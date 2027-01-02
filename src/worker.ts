import {withoutSurveyLawn} from './survey-context';
import type {CityManifest} from './types';
import {findRoofs} from "./labels/roofs";
import {narrow,shareTerrain} from './tiles/clusters';
import {shareCorners,shift,type Geometry} from './mesh';
import { decodeModel, decodeTile, decodeOverview } from './decode';
import {Kernel} from './wasm';
import {Unpacker} from './models';
import type { Mask, Point, Vec3 } from './types';
import {level,outside,type Relief} from './terrain';
let surveyBounds:CityManifest['bounds']|undefined;
let terrain:Relief|undefined;
let replaced=new Set<number>();
/** One lot of several in a scene. It has its own origin and ground level. */
interface Site {at?:Point;level:number}
interface Work { surveyBounds?:CityManifest['bounds']; code?:string; overview?:boolean; grid?:Relief; ways?:number[]; models?:string; id:number; data:ArrayBuffer; masks?:Mask[]; position?:Vec3; roofHeight?:number; site?:Site }

const magic=(data:ArrayBuffer)=>String.fromCharCode(...new Uint8Array(data.slice(0,4)));
/** BK03 or BP03, which decode.ts can't read. A model can be a BM03. */
const packed=(data:ArrayBuffer)=>/^B[KP]03/.test(magic(data));
// Blob.stream() opens a blob:null URL in local-file WebKit workers.
const gunzip=(data:ArrayBuffer)=>
  new Response(new Response(data).body!.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
// TypeScript builds every mesh until the module has loaded. It carries on in
// an old browser, under a CSP without 'wasm-unsafe-eval' or if the file can't
// be fetched. The stream says when a download won't hold up the map.
let kernel:Kernel|undefined;
const get=(url:string)=>async()=>{
  const response=await fetch(url,{priority:'low'});
  if(!response.ok)throw Error('HTTP '+response.status);
  const file=await response.arrayBuffer();
  return new Uint8Array(file)[0]===31?gunzip(file):file;
};
async function load(url:string) {
  const next=await Kernel.load(get(url));
  next?.city(terrain,replaced);
  kernel=next;
  if(next)self.postMessage({ready:true});
}
// The reader of packed landmarks is a module of its own, for a view with
// enough of them. Without it every landmark comes in the plain format.
let unpacker:Unpacker|undefined;
async function equip(url:string) {
  unpacker=await Unpacker.load(get(url));
  if(unpacker)self.postMessage({unpacks:true});
}

// A building or a road can project well beyond the edge of its home tile.
// Retry only jobs that actually sampled a missing height, using the same bytes.
const parked:Work[]=[];
self.onmessage=({data}:MessageEvent<Work>)=>void decode(data);
async function decode(job:Work) {
  const {id,data,masks,position,grid,ways,overview,code,site}=job;
  if(code){void load(code);return;}
  if(job.models){void equip(job.models);return;}
  try {
    if(ways){
      surveyBounds=job.surveyBounds;terrain=grid;replaced=new Set(ways);kernel?.city(terrain,replaced);
      for(const held of parked.splice(0))void decode(held);
      return;
    }
    let raw=data;
    if (new Uint8Array(raw)[0]===31)raw=await gunzip(raw);
    if(position&&/^BL0[123]$/.test(magic(raw))){
      const model=unpacker?.unpack(raw);
      if(!model){self.postMessage({id,plain:true});return;}
      raw=model;
    }
    if(site){
      const ground=level([{x:0,y:0,level:site.level}]);
      const mesh=position?decodeModel(raw,position,ground):decodeTile(raw,undefined,ground);
      narrow(mesh);
      if(position){shareCorners(mesh);if(job.roofHeight)findRoofs(mesh,job.roofHeight);}else shift(mesh,site.at!);
      send(id,mesh);
      return;
    }
    if(surveyBounds&&!position&&!overview){
      if(packed(raw)){
        const expanded=kernel?.unpack(raw);
        if(!expanded){self.postMessage({id,plain:true});return;}
        raw=expanded;
      }
      raw=withoutSurveyLawn(raw,surveyBounds);
    }
    let mesh=overview?kernel?.overview(raw):position?kernel?.model(raw,position,true):kernel?.tile(raw,masks);
    if(!mesh&&!overview&&!position&&packed(raw)){
      // Damaged on the way, or more than the module can take. The plain copy
      // of the same tile suits both decoders.
      self.postMessage({id,plain:true});
      return;
    }
    if(!mesh){
      mesh=overview?decodeOverview(raw):position?decodeModel(raw,position,terrain):decodeTile(raw,masks,terrain,replaced);
      narrow(mesh);
      if(position&&!overview)shareCorners(mesh);
    }
    if(!position&&!overview)shareTerrain(mesh);
    if(position&&!overview&&job.roofHeight)findRoofs(mesh,job.roofHeight);
    send(id,mesh);
  } catch (error) {
    if(error===outside){
      if(!parked.length)self.postMessage({expand:true});
      parked.push(job);
    }else self.postMessage({id,error:String(error)});
  }
}
function send(id:number,mesh:Geometry) {
  const transfer=[mesh.vertices,mesh.indices.buffer,...mesh.instances.map(a=>a.buffer)];
  if(mesh.clusters)transfer.push(mesh.clusters.buffer);
  if(mesh.field)transfer.push(mesh.field.values.buffer);
  if(mesh.field?.owners)transfer.push(mesh.field.owners.buffer);
  if(mesh.field?.spans)transfer.push(mesh.field.spans.buffer);
  if(mesh.water)transfer.push(mesh.water.buffer);
  if(mesh.wires)transfer.push(mesh.wires.buffer);
  self.postMessage({id,mesh},{transfer});
}
