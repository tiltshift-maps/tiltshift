import {heights,type HeightField} from './visibility';
import {cellStep,groundAt,type Relief} from './terrain';
import type { CutLayer, Point, Vec3 } from './types';

export interface Label {
  x: number; y: number; role: number; angle: number; rank: number; text: string;
  run?: [number,number];
}
export interface Geometry {
  vertices: ArrayBuffer;
  indices: Uint32Array<ArrayBuffer>|Uint16Array<ArrayBuffer>;
  clusters?:Float32Array<ArrayBuffer>;
  instances: Float32Array<ArrayBuffer>[];
  labels: Label[];
  buildings: number;
  groundIndices?:number;
  paneIndices?:number;
  field?: HeightField;
  water?: Float32Array<ArrayBuffer>;
  wires?: Float32Array<ArrayBuffer>;
  compact:boolean;
}
export const STRIDE = 32;

/** A model emits three separate corners per face for flat shading, UVs
 * and smooth normals. Once that work is done, adjacent triangles can use
 * the same vertex if every attribute agrees. Leave the draw order intact. */
export function shareCorners(mesh:Geometry) {
  const {vertices,indices}=mesh;
  // Survey buildings have independent, contiguous ranges for recoloring.
  if(mesh.compact||mesh.field?.spans)return;
  const words=new Uint32Array(vertices),count=words.length/8;
  const remap=new Uint32Array(count),recent=new Uint32Array(1024);
  let n=0;
  for(let i=0;i<count;i++){
    const at=8*i;
    // One candidate per slot keeps the work bounded on repetitive facades.
    // A collision only misses an opportunity to share.
    const slot=Math.imul(words[at]+31*words[at+1]+73*words[at+2],0x9e3779b1)>>>22;
    const other=recent[slot]-1;
    let j=0;
    if(other>=0)while(j<8&&words[at+j]===words[8*other+j])j++;
    if(j===8){remap[i]=other;continue;}
    if(i!==n)for(let j=0;j<8;j++)words[8*n+j]=words[at+j];
    remap[i]=n++;
    recent[slot]=n;
  }
  if(n===count)return;
  mesh.vertices=vertices.slice(0,n*STRIDE);
  // WebGL 2 reserves 65535 for primitive restart.
  if(n<=65535&&indices.BYTES_PER_ELEMENT===4)mesh.indices=new Uint16Array(indices.length);
  for(let i=0;i<indices.length;i++)mesh.indices[i]=remap[indices[i]];
}

/** Move the ground of a lot from its own origin to that of the scene. */
export function shift({vertices,compact,clusters,field}:Geometry,[x,y]:Point) {
  const f=new Float32Array(vertices),stride=compact?4:8;
  for(let i=0;i<f.length;i+=stride){f[i]+=x;f[i+1]+=y;}
  if(clusters)for(let k=0;k<clusters.length;k+=8)for(const i of [2,5]){clusters[k+i]+=x;clusters[k+i+1]+=y;}
  if(field){field.x+=x;field.y+=y;}
}

export const pack = (a: number, b=0, c=0, d=0) => a | (b<<8) | (c<<16) | (d<<24);
export const norm = (a:number,b:number,c:number) => {
  const f=127 / (Math.hypot(a,b,c)||1);
  return pack(Math.round(a*f)&255,Math.round(b*f)&255,Math.round(c*f)&255);
};
export const UP = norm(0,0,1);

export class Mesh {
  constructor(readonly terrain?:Relief,readonly compact=false,corners=0) {
    this.f=new Float32Array(corners?corners*8:8192);
    this.i=new Uint32Array(this.f.buffer);
    this.ix=new Uint32Array(corners||3072);
  }
  anchor=0;
  drape=false;
  followSlope=false;
  private flatZ=0;
  private wet=false;
  private clear=false;
  private f:Float32Array<ArrayBuffer>;
  private i:Uint32Array<ArrayBuffer>;
  private ix:Uint32Array<ArrayBuffer>;
  private length = 0;
  private count = 0;
  objects: number[][] = [[],[],[],[],[],[],[]];
  labels: Label[] = [];
  buildings = 0;

  vertex(x:number,y:number,z:number, normal:number, material:number,
         u=0,v=0,width=0,height=0) {
    const i = this.length;
    if (i >= this.f.length) {
      const f=new Float32Array(i*2);
      f.set(this.f);
      this.f=f;
      this.i=new Uint32Array(f.buffer);
    }
    this.f[i]=x; this.f[i+1]=y;
    this.flatZ=z;
    const kind=material&255;
    if(kind===1||kind===2||kind===31||kind===68)this.wet=true;
    if(kind===111)this.clear=true;
    if (kind<32 || this.drape || this.followSlope) z+=groundAt(this.terrain,x,y);
    else if (kind<48) {
      if (z===0 && this.terrain) {
        z=Math.min(this.anchor,groundAt(this.terrain,x,y))-2;
        v=z-this.anchor;
      }
      else z+=this.anchor;
    }
    this.f[i+2]=z;
    this.i[i+3]=normal; this.i[i+4]=material;
    this.f[i+5]=u; this.f[i+6]=v;
    this.i[i+7]=(Math.round(width*16)&65535) | (Math.round(height*16)<<16);
    this.length+=8;
    return i/8;
  }
  tri(a:number,b:number,c:number) {
    if (this.terrain && (this.drape || (this.i[8*a+4]&255)<32)) {
      // Subdivide on the elevation grid in the worker. A footpath and a park
      // then occupy exactly parallel planes, even over a hill.
      this.split([a,b,c],0,this.flatZ,this.terrain.step);
    } else this.raw(a,b,c);
  }
  private split(poly:number[],axis:number,z:number,step:number) {
    for(;axis<3;axis++){
      // X and Y clipping have confined this polygon to one coarse cell.
      // Use an interior point since a vertex could lie on its upper edge.
      if(axis===2 && this.terrain?.detail && step===this.terrain.step){
        let x=0,y=0;
        for(const i of poly){x+=this.f[8*i];y+=this.f[8*i+1];}
        const finer=cellStep(this.terrain,x/poly.length,y/poly.length);
        if(finer<step){this.split(poly,0,z,finer);return;}
      }
      const at=(i:number)=>axis<2?this.f[8*i+axis]:this.f[8*i]+this.f[8*i+1];
      let lo=Infinity,hi=-Infinity;
      for(const id of poly){const d=at(id);lo=Math.min(lo,d);hi=Math.max(hi,d);}
      const first=Math.floor((lo+.004)/step)+1,last=Math.ceil((hi-.004)/step)-1;
      if (first>last) continue;
      const cut=Math.floor((first+last)*.5)*step;
      const left:number[]=[],right:number[]=[];
      for(let j=0;j<poly.length;j++){
        const a=poly[j],b=poly[(j+1)%poly.length],p=at(a),q=at(b);
        if(p<=cut)left.push(a);
        if(p>=cut)right.push(a);
        if((p<cut&&q>cut)||(p>cut&&q<cut)){
          const t=(cut-p)/(q-p);
          const lerp=(k:number)=>this.f[8*a+k]+(this.f[8*b+k]-this.f[8*a+k])*t;
          const normal=UP|(this.i[8*a+3]&0xff000000);
          const i=this.vertex(lerp(0),lerp(1),z,normal,this.i[8*a+4],lerp(5),lerp(6),
            (this.i[8*a+7]&65535)/16,this.i[8*a+7]>>>20);
          left.push(i);right.push(i);
        }
      }
      if(left.length>=3)this.split(left,axis,z,step);
      if(right.length>=3)this.split(right,axis,z,step);
      return;
    }
    for(let i=2;i<poly.length;i++) this.raw(poly[0],poly[i-1],poly[i]);
  }
  ground(x:number,y:number,size:number) {
    if (!this.terrain)return;
    const step=this.terrain.step,n=Math.round(size/step);
    let prev:number[]=[];
    for(let j=0;j<=n;j++) {
      const row=[];
      for(let i=0;i<=n;i++){
        const v=this.vertex(x+i*step,y+j*step,0,UP,0);
        row.push(v);
        if (i&&j) {
          const a=x+(i-1)*step,b=y+(j-1)*step;
          const local=cellStep(this.terrain,a,b);
          if(local===step){
            this.raw(prev[i-1],prev[i],row[i-1]);
            this.raw(prev[i],v,row[i-1]);
          } else this.patch(a,b,local,step/local);
        }
      }
      prev=row;
    }
  }
  private patch(x:number,y:number,step:number,n:number) {
    for(let j=0;j<=n;j++)for(let i=0;i<=n;i++){
      const v=this.vertex(x+i*step,y+j*step,0,UP,0);
      if(i&&j){
        this.raw(v-n-2,v-n-1,v-1);
        this.raw(v-n-1,v,v-1);
      }
    }
  }
  /** Already triangulated in 3D. In particular, never drape a deck over
   * terrain a second time when a tile crosses an elevation cell. */
  raw(a:number,b:number,c:number) {
    if (this.count === this.ix.length) {
      const next = new Uint32Array(this.count*2);
      next.set(this.ix);
      this.ix=next;
    }
    this.ix[this.count++]=a;this.ix[this.count++]=b;this.ix[this.count++]=c;
  }
  quad(i:number) {
    this.tri(i,i+1,i+2); this.tri(i,i+2,i+3);
  }
  curb(ax:number,ay:number,bx:number,by:number,z:number,order:number) {
    // A clipping edge on a tile boundary is not a real kerb.
    if((ax===bx && ax%512===0)||(ay===by && ay%512===0))return;
    const dx=bx-ax,dy=by-ay,w=Math.hypot(dx,dy);
    if(w<.11)return;
    const nx=dy*order/w,ny=-dx*order/w;
    const n=norm(nx,ny,.68),material=pack(30);
    const u=.082*nx,v=.082*ny;
    // Endpoints already follow the local terrain, like the walking surface.
    // A vertical lip has two heights, so bypass planar polygon splitting.
    const i=this.vertex(ax+u,ay+v,.068,n,material);
    this.vertex(bx+u,by+v,.068,n,material);
    this.vertex(bx,by,z,n,material);
    this.vertex(ax,ay,z,n,material);
    this.raw(i,i+1,i+2);this.raw(i,i+2,i+3);
  }
  face(a:Vec3,b:Vec3,c:Vec3,material:number) {
    const u=b[0]-a[0],v=b[1]-a[1],w=b[2]-a[2];
    const x=c[0]-a[0],y=c[1]-a[1],z=c[2]-a[2];
    // Preserve the model's drape flag in the spare normal byte. A building
    // tint should leave its pedestrian plaza and street furniture untouched.
    const n=norm(v*z-w*y,w*x-u*z,u*y-v*x)|((material&128)<<23);
    material&=~128;
    const first=this.vertex(a[0],a[1],a[2],n,material);
    this.tri(first,this.vertex(b[0],b[1],b[2],n,material),this.vertex(c[0],c[1],c[2],n,material));
    if((material&255)===88){
      // Give a curved glass face a *fixed* window grid before smoothing.
      // If it followed the interpolated surface normal, lights would slide
      // across windows and bunch up at the rounded corners.
      const tx=w*x-u*z,ty=w*y-v*z, scale=1/(Math.hypot(tx,ty)||1);
      for(let j=8*first;j<8*first+24;j+=8){
        this.f[j+5]=(tx*this.f[j]+ty*this.f[j+1])*scale;
        this.f[j+6]=this.f[j+2];
      }
    }
    return first;
  }
  chairs(first:number) {
    if(first<0)return;
    const i=8*first;
    const width=Math.hypot(this.f[i]-this.f[i+8],this.f[i+1]-this.f[i+9]);
    const count=Math.max(1,Math.round(width/.539));
    this.f[i+8+5]=this.f[i+16+5]=this.f[i+32+5]=count;
    this.f[i+16+6]=this.f[i+32+6]=this.f[i+40+6]=1;
  }
  /** Smooth a curved surface while keeping a sharp crease at a roof edge.
   * A corner group shares a vertex position and one material. */
  soften(groups:Map<number,number[]>) {
    for(const ids of groups.values()){
      if(ids.length<2 || ids.length>128)continue;
      const limit=(this.i[ids[0]*8+4]&255)===87?.15:.819;
      const normals=ids.map(i=>{
        const n=this.i[i*8+3];
        return [n<<24>>24,n<<16>>24,n<<8>>24];
      });
      for(let i=0;i<ids.length;i++){
        const [nx,ny,nz]=normals[i];
        let sx=0,sy=0,sz=0;
        for(const [x,y,z] of normals){
          if(nx*x+ny*y+nz*z<limit*127*127)continue;
          sx+=x;sy+=y;sz+=z;
        }
        this.i[ids[i]*8+3]=norm(sx,sy,sz);
      }
    }
  }
  // City blocks arrive in building order. Each span usually covers a
  // short piece of a row. Only shell triangles can be clipped by a shell
  // mask. Empty spans cover all the streets, trees and water at once.
  private shellSpans(){
    const spans:{w:number;s:number;e:number;n:number;end:number}[]=[];
    for(let k=0;k<this.count;){
      const end=Math.min(k+96,this.count);
      let w=Infinity,e=-Infinity,s=Infinity,n=-Infinity;
      for(;k<end;k+=3){
        const type=this.i[8*this.ix[k]+4]&255;
        if(type<32||type>=64)continue;
        for(let j=k;j<k+3;j++){
          const a=8*this.ix[j],x=this.f[a],y=this.f[a+1];
          w=Math.min(w,x);e=Math.max(e,x);s=Math.min(s,y);n=Math.max(n,y);
        }
      }
      spans.push({w,s,e,n,end});
    }
    return spans;
  }
  /** Subtract convex loops after triangulation. Used by the decoder on
   * tiles touching a basin, plaza or a partially replaced building. */
  cut(rings:Point[][],layer:CutLayer,buildings?:number[]) {
    const base=this.vertexCount,parents:number[]=[];
    const spans=layer==='shell'&&rings.length>=5&&this.count>=1536?this.shellSpans():undefined;
    for(const ring of rings) {
      const xs=ring.map(p=>p[0]),ys=ring.map(p=>p[1]);
      const x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);
      const count=this.count,old=this.ix;
      // A clipped triangle produces only points in its original bounds,
      // in its original position among its neighbors. Keep each span's
      // end index current as triangles split or disappear.
      let k=0;
      const total=spans?.length??1;
      for(let i=0;i<total;i++){
        const span=spans?.[i],end=span?.end??count;
        if(span&&(span.e<=x0||span.w>=x1||span.n<=y0||span.s>=y1)){
          if(this.ix!==old&&end>k){
            const next=this.count+end-k;
            if(next>this.ix.length){
              const larger=new Uint32Array(Math.max(next,this.ix.length*2));
              larger.set(this.ix);this.ix=larger;
            }
            this.ix.set(old.subarray(k,end),this.count);
            this.count=next;
          }
          k=end;
        }
        for(;k<end;k+=3){
          const a=old[k],b=old[k+1],c=old[k+2], mat=this.i[8*a+4];
          const type=mat&255;
          if ((layer==='water' && type!==2 && type!==31) ||
              (layer==='pier' && type!==8) ||
              (layer==='rail' && type!==23) ||
              (layer==='road' && type!==14 && type!==15 && (type<19||type>30)) ||
              // The municipal pavement survey may have a second copy of an
              // elevated deck at grade. Include the curb faces (30) as well as
              // their walkbed tops, or thin lines remain on the water.
              (layer==='outline' && type!==15 && type!==14 && (type<25||type>30)) ||
              (layer==='overpass' && type!==15 && !((type===19||type===22)&&(mat&0x1000000))) ||
              (layer==='shell' ? type<32||type>=64 : type>=32) ||
              Math.max(this.f[8*a],this.f[8*b],this.f[8*c])<=x0 ||
              Math.min(this.f[8*a],this.f[8*b],this.f[8*c])>=x1 ||
              Math.max(this.f[8*a+1],this.f[8*b+1],this.f[8*c+1])<=y0 ||
              Math.min(this.f[8*a+1],this.f[8*b+1],this.f[8*c+1])>=y1) {
            if(this.ix!==old)this.raw(a,b,c);
            continue;
          }
          // A mask near a tile can miss all its triangles. Only allocate
          // after the first hit, copying the untouched prefix in one go.
          if(this.ix===old){
            this.ix=new Uint32Array(old.length);
            this.ix.set(old.subarray(0,k));
            this.count=k;
          }
          let poly=[a,b,c];
          for(let j=0;j<ring.length && poly.length>=3;j++){
            const [x,y]=ring[j],[u,v]=ring[(j+1)%ring.length];
            const distance=(i:number)=>(u-x)*(this.f[8*i+1]-y)-(v-y)*(this.f[8*i]-x);
            const outside:number[]=[],inside:number[]=[];
            for(let i=0;i<poly.length;i++){
              const l=poly[i],r=poly[(i+1)%poly.length],d=distance(l),e=distance(r);
              if(d>=0)inside.push(l);
              if(d<=0)outside.push(l);
              if(d*e<0){
                const t=d/(d-e);
                const blend=(n:number)=>this.f[8*l+n]+t*(this.f[8*r+n]-this.f[8*l+n]);
                // All three vertices are in the same face. Preserve the face
                // normal and dimensions, interpolating the window coordinates.
                const p=this.vertex(blend(0),blend(1),0,this.i[8*l+3],mat);
                this.f[8*p+2]=blend(2);
                this.f[8*p+5]=blend(5);
                this.f[8*p+6]=blend(6);
                this.i[8*p+7]=this.i[8*l+7];
                if(buildings)parents.push(l<base?l:parents[l-base]);
                inside.push(p);outside.push(p);
              }
            }
            for(let i=2;i<outside.length;i++)this.raw(outside[0],outside[i-1],outside[i]);
            poly=inside;
          }
        }
        if(span&&this.ix!==old)span.end=this.count;
      }
    }
    if(buildings&&parents.length)this.groupCorners(buildings,parents);
  }
  // A shell cut appends corners but leaves its triangles in building order.
  // A high index on an early roof would advance the picking cursor past all
  // later buildings. Keep each corner in its original building's tint range.
  private groupCorners(spans:number[],parents:number[]){
    const count=this.vertexCount,base=count-parents.length;
    const map=new Uint32Array(count);
    for(const p of parents)map[p]++;
    const tail=this.i.slice(base*8,count*8);
    // Open one gap per parent, moving contiguous runs backwards in place.
    let end=base,shift=parents.length;
    for(let i=base-1;i>=0;i--){
      const n=map[i];
      map[i]=i+shift;
      if(!n)continue;
      if(i+1<end)this.i.copyWithin((i+1+shift)*8,(i+1)*8,end*8);
      end=i+1;
      shift-=n;
    }
    // Filling the gaps leaves map[p] pointing at the original parent.
    for(let i=parents.length-1;i>=0;i--){
      const dest=map[parents[i]]--;
      this.i.set(tail.subarray(8*i,8*i+8),8*dest);
      map[base+i]=dest;
    }
    for(let k=0;k<this.count;k++)this.ix[k]=map[this.ix[k]];
    for(let k=0;k<spans.length;k+=6){
      spans[k+4]=map[spans[k+4]];
      spans[k+5]=spans[k+5]===base?count:map[spans[k+5]];
    }
  }
  // Small bounds for visible water. The main thread can select a reflection
  // plane without reading GPU memory or asking for a second set of tiles.
  private water() {
    const water:number[]=[];
    for(let i=0;i<this.count;i+=3) {
      const a=this.ix[i]*8,kind=this.i[a+4]&255;
      // Swimming pools and simple fountain polygons can sit under an
      // authored basin. A mapped pool must not move the reflecting plane.
      if(kind!==1&&kind!==2&&kind!==31&&kind!==68)continue;
      const b=this.ix[i+1]*8,c=this.ix[i+2]*8;
      const x=this.f[a],y=this.f[a+1],bx=this.f[b]-x,by=this.f[b+1]-y;
      const cx=this.f[c]-x,cy=this.f[c+1]-y;
      const area=Math.abs(bx*cy-by*cx)*.5;
      if(area<2)continue;
      const dx=(bx+cx)/3,dy=(by+cy)/3;
      const radius=Math.max(Math.abs(dx),Math.abs(dy),Math.abs(bx-dx),Math.abs(by-dy),Math.abs(cx-dx),Math.abs(cy-dy));
      water.push(x+dx,y+dy,(this.f[a+2]+this.f[b+2]+this.f[c+2])/3,radius,area);
    }
    if(water.length)return new Float32Array(water);
  }
  get vertexCount(){return this.length/8;}
  highest(first:number) {
    let top=-Infinity;
    for(let i=8*first+2;i<this.length;i+=8)top=Math.max(top,this.f[i]);
    return top;
  }
  get indexCount(){return this.count;}
  finish(field?:'building'|'model'|'overview',spans?:Float32Array<ArrayBuffer>): Geometry {
    const water=this.wet&&field!=='overview'?this.water():undefined;
    // Distant roofs share their edges with walls. At this size there's no
    // need to send texture coordinates, normals or dimensions for each vertex.
    if(this.compact){
      for(let i=0;i<this.length;i+=8){
        this.i[i/2]=this.i[i];this.i[i/2+1]=this.i[i+1];this.i[i/2+2]=this.i[i+2];
        // Bit 7 distinguishes compact vertices independently of any
        // generic attribute values left behind by a host GL context.
        this.i[i/2+3]=this.i[i+4]|128;
      }
    }
    const vertices=this.f.buffer.slice(0,this.length*(this.compact?2:4)),indices=this.ix.slice(0,this.count);
    // Keep thin, translucent panels out of depth, shadows and picking. A
    // stable partition preserves the artist's pane order with one upload.
    let opaque=indices.length;
    if(this.clear){
      let n=0;
      for(const pane of [false,true]){
        for(let j=0;j<this.count;j+=3){
          if(((this.i[this.ix[j]*8+4]&255)===111)===pane){
            indices[n++]=this.ix[j];indices[n++]=this.ix[j+1];indices[n++]=this.ix[j+2];
          }
        }
        if(!pane)opaque=n;
      }
    }
    return {vertices,indices,water,compact:this.compact,paneIndices:indices.length-opaque,
      field:field&&field!=='overview'?heights(vertices,indices.subarray(0,opaque),field==='model',spans):undefined,
      instances:this.objects.map(a=>new Float32Array(a)),labels:this.labels,buildings:this.buildings};
  }
}
