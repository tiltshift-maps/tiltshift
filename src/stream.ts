import {permitted,indexBlocks,verifyBlock,type Block,type BlockCity} from './tiles/blocks';
import {usesSurveyInfill} from './survey-context';
import {trailingCars} from './tiles/consist';
import type {Camera} from './camera';
import type { Geometry } from './mesh';
import type { CityManifest, Landmark, Mask, Point, Vec3 } from './types';
import {prepareTrees} from './gl/species';
import type { Batch, Engine } from './gl/scene';
import { type Cell, coverage, limits, mobile, visibleCells, shownModels, modelAsset } from './tiles/spatial';
import {compactView} from './quality';
import {CompressedCache} from './tiles/cache';
import {Pace} from './tiles/pace';
import {around} from './tiles/around';
import {groundAt} from './terrain';
import {modelURL,packedURL,tileURL} from './tiles/store';
import { Predictor } from './tiles/predictor';
import { PageTable, selectResidents } from './tiles/pages';
import type {Cover} from './cover';
export { shownModels } from './tiles/spatial';

declare const __WORKER__: string;
/** The faster decoder, next to the SDK. A worker in a blob can't find it.
 * Undefined in a classic script, and then the worker does without. */
function decoder() {
  try {return new URL('./mesh.bin',import.meta.url).href;} catch {return;}
}
/** The reader of packed landmarks, in the same place. */
function reader() {
  try {return new URL('./models.bin',import.meta.url).href;} catch {return;}
}
export interface Job {
  key:string;
  url:string;
  priority:number;
  cell?:Cell;
  position?:Vec3;
  roofHeight?:number;
  landmark?:string;
  site?:{at?:Point;level:number};
}
interface Resident { batch:Batch; frame:number }
interface Pending {job:Job; controller:AbortController; id:number; sent:number; done?:Promise<void>; plain?:boolean; extra?:boolean}
interface Decoded {ready?:boolean;plain?:boolean;id:number;mesh?:Geometry;error?:string;expand?:boolean}
interface Transit {moving?:Camera; until:number; timer:number}
interface Early {done:Promise<void>; controller?:AbortController; patience?:number}
interface Rest {camera:Camera; budget:number[]; timer:number}
const motionPauseMs=260; // milliseconds of stillness, including the gap between pinches
const foregroundCutoff=.15;
const earlyMs=1000; // longest wait for a nearby tile that is already on its way
const quickReach=2; // how much farther to look along a pan on a quick link
// A packed landmark saves over 1 kB on average in every large city, and its
// reader is a download of 25 kB. This many of them pay for it twice.
const manyModels=48;
const knownLink=6; // downloads that tell how quick the link is
const restMs=240; // milliseconds at rest before fetching beyond the screen
const MiB=1024*1024;

/** Tiles that were requested before there was a stream to ask for them. */
export interface Head extends Map<string,{data:Promise<ArrayBuffer|undefined>;controller:AbortController}> {
  focus?:string;
  elevations?:{bounds:[number,number,number,number];finish:()=>Promise<void>};
}

export class Stream {
  private blocks=new Map<string,Block>();
  private blocksAllowed=false;
  private dense=false;
  private unavailable=new Set<Block>();
  private predictor=new Predictor();
  private pace=new Pace();
  /** Models sent beyond the usual limit, and how many of them are done. */
  private extras={sent:0,done:0};
  private ahead=new Map<string,Early>();
  private rest?:Rest;
  /** During motion the current camera update sets the transfer limit. */
  private parallel?:number;
  /** The camera moves on a link that is quick enough to fill the edge. */
  private sweeping=false;
  private transit?:Transit;
  private resident=new Map<string,Resident>();
  private consists=new WeakMap<Batch,Batch[]>();
  private busy=new Map<string,Pending>();
  private messages=new Map<number,Pending>();
  private queue:Job[]=[];
  private uploads:{job:Job;mesh:Geometry}[]=[];
  private wanted=new Set<string>();
  private failed=new Set<string>();
  private worker:Worker;
  private module=decoder();
  // Packed tiles are smaller, but only the module reads them. Until it has
  // loaded every tile comes in the plain format, so nothing waits for it.
  private packs=false;
  private unpackable=0;
  // Landmarks have a decoder of their own, which most views don't need.
  private reader=reader();
  private modelPacks=false;
  private unpackableModels=0;
  // Lost connections since a packed file last arrived, and when the latest was noticed.
  private lost={tiles:{times:0,at:0},models:{times:0,at:0}};
  private version=0;
  private id=0;
  private started=false;
  groundTiles=0;
  refining=0;
  overview=false;
  private table:PageTable;
  private dead=false;
  private workerFault=false;
  private presented=false;
  private reveal?:number;
  groundOnly=true;
  private land?:ImageBitmap|null;
  private cells:Cell[]=[];
  private models:[string,string][]=[];
  // Both levels of a landmark are revisited on every move and prediction.
  private paths=new WeakMap<Landmark,{near:[string,string];far:[string,string]}>();
  private lastCells:Cell[]=[];
  private pavement:string;
  private overlays=new Map<string,string>();
  private maskBounds:{mask:Mask;bounds:number[]}[];
  private pinned=new Set<string>();
  // Only a desktop with a RAM hint can opt into extra landmark retention.
  // The map itself may be compact when a sidebar shares the window.
  private readonly desktop=globalThis.matchMedia?.('(min-width: 960px) and (hover:hover) and (pointer:fine)');
  private readonly memory=(globalThis.navigator as Navigator&{deviceMemory?:number})?.deviceMemory??0;
  private reserve=0;
  private landmarkBytes=0;
  // Leave the pan predictor on the ordinary budget. Only uploaded models
  // can make the eviction threshold grow.
  private get retentionBudget(){return this.budget+Math.min(this.reserve,this.landmarkBytes);}
  private budget=112*1024*1024;
  // The stream of a preview and the one that follows share their downloads.
  private lent=false;
  private twin?:Stream;
  private trailing?:AbortController;
  cache=new CompressedCache(3*1024*1024);
  // The preview and host can read the same city concurrently. Account for
  // arrivals once, even when a response finishes after the handoff.
  private received={models:0,tiles:0};
  private overviewBytes=0;
  terrainBytes=0;
  get modelBytes(){return this.received.models;}
  get tileBytes(){return this.received.tiles+this.overviewBytes;}
  get bytes(){return this.modelBytes+this.terrainBytes+this.tileBytes;}
  gpuBytes=0;
  // Unlike mesh storage, color overrides can be attached or released after
  // upload. Count them in the residency budget until cleared or evicted.
  private tints=new WeakMap<Batch,number>();
  tint(batch:Batch,colors?:Uint8Array<ArrayBuffer>){
    const previous=this.tints.get(batch)??0;
    if(!previous&&!colors)return;
    batch.tint(colors);
    this.gpuBytes+=(colors?.byteLength??0)-previous;
    if(colors)this.tints.set(batch,colors.byteLength);else this.tints.delete(batch);
  }
  get pending(){return this.queue.length+this.busy.size+this.uploads.length+Number(this.groundOnly&&this.groundTiles>0);}
  get errors(){return this.failed.size;}
  /** Whether the overview can stand in for any missing tile. */
  get backed(){return this.resident.has('overview');}
  constructor(readonly renderer:Engine, readonly city:CityManifest, private root:string,
    private invalidate:()=>void,private error:(e:Error)=>void,workerURL?:string|URL,overview?:ArrayBuffer,private preview?:Head) {
    if((city as BlockCity).managedBlocks){
      void permitted(city.id).then(ok=>{
        if(ok&&!this.dead){
          this.blocksAllowed=true;
          this.refreshBlocks();
          this.invalidate();
        }
      });
    }else{
      this.blocksAllowed=true;
      this.refreshBlocks();
    }
    // A preview is gone before a second decoder would pay for itself.
    if(preview)this.module=this.reader=undefined;

    for(const [key,{data,controller}] of preview??[])this.ahead.set(key,{controller,patience:8000,done:data.then(bytes=>{
      if(!bytes||this.dead&&!this.lent)return;
      if(key.startsWith('m/'))this.received.models+=bytes.byteLength;
      else this.received.tiles+=bytes.byteLength;
      this.cache.remember(key,bytes);
    }).catch(()=>{})});
    this.table=new PageTable(city.bounds);
    this.pavement=city.pavement?atob(city.pavement):'';
    const [w,s,e,n]=city.bounds;
    if(this.pavement && this.pavement.length!==(e-w)*(n-s)/(512*512))
      throw Error('Invalid pavement index');
    const url=workerURL || URL.createObjectURL(new Blob([__WORKER__],{type:'text/javascript'}));
    this.worker=new Worker(url,{name:'Tiltshift mesh decoder'});
    const fault=(key:string,message:string)=>{
      if(this.dead)return;
      this.workerFault=true;
      for(const {controller} of this.busy.values())controller.abort();
      this.busy.clear();this.messages.clear();this.queue=[];
      this.fail(key,message);
      this.invalidate();
    };
    const partial=preview?.elevations;
    const send=(window?:[number,number,number,number])=>this.worker.postMessage({
      surveyBounds:usesSurveyInfill(city)?city.bounds:undefined,
      grid:window?{...city.relief,window}:city.grounds?undefined:city.relief,ways:city.landmarks.flatMap(l=>l.replaceWays??[])});
    send(partial?.bounds);
    if (!workerURL) URL.revokeObjectURL(String(url));
    this.worker.onmessage=({data:{id,mesh,error,expand,ready,unpacks,plain}}:MessageEvent<Decoded&{unpacks?:boolean}>)=>{
      if(ready){
        this.usePacked(true);
        return;
      }
      if(unpacks){
        this.usePackedModels(true);
        return;
      }
      if(expand&&partial){
        partial.finish().then(()=>{if(!this.dead)send();},e=>fault('terrain',String(e)));
        return;
      }
      const req=this.messages.get(id);
      if (!req) return;
      const key=req.job.key;
      this.messages.delete(id);
      // Whatever is wrong with a packed file, the original may still be fine.
      if((plain||error)&&!req.plain&&this.packable(req.job)){
        this.cache.forget(key);
        this.unpacked(req);
        this.doubt(req.job);
        req.sent=performance.now();
        req.done=this.fetch(req);
        return;
      }
      this.busy.delete(key);
      if (mesh){
        this.uploads.push({job:req.job,mesh});
        if(key!=='overview' && !req.job.landmark && !key.startsWith('paint/'))this.started=true;
      }
      else this.fail(key,error||'Tile worker failed');
      this.pump();
      this.accelerate();
      this.invalidate();
    };
    this.worker.onerror=e=>fault('worker',e.message||'Unable to launch mesh decoder. Check workerURL and CSP.');
    this.maskBounds=city.landmarks.flatMap(m=>m.masks).map(mask=>{
      const xs=mask.ring.map(p=>p[0]),ys=mask.ring.map(p=>p[1]);
      return {mask,bounds:[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]};
    });
    if(overview)this.backdrop(overview);
  }
  cover(load:Cover){
    this.land=null;
    const show=(image?:ImageBitmap)=>{
      if(this.dead||!image){image?.close();return 0;}
      const {width}=image;
      this.land?.close();
      this.land=image;this.invalidate();
      return width;
    };
    load().then(async image=>{
      const width=show(image);
      if(!this.dead)show(await load(width));
    }).catch(error=>{if(!this.dead)console.warn('Land cover unavailable',error);});
  }
  takeLand(){
    const image=this.land;
    this.land=undefined;
    return image;
  }
  /** A single worker upload is retained even if the user jumps across
   * the entire map and the nearest detailed tile is still on the wire. */
  backdrop(overview:ArrayBuffer) {
    if(this.dead||this.workerFault)return;
    const key='overview',id=++this.id;
    const job={key,url:this.root+this.city.overview,priority:-101};
    const pending={id,job,sent:performance.now(),controller:new AbortController()};
    this.overviewBytes+=overview.byteLength;
    this.pace.seed(job.url);
    this.messages.set(id,pending);
    this.busy.set(key,pending);
    this.worker.postMessage({id,data:overview,overview:true},[overview]);
  }
  /** Continue from a preview of the same city, without a second download. */
  inherit(other:Stream,late?:Promise<ArrayBuffer|undefined>,request?:AbortController) {
    // The preview has already shown the ground. Do not flatten it again.
    this.groundOnly=other.groundOnly&&!other.groundTiles;
    this.trailing=request;
    late?.catch(()=>undefined).then(data=>{
      // The controller also holds on to everything the preview consists of.
      this.trailing=undefined;
      return data?this.backdrop(data):this.fallback();
    });
    this.cache=other.cache;other.lent=true;
    this.received=other.received;
    this.twin=other;other.twin=this;
    this.pace.window=Math.max(this.pace.window,other.pace.window);
    this.pace.models=Math.min(this.pace.models,other.pace.models);
  }
  /** Read the overview if the preview could not. */
  private async fallback() {
    const key='overview';
    if(this.dead||this.workerFault||!this.city.overview||this.busy.has(key)||this.resident.has(key))return;
    const url=this.root+this.city.overview,controller=new AbortController();
    this.failed.delete(key);
    this.busy.set(key,{job:{key,url,priority:-101},id:++this.id,sent:performance.now(),controller});
    try {
      const response=await fetch(url,{signal:controller.signal});
      if(!response.ok)throw Error('HTTP '+response.status);
      this.backdrop(await response.arrayBuffer());
    } catch(e) {
      if(this.dead||controller.signal.aborted)return;
      this.busy.delete(key);
      this.fail(key,String(e));
      this.pump();this.invalidate();
    }
  }
  private at(file:string){return tileURL(this.city,this.root,file);}
  private tile(key:string) {
    const file=key+'.bkt';
    return this.packs&&packedURL(this.city,this.root,file)||this.at(file);
  }
  private landmark(file:string) {
    return this.modelPacks&&modelURL(this.city,this.root,file)||this.at(file);
  }
  private packable({key,cell,landmark}:Job) {
    return landmark?!!modelURL(this.city,this.root,key.slice(2)):!!cell&&!!packedURL(this.city,this.root,key+'.bkt');
  }
  /** The address of the original. */
  private plain({key,landmark}:Job){return this.at(landmark?key.slice(2):key+'.bkt');}
  private usePacked(enabled:boolean){
    this.packs=enabled;
    // Leave the in-flight requests alone. Landmarks have their own switch.
    for(const job of this.queue)if(job.cell&&!job.landmark)job.url=this.tile(job.key);
  }
  private refreshBlocks(){
    if(!this.blocksAllowed)return;
    const packed=this.modelPacks&&!this.preview;
    this.blocks=!packed&&!this.preview&&(this.city as BlockCity).siteBlocks?new Map():indexBlocks(this.city,packed);
  }
  private usePackedModels(enabled:boolean){
    if(this.modelPacks!==enabled){
      this.modelPacks=enabled;
      if(!this.preview)this.refreshBlocks();
    }
    for(const job of this.queue)if(job.landmark)job.url=this.landmark(job.key.slice(2));
  }
  /** After a few unusable packed files, put the queue back on plain ones. A
   * packed landmark from a shared cache may arrive before this reader. */
  private doubt(job?:Job){
    if(job?.landmark){if(this.modelPacks&&++this.unpackableModels===4)this.usePackedModels(false);}
    else if(++this.unpackable===4)this.usePacked(false);
  }
  /** Only the packed copy got no answer. A connection that drops takes every
   * request on it along, so those count as one. If no packed file gets through
   * between four of them, something blocks the packed copies. */
  private lose(job:Job,sent:number){
    const lost=this.lost[job.landmark?'models':'tiles'];
    if(sent<lost.at)return;
    lost.at=performance.now();
    if(++lost.times<4)return;
    if(job.landmark)this.usePackedModels(false);
    else this.usePacked(false);
  }
  /** Ask for the plain copy instead. */
  private unpacked(req:Pending) {
    req.plain=true;
    req.job={...req.job,url:this.plain(req.job)};
  }
  /** The same file on its way for the other stream. */
  private shared(key:string):Early|undefined {
    const done=this.twin?.busy.get(key)?.done??this.twin?.ahead.get(key)?.done;
    return done&&{done,patience:8000};
  }
  private fail(key:string,message:string) {
    this.failed.add(key);
    this.error(new Error('Tiltshift '+key+' – '+message));
  }
  private startBlock(block:Block,background=false){
    const controller=new AbortController();
    const done=(async()=>{
      const path=(this.city as BlockCity).siteBlocks?'/start/'+block.hash+'.bin':
        new URL('blocks/'+block.hash+'.bin',new URL(this.root,document.baseURI));
      const response=await fetch(path,{
        signal:controller.signal,priority:background?'low':'auto'});
      if(!response.ok)throw Error('Missing block');
      const data=await response.arrayBuffer();
      this.received.models+=data.byteLength;
      await verifyBlock(block,data);
      if(controller.signal.aborted||this.dead&&!this.lent)return;
      let at=0;
      for(const [i,key] of block.keys.entries()){
        const end=at+block.sizes[i];
        if(!this.cache.has(key))this.cache.remember(key,data.slice(at,end));
        at=end;
      }
    })().catch(()=>{this.unavailable.add(block);}).finally(()=>{
      clearTimeout(timeout);
      for(const key of block.keys)if(this.ahead.get(key)?.controller===controller)this.ahead.delete(key);
    });
    const timeout=setTimeout(()=>controller.abort(),4000);
    for(const key of block.keys)this.ahead.set(key,{controller,done,patience:4100});
    return done;
  }
  private async fetch(req:Pending) {
    const {job,controller,id}=req;
    try {
      const block=this.dense&&!req.plain&&job.landmark&&this.parallel===undefined&&!this.transit&&this.blocks.get(job.key);
      if(block&&this.unavailable.size<2&&!this.unavailable.has(block)&&!this.cache.has(job.key)&&!this.shared(job.key)&&
        !block.keys.some(key=>this.ahead.has(key))){
        let demand=0;
        for(const [i,key] of block.keys.entries())
          if(this.wanted.has(key)&&!this.resident.has(key)&&!this.cache.has(key)&&!this.shared(key)&&
             (key===job.key||!this.busy.has(key)))demand+=block.sizes[i];
        if(demand>=block.bytes*.95)this.startBlock(block);
      }
      const early=this.ahead.get(job.key)??(this.cache.has(job.key)?undefined:this.shared(job.key));
      if(early){
        // One that began just before the connection dropped must not hold
        // up a tile that is now on screen.
        await Promise.race([early.done,new Promise(done=>setTimeout(done,early.patience??earlyMs))]);
        if(this.ahead.get(job.key)===early){
          if(!this.cache.has(job.key))early.controller?.abort();
          this.ahead.delete(job.key);
        }
        if(this.dead||controller.signal.aborted)return;
      }
      let data=this.cache.copy(job.key);
      if(!data){
        const start=performance.now(),{done}=this.extras;
        const own=new AbortController();
        controller.signal.addEventListener('abort',()=>own.abort(),{once:true});
        let url=job.url;
        const load=async()=>{
          let refused=false;
          const get=async()=>{
            const response=await fetch(req.job.url,{signal:own.signal});
            if(!response.ok){refused=true;throw Error('HTTP '+response.status);}
            url=response.url;
            return response.arrayBuffer();
          };
          const packed=this.packable(job)&&job.url!==this.plain(job);
          try {
            const data=await get();
            if(packed)this.lost[job.landmark?'models':'tiles'].times=0;
            return data;
          }
          catch(e) {
            if(own.signal.aborted||!packed)throw e;
            const missing=refused;
            this.unpacked(req);
            const data=await get();
            if(missing)this.doubt(job);
            else this.lose(job,start);
            return data;
          }
        };
        // The one that this gave up on may still be the first to arrive.
        const other=early?.done.then(()=>this.cache.copy(job.key)??new Promise<never>(()=>{}));
        let given=false;
        data=await (other?Promise.race([load(),other.then(bytes=>{given=true;return bytes;})]):load());
        if(given)own.abort();
        if(this.dead&&!this.lent||controller.signal.aborted)return;
        if(!given){
          this.pace.arrived(performance.now()-start,data.byteLength,url,!!job.landmark&&!this.transit,this.extras.sent-done,req.extra);
          if(job.landmark)this.received.models+=data.byteLength;
          else this.received.tiles+=data.byteLength;
          this.cache.remember(job.key,data);
        }
        if(this.dead)return;
      }
      this.messages.set(id,req);
      this.worker.postMessage({id,data,masks:job.cell&&this.masks(job.cell),position:job.position,roofHeight:job.roofHeight,site:job.site},[data]);
      this.accelerate();
    } catch(e) {
      if (this.dead||controller.signal.aborted) return;
      this.messages.delete(id);
      this.busy.delete(job.key);
      this.fail(job.key,String(e));
      this.pump();this.invalidate();
    }
  }
  /** After the first ground mesh, fetch the decoder on a quiet wire.
   * A full window of waiting survey tiles can pay for it in smaller
   * transfers, so let it start sooner while the camera is still. */
  private accelerate() {
    this.equip();
    // A quiet wire between two touches is reserved for the next swipe.
    if(!this.module||!this.started||this.transit||this.paused)return;
    if(this.busy.size>this.messages.size){
      if(this.parallel!==undefined||!this.city.store?.packed||this.queue.length<6)return;
      let tiles=0;
      for(const job of this.queue){
        if(!job.cell||job.key.startsWith('paint/')||!this.packable(job))continue;
        if(++tiles===6)break;
      }
      if(tiles<6)return;
    }
    this.worker.postMessage({code:this.module});
    this.module=undefined;
  }
  /** Fetch the reader of packed landmarks if many still wait. A phone takes
   * a few milliseconds to unpack one. On a quick link the plain file is there
   * sooner. A preview shares its downloads but has no reader, so wait until
   * it is gone. */
  private equip() {
    if(!this.reader||!this.city.store?.models||!this.started||this.transit||this.paused||
      this.twin&&!this.twin.dead||this.parallel!==undefined||this.pace.roomy||this.pace.heard<knownLink)return;
    let waiting=0;
    for(const job of this.queue){
      if(!job.landmark||++waiting<manyModels)continue;
      if(this.packable(job)){
        this.worker.postMessage({models:this.reader});
        this.reader=undefined;
      }
      return;
    }
  }
  private masks({x,y,size}:Cell) {
    const r=size*.5+120;
    return this.maskBounds.filter(({bounds:b})=>b[0]<=x+r && b[1]<=y+r && b[2]>=x-r && b[3]>=y-r).map(m=>m.mask);
  }
  // Keep one timer per burst. A new pinch extends the deadline, while
  // slow trailing events can immediately start nearby street tiles.
  private prioritize(moving:Camera|undefined,now:number){
    if(!moving&&!this.transit?.moving)return;
    if(!this.transit){
      this.transit={moving,until:now+motionPauseMs,timer:window.setTimeout(this.resume,motionPauseMs)};
    }else{
      this.transit.moving=moving;
      this.transit.until=now+motionPauseMs;
    }
  }
  private resume=()=>{
    const transit=this.transit;
    if(!transit||this.dead||this.workerFault)return;
    const left=transit.until-performance.now();
    if(left>0){transit.timer=window.setTimeout(this.resume,Math.ceil(left));return;}
    this.transit=undefined;
    // MapLibre emits no moveend when two fingers stop without lifting.
    // Rebuild the full selection once if the last frame was still fast.
    if(transit.moving){this.update(transit.moving);this.invalidate();}
    else this.pump();
    this.accelerate();
  };
  private paused?:AbortSignal;
  /** Free a landing scene's connection for a navigation. Keep the scene
   * visible and its worker alive in case the browser restores this page. */
  pauseDownloads(until:AbortSignal){
    if(this.dead||this.preview||this.twin||until.aborted)return;
    this.paused=until;
    clearTimeout(this.rest?.timer);this.rest=undefined;
    for(const {controller} of this.ahead.values())controller?.abort();
    this.ahead.clear();
    for(const [key,{controller,id,job}] of this.busy){
      if(key==='overview'||this.messages.has(id))continue;
      controller.abort();
      this.busy.delete(key);
      if(this.wanted.has(key))this.queue.push(job);
    }
    this.queue.sort((a,b)=>a.priority-b.priority);
    until.addEventListener('abort',()=>{
      if(this.paused!==until||this.dead)return;
      this.paused=undefined;
      this.pump();this.invalidate();
    },{once:true});
  }
  private pump(){
    if (this.dead || this.workerFault || this.paused) return;
    // Avoid competing with the central city block for bandwidth on a
    // cold mobile connection. A map and its featured model go first.
    // A stationary view can have hundreds of small models left to fetch
    // after the first tiles have told us how fast the link is. Follow
    // changes in either direction while the camera stays still.
    const limit=this.parallel??Math.max(6,this.pace.window);
    const parallel=(this.started||this.pace.roomy)&&!this.transit?limit:2;
    const models=this.started&&!this.transit&&this.parallel===undefined?Math.max(parallel,this.pace.models):parallel;
    while (this.queue.length && this.uploads.length<Math.max(10,parallel)) {
      // Keep priority order. Only a run of models at the head of the
      // queue gets the extra slots, with the same upload backpressure.
      // Those must hold up no one. They wait while ground is on its way,
      // and don't count against the usual limit. A low fetch priority is
      // no help. Chrome can then hold them until nothing else is left.
      let usual=0,ground=false;
      for(const {job,extra} of this.busy.values()){
        if(!extra)usual++;
        if(job.cell&&!job.key.startsWith('paint/'))ground=true;
      }
      // Siblings share one transfer. Leave them queued until the cache fills.
      if(this.blocks.size&&this.ahead.has(this.queue[0].key)&&this.blocks.has(this.queue[0].key)){
        const next=this.queue.findIndex(j=>!this.ahead.has(j.key));
        if(next>0)this.queue.unshift(this.queue.splice(next,1)[0]);
      }
      const extra=usual>=parallel;
      if(extra&&(ground||!this.queue[0].landmark||this.busy.size>=models))break;
      if(this.transit){
        // Allow only one district-sized transfer at a time. Leave
        // bandwidth for a landmark or a street under the fingers.
        const head=this.queue[0];
        const nearby=!this.transit.moving&&head.cell?.level===3&&head.priority<=1.5;
        if(head.priority>=foregroundCutoff&&!nearby)break;
        if(head.cell&&head.cell.level<=1){
          for(const {job} of this.busy.values())if(job.cell&&job.cell.level<=1)return;
        }
      }
      const job=this.next(parallel);
      const req:Pending={job,id:++this.id,sent:performance.now(),controller:new AbortController(),extra};
      this.busy.set(job.key,req);
      req.done=this.fetch(req);
      if(extra){this.extras.sent++;void req.done.then(()=>{this.extras.done++;});}
    }
  }
  /** A dense city has more landmarks in view than transfers. During a pan
   * they may hold a third of the link while the ground beneath them waits,
   * or the edge of the screen stays coarse. */
  private next(parallel:number):Job {
    const model=(job:Job)=>job.key.startsWith('m/');
    if(this.sweeping&&model(this.queue[0])&&this.queue[0].priority>-50){
      let models=0;
      for(const {job} of this.busy.values())if(model(job))models++;
      if(models>=Math.max(2,Math.floor(parallel/3))){
        const ground=this.queue.findIndex(job=>job.cell&&!job.key.startsWith('paint/'));
        if(ground>0)return this.queue.splice(ground,1)[0];
      }
    }
    return this.queue.shift()!;
  }
  private needs(key:string){
    if(this.wanted.has(key))return false;
    this.wanted.add(key);
    return !this.resident.has(key)&&!this.busy.has(key)&&!this.failed.has(key)&&!this.uploads.some(a=>a.job.key===key);
  }
  private add(job:Omit<Job,'url'>) {
    const {key}=job;
    if(!this.needs(key))return;
    // A camera update revisits the resident blocks and their predictions
    // every frame. Only a new request needs to resolve a release URL.
    this.queue.push({...job,url:job.site?this.at(key.slice(2)):this.tile(key)});
  }
  private request(cell:Cell,c:Camera,forecast=false,edge=false) {
    const {x,y,key,priority}=cell;
    const center=Math.abs(x-c.target[0])<=cell.size*.5 && Math.abs(y-c.target[1])<=cell.size*.5;
    if(cell.children.length) {
      // Keep an incoming ancestor useful across a zoom. If several
      // districts are cold, one shared tile can cover a whole swipe.
      if(this.busy.has(key))this.wanted.add(key);
      if(this.transit?.moving&&center&&cell.level===0&&c.mpp>mobile[1]&&!this.resident.has(key)){
        let cold=0;
        for(const sub of cell.children)if(!this.resident.has(sub.key))cold++;
        if(cold>=3)this.add({key,priority:-110,cell});
      }
      for(const sub of cell.children) this.request(sub,c,forecast,edge);
      if(!cell.retainParent)return;
    }
    const far=forecast&&!center&&priority>1;
    if(far&&(!edge||this.transit)||forecast&&!center&&this.transit&&cell.level<=1)return;
    // The rest of the incoming edge queues behind blocks as near on screen.
    const rank=center?(forecast?-46:-100):far?priority+1:forecast?priority-.93:
      !this.presented&&this.preview?.has(key)?-99:priority;
    this.add({key,priority:rank,cell});
    if(forecast)return;
    if(this.pavement && cell.size===512 && c.mpp<.89){
      const [w,s,e]=c.city.bounds;
      const i=Math.floor((x-w)/512), j=Math.floor((y-s)/512);
      const height=3*this.pavement.charCodeAt(j*(e-w)/512+i);
      // Ground-only overlays can be culled beneath a high camera. A
      // rooftop unit lives in its building's tile, including its overhang.
      const pad=height ? coverage(c.city)(3,Math.floor(x/512),Math.floor(y/512)).pad : 0;
      if(height && c.intersects(x,y,256+pad,height)){
        const extra='paint'+key.slice(1);
        this.add({key:extra,priority:6+priority,cell});
        this.overlays.set(key,extra);
      }
    }
  }
  private model(m:Landmark,c:Camera,compact:boolean,penalty=0):[string,string] {
    const [x,y]=m.position;
    const {file,pp}=modelAsset(m,c,compact);
    let paths=this.paths.get(m);
    if(!paths){
      const full='m/'+m.file,small=m.overview?'m/'+m.overview:'';
      this.paths.set(m,paths={near:[full,small],far:[small,full]});
    }
    const pair=file===m.file?paths.near:paths.far;
    const key=pair[0];
    // A resident model still participates in selection and eviction,
    // but has no request to rank against the waiting tiles.
    if(!this.needs(key))return pair;
    const distance=Math.hypot(x-c.target[0],y-c.target[1])/Math.max(m.radius,150,c.mpp*420);
    const priority=(distance<1.8&&pp>35?-4:pp>33?.9:4.5)+distance*.24-Math.min(2,pp/220);
    const edge=this.dense&&this.blocks.has(key)&&file===m.overview&&priority>=0?Math.min(2,distance*.65):0;
    this.queue.push({key,url:this.landmark(file),priority:key===this.preview?.focus?-98:priority+penalty+edge,position:m.position,landmark:m.id,
      roofHeight:!m.motion&&m.height>=45&&(m.group==='tower'||m.group==='building')?m.height:undefined,
      site:this.city.grounds&&{level:groundAt(this.city.relief,x,y)}});
    return pair;
  }
  update(c:Camera & {sunAltitude?:number},moving=false,destination?:Camera) {
    if(this.workerFault)return;
    this.version++;
    const now=performance.now();
    const lead=this.predictor.lead(c,moving,now,this.pace.roomy?quickReach:1);
    const small=compactView(this.renderer.quality,c.width,c.height);
    const budget=small?mobile:limits;
    this.budget=(small?44:this.renderer.quality==='high'?310:112)*MiB;
    const desktop=this.desktop?.matches&&this.memory>=8;
    const large=desktop&&this.memory>=16&&!small;
    if(this.renderer.quality==='auto'&&desktop)this.reserve=(large?160:48)*MiB;
    else this.reserve=this.renderer.quality==='high'&&large?24*MiB:0;
    const fast=moving&&this.predictor.speed>.52;
    const overview=this.resident.has('overview');
    // Hold work back during a gesture only if the link can't carry it.
    const roomy=this.pace.roomy;
    this.parallel=!moving?undefined:roomy?this.pace.window:fast?3:6;
    this.sweeping=roomy&&moving&&!destination;
    this.prioritize(small&&overview&&lead&&!roomy?c:undefined,now);
    // Reusing compressed responses costs far less than retaining decoded
    // geometry on a compact map. Leave explicit low quality unchanged.
    this.cache.limit=(small?(this.renderer.quality==='low'?3:6):12)*MiB;
    this.wander(moving?undefined:c,budget);
    const {grounds}=this.city;
    this.cells=grounds?[]:visibleCells(c,budget);
    this.wanted.clear();this.queue=[];
    // A low custom sun can throw a shadow beyond the two-height margin.
    // Use the incoming view, never the renderer's previous light. Without
    // that angle, keep the original square just as for reflected views.
    const trim=small&&(c.sunAltitude??0)>=30;
    const visible=shownModels(c,trim);
    // Leave a close-up or a sparse opening on its original schedule.
    this.dense=visible.length>=2*manyModels;
    this.models=visible.map(m=>this.model(m,c,small));
    // A dense overview pays for the decoder. Start it alongside the first
    // streets, without holding any individual request for WebAssembly.
    if(this.blocksAllowed&&this.dense&&this.reader&&!moving&&!this.transit&&!this.paused&&(this.city as BlockCity).packedBlocks?.length&&
       this.city.store?.models?.format===3&&this.queue.length>=manyModels){
      let waiting=0;
      for(const [key,alt] of this.models)if(alt&&this.wanted.has(key)&&!this.cache.has(key)&&
        !this.resident.has(key)&&modelURL(this.city,this.root,key.slice(2))&&++waiting===manyModels){
        this.worker.postMessage({models:this.reader});
        this.reader=undefined;
        break;
      }
    }
    for(const {file,at,level} of grounds??[])this.add({key:'g/'+file,priority:-100,site:{at,level}});
    this.overlays.clear();
    for(const cell of this.cells)this.request(cell,c);
    const next=destination||lead;
    if(next&&moving){
      // Give an approaching block an early slot, without fetching paint
      // for buildings we may pass between two frames.
      // A quick link has room for the whole edge that a pan is about to show.
      // These blocks can't be evicted, so stop where the memory budget does.
      const edge=roomy&&!destination&&this.gpuBytes<this.budget;
      if(!grounds)for(const cell of visibleCells(next,budget))this.request(cell,next,true,edge);
      for(const m of shownModels(next,trim))this.model(m,next,small,2);
    }
    if(fast&&overview&&!roomy){
      // Across a fast zoom, favour broad coverage on the way out
      // and street detail on the way in. A held pinch or a slower
      // update brings every intermediate level back into contention.
      const zoom=small&&next?next.view.zoom-c.view.zoom:0;
      this.queue=this.queue.filter(job=>{
        if(job.priority>=foregroundCutoff)return false;
        if(!job.cell)return true;
        if(zoom<-.22)return job.cell.level===0;
        if(zoom>.22)return job.cell.level===3;
        return true;
      });
    }
    // Opening streets (-100, -99) come before the featured model (-98).
    // It can load ahead of distant tiles and pavement markings.
    this.queue.sort((a,b)=>a.priority-b.priority);
    let stalled=false;
    for (const [key,{controller,id,sent,extra}] of this.busy) {
      if(key==='overview'||this.wanted.has(key)||this.messages.has(id))continue;
      // Give small responses a chance to finish. A cancelled transfer
      // consumes bandwidth and cannot serve a reverse pan.
      if(now-sent<(this.transit?1650:1100)&&(moving||now-sent>120))continue;
      // An extra model waits behind the others of its burst.
      if(!extra&&now-sent>=1100)stalled=true;
      controller.abort();this.busy.delete(key);
    }
    if(stalled)this.pace.stalled();
    this.pump();
  }
  /** At rest on a quick link, collect the compressed blocks just outside the
   * screen. The next drag then waits for the decoder, not for the network. */
  private wander(camera:Camera|undefined,budget:number[]) {
    clearTimeout(this.rest?.timer);
    this.rest=undefined;
    // A preview leaves the bandwidth to the map that replaces it.
    if(!camera||this.preview||this.paused||this.city.grounds)return;
    const rest:Rest=this.rest={camera,budget,timer:window.setTimeout(()=>void this.collect(rest),restMs)};
  }
  private async collect(rest:Rest) {
    const {camera:c,budget}=rest,current=()=>!this.dead&&this.rest===rest;
    if(!current())return;
    // The visible tiles go first, and show how quick the link is.
    if(this.pending){this.wander(c,budget);return;}
    if(document.hidden||!this.pace.roomy||(navigator as Navigator&{connection?:{saveData?:boolean}}).connection?.saveData)return;
    let left=budget===mobile?256000:1000000;
    // One small adjacent block, charged to the same idle allowance as streets.
    if((this.city as BlockCity).prefetchBlocks&&this.blocks.size&&budget!==mobile&&c.view.zoom<=16&&this.pace.window>=8){
      const distance=(b:Block)=>Math.hypot(b.x-c.target[0],b.y-c.target[1]);
      const candidate=[...new Set(this.blocks.values())].filter(b=>b.bytes<=48000&&
        distance(b)<Math.max(c.width,c.height)*c.mpp&&!this.unavailable.has(b)&&
        b.keys.every(k=>!this.wanted.has(k)&&!this.cache.has(k)&&!this.ahead.has(k)&&!this.resident.has(k)))
        .sort((a,b)=>distance(a)-distance(b))[0];
      if(candidate){
        left-=candidate.bytes;
        await this.startBlock(candidate,true);
      }
    }
    if(!current()||this.pending)return;
    const list=around(c,budget);
    const next=async():Promise<void>=>{
      while(current()&&!this.pending&&left>0){
        const cell=list.shift();
        if(!cell)return;
        const {key}=cell;
        if(this.resident.has(key)||this.cache.has(key)||this.failed.has(key)||this.ahead.has(key)||this.shared(key))continue;
        const controller=new AbortController();
        const done=(async()=>{
          const response=await fetch(this.tile(key),{priority:'low',signal:controller.signal});
          if(!response.ok)return;
          const data=await response.arrayBuffer();
          if(this.dead&&!this.lent||controller.signal.aborted)return;
          left-=data.byteLength;
          this.received.tiles+=data.byteLength;
          this.cache.remember(key,data);
        })().catch(()=>undefined).finally(()=>{
          if(this.ahead.get(key)?.controller===controller)this.ahead.delete(key);
        });
        this.ahead.set(key,{done,controller});
        await done;
      }
    };
    await Promise.all([next(),next()]);
  }
  retry(){
    if(this.workerFault)return;
    const overview=this.failed.has('overview');
    this.failed.clear();
    if(overview)void this.fallback();
  }
  pin() {for(const key of this.wanted)this.pinned.add(key);}
  unpin(){this.pinned.clear();}
  // Give adjacent streets up to 200 ms to join the first block. A model
  // in the same group never holds the ground back.
  private showFirst(ground:number){
    if(!this.preview||this.presented)return true;
    if(!ground)return false;
    for(const key of this.preview.keys()){
      if(key.startsWith('m/')||!this.wanted.has(key)||this.resident.has(key)||this.failed.has(key))continue;
      this.reveal??=window.setTimeout(()=>{this.presented=true;this.invalidate();},200);
      return false;
    }
    clearTimeout(this.reveal);
    this.presented=true;
    return true;
  }
  private uploaded(key:string): Batch|undefined {
    const item=this.resident.get(key);
    if(item){item.frame=this.version;return item.batch;}
  }
  /** Optional, synchronous observation of new pavement geometry before the
   * decoded mesh is released. The observer must not keep the mesh alive. */
  draw(onPavement?:(batch:Batch,mesh:Geometry)=>void):Batch[] {
    const start=performance.now();
    while(this.uploads.length) {
      const {job:{key,landmark,cell},mesh}=this.uploads.shift()!;
      prepareTrees(mesh.instances,this.city.id,landmark,cell?.level);
      const batch=this.renderer.upload(mesh);
      if(onPavement&&key.startsWith('paint/'))onPavement(batch,mesh);
      batch.landmark=landmark;
      if(landmark){
        this.landmarkBytes+=batch.bytes;
        const model=this.city.landmarks.find(m=>m.id===landmark);
        batch.motion=model?.motion;
        if(model?.consist&&batch.motion)this.consists.set(batch,trailingCars(batch,model.consist));
      }
      this.resident.set(key,{batch,frame:this.version});
      this.gpuBytes+=batch.bytes;
      if(performance.now()-start>3) break;
    }
    this.pump();
    if(this.uploads.length)this.invalidate();
    const {active:selected,partial,missing}=selectResidents(this.cells,this.lastCells,key=>this.resident.has(key));
    const lawns=(this.city.grounds??[]).flatMap(({file})=>this.uploaded('g/'+file)??[]);
    this.refining=missing;
    if(!this.showFirst(selected.length))return [];
    // Draw streets once, then use all available buildings on the very
    // next frame, even while surrounding tiles and vegetation are loading.
    if(this.groundOnly&&this.groundTiles)this.groundOnly=false;
    this.lastCells=selected;this.groundTiles=selected.length+lawns.length;
    if(this.groundOnly&&this.groundTiles)this.invalidate();
    const overview=missing?this.uploaded('overview'):undefined;
    this.overview=!!overview;
    const masks=overview||partial.size?this.table.forCells(selected):undefined;
    const active=selected.map(cell=>{
      const batch=this.uploaded(cell.key)!;
      batch.cover=partial.has(cell)?masks![cell.level+1]:undefined;
      if(batch.field)batch.field.cover=batch.cover;
      return batch;
    });
    active.push(...lawns);
    if(overview){
      overview.cover=masks![0];
      active.unshift(overview);
    }
    for(const cell of selected){
      const overlay=this.overlays.get(cell.key);
      if(!overlay)continue;
      const batch=this.uploaded(overlay);
      if(batch)active.push(batch);
    }
    if(!this.groundOnly)for(const [key,alt] of this.models){
      const batch=this.uploaded(key)||this.uploaded(alt);
      if(!batch)continue;
      active.push(batch);
      const cars=this.consists.get(batch);
      if(cars)active.push(...cars);
    }
    const target=this.retentionBudget;
    if (this.gpuBytes>target) {
      const entries=[...this.resident.entries()].sort((a,b)=>a[1].frame-b[1].frame);
      for(const [key,{frame,batch}] of entries) {
        // Evicting a model can shrink the allowance. Trim once, then check
        // that the remaining meshes also fit the smaller budget.
        if (this.gpuBytes<=target*.85&&this.gpuBytes<=this.retentionBudget) break;
        if(key==='overview'||frame===this.version||this.wanted.has(key)||this.pinned.has(key))continue;
        if(batch.landmark)this.landmarkBytes-=batch.bytes;
        this.gpuBytes-=batch.bytes+(this.tints.get(batch)??0);
        this.resident.delete(key);
        batch.destroy();
      }
    }
    return active;
  }
  private hangUp(){
    for(const {controller} of [...this.ahead.values(),...this.busy.values()])controller?.abort();
    this.ahead.clear();this.busy.clear();
  }
  destroy(){
    this.dead=true;this.trailing?.abort();this.trailing=undefined;
    this.land?.close();
    clearTimeout(this.reveal);
    const {twin}=this;
    // Downloads that the other stream may be waiting for run to their end.
    if(!this.lent||!twin||twin.dead)this.hangUp();
    else {
      void Promise.allSettled([...this.busy.values(),...this.ahead.values()].map(r=>r.done)).then(()=>{
        if(twin.twin===this)twin.twin=undefined;
        this.busy.clear();this.ahead.clear();
      });
    }
    if(twin?.dead)twin.hangUp();
    else if(twin&&!this.lent)twin.twin=undefined;
    if(this.transit)clearTimeout(this.transit.timer);
    clearTimeout(this.rest?.timer);this.rest=undefined;
    this.transit=undefined;if(!this.lent)this.cache.clear();
    this.worker.terminate();
    for (const {batch} of this.resident.values()) batch.destroy();
    this.resident.clear();this.messages.clear();this.uploads=[];this.queue=[];
  }
}

export function traffic(s?:Stream) {
  return {
    bytes:s?.bytes??0,modelBytes:s?.modelBytes??0,tileBytes:s?.tileBytes??0,
    terrainBytes:s?.terrainBytes??0,residentBytes:s?.gpuBytes??0,
    cacheBytes:s?.cache.bytes??0,cacheHits:s?.cache.hits??0
  };
}
