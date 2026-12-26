import {clamp,ease,mix,rad,spin} from './camera';
import type {Access} from './access';
import {readRelief} from './terrain';
import type {Map as Host} from 'maplibre-gl';
import type {Stream} from './stream';
import type {cityCover} from './cover';
import type {CityManifest,Landmark,LngLat,Point,View} from './types';

export type Place=Pick<Landmark,'id'|'name'|'group'|'order'|'frame'|keyof View>;
export interface Region extends Pick<CityManifest,'id'|'name'|'home'|'scale'|'origin'|'bounds'|'attribution'|'terrain'|'overview'|'surveyContext'> {
  /** Independent tile root for a region published outside the main release. */
  tiles?:string;
  places:Place[];
  /** Driveways of a single lot. Each continues to the nearest world street. */
  access?:Access[];
  /** Footprints of a single lot that stand in for world buildings. */
  replace?:LngLat[][];
  /** Optional occupancy marks real 2×2 groups of coverage cells before edge padding. */
  coverage:{width:number;height:number;values:string;occupied?:string};
}
export interface Catalog {version:1; cities:Region[]}
export const rootURL=(base='/tiles/')=>base.replace(/\/?$/,'/');

// Only the exact region object from this catalog may consume its pending
// files. Loading a different map or revisiting a city starts fresh.
type InitialFiles=Map<string,(signal?:AbortSignal)=>Promise<Response|undefined>>;
const arrivals=new WeakMap<Region,InitialFiles>();

async function get(path:string,signal?:AbortSignal,files?:InitialFiles) {
  const early=files?.get(path);
  files?.delete(path);
  const response=(early&&await early(signal))??await fetch(path,{signal});
  if(!response.ok)throw Error(path+' returned HTTP '+response.status);
  return response;
}

/** Optionally pass one-use response readers keyed by request path, including
 * the tile root. Return undefined to retry an unsuccessful early request. */
export async function loadCatalog(root?:string,signal?:AbortSignal,initial?:InitialFiles):Promise<Catalog> {
  const base=rootURL(root);
  const doc:Catalog=await (await get(base+'catalog.json',signal,initial)).json();
  if(doc.version!==1||!Array.isArray(doc.cities))throw Error('Unsupported city catalog');
  for(const c of doc.cities){
    const {width,height,values,occupied}=c.coverage;
    if(!/^[a-z0-9-]+$/.test(c.id)||atob(values).length!==width*height||
      (occupied!==undefined&&(width%2||height%2||atob(occupied).length!==Math.ceil(width*height/32))))
      throw Error('Invalid region '+c.id);
    if(initial?.has(base+c.id+'/city.json'))arrivals.set(c,initial);
  }
  return doc;
}

export interface Loaded {root:string; city:CityManifest; overview?:ArrayBuffer; bytes:number;
  /** The preview of this city, and the overview that it may still wait for. */
  from?:Stream; late?:Promise<ArrayBuffer|undefined>; request?:AbortController; cover?:ReturnType<typeof cityCover>}
export interface Handover {region:Region; data:Promise<Loaded>}

export async function loadRegion(base:string,region:Region,signal:AbortSignal,terrain:boolean,streetDetail:boolean,
  ready?:Promise<Loaded>):Promise<Loaded> {
  const data=await ready?.catch(()=>undefined);
  if(data)return data;
  const {overview,...parts}=openRegion(base,region,signal,terrain,streetDetail);
  const [{city,bytes},atlas]=await Promise.all([parts.city,overview()]);
  return {root:parts.root,city,overview:atlas,bytes};
}

/** The overview is a fallback for missing tiles. Read it when it suits. */
export function openRegion(base:string,region:Region,signal:AbortSignal,terrain:boolean,streetDetail:boolean) {
  const root=(region.tiles?rootURL(region.tiles):base)+region.id+'/';
  const files=arrivals.get(region);
  if(files)arrivals.delete(region);
  const binary=async(file?:string)=>file?(await get(root+file,signal,files)).arrayBuffer():undefined;
  const manifest=get(root+'city.json',signal,files).then(r=>r.json()) as Promise<CityManifest>;
  return {root,manifest,city:read(),overview:()=>binary(region.overview),
    asset:(path:string,abort=signal)=>get(path,abort,files)};
  async function read(){
    const [city,heights]:[CityManifest,ArrayBuffer|undefined]=await Promise.all([
      manifest,binary(terrain?region.terrain:undefined)
    ]);
    if(city.version!==1||city.id!==region.id)throw Error('Unsupported city manifest');
    if(heights)city.relief=await readRelief(heights);
    if(!streetDetail)city.pavement=undefined;
    return {city,bytes:heights?.byteLength??0};
  }
}

// The catalog stores the first six 256 m steps of the distance to the
// survey edge. Extend it inland for a gradual fade at neighborhood scale.
// Keep the original samples for marker/anchor tests.
const cell=256,range=12*cell,fadeInset=2*cell,margin=50;
// A single lot uses a much finer grid. Measure its edge in its own cells,
// or a blend made for whole neighborhoods swallows the entire site.
const unit=(r:Region)=>Math.min(1,(r.bounds[2]-r.bounds[0])/r.coverage.width/cell);
export const compact=(r:Region)=>unit(r)<.25;
const fields=new WeakMap<Region,{raw:string;depth:Uint8Array<ArrayBuffer>;occupied?:string}>();
function distances(r:Region){
  const cached=fields.get(r);
  if(cached)return cached;
  const {width,height,values}=r.coverage,[w,s,e,n]=r.bounds;
  const raw=atob(values),reach=range*unit(r);
  // The compiler leaves two cells of padding at the last roof. Continue
  // that ramp inland from a cut, then restore the unsurveyed cells to zero.
  // A lot starts from nothing at its own line, so no seam shows there.
  const edge=compact(r)?Math.floor(255*fadeInset/range):Math.ceil(255*(fadeInset+margin)/range);
  const depth=Uint8Array.from(raw,v=>{
    const d=v.charCodeAt(0);
    return d===0?edge:d===255?255:Math.round(d/2);
  });
  // Two chamfer sweeps continue the ramp through saturated cells.
  // The lawn of a lot melts into the world over a few metres. The renderer
  // keeps the house, trees and paving above it solid.
  const box=compact(r)?lot(r):[],size=box.length?Math.min(box[1][0]-box[0][0],box[2][1]-box[1][1]):0;
  const blur=size?Math.max(1,Math.min(12,size/3)/(cell*unit(r))):1;
  const step=Math.max(1,Math.round(255*(e-w)/width/reach/blur)),diagonal=Math.round(step*Math.SQRT2);
  for(const dir of [1,-1]){
    for(let k=dir>0?0:depth.length-1;k>=0&&k<depth.length;k+=dir){
      const prev=k-width*dir;
      if(prev<0||prev>=depth.length||k%width===0||k%width===width-1)continue;
      depth[k]=Math.min(depth[k],Math.min(depth[k-dir],depth[prev])+step,
        Math.min(depth[prev-1],depth[prev+1])+diagonal);
    }
  }
  for(let k=0;k<depth.length;k++)if(!raw.charCodeAt(k))depth[k]=0;
  // Give landmarks close to the edge (including bridge approaches)
  // room to be fully opaque at street scale. Never extend the survey.
  const floor=Math.ceil(255*(fadeInset+cell+margin)/range);
  for(const place of r.places){
    const [x,y]=local(r,place.center);
    const u=(x-w)*width/(e-w)-.5,v=(y-s)*height/(n-s)-.5;
    for(let j=Math.max(0,Math.ceil(v-3));j<=Math.min(height-1,v+3);j++)
      for(let i=Math.max(0,Math.ceil(u-3));i<=Math.min(width-1,u+3);i++){
        const k=i+j*width;
        if(depth[k])depth[k]=Math.max(depth[k],Math.round(floor*clamp(3-Math.hypot(i-u,j-v),0,1)));
      }
  }
  const out={raw,depth,occupied:r.coverage.occupied&&atob(r.coverage.occupied)};
  fields.set(r,out);
  return out;
}
export const field=(r:Region)=>distances(r).depth;
export function sample(r:Region,x:number,y:number) {
  const [w,s,e,n]=r.bounds;
  if(x<w||y<s||x>=e||y>=n)return 0;
  const {width,height}=r.coverage;
  return distances(r).raw.charCodeAt(Math.floor((y-s)/(n-s)*height)*width+Math.floor((x-w)/(e-w)*width));
}

export function local(r:Region,p:LngLat):Point {
  return [spin(p[0]-r.origin[0])*r.scale[0],(p[1]-r.origin[1])*r.scale[1]];
}

// The host and the composite shader must agree on the opaque edge. The
// extra margin starts the world source before the first exposed pixel.
export function coverageBand(zoom:number,r?:Region):Point {
  // A lot is too small for the wide blend. Keep its narrow edge at every zoom.
  const near=r&&compact(r)?1:ease(clamp((zoom-12)/2.25,0,1));
  // Mix over several blocks in an overview. Pull the narrow close-up
  // blend inside the data fringe so the last empty strip stays invisible.
  const width=mix(9*cell,cell,near);
  return [fadeInset/range,(fadeInset+width)/range];
}
// A neighborhood survey smaller than the overview blend has no interior
// at city scale. Let the host supply its streets and shoreline until closer.
export function groundMix(zoom:number,r?:Region) {
  if(!r||compact(r))return 1;
  // An explicit building-only survey has no streets, parks or water.
  // Keep the host ground visible even at maximum survey coverage.
  if(r.surveyContext===true)return 0;
  const [w,s,e,n]=r.bounds;
  return Math.max(e-w,n-s)<=9*cell?ease(clamp((zoom-14)/2,0,1)):1;
}
export const solidAt=(zoom:number,r?:Region)=>groundMix(zoom,r)<1?Infinity:coverageBand(zoom,r)[1]+margin/range;
export function coverageAt(r:Region,x:number,y:number) {
  const [w,s,e,n]=r.bounds,{width,height}=r.coverage;
  const u=(x-w)/(e-w)*width-.5,v=(y-s)/(n-s)*height-.5;
  if(u<.5||u>width-1.5||v<.5||v>height-1.5)return 0;
  const i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j;
  const bytes=field(r),k=i+j*width;
  return ((bytes[k]*(1-a)+bytes[k+1]*a)*(1-b)+(bytes[k+width]*(1-a)+bytes[k+width+1]*a)*b)/255;
}

// A narrow inlet in the survey can slip between the nine quick probes.
// Check the perimeter at half-cell intervals and all the texture samples
// inside the projected viewport before putting the world map to sleep.
export function solidFootprint(r:Region,corners:Point[],limit:number) {
  const [w,s,e,n]=r.bounds,{width,height}=r.coverage;
  const dx=(e-w)/width,dy=(n-s)/height,bytes=field(r);
  let bottom=n,top=s;
  for(let i=0;i<4;i++){
    const [x,y]=corners[i],[u,v]=corners[(i+1)%4];
    bottom=Math.min(bottom,y);top=Math.max(top,y);
    const steps=Math.ceil(2*Math.max(Math.abs(u-x)/dx,Math.abs(v-y)/dy));
    for(let j=1;j<steps;j++)
      if(coverageAt(r,x+(u-x)*j/steps,y+(v-y)*j/steps)<limit)return false;
  }
  for(let row=Math.ceil((bottom-s)/dy-.5);row<height;row++){
    const y=s+(row+.5)*dy;
    if(y>top)break;
    let left=e,right=w;
    for(let i=0;i<4;i++){
      const [x0,y0]=corners[i],[x1,y1]=corners[(i+1)%4];
      if((y0>y)===(y1>y))continue;
      const x=x0+(x1-x0)*(y-y0)/(y1-y0);
      left=Math.min(left,x);right=Math.max(right,x);
    }
    for(let col=Math.ceil((left-w)/dx-.5);col<=(right-w)/dx-.5;col++)
      if(bytes[row*width+col]<limit*255)return false;
  }
  return true;
}

/** The surveyed rectangle of a lot. The probes below are far enough apart
 * to miss it, so compare it with the outline of the view instead. */
const lots=new WeakMap<Region,Point[]>();
function lot(r:Region){
  let box=lots.get(r);
  if(box)return box;
  const {width,height,values}=r.coverage,[w,s,e,n]=r.bounds,raw=atob(values);
  let a=width,b=height,c=0,d=0;
  for(let k=0;k<raw.length;k++)if(raw.charCodeAt(k)){
    const i=k%width,j=Math.floor(k/width);
    a=Math.min(a,i);b=Math.min(b,j);c=Math.max(c,i+1);d=Math.max(d,j+1);
  }
  const x=(i:number)=>w+i*(e-w)/width,y=(j:number)=>s+j*(n-s)/height;
  box=c?[[x(a),y(b)],[x(c),y(b)],[x(c),y(d)],[x(a),y(d)]]:[];
  lots.set(r,box);
  return box;
}

/** Two convex outlines meet unless one of their sides separates them. */
function meets(a:Point[],b:Point[]){
  if(!a.length||!b.length)return false;
  for(const ring of [a,b])for(let i=0;i<ring.length;i++){
    const p=ring[i],q=ring[(i+1)%ring.length],nx=q[1]-p[1],ny=p[0]-q[0];
    const span=(points:Point[])=>{
      const d=points.map(([x,y])=>x*nx+y*ny);
      return [Math.min(...d),Math.max(...d)];
    };
    const [l,h]=span(a),[m,k]=span(b);
    if(h<m||k<l)return false;
  }
  return true;
}

function hasRoofs(r:Region,x:number,y:number){
  const bits=distances(r).occupied;
  if(!bits)return false;
  const [w,s,e,n]=r.bounds;
  const cols=r.coverage.width/2,rows=r.coverage.height/2;
  const k=Math.floor((y-s)/(n-s)*rows)*cols+Math.floor((x-w)/(e-w)*cols);
  return !!(bits.charCodeAt(k>>3)&(1<<(k&7)));
}

/** A very small directory lets us reject a city before requesting any of it.
 * Check the whole frustum, so the opposite bank can enter first during a pan. */
export function survey(map:Host,cities:Region[],inset=0) {
  const zoom=map.getZoom();
  if(zoom<=9.85||Math.abs(map.getRoll())>.001)return;
  const ll=map.getCenter().toArray();
  const canvas=map.getCanvas();
  const w=canvas.clientWidth,h=canvas.clientHeight;
  const mpp=40075016.69*Math.cos(ll[1]*rad)/512/2**zoom;
  const reach=Math.min(100000,Math.hypot(w,h)*mpp*6);
  let probes:LngLat[]|undefined;
  let edge:{region:Region;full:boolean}|undefined;
  let partial:Region|undefined,best=0;
  let fringe:Region|undefined;
  for(const r of cities) {
    const [x,y]=local(r,ll),[l,b,u,t]=r.bounds;
    if(x<l-reach||y<b-reach||x>u+reach||y>t+reach)continue;
    if(!probes){
      probes=[];
      const stops=[inset,.5,1-inset];
      for(const j of stops)for(const i of stops)probes.push(map.unproject([i*w,j*h]).toArray());
    }
    let min=1,max=0;
    for(const p of probes){
      const v=coverageAt(r,...local(r,p));
      min=Math.min(v,min);max=Math.max(v,max);
    }
    const limit=solidAt(zoom,r);
    const outline=[0,2,8,6].map(i=>local(r,probes![i]));
    // The basemap's own buildings also start at this zoom.
    const small=compact(r);
    const found=small?zoom>=12&&meets(lot(r),outline):max>0;
    if(!found)continue;
    const scene={region:r,full:min>=limit&&zoom>=11.7&&solidFootprint(r,outline,limit)};
    // A stadium on the horizon can enter the view before downtown. Keep
    // it as a fallback while looking for coverage at the camera center.
    // Adjacent building surveys overlap along their fading margins.
    // Prefer the stronger center sample, regardless of catalog order.
    const center=coverageAt(r,x,y);
    if(!small&&r.surveyContext===true&&center>0){
      const score=center+(hasRoofs(r,x,y)?1:0);
      if(score>best){partial=r;best=score;}
      continue;
    }
    // Across a municipal boundary the previous city's fade can extend
    // over an entire venue. Keep that edge unless a survey has actual
    // roofs here and is opaque at this zoom. Solid city ground still wins.
    if(!small&&zoom>=12&&center>0&&center<coverageBand(zoom,r)[1]){
      fringe??=r;
      continue;
    }
    if((partial||fringe)&&small)continue;
    if(zoom<12||cities.length===1||scene.full||center>0)return scene;
    if(small){
      // All visible lots share a scene. Leave room for the streets between
      // them so dragging across a block does not switch scenes at each wall.
      if(!edge)return scene;
      const [sw,,ne]=lot(r),pad=Math.min(w,h)*mpp/3;
      if(x>=sw[0]-pad&&x<=ne[0]+pad&&y>=sw[1]-pad&&y<=ne[1]+pad)return scene;
    }
    edge??=scene;
  }
  if(fringe&&(!partial||best<1+coverageBand(zoom,partial)[1]))return {region:fringe,full:false};
  return partial?{region:partial,full:false}:edge;
}

/** The lots in view and just outside it, nearest first. */
export function lotsNear(map:Host,cities:Region[]) {
  if(map.getZoom()<12)return [];
  const {clientWidth:w,clientHeight:h}=map.getCanvas(),center=map.getCenter().toArray();
  const corners=[[0,0],[w,0],[w,h],[0,h]].map(p=>map.unproject(p as Point).toArray());
  const found:{region:Region;seen:boolean;distance:number}[]=[];
  for(const region of cities){
    if(!compact(region))continue;
    const [x0,y0]=local(region,center),outline=corners.map(p=>local(region,p)),[l,b,r,t]=region.bounds;
    const reach=1.6*Math.max(...outline.map(p=>Math.hypot(p[0]-x0,p[1]-y0)))+Math.hypot(r-l,t-b);
    if(Math.hypot(x0,y0)>reach)continue;
    const box=lot(region);
    const [x,y]=[0,1].map(k=>outline.reduce((sum,p)=>sum+p[k]/4,0));
    const wide=outline.map(([a,b]):Point=>[a+.3*(a-x),b+.3*(b-y)]);
    if(meets(box,wide))found.push({region,seen:meets(box,outline),distance:Math.hypot(x0,y0)});
  }
  return found.sort((a,b)=>a.distance-b.distance);
}

/** Aim through the landmark down to the street plane. This preserves the
 * shot's eye position and field of view, while MapLibre markers, zoom
 * anchors and route lines all keep using their native zero-height plane. */
export function streetView(view:View,region:Region,focal:number):View {
  if(!view.altitude)return view;
  const {center,pitch,bearing,altitude}=view;
  const angle=bearing*rad;
  const mpp=40075016.68558*Math.cos(region.origin[1]*rad)/512/2**view.zoom;
  const horizontal=altitude*Math.tan(pitch*rad);
  const lon=center[0]+horizontal*Math.sin(angle)/region.scale[0];
  const lat=center[1]+horizontal*Math.cos(angle)/region.scale[1];
  const zoom=view.zoom-Math.log2(1+altitude/(Math.cos(pitch*rad)*mpp*focal));
  return {center:[lon,lat],pitch,bearing,altitude:0,zoom};
}

export function pose(model:Place,width:number,height:number):View {
  const {center,pitch,bearing,altitude}=model;
  return {center:[...center],pitch,bearing,altitude,zoom:model.zoom+Math.log2(
    Math.max(.01,Math.min(height/700,width/(model.frame??720))))};
}
