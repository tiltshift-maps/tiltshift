import {groundAt,overview,type Relief} from './terrain';
import earcut from 'earcut';
import { unpackTile } from './wire';
import { fixture } from './fixtures';
import { Mesh, norm, pack, UP } from './mesh';
import type { Geometry } from './mesh';
import {inside} from './visibility';
import {track} from './labels/track';
import {cluster} from './tiles/clusters';
export {inside} from './visibility';
import {cutLayers,type Mask,type Vec3} from './types';

import {SIZES,pageId} from './tiles/grid';
export {SIZES};
const scale = [1,1/4,1/8,1/16];
// A few centimetres of separation make surfaces order-independent across tiles.
const grade = [0,.018,.084,.038,.050,.054,.060,.069,.103,.055,.080,.076,.077,.092,.13,.23,.089,.089,.052,
  0,0,0,0,0,0,.204,.219,.226,.246,.181,0,.084];

class Reader {
  offset=0;
  view: DataView;
  bytes: Uint8Array;
  decoder=new TextDecoder();
  constructor(buffer:ArrayBuffer) {
    this.view=new DataView(buffer);
    this.bytes=new Uint8Array(buffer);
  }
  u8() {return this.view.getUint8(this.offset++);}
  i16() {this.offset+=2;return this.view.getInt16(this.offset-2,true);}
  u16() {this.offset+=2;return this.view.getUint16(this.offset-2,true);}
  u32() {this.offset+=4;return this.view.getUint32(this.offset-4,true);}
  f32() {this.offset+=4;return this.view.getFloat32(this.offset-4,true);}
  delta() {
    let x=0;
    for(let shift=0;shift<=14;shift+=7) {
      const b=this.u8();
      x|=(b&127)<<shift;
      if (!(b&128)) return (x>>>1)^-(x&1);
    }
    throw Error('Bad landmark index');
  }
  string(n:number) {
    this.offset+=n;
    if (this.offset>this.view.byteLength) throw Error('Truncated tile');
    return this.decoder.decode(this.bytes.subarray(this.offset-n,this.offset));
  }
}

// A planar path with mitred joins. The fragment shader adds curbs, centre
// dashes, zebra markings and bike-lane edges from just two vertices per knot.
function stroke(m:Mesh, xy:number[], width:number, z:number, material:number) {
  if (xy.length<4) return;
  let dx=0,dy=0, progress=0, prev=0;
  // Whole bars at both curbs. Use distance along the way for all other paint.
  let repeat=1;
  if((material&255)===24) {
    let length=0;
    for(let i=2;i<xy.length;i+=2) length+=Math.hypot(xy[i]-xy[i-2],xy[i+1]-xy[i-1]);
    if(length>.1)repeat=Math.max(1,Math.round(length/1.09))/length;
  }
  for (let j=0; j<xy.length; j+=2) {
    const x=xy[j], y=xy[j+1];
    let sx=dx, sy=dy;
    if (j+2<xy.length) {
      sx=xy[j+2]-x; sy=xy[j+3]-y;
      const d=Math.hypot(sx,sy)||1;
      sx/=d; sy/=d;
    }
    if (j===0) {dx=sx;dy=sy;}
    if (j) progress+=Math.hypot(x-xy[j-2],y-xy[j-1]);
    const factor=width*.5/Math.max(.45,1+dx*sx+dy*sy);
    const ex=-(dy+sy)*factor, ey=(dx+sx)*factor;
    const v=m.vertex(x+ex,y+ey,z,UP,material,0,progress*repeat,width);
    m.vertex(x-ex,y-ey,z,UP,material,width,progress*repeat,width);
    if (j) {m.tri(prev,prev+1,v);m.tri(v,prev+1,v+1);}
    dx=sx;dy=sy;prev=v;
  }
}

function deck(m:Mesh,xy:number[],heights:number[],kind:number,width:number,lanes:number,flags:number,d:number) {
  if(xy.length<4)return;
  const material=kind<=5?pack(19,kind,lanes||(kind<4?2:1),flags&7):kind===8?21:20;
  const edge=pack(22,0,0,1);
  let prev=0,walk=0,tx=0,ty=0;
  for(let j=0;j<xy.length;j+=2){
    const x=xy[j],y=xy[j+1];
    let u=tx,v=ty;
    if(j+2<xy.length){
      const len=Math.hypot(xy[j+2]-x,xy[j+3]-y)||1;
      u=(xy[j+2]-x)/len;v=(xy[j+3]-y)/len;
    }
    if(!j){tx=u;ty=v;}
    else walk+=Math.hypot(x-xy[j-2],y-xy[j-1]);
    const f=.5*width/Math.max(.47,1+tx*u+ty*v),ex=-(ty+v)*f,ey=(tx+u)*f;
    const z=groundAt(m.terrain,x,y)+heights[j>>1]+.179;
    const top=(side:number)=>Math.max(.176,z-groundAt(m.terrain,x+side*ex,y+side*ey));
    const left=top(1),right=top(-1);
    const here=m.vertex(x+ex,y+ey,left,UP,material,0,walk,width);
    m.vertex(x-ex,y-ey,right,UP,material,width,walk,width);
    if(j){m.raw(prev,prev+1,here);m.raw(here,prev+1,here+1);}
    if(d>0){
      // Dark fascia in shade, with a pale safety curb. Keep beneath-deck
      // streets, rail and water intact at every level of detail.
      const depth=Math.min(1.46,width*.152);
      for(const side of [1,-1]){
        const h=side>0?left:right;
        const n=norm(side*ex,side*ey,0);
        const at=m.vertex(x+side*ex,y+side*ey,h+(d>1?.31:.06),n,edge);
        m.vertex(x+side*ex,y+side*ey,h-depth,n,edge);
        if(!j)continue;
        const a=prev+(at-here);
        m.raw(a,at,at+1);m.raw(a,a+1,at+1);
      }
      if(j){
        m.raw(prev+3,here+3,prev+5);m.raw(prev+5,here+3,here+5);
      }
    }
    prev=here;tx=u;ty=v;
  }
}

function path(m:Mesh, xy:number[], kind:number, width:number, lanes:number, flags:number, d:number) {
  if (xy.length<4) return;
  const over=(flags&1) ? 1.2 : 0;
  const curb=flags&2;
  if (kind<=5) {
    if (d===3 && flags&8) return; // measured street + paint, keep only the label
    if (d>1 && !curb) stroke(m,xy,width+1,.116+over,pack(22,0,0,flags&1));
    // Use the surveyed roadbed for the silhouette. Its centreline carries paint.
    stroke(m,xy,curb?Math.max(3,width*.68):width,.146+(5-kind)*.006+over,
           pack(19,kind,lanes || (kind<4 ? 2:1),flags));
  } else if (kind===6 || kind===7 || kind===13) {
    stroke(m,xy,width,(kind===13?.108:.112)+over,pack(kind===13?22:20));
  } else if (kind===8) {
    stroke(m,xy,width,.185+over,pack(21));
  } else if (kind===9) stroke(m,xy,width,.184+over,pack(23));
  else if (kind===10) stroke(m,xy,width,.115,pack(8));
  else if (kind===11) stroke(m,xy,width,.086,pack(2));
  else if (kind===12) stroke(m,xy,width,.201+over,pack(24));
  else if (kind===14) stroke(m,xy,.157,.21,pack(25));
}

function face(m:Mesh, r:Reader, ox:number,oy:number,q:number,z:number,
              roof:number,wall=0, storey=0) {
  const count=r.u16(), varying=z===0;
  const xy:number[]=[], zs:number[]=[], holes:number[]=[];
  const paving=roof===26||roof===27;
  let longest=0,cs=1,sn=0;
  for (let ring=0; ring<count; ++ring) {
    const n=r.u16(), start=xy.length/2;
    let area=0;
    for (let i=0;i<n;i++) {
      const x=ox+r.i16()*q,y=oy+r.i16()*q;
      xy.push(x,y);
      if (varying) zs.push(r.i16()*.1);
      if (i) area+=xy[xy.length-4]*y-x*xy[xy.length-3];
    }
    if (n<3) {
      xy.length=start*2;
      if (varying) zs.length=start;
      continue;
    }
    if (start) holes.push(start);
    if ((!wall&&!paving)||m.compact) continue;
    area+=xy[xy.length-2]*xy[start*2+1]-xy[start*2]*xy[xy.length-1];
    const order=(area>0)!==(ring>0)?1:-1;
    if(paving) {
      for(let i=start;i<start+n;i++) {
        const j=i+1===start+n?start:i+1;
        const ax=xy[2*i],ay=xy[2*i+1],bx=xy[2*j],by=xy[2*j+1];
        const w=Math.hypot(bx-ax,by-ay);
        if(w>longest){cs=(bx-ax)/w;sn=(by-ay)/w;longest=w;}
        m.curb(ax,ay,bx,by,z,order);
      }
      continue;
    }
    // Keep the top row of windows below the eaves. The two halves of a
    // gable share a ridge but neither should gain a storey at its midpoint.
    let eave=z;
    if(varying) {
      eave=Infinity;
      for(let i=start;i<start+n;i++) eave=Math.min(eave,zs[i]);
    }
    const floors=Math.min(255,Math.max(1,Math.round((eave-.22)/storey)));
    const interval=Math.max(2.36,Math.min(5.6,(eave-.22)/floors));
    const skin=(wall&0xff00ffff)|(floors<<16);
    for (let i=start; i<start+n; i++) {
      const j=i+1===start+n?start:i+1;
      const ax=xy[2*i],ay=xy[2*i+1],bx=xy[j*2],by=xy[j*2+1];
      const w=Math.hypot(bx-ax,by-ay);
      if (w<.03) continue;
      const normal=norm((by-ay)*order,(ax-bx)*order,0);
      const za=varying?zs[i]:z,zb=varying?zs[j]:z;
      const v=m.vertex(ax,ay,0,normal,skin,0,0,w,interval);
      m.vertex(bx,by,0,normal,skin,w,0,w,interval);
      m.vertex(bx,by,zb,normal,skin,w,zb,w,interval);
      m.vertex(ax,ay,za,normal,skin,0,za,w,interval);
      m.quad(v);
    }
  }
  if (xy.length<6) return;
  const ids=xy.length===6?[0,1,2]:earcut(xy,holes);
  if (!ids.length) return;
  if(m.compact && wall){
    let base=0;
    for(let i=0;i<xy.length;i+=2) {
      const v=m.vertex(xy[i],xy[i+1],0,UP,wall);
      m.vertex(xy[i],xy[i+1],varying?zs[i/2]:z,UP,wall);
      if(i===0)base=v;
    }
    let first=0;
    for(const end of [...holes,xy.length/2]) {
      for(let i=first;i<end;i++) {
        const a=base+2*i,b=base+2*(i+1===end?first:i+1);
        m.tri(a,b,b+1);m.tri(a,b+1,a+1);
      }
      first=end;
    }
    for(let j=0;j<ids.length;j+=3)
      m.tri(base+2*ids[j]+1,base+2*ids[j+1]+1,base+2*ids[j+2]+1);
    return;
  }
  let normal=UP;
  if (varying) {
    const [a,b,c]=ids;
    const x=xy[b*2]-xy[a*2],y=xy[b*2+1]-xy[a*2+1],h=zs[b]-zs[a];
    const u=xy[c*2]-xy[a*2],v=xy[c*2+1]-xy[a*2+1],k=zs[c]-zs[a];
    const sign=(x*v-y*u)<0?-1:1;
    normal=norm((y*k-h*v)*sign,(u*h-x*k)*sign,Math.abs(x*v-y*u));
  }
  let start=0;
  for (let i=0; i<xy.length; i+=2) {
    const x=xy[i],y=xy[i+1];
    const v=m.vertex(x,y,varying?zs[i>>1]:z,normal,roof,paving?x*cs+y*sn:0,paving?y*cs-x*sn:0);
    if (!i) start=v;
  }
  for (let j=0; j<ids.length; j+=3) m.tri(start+ids[j],start+ids[j+1],start+ids[j+2]);
}

/** A city-wide mesh which never participates in tile eviction. Footprint
 * deltas cost four bytes per vertex, towers eight bytes each. Keep the
 * ground in painter's order to avoid depth precision issues at city scale.
 */
export function decodeOverview(buffer:ArrayBuffer):Geometry {
  const r=new Reader(buffer);
  if(r.string(4)!=='BA01')throw Error('Unsupported overview');
  const ground=r.u32(),groups=r.u32(),towers=r.u32();
  const m=new Mesh(undefined,true);
  function shell(xy:number[],holes:number[],height:number,kind:number) {
    let base=0,step=height?2:1;
    for(let i=0;i<xy.length;i+=2) {
      const idx=m.vertex(xy[i],xy[i+1],0,UP,kind);
      if(!i)base=idx;
      if(height)m.vertex(xy[i],xy[i+1],height,UP,kind);
    }
    if(height){
      let start=0;
      for(const end of [...holes,xy.length/2]){
        for(let j=start;j<end;j++){
          const a=base+2*j,b=base+2*(j+1===end?start:j+1);
          m.raw(a,b,b+1);m.raw(a,b+1,a+1);
        }
        start=end;
      }
      base++;
      m.buildings++;
    }
    const indices=earcut(xy,holes);
    for(let k=0;k<indices.length;k+=3)m.raw(base+indices[k]*step,base+indices[k+1]*step,base+indices[k+2]*step);
  }
  let split=0;
  for(let i=0;i<ground+groups;i++) {
    const kind=r.u8(),value=r.u8(),rings=r.u16(),xy:number[]=[],holes:number[]=[];
    for(let ring=0;ring<rings;ring++) {
      if(ring)holes.push(xy.length/2);
      let x=0,y=0,n=r.u16();
      while(n-->0){
        x+=4*r.i16();
        y+=4*r.i16();
        xy.push(x,y);
      }
    }
    if(kind===19)stroke(m,xy,value,0,pack(19,value>14?1:4));
    else if(kind===32)shell(xy,holes,value,pack(32+(i%7===1?2:0),i*179&255));
    else shell(xy,holes,0,kind);
    if(i+1===ground)split=m.indexCount;
  }
  for(let i=0;i<towers;i++){
    const x=2*r.i16(),y=2*r.i16(),height=2*r.u8(),w=r.u8(),h=r.u8(),angle=r.u8()*Math.PI/255;
    const a=Math.cos(angle),b=Math.sin(angle),u=a*w,v=b*w,l=-b*h,t=a*h;
    shell([x-u-l,y-v-t,x+u-l,y+v-t,x+u+l,y+v+t,x-u+l,y-v+t],[],height,pack(32+(i%3===0?1:i%2?3:4),i*137&255));
  }
  if(r.offset!==buffer.byteLength)throw Error('Unexpected end of overview');
  const mesh=m.finish('overview');
  mesh.groundIndices=split;
  return mesh;
}

function skipFaces(r:Reader,n:number) {
  while (n-->0) {
    const stride=r.u16()===0?6:4;
    let paths=r.u16();
    while (paths-->0) {const size=r.u16();r.offset+=size*stride;}
    if (r.offset>r.view.byteLength) throw Error('Truncated building');
  }
}

type Layer=Mask['layers'][number];

// A single coarse tile can have thousands of trees and hundreds of building
// masks. Index the rings once and reserve the polygon test for nearby points.
function pointFilter(masks:Mask[]) {
  type Region={left:number;bottom:number;right:number;top:number;ring:Mask['ring']};
  if(!masks.length)return ()=>false;
  const groups:Partial<Record<Layer,Region[]>>=Object.create(null);
  for(const {layers,ring} of masks){
    let left=Infinity,bottom=Infinity,right=-Infinity,top=-Infinity;
    for(const [x,y] of ring){
      left=Math.min(left,x);right=Math.max(right,x);
      bottom=Math.min(bottom,y);top=Math.max(top,y);
    }
    const region={left,bottom,right,top,ring};
    for(const layer of layers)(groups[layer]??=[]).push(region);
  }
  return (x:number,y:number,layer:Layer)=>{
    const group=groups[layer];
    if(group)for(const r of group){
      if(x>=r.left&&x<=r.right&&y>=r.bottom&&y<=r.top&&inside(x,y,r.ring))return true;
    }
    return false;
  };
}

export function decodeTile(buffer:ArrayBuffer,masks:Mask[]=[],terrain?:Relief,replaced?:Set<number>): Geometry {
  buffer=unpackTile(buffer);
  const r=new Reader(buffer);
  const version=r.string(4), overlay=version==='BP01';
  if (!overlay && version!=='BK01') throw Error('Unsupported tile version');
  const d=r.u8(),size=SIZES[d],q=scale[d];
  if (!size) throw Error('Invalid tile resolution');
  if (!d)terrain=overview(terrain);
  else if (d===1&&terrain?.detail)terrain={...terrain,detail:undefined};
  const m=new Mesh(terrain,d<=1);
  const ox=(r.i16()+.5)*size, oy=(r.i16()+.5)*size;
  let street:number[]|undefined;
  const spans:number[]=[];
  if(!overlay)m.ground(ox-size/2,oy-size/2,size);
  const hidden=pointFilter(masks);
  while (r.offset<buffer.byteLength) {
    const command=r.u8(), type=r.u8();
    switch (command) {
      case 1:
        if (!grade[type]) throw Error('Unknown surface type');
        face(m,r,ox,oy,q,grade[type],type);
        break;
      case 2:
      case 9: {
        const w=r.u8()*.2,lanes=r.u8(),flags=r.u8();
        const way=command===9?r.u32():0,measured=command===9&&Boolean(flags&32);
        const n=r.u16(),line:number[]=[],rise:number[]=[];
        street=undefined;
        if(way&&replaced?.has(way)){
          r.offset+=n*(measured?6:4);
          if(r.offset>buffer.byteLength)throw Error('Truncated road');
          break;
        }
        for (let i=0;i<n;i++){
          line.push(ox+r.i16()*q,oy+r.i16()*q);
          if(measured)rise.push(r.i16()*.1);
        }
        if(command===2)street=line;
        if(measured)deck(m,line,rise,type,w,lanes,flags,d);
        else path(m,line,type,w,lanes,flags,d);
        break;
      }
      case 3: {
        const seed=r.u8(), levels=r.u8(), h=r.u16()*.1;
        const x=ox+r.i16()*q, y=oy+r.i16()*q, count=r.u16();
        if (hidden(x,y,'building')) {skipFaces(r,count);break;}
        m.buildings++;
        m.anchor=groundAt(terrain,x,y);
        const page=pageId(x,y);
        const wall=pack(32+type,seed,levels,page), roof=pack(40+type,seed,levels,page);
        const first=m.vertexCount;
        const storey=Math.max(2.4,Math.min(5,h/(levels||1)));
        for (let i=0;i<count;i++) face(m,r,ox,oy,q,r.u16()*.1,roof,wall,storey);
        if(d>1&&!overlay&&m.vertexCount>first)spans.push(x,y,seed,m.highest(first),first,m.vertexCount);
        break;
      }
      case 4: {
        const x=ox+r.i16()*q, y=oy+r.i16()*q, h=r.u8()*.1, seed=r.u8(), variant=r.u8();
        if (type>=m.objects.length) throw Error('Unknown point type');
        const angle=type<=2?seed*2.399963:variant*Math.PI/128;
        const s=type===0?seed+variant*256:seed;
        if (!hidden(x,y,type<=2?'tree':'furniture')) m.objects[type].push(x,y,h,s,Math.cos(angle),Math.sin(angle),groundAt(terrain,x,y));
        break;
      }
      case 5: {
        const x=ox+r.i16()*q,y=oy+r.i16()*q;
        const angle=r.u8()*Math.PI/128,rank=r.u8(),text=r.string(r.u8());
        m.labels.push({x,y,role:type,angle,rank,text,run:type===0?track(street,x,y,angle):undefined});
        break;
      }
      case 6:
        // A low-rise group occupies one shape. Individual towers and
        // contributed models remain separate at every zoom.
        if(d!==0 || !type)throw Error('Unexpected block group');
        m.followSlope=true;
        face(m,r,ox,oy,q,type,pack(40),pack(32));
        m.followSlope=false;
        break;
      case 7: {
        if(!overlay || type>2)throw Error('Unknown roof fixture');
        const x=ox+r.i16()*q,y=oy+r.i16()*q,ax=ox+r.i16()*q,ay=oy+r.i16()*q;
        const z=r.u16()*.1,w=r.u8()*.1,depth=r.u8()*.1,h=r.u8()*.1,angle=r.u8()*Math.PI/128;
        if(!hidden(ax,ay,'building'))
          fixture(m,type,x,y,z+groundAt(terrain,ax,ay),w,depth,h,angle);
        break;
      }
      case 8: {
        if(d!==1||type!==1) throw Error('Unexpected canopy layer');
        const count=r.u16(),crowns=m.objects[0];
        for(let i=0;i<count;i++){
          const bits=r.u16()|(r.u8()<<16);
          const x=ox-1023+2*(bits&1023),y=oy-1023+2*((bits>>10)&1023);
          if(hidden(x,y,'tree'))continue;
          const h=4+(bits>>>20),seed=(x*5393^y*8957)&255;
          crowns.push(x,y,h,seed,1,0,groundAt(terrain,x,y));
        }
        break;
      }
      default: throw Error('Unknown tile command');
    }
  }
  for (const layer of cutLayers) {
    const cuts=masks.filter(mask=>mask.layers.includes(layer));
    if(!cuts.length)continue;
    m.cut(cuts.map(mask=>mask.ring),layer,layer==='shell'&&spans.length?spans:undefined);
    if(layer==='road')m.labels=m.labels.filter(a=>a.role!==0||!hidden(a.x,a.y,'road'));
    if(layer==='overpass')m.labels=m.labels.filter(a=>a.role!==0||!hidden(a.x,a.y,'overpass'));
    if(layer==='outline')m.labels=m.labels.filter(a=>a.role!==0||!hidden(a.x,a.y,'outline'));
  }
  const mesh=m.finish(d>1&&!overlay?'building':undefined,
    spans.length&&spans.length<=65535*6?new Float32Array(spans):undefined);
  cluster(mesh,ox-size/2,oy-size/2,size);
  return mesh;
}

// Index and swatch streams are independent of the basemap. Axis deltas
// wrap in 16 bits and are rotated into the city grid only after decoding.
export function decodeModel(buffer:ArrayBuffer, position:Vec3, terrain?:Relief): Geometry {
  const r=new Reader(buffer);
  const version=r.string(4);
  if (!['BM02','BM03','BM04','BM05'].includes(version)) throw Error('Unsupported landmark version');
  const scale=r.u16()/1000, count=r.u32(), triangles=r.u32(), cs=r.f32(), sn=r.f32();
  if (!count || !triangles || count>300000 || triangles>100000 || scale<.005 || scale>1 ||
      !Number.isFinite(cs+sn) || Math.abs(cs*cs+sn*sn-1)>.0001 ||
      22+count*6+triangles*7>buffer.byteLength) throw Error('Invalid landmark header');
  // Only terrain-following faces need a height relative to the model.
  // Keep it in the original units alongside the transformed coordinates.
  const levels=new Int16Array(count);
  const world:Vec3[]=new Array(count);
  // One corner per vertex of each face. The builder can still grow to
  // split a terrain-following triangle across elevation cells.
  const m=new Mesh(terrain,false,triangles*3);
  const base=position[2]+groundAt(terrain,position[0],position[1]);
  let dx=0,dy=0,dz=0;
  for (let i=0;i<count;i++) {
    dx=(dx+r.i16())<<16>>16;
    dy=(dy+r.view.getInt16(22+2*(i+count),true))<<16>>16;
    dz=(dz+r.view.getInt16(22+2*(i+count*2),true))<<16>>16;
    const x=position[0]+scale*(dx*cs-dy*sn),y=position[1]+scale*(dx*sn+dy*cs),z=scale*dz;
    levels[i]=dz;
    const foot=Math.abs(z)<=.1 && terrain ? Math.min(base,groundAt(terrain,x,y)-.3) : base;
    world[i]=[x,y,foot+z];
  }
  const local=(i:number,follow=false):Vec3=>{
    const [x,y]=world[i],z=scale*levels[i];
    return [x,y,follow?groundAt(terrain,x,y)+z:z];
  };
  const colors=22+count*6;
  r.offset=colors+triangles*4;
  const smooth=new Map<number,number[]>();
  let a=0, rowA=-1, rowC=-1;
  for (let i=0;i<triangles;i++) {
    a+=r.delta();
    const b=a+r.delta(),c=a+r.delta(),s=r.view.getUint32(colors+i*4,true);
    if (a<0 || b<0 || c<0 || a>=count || b>=count || c>=count || (s&127)<64 || ((s&127)>95&&((s&127)<110||(s&127)>112)) || (s&127)===79)
      throw Error('Invalid landmark triangle');
    if((s&255)!==89)rowA=-1;
    if (!(s&128)) {
      const first=m.face(world[a],world[b],world[c],s);
      const kind=s&127;
      if (kind===89) {
        // One quad per row instead of one mesh per chair. Recover its
        // four UVs from the two triangles emitted by Model.quad().
        if(a===rowA && b===rowC){
          m.chairs(first-3);
          rowA=-1;
        } else {
          rowA=a;
          rowC=c;
        }
      }
      if(kind>=85 && kind<=88){
        const ids=[a,b,c];
        for(let j=0;j<3;j++){
          const key=ids[j]*128+(s&127);
          const corners=smooth.get(key);
          if(corners)corners.push(first+j);
          else smooth.set(key,[first+j]);
        }
      }
    }
    else if (levels[a]===levels[b] && levels[b]===levels[c]) {
      m.drape=true;
      m.face(local(a),local(b),local(c),s);
      m.drape=false;
    } else {
      m.face(local(a,true),local(b,true),local(c,true),s);
    }
  }
  const lights=r.u16();
  if (lights>2048 || r.offset+lights*12>buffer.byteLength) throw Error('Invalid landmark lights');
  const sources:number[]=[];
  for(let j=0;j<lights;j++) {
    const dx=scale*r.i16(),dy=scale*r.i16(),x=position[0]+dx*cs-dy*sn,y=position[1]+dx*sn+dy*cs;
    const dz=scale*r.i16(),radius=r.i16()/10,rgb=r.u32();
    const z=dz+(rgb&1?groundAt(terrain,x,y):base);
    sources.push(x,y,z,radius,(rgb>>>8&255)/255,(rgb>>>16&255)/255,(rgb>>>24)/255);
  }
  if (lights) m.objects.push(sources);
  if(version!=='BM02'){
    const n=r.u16();
    if(n>8192||r.offset+n*11>buffer.byteLength)throw Error('Invalid tree list');
    for(let i=0;i<n;i++){
      const dx=scale*r.i16(),dy=scale*r.i16(),x=position[0]+dx*cs-dy*sn,y=position[1]+dx*sn+dy*cs;
      const dz=scale*r.i16(),height=r.u16()/100,kind=r.u8(),form=r.u8(),seed=r.u8();
      const type=kind&127,angle=seed*2.399963;
      if(type>2 || height<=0 || height>100 || form>6)throw Error('Invalid tree');
      const ground=(kind&128)?groundAt(terrain,x,y):base;
      m.objects[type].push(x,y,height,seed+form*256,Math.cos(angle),Math.sin(angle),ground+dz-.14);
    }
  }
  let wires:Float32Array<ArrayBuffer>|undefined;
  if(version==='BM04'||version==='BM05'){
    const n=r.u16();
    if(!n||n>16384||r.offset+n*18!==buffer.byteLength)throw Error('Invalid cable list');
    // A reusable strip followed by one instance per line segment.
    wires=new Float32Array(8+n*11);
    wires.set([-1,0,1,0,-1,1,1,1]);
    const offset=r.offset;
    const endpoints=version==='BM05'?new Int16Array(6):undefined;
    if(endpoints)r.offset+=n*12;
    let i=8;
    for(let j=0;j<n;j++){
      // The Int16Array wraps across the signed boundary, even when the
      // distance between two endpoints is larger than a signed delta.
      if(endpoints)for(let k=0;k<6;k++)endpoints[k]+=r.view.getInt16(offset+2*(n*k+j),true);
      for(let k=0;k<2;k++){
        const x=scale*(endpoints?endpoints[3*k]:r.i16());
        const y=scale*(endpoints?endpoints[3*k+1]:r.i16());
        wires[i++]=position[0]+x*cs-y*sn;
        wires[i++]=position[1]+x*sn+y*cs;
        wires[i++]=base+scale*(endpoints?endpoints[3*k+2]:r.i16());
      }
      const radius=r.u16(),rgb=r.u32(),kind=rgb&255;
      if(radius===0||radius>2000||kind<64||kind>95||kind===79)throw Error('Invalid cable style');
      wires[i++]=radius*.001;
      wires[i++]=(rgb>>>8&255)/255;
      wires[i++]=(rgb>>>16&255)/255;
      wires[i++]=(rgb>>>24)/255;
      wires[i++]=kind===65||kind===69?1:kind===71||kind===77?.68:0;
    }
  }
  if(r.offset!==buffer.byteLength)throw Error('Unexpected model data');
  m.soften(smooth);
  const mesh=m.finish('model');
  mesh.wires=wires;
  return mesh;
}
