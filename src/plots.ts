import {foundationTerrain} from './foundation-terrain';
import {addProtocol,removeProtocol,type RequestParameters,type RequestTransformFunction} from 'maplibre-gl';
import {replaced,share} from './access';
import {local,type Region} from './catalog';
import type {LngLat,Point} from './types';

// A tile of the world map joins buildings of one height into a feature. A
// filter can only leave out all of them. So in the few tiles with a custom
// building, move what it replaces into a feature of its own.
let maps=0;
const detail=14;

/** The id of the buildings that a lot replaces, the same in every tile. */
export function plotID(r:Region) {
  let h=2166136261;
  for(let i=0;i<r.id.length;i++)h=Math.imul(h^r.id.charCodeAt(i),16777619);
  // Far above the ids of OpenStreetMap, and still exact in a double.
  return 2**50+(h>>>0);
}

const mercator=([lng,lat]:LngLat):Point=>
  [(lng+180)/360,.5-Math.log(Math.tan(Math.PI/4+lat*Math.PI/360))/(2*Math.PI)];
const geographic=(x:number,y:number):LngLat=>[x*360-180,Math.atan(Math.sinh(Math.PI*(1-2*y)))*180/Math.PI];

// Use the same buffer as the lot splitter. An edge landmark can occupy
// two source tiles. Never apply these changes to an ordinary city.
const margin=.1,span=2**detail;
const empty:readonly Point[]=[];
const masks=new WeakMap<LngLat[][],ReturnType<typeof bounds>>();
const nearby=new WeakMap<Region,Map<number,Point[]>>();
function centers(city:Region,x:number,y:number):readonly Point[]{
  if(!city.surveyContext)return empty;
  let grid=nearby.get(city);
  if(!grid){
    grid=new Map();
    for(const place of city.places){
      const [u,v]=mercator(place.center).map(q=>q*span);
      if(!(u>=0&&u<=span&&v>=0&&v<=span))continue;
      for(let i=Math.max(0,Math.floor(u-margin));i<span&&i<=u+margin;i++){
        for(let j=Math.max(0,Math.floor(v-margin));j<span&&j<=v+margin;j++){
          const key=i*span+j;
          if(!grid.has(key))grid.set(key,[]);
          grid.get(key)!.push([u-i,v-j]);
        }
      }
    }
    nearby.set(city,grid);
  }
  return grid.get(x*span+y)??empty;
}

/** Lots and surveyed landmarks in this tile or its buffer. */
function within(cities:readonly Region[],x:number,y:number) {
  return cities.filter(city=>{
    if(centers(city,x,y).length)return true;
    const {replace}=city;
    if(!replace?.length)return false;
    // Survey footprints repeat for every tile request and overzoom level.
    let box=masks.get(replace);
    if(!box){
      box=bounds(replace.flat().map(mercator));
      if(city.surveyContext)masks.set(replace,box);
    }
    return box.e*span>x-margin&&box.w*span<x+1+margin&&box.n*span>y-margin&&box.s*span<y+1+margin;
  });
}

function sameBytes(a:Uint8Array,b:Uint8Array){
  for(let i=0;i<a.length;i++)if(a[i]!==b[i])return false;
  return true;
}

/** Keep the last few results of split(). Close up, the host asks for the same
 * tile once for every level it overzooms to, and again as the view turns. */
export function memo(run:typeof split,size=4):typeof split {
  const kept:{x:number;y:number;tile:Uint8Array;lots:Region[];result:ArrayBuffer}[]=[];
  return (tile,x,y,lots)=>{
    const now=new Uint8Array(tile);
    const at=kept.findIndex(k=>k.x===x&&k.y===y&&k.tile.length===now.length&&
      k.lots.length===lots.length&&k.lots.every((lot,i)=>lot===lots[i])&&sameBytes(k.tile,now));
    const own=at<0?{x,y,tile:now,lots,result:run(tile,x,y,lots)}:kept.splice(at,1)[0];
    kept.unshift(own);
    kept.length=Math.min(kept.length,size);
    // The host moves the buffer that it gets to a worker, so keep this one.
    return own.result.slice(0);
  };
}

/** Prepare world buildings near landmarks and terrain under standalone lots. */
export function plots(cities:()=>readonly Region[],inner?:RequestTransformFunction|null,levelTerrain=false) {
  // Each map has its own catalog.
  const scheme='tiltshift-plots-'+maps++,apart=memo(split);
  const foundations=levelTerrain?foundationTerrain(cities):undefined;
  addProtocol(scheme,async(request,abort)=>{
    const mark=request.url.lastIndexOf('#'),url=request.url.slice(scheme.length+3,mark);
    const target=request.url.slice(mark+1);
    const {headers,credentials}=request as RequestParameters;
    const response=await fetch(url,{headers,credentials,signal:abort.signal});
    if(!response.ok)throw Object.assign(Error('HTTP '+response.status+' '+url),{status:response.status});
    const data=await response.arrayBuffer();
    let result=data;
    // The tile still serves as it is.
    try{
      if(target==='terrain'){
        const tile=foundations?.tile(url);
        if(foundations&&tile)result=await foundations.level(tile,data,abort.signal);
      }else{
        const [x,y]=target.split('/').map(Number);
        result=apart(data,x,y,within(cities(),x,y));
      }
    }catch(error){if(abort.signal.aborted)throw error;console.warn(error);}
    return {data:result,cacheControl:response.headers.get('Cache-Control'),expires:response.headers.get('Expires')};
  });
  const route=(request:RequestParameters):RequestParameters=>{
    if(foundations?.tile(request.url))return {...request,url:scheme+'://'+request.url+'#terrain'};
    const at=/\/(\d+)\/(\d+)\/(\d+)\.(?:pbf|mvt)(?:\?|$)/.exec(request.url);
    if(!at||+at[1]!==detail||!/^https?:/.test(request.url)||!within(cities(),+at[2],+at[3]).length)return request;
    return {...request,url:scheme+'://'+request.url+'#'+at[2]+'/'+at[3]};
  };
  const transform:RequestTransformFunction=(url,type)=>{
    const own=inner?.(url,type);
    if(type!=='Tile')return own;
    return own instanceof Promise?own.then(r=>route(r??{url})):route(own??{url});
  };
  return {route:transform,remove:()=>removeProtocol(scheme)};
}

class Reader {
  at=0;
  constructor(readonly b:Uint8Array){}
  get more(){return this.at<this.b.length;}
  varint() {
    let value=0,scale=1,c;
    do{
      if(!this.more)throw Error('Incomplete vector tile');
      c=this.b[this.at++];value+=(c&127)*scale;scale*=128;
    }while(c>127);
    return value;
  }
  /** The next field, with its bytes as written. */
  field() {
    const from=this.at,tag=this.varint(),type=tag&7;
    let value=0,body=this.b.subarray(0,0);
    if(type===0)value=this.varint();
    else {
      const size=type===2?this.varint():type===1?8:type===5?4:NaN;
      if(!(this.at+size<=this.b.length))throw Error('Invalid vector tile');
      body=this.b.subarray(this.at,this.at+=size);
    }
    return {id:tag>>>3,value,body,raw:this.b.subarray(from,this.at)};
  }
}
const bytes=(values:number[])=>{
  const out:number[]=[];
  for(let v of values){
    while(v>127){out.push(v%128|128);v=Math.floor(v/128);}
    out.push(v);
  }
  return Uint8Array.from(out);
};
function join(parts:Uint8Array[]) {
  const out=new Uint8Array(parts.reduce((n,p)=>n+p.length,0));
  let at=0;
  for(const p of parts){out.set(p,at);at+=p.length;}
  return out;
}
const block=(id:number,body:Uint8Array)=>join([bytes([id<<3|2,body.length]),body]);

type Ring=Point[];
const area=(r:Ring)=>r.reduce((sum,[x,y],i)=>{const [u,v]=r[(i+1)%r.length];return sum+x*v-u*y;},0);
/** Outer rings, each with its courtyards. */
function polygons(geometry:Uint8Array) {
  const r=new Reader(geometry),rings:Ring[]=[];
  let x=0,y=0;
  const step=()=>{const n=r.varint();return n%2?-(n+1)/2:n/2;};
  while(r.more){
    const command=r.varint(),kind=command&7;
    if(kind===7)continue;
    for(let i=command>>>3;i>0;i--){
      x+=step();y+=step();
      if(kind===1)rings.push([]);
      rings[rings.length-1].push([x,y]);
    }
  }
  const out:Ring[][]=[],outer=Math.sign(area(rings[0]??[]));
  for(const ring of rings){
    if(!out.length||Math.sign(area(ring))===outer)out.push([ring]);
    else out[out.length-1].push(ring);
  }
  return out;
}
function encode(shapes:Ring[][]) {
  const out:number[]=[];
  let x=0,y=0;
  const to=([u,v]:Point)=>{
    for(const d of [u-x,v-y])out.push(d<0?-2*d-1:2*d);
    x=u;y=v;
  };
  for(const [first,...rest] of shapes.flat()){
    out.push(9);to(first);
    out.push(rest.length<<3|2);rest.forEach(to);
    out.push(15);
  }
  return bytes(out);
}

function bounds(points:readonly Point[]){
  let w=Infinity,s=Infinity,e=-Infinity,n=-Infinity;
  for(const [u,v] of points){w=Math.min(w,u);s=Math.min(s,v);e=Math.max(e,u);n=Math.max(n,v);}
  return {w,s,e,n};
}

// A station or pier can share a long podium with the next block. If
// the mask covers one entire end, separate it at the model's own edge.
// Keep holes, ambiguous cuts and partial side overlaps on the normal path.
function coveredEnd(ring:Ring,mask:Ring){
  const axis=Math.sign(area(mask));
  if(!axis)return;
  const edges=mask.map(([x,y],i)=>{
    const [a,b]=mask[(i+1)%4],size=Math.hypot(a-x,b-y);
    return ([u,v]:Point)=>axis*((a-x)*(v-y)-(b-y)*(u-x))/size;
  });
  if(!edges.every((side,i)=>side(mask[(i+2)%4])>0))return;
  for(const side of edges){
    // Avoid tangents and cuts that would snap back onto a vertex.
    if(ring.some(p=>Math.abs(side(p))<=Math.SQRT2))continue;
    const end:Ring=[],rest:Ring=[];
    const joins:Ring=[];
    for(let i=0;i<ring.length;i++){
      const p=ring[i],q=ring[(i+1)%ring.length],u=side(p),v=side(q);
      (u>=0?end:rest).push(p);
      if((u>=0)===(v>=0))continue;
      const t=u/(u-v);
      const at:Point=[Math.round(p[0]+t*(q[0]-p[0])),Math.round(p[1]+t*(q[1]-p[1]))];
      end.push(at);rest.push(at);joins.push(at);
    }
    // The source and the registered outline are on different grids.
    // Allow one grid diagonal at the joins, never an uncovered wing.
    if(joins.length!==2||!end.every(p=>edges.every(f=>f(p)>=-Math.SQRT2)))continue;
    const sign=Math.sign(area(ring));
    if(area(end)*sign<replaced*Math.abs(area(mask))||area(rest)*sign<=0)continue;
    // A cut must not collapse to one point in the integer encoding.
    if(joins[0][0]===joins[1][0]&&joins[0][1]===joins[1][1])continue;
    return {end,rest};
  }
}

/** Separate the host roofs that may need independent coverage tests. */
export function split(tile:ArrayBuffer,x:number,y:number,lots:Region[]):ArrayBuffer {
  const sites=lots.flatMap(r=>centers(r,x,y));
  const areas=lots.filter(r=>r.replace?.length).map(lot=>{
    const footprints=lot.replace!.map(ring=>ring.map(p=>local(lot,p)));
    const limits=bounds(lot.replace!.flat().map(point=>{
      const [u,v]=mercator(point);
      return [u*span-x,v*span-y];
    }));
    return {lot,id:plotID(lot),footprints,limits};
  });
  const layer=(body:Uint8Array)=>{
    const fields:ReturnType<Reader['field']>[]=[];
    for(const r=new Reader(body);r.more;)fields.push(r.field());
    if(new TextDecoder().decode(fields.find(f=>f.id===1)?.body)!=='building')return;
    const size=(fields.find(f=>f.id===5)?.value??4096)*2**detail;
    const at=size/2**detail;
    // At z14 the same feature can include unrelated roofs of equal height.
    // Give individual polygons by a landmark separate IDs so surveyMatcher
    // can keep an uncovered neighbor without redrawing the landmark's roof.
    // MapLibre preserves the ID when it clips the polygon at higher zooms.
    let number=0;
    // A small buffer includes setbacks and adjacent parts of the same
    // complex. This is a prefilter only. The matcher tests the actual roof.
    const gap=at/64;
    const independent=()=>{
      // 28 bits of tile coordinates followed by 23 bits of polygon index.
      // This is separate from plotID and exact in a double.
      if(number>=2**23)throw Error('Too many building polygons');
      return 2**51+(x*span+y)*2**23+number;
    };
    const owner=(shape:Ring[],needsID:boolean)=>{
      const ring=shape[0];
      const {w,s,e,n}=bounds(ring);
      const partial:Region[]=[];
      for(const {limits:r,lot,id,footprints} of areas){
        // Avoid a projection and point-in-polygon tests for unrelated blocks.
        if(r.w*at>e+1||r.s*at>n+1||r.e*at<w-1||r.n*at<s-1)continue;
        const outline=ring.map(([u,v])=>local(lot,geographic((x*at+u)/size,(y*at+v)/size)));
        const fraction=share(outline,footprints);
        // Apply the same coverage threshold to the part worth keeping.
        if(fraction>0&&fraction<1-replaced&&lot.surveyContext&&shape.length===1){
          for(const mask of lot.replace!){
            if(mask.length!==4)continue;
            const cut=coveredEnd(ring,mask.map(p=>{
              const [u,v]=mercator(p);
              return [u*size-x*at,v*size-y*at];
            }));
            if(cut)return {id,shape:[cut.end],rest:[cut.rest]};
          }
        }
        if(fraction>=replaced)return {id,shape};
        if(needsID&&fraction>0)partial.push(lot);
      }
      if(!needsID)return;
      // A shared podium belongs to no single lot. Separate it from other
      // roofs so the active sites can hide or restore it as they load.
      if(partial.length>1){
        const point=(p:LngLat)=>local(partial[0],p);
        const outline=ring.map(([u,v])=>point(geographic((x*at+u)/size,(y*at+v)/size)));
        const masks=partial.flatMap(r=>r.replace!.map(mask=>mask.map(point)));
        if(share(outline,masks)>=replaced)return {id:independent(),shape};
      }
      if(!sites.some(([u,v])=>u*at>=w-gap&&u*at<=e+gap&&v*at>=s-gap&&v*at<=n+gap))return;
      return {id:independent(),shape};
    };
    return join(fields.flatMap(f=>{
      if(f.id!==2)return [f.raw];
      const parts:ReturnType<Reader['field']>[]=[];
      for(const r=new Reader(f.body);r.more;)parts.push(r.field());
      const geometry=parts.find(p=>p.id===4);
      if(!geometry||parts.find(p=>p.id===3)?.value!==3)return [f.raw];
      const rest:Ring[][]=[],own=new Map<number,Ring[][]>();
      const shapes=polygons(geometry.body);
      const needsID=shapes.length>1||!parts.some(p=>p.id===1);
      for(const shape of shapes){
        const part=owner(shape,needsID);
        if(!part)rest.push(shape);
        else {
          if(part.rest){
            if(shapes.length>1)own.set(independent(),[part.rest]);
            else rest.push(part.rest);
          }
          own.set(part.id,[...own.get(part.id)??[],part.shape]);
        }
        number++;
      }
      if(!own.size)return [f.raw];
      const feature=(shapes:Ring[][],id?:number)=>block(2,join([
        ...id===undefined?[]:[bytes([8,id])],
        ...parts.filter(p=>p.id!==4&&(id===undefined||p.id!==1)).map(p=>p.raw),block(4,encode(shapes))]));
      return [...rest.length?[feature(rest)]:[],...[...own].map(([id,shapes])=>feature(shapes,id))];
    }));
  };
  const out:Uint8Array[]=[];
  for(const r=new Reader(new Uint8Array(tile));r.more;){
    const f=r.field(),changed=f.id===3&&layer(f.body);
    out.push(changed?block(3,changed):f.raw);
  }
  return join(out).buffer;
}
