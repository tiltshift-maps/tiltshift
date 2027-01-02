import {pick} from './pick';
import type {Batch} from './gl/scene';
import type {cityCover} from './cover';
import {groundAt,parseRelief} from './terrain';
import { Camera, clamp, ease, fitLandmark, interpolate, mercator, mix, sanitized, toGeo, toLocal, displacement } from './camera';
import { Renderer } from './gl/renderer';
import { Labels } from './labels';
import { gestures } from './gestures';
import {Perspective,placeFlight,profile} from './camera/perspective';
import {scenePivot} from './camera/anchor';
import {sceneScale} from './quality';
import { Stream,traffic,type Head } from './stream';
import type { Animation, CityManifest, Destination, Events, Landmark, LngLat, LabelOptions, MapOptions, Point, Stats, Theme, View, Sun, Lighting, Shot } from './types';
export type * from './types';

/** @internal City data that is already on its way. */
export interface Seed {singleFrame?:boolean;city:Promise<{city:CityManifest;extra:number}>; head:Head; cover?:ReturnType<typeof cityCover>}

const reduced=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
const defaults:View={center:[0,0],zoom:17,pitch:52,bearing:0,altitude:0};

function merge(a:View,b:Partial<View>):View {
  return {center:[...(b.center??a.center)],zoom:b.zoom??a.zoom,pitch:b.pitch??a.pitch,
          bearing:b.bearing??a.bearing,altitude:b.altitude??a.altitude};
}

export class TiltshiftMap {
  readonly ready:Promise<this>;
  readonly canvas=document.createElement('canvas');
  private readonly surface=document.createElement('div');
  private readonly credit=document.createElement('div');
  private readonly overlay=document.createElement('canvas');
  private readonly labels=new Labels(this.overlay);
  private readonly resizeObserver:ResizeObserver;
  private readonly renderer:Renderer;
  private readonly root:string;
  private readonly listeners=new Map<string,Set<(x:never)=>void>>();
  private controls?:ReturnType<typeof gestures>;
  private perspective=new Perspective();
  private zoomTarget?:number;
  private cityAbort?:AbortController;
  private camera?:Camera;
  private stream?:Stream;
  private raf=0;
  private flight?:{at:(t:number)=>View;start:number;duration:number;subject?:string};
  private lighting?:{a:number;b:number;start:number;duration:number};
  private dirty=true;
  private closed=false;
  private moving=false;
  private dark=0;
  private theme:Theme;
  private enabled:boolean;
  private time=0;
  private sun?:Sun;
  private aperture=0;
  private focus=1;
  private width=1;
  private height=1;
  private rendered=0;
  private idle=false;
  private scale=1;
  private calls={drawCalls:0,triangles:0};
  private container:HTMLElement;

  constructor(options:MapOptions);
  /** @internal */
  constructor(options:MapOptions,seed?:Seed);
  constructor(private options:MapOptions,private seed?:Seed) {
    const node=typeof options.container==='string'?document.querySelector<HTMLElement>(options.container):options.container;
    if (!node) throw Error('Map container missing');
    this.container=node;
    this.sun=options.sun;
    this.root=new URL((options.tiles||'/tiles/').replace(/\/?$/,'/'),document.baseURI).href;
    this.theme=options.theme??'day';
    this.dark=+(this.theme==='night');
    this.enabled=options.labels!==false;
    this.labels.configure(options.labelOptions);
    this.surface.style.cssText='width:100%;height:100%;position:relative;overflow:hidden;isolation:isolate;';
    for (const c of [this.canvas,this.overlay]) c.style.cssText='position:absolute;inset:0;width:100%;height:100%;display:block;';
    this.overlay.style.pointerEvents='none';
    this.overlay.setAttribute('aria-hidden','true');
    this.canvas.tabIndex=options.interactive===false?-1:0;
    this.canvas.setAttribute('role',options.interactive===false?'img':'application');
    this.canvas.setAttribute('aria-label',options.ariaLabel??'3D map. Arrow keys pan, Shift and arrows rotate or tilt. Plus and minus zoom.');
    this.credit.style.cssText='position:absolute;bottom:max(0px,env(safe-area-inset-bottom));right:0;padding:2px 5px;font:10px/1.45 system-ui,sans-serif;background:#ffffffbf;color:#34454d;border-radius:5px 0 0 0;max-width:100%;text-align:right;';
    this.surface.append(this.canvas,this.overlay,this.credit);
    this.renderer=new Renderer(this.canvas,options.quality??'auto',undefined,options.detailFade);
    // The files travel while the shaders compile.
    this.ready=this.setCity(options.city??'new-york',options);
    if(seed)this.renderer.specialize=false;
    else{
      try{this.renderer.check();}
      catch(error){this.cityAbort?.abort();this.ready.catch(()=>{});this.renderer.destroy();throw error;}
    }
    node.appendChild(this.surface);
    this.resizeObserver=new ResizeObserver(()=>this.resize());
    this.resizeObserver.observe(node);
    this.resize();
  }

  on<K extends keyof Events>(key:K,fn:(value:Events[K])=>void) {
    if (!this.listeners.has(key))this.listeners.set(key,new Set());
    this.listeners.get(key)!.add(fn);
    return ()=>this.listeners.get(key)?.delete(fn);
  }
  private emit<K extends keyof Events>(key:K,value:Events[K]) {
    this.listeners.get(key)?.forEach(fn=>fn(value as never));
    if(key==='error'&&!this.listeners.get(key)?.size)console.error(value);
  }
  private current() {
    if(!this.camera||this.closed)throw Error(this.closed?'Map was destroyed':'Await map.ready before moving the camera');
    return this.camera;
  }
  private credits(city:CityManifest) {
    this.credit.replaceChildren();
    for(const item of city.attribution) {
      const link=document.createElement('a');
      const url=new URL(item.href);
      if(url.protocol!=='https:')continue;
      link.href=url.href;link.textContent=item.name;link.target='_blank';link.rel='noopener noreferrer';
      link.style.cssText='color:inherit;text-decoration:none';
      if(this.credit.childElementCount)this.credit.append(' · ');
      this.credit.append(link);
    }
  }
  private frame(city:CityManifest,view:View) {
    // A preview has to land on the same pixels as the map that follows it.
    const {width:w,height:h}=this;
    return new Camera(city,view,w,h,undefined,undefined,this.seed&&
      {focal:Math.max(1.58*h,.82*w),offset:[0,0],scale:mercator(city,view.center[1])});
  }
  /** @internal */
  get source(){return this.stream;}
  private preset(city:CityManifest,id:string) {
    const model=city.landmarks.find(a=>a.id===id);
    if(!model)throw Error('Unknown landmark '+id);
    // Constrain both axes. A stadium and a clock tower need different crops
    // even if they're centred on the same point in a portrait viewport.
    const factor=Math.min(this.height/700,this.width/(model.frame??720));
    const view=merge(model,{zoom:model.zoom+Math.log2(factor)});
    if(model.motion) {
      const [x,y]=toLocal(city,view.center),[u,v,h]=displacement(model.motion,this.time);
      view.center=toGeo(city,[x+u,y+v]);
      view.altitude+=h+groundAt(city.relief,x,y)-groundAt(city.relief,x+u,y+v);
      return view;
    }
    return fitLandmark(city,view,Math.max(1,this.height*1.58,this.width*.82));
  }
  private async read(id:string,root:string,signal:AbortSignal) {
    const files=this.options.initialFiles;
    const get=async(name:string)=>{
      const path=root+name,early=files?.get(path);
      files?.delete(path);
      return (early&&await early(signal))??fetch(path,{signal});
    };
    const response=await get('city.json');
    if(!response.ok) throw Error('City manifest for '+id+' failed with HTTP '+response.status);
    const city:CityManifest=await response.json();
    if(city.version!==1||city.id!==id) throw Error('Unsupported city manifest');
    let extra=0;
    const overview=city.overview?get(city.overview)
      .then(r=>{if(!r.ok)throw Error('Could not load city overview');return r.arrayBuffer();})
      .catch(e=>{if(!signal.aborted)this.emit('error',e as Error);return undefined;}):undefined;
    if(city.terrain&&this.options.terrain!==false) {
      const response=await get(city.terrain);
      if(!response.ok)throw Error('Could not load elevations');
      let raw=await response.arrayBuffer();
      extra=raw.byteLength;
      if(new Uint8Array(raw)[0]===31)
        raw=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
      city.relief=parseRelief(raw);
    }
    const atlas=await overview;
    return {city,atlas,extra};
  }
  async setCity(id:string,view:Destination={}):Promise<this> {
    if(this.closed) throw Error('Map was destroyed');
    if(!/^[a-z0-9-]+$/.test(id))throw Error('Invalid city id');
    this.cityAbort?.abort();
    const request=this.cityAbort=new AbortController();
    const root=this.root+id+'/';
    try {
      const seed=this.seed,{city,atlas,extra}=seed?{...await seed.city,atlas:undefined}:await this.read(id,root,request.signal);
      if(request.signal.aborted)return this;
      if(this.options.streetDetail===false)city.pavement=undefined;
      const place=view.place??(view.center?undefined:city.landmarks[0]?.id);
      const base=place?this.preset(city,place):merge(defaults,city.home);
      if(view.center&&!place){
        base.altitude=0;base.bearing=0;
        if(view.pitch===undefined&&this.options.adaptivePitch!==false&&!reduced())
          base.pitch=profile({width:this.width,height:this.height},view.center[1])(view.zoom??base.zoom);
      }
      const start=sanitized(city,merge(base,view));
      const stream=new Stream(this.renderer,city,root,this.invalidate,e=>this.emit('error',e),this.options.workerURL,atlas,seed?.head);
      if(seed?.cover)stream.cover(seed.cover);
      this.stop();
      this.stream?.destroy();
      this.stream=stream;this.visible=[];stream.terrainBytes=extra;
      this.perspective.reset();
      this.camera=this.frame(city,start);
      this.dirty=true;this.moving=false;
      this.credits(city);
      if(this.options.interactive!==false&&!this.controls) {
        this.canvas.style.touchAction='none';this.canvas.style.cursor='grab';
        this.controls=gestures(this.canvas,{
          camera:()=>this.current(),change:v=>{this.moving=true;this.change(v);},
          zoom:(c,p)=>this.zoomPath(c,p),
          stop:()=>this.stop(),finish:()=>this.finish(),
          tap:p=>this.emit('click',{point:p,lngLat:this.unproject(p),
            landmark:this.landmarkAt(p)})
        });
      }
      this.invalidate();
      this.emit('load',city);
    } catch(error) {
      if(!request.signal.aborted){this.emit('error',error as Error);throw error;}
    }
    return this;
  }

  get city() {return this.camera?.city.id;}
  get following(){return this.flight?.subject;}
  get landmarks():readonly Landmark[] {return this.camera?.city.landmarks??[];}
  getTheme(){return this.theme;}
  getView(){return merge(this.current().view,{});}
  getStats():Stats {
    return {city:this.city||'',frames:this.rendered,activeTiles:this.active,groundTiles:this.stream?.groundTiles??0,...this.calls,
      overview:this.stream?.overview??false,refining:this.stream?.refining??0,
      ...traffic(this.stream),pending:this.stream?.pending??0,
      errors:this.stream?.errors??0,renderScale:this.scale};
  }
  project(ll:LngLat, altitude=0):Point {const c=this.current();return c.project(...toLocal(c.city,ll),altitude);}
  unproject(p:Point, altitude=0):LngLat {const c=this.current();return toGeo(c.city,c.ground(p,altitude));}

  private visible:Batch[]=[];
  /** Closest landmark at a CSS pixel. Includes the name or the building itself. */
  landmarkAt(point:Point) {
    const c=this.current();
    return pick(point,c,this.labels,this.visible);
  }
  private change(view:View){
    const city=this.current().city;
    this.camera=this.frame(city,sanitized(city,view));
    this.dirty=true;this.invalidate();
    this.emit('move',this.getView());
  }
  private zoomPath(c:Camera,point:Point){
    const pivot=scenePivot(c,point);
    const guide=this.options.adaptivePitch!==false&&!reduced()?this.perspective.start(c,c.view):undefined;
    return (value:number,after=point,bearing=c.view.bearing)=>{
      const zoom=clamp(value,10,21.5);
      return pivot({...c.view,bearing,zoom,pitch:guide?.(zoom)??c.view.pitch},after);
    };
  }
  private finish(){
    this.zoomTarget=undefined;
    this.dirty=true;
    this.moving=false;
    this.invalidate();
    this.emit('moveend',this.getView());
  }
  stop(){
    this.controls?.halt();
    this.zoomTarget=undefined;
    this.flight=undefined;
    if(this.moving){this.moving=false;this.dirty=true;this.invalidate();}
    return this;
  }
  jumpTo(view:Partial<View>){
    this.stop();this.change(merge(this.current().view,view));this.finish();return this;
  }
  /** Set an explicit eye, subject and lens for photography or a scripted flight.
   * jumpTo, show and flyTo return to the regular map camera. */
  lookAt(shot:Shot){
    const camera=Camera.fromShot(this.current().city,shot,this.width,this.height);
    this.stop();
    this.camera=camera;
    this.dirty=true;
    this.emit('move',this.getView());
    this.finish();
    return this;
  }
  /** Animated, interruptible zoom. Repeated button presses accumulate. */
  zoomBy(delta:number,animation:Animation&{around?:Point}={}){
    const c=this.current(),a=c.view;
    if(!Number.isFinite(delta)||animation.around?.some(x=>!Number.isFinite(x)))throw RangeError('Invalid zoom');
    const zoom=clamp((this.zoomTarget??a.zoom)+delta,10,21.5);
    this.stop();
    const path=this.zoomPath(c,animation.around??[c.width/2,c.height/2]);
    const duration=reduced()&&!animation.essential?0:animation.duration??290;
    if(duration<=0)return this.jumpTo(path(zoom));
    this.zoomTarget=zoom;
    this.flight={at:t=>path(mix(a.zoom,zoom,1-(1-t)**3)),start:performance.now(),duration};
    this.moving=true;
    this.invalidate();
    return this;
  }
  flyTo(view:Partial<View>,animation:Animation={}) {
    if(view.zoom!==undefined&&Object.keys(view).length===1){
      this.stop();
      return this.zoomBy(view.zoom-this.current().view.zoom,animation);
    }
    this.stop();
    const c=this.current(),a=c.view,b=sanitized(c.city,merge(a,view));
    const duration=reduced()&&!animation.essential?0:animation.duration??1250;
    if(duration<=0)return this.jumpTo(b);
    const [x,y]=toLocal(c.city,b.center);
    const distance=Math.hypot(x-c.target[0],y-c.target[1]);
    const arc=clamp(Math.log2(Math.max(1,distance/c.distance))*.91,0,4.65);
    this.flight={at:t=>interpolate(a,b,ease(t),arc),start:performance.now(),duration};
    this.moving=true;
    this.invalidate();
    return this;
  }
  show(id:string,animation:Animation={}){
    const c=this.current(),b=sanitized(c.city,this.preset(c.city,id));
    const [x,y]=toLocal(c.city,b.center);
    const distance=Math.hypot(x-c.target[0],y-c.target[1]);
    const spans=distance/(Math.max(c.width,c.height)*c.mpp);
    const duration=reduced()&&!animation.essential?0:animation.duration??clamp(540+300*Math.log2(1+spans),600,1900);
    this.perspective.reset();
    if(duration<=0)return this.jumpTo(b);
    this.stop();
    const at=placeFlight(c,c.view,b,distance,c.mpp);
    this.flight={at,start:performance.now(),duration};
    this.moving=true;
    this.invalidate();
    return this;
  }
  /** Follow a model along its motion path, turning the view by orbit degrees. */
  follow(id:string,options:Animation & {from?:number;to?:number;orbit?:number}={}){
    const keys=this.landmarks.find(l=>l.id===id)?.motion;
    if(!keys)throw Error('No motion path for '+id);
    const {from=keys[0][0],to=keys[keys.length-1][0],orbit=0}=options;
    const duration=reduced()&&!options.essential?0:options.duration??Math.abs(to-from)*1000;
    if(![from,to,orbit,duration].every(Number.isFinite))throw new RangeError('Invalid tracking shot');
    const at=(t:number)=>{
      this.time=mix(from,to,t);
      const view=this.viewFor(id);
      view.bearing+=orbit*ease(t);
      return view;
    };
    if(duration<=0)return this.jumpTo(at(1));
    this.stop();
    this.flight={at,start:performance.now(),duration,subject:id};
    this.moving=true;
    this.invalidate();
    return this;
  }
  /** Replace the caption policy. Omit options to restore defaults. */
  setLabelOptions(options?:LabelOptions){this.labels.configure(options);this.invalidate();return this;}
  setLabels(on:boolean){this.enabled=on;this.invalidate();return this;}
  setTheme(theme:Theme,animation:Animation={}){
    this.theme=theme;
    const duration=reduced()&&!animation.essential?0:animation.duration??850;
    this.lighting=undefined;
    if(duration>0)this.lighting={a:this.dark,b:+(theme==='night'),start:performance.now(),duration};
    else this.dark=+(theme==='night');
    this.invalidate();this.emit('theme',theme);return this;
  }
  /** Second on the scene clock. The map never starts an implicit animation loop. */
  setTime(seconds:number){
    if(!Number.isFinite(seconds))throw new RangeError('Scene time must be finite.');
    this.time=seconds;this.invalidate();return this;
  }
  /** Resolve a preset at the current scene time without starting a flight. */
  viewFor(id:string){return this.preset(this.current().city,id);}
  /** Deterministic intermediate lighting and lens settings for editorial sequences. */
  setLight(amount:number,options:Lighting={}){
    if(![amount,options.time??0,options.aperture??0,options.focus??1,...options.sun??[]].every(Number.isFinite))
      throw new RangeError('Lighting values must be finite.');
    this.lighting=undefined;
    this.dark=clamp(amount,0,1);this.theme=this.dark>.5?'night':'day';
    this.time=options.time??this.time;
    this.sun=options.sun??this.options.sun;
    if(this.camera&&this.camera.sunAltitude!==(this.sun?.[1]??51))this.dirty=true;
    this.aperture=clamp(options.aperture??0,0,260);
    this.focus=clamp(options.focus??1,.01,10);
    this.invalidate();return this;
  }
  resize(){
    this.width=Math.max(1,this.container.clientWidth);this.height=Math.max(1,this.container.clientHeight);
    const max=this.options.quality==='high'?16384:4096;
    const pixelRatio=Math.min(this.options.pixelRatio??Math.min(window.devicePixelRatio||1,2),
                        max/Math.max(this.width,this.height));
    this.scale=this.options.pixelRatio?pixelRatio:sceneScale(this.options.quality??'auto',this.width,this.height,pixelRatio);
    for (const canvas of [this.canvas,this.overlay]) {
      // Text keeps its full display density even on a budgeted 3D surface.
      const ratio=canvas===this.overlay?pixelRatio:this.scale;
      const w=Math.max(1,Math.round(this.width*ratio)),h=Math.max(1,Math.round(this.height*ratio));
      if(w!==canvas.width) canvas.width=w;
      if(h!==canvas.height) canvas.height=h;
    }
    if(this.camera) {
      const c=this.camera;
      this.camera=c.shot?Camera.fromShot(c.city,c.shot,this.width,this.height):
        this.frame(c.city,c.view);
      this.dirty=true;this.invalidate();
    }
    return this;
  }
  whenIdle():Promise<Stats> {
    if(this.closed)return Promise.reject(Error('Map was destroyed'));
    if(this.idle)return Promise.resolve(this.getStats());
    return new Promise((resolve,reject)=>{
      const off=this.on('idle',s=>{off();this.waiters.delete(cancel);resolve(s);});
      const cancel=()=>{off();reject(Error('Map was destroyed'));};
      this.waiters.add(cancel);
    });
  }
  private waiters=new Set<()=>void>();
  private active=0;
  private invalidate=()=>{
    this.idle=false;
    if(!this.raf&&!this.closed)this.raf=requestAnimationFrame(this.paint);
  };
  private paint=(now:number)=>{
    this.raf=0;
    if(this.closed||!this.camera||!this.stream)return;
    const f=this.flight;
    if(f){
      const t=clamp((now-f.start)/f.duration,0,1);
      this.change(f.at(t));
      if(t>=1&&this.flight===f){this.flight=undefined;this.finish();}
    }
    const q=this.lighting;
    if(q){
      const t=clamp((now-q.start)/q.duration,0,1);
      this.dark=mix(q.a,q.b,ease(t));
      if(t>=1)this.lighting=undefined;
      else this.invalidate();
    }
    // Budget the search during a run of uploads to the same street map.
    const streetsReady=!this.dirty&&!this.stream.groundOnly&&!this.stream.refining;
    if(this.dirty){
      const destination=this.flight&&!this.flight.subject?
        this.frame(this.camera.city,this.flight.at(1)):undefined;
      this.camera.sunAltitude=this.sun?.[1]??51;
      this.stream.update(this.camera,this.moving,destination);
      this.dirty=false;
    }
    const batches=this.visible=this.stream.draw();
    this.active=batches.length;
    // The offscreen renderer has no audience for intermediate frames.
    // Keep draining tile uploads, but shade only after the requests settle.
    if(this.seed?.singleFrame&&this.stream.pending)return;
    // The instant preview is hidden until it has ground. Let the worker
    // build those tiles while the driver links the shaders, and avoid
    // allocating render targets or drawing anything behind the veil.
    if(this.seed&&!this.rendered){
      if(!this.stream.groundTiles){this.settle();return;}
      try{this.renderer.check();}
      catch(error){this.emit('error',error as Error);return;}
    }
    const landCover=this.stream.takeLand();
    try{
      this.calls=this.renderer.render({camera:this.camera,batches,night:this.dark,landCover,groundOnly:this.stream.groundOnly,
        time:this.time,aperture:this.aperture,focus:this.focus,sun:this.sun});
    }finally{landCover?.close();}
    if(this.renderer.refining)this.invalidate();
    this.rendered++;
    if(this.enabled)this.labels.draw(this.camera,batches,this.dark,1,this.settle,
      this.moving||streetsReady&&!!this.stream.pending);
    else this.labels.clear();
    this.settle();
  };
  private settle=()=>{
    if(this.stream&&!this.closed&&!this.idle&&!this.stream.pending&&!this.moving&&!this.lighting&&!this.raf&&!this.labels.fading){
      this.idle=true;this.emit('idle',this.getStats());
    }
  };
  destroy() {
    if(this.closed)return;
    this.closed=true;
    this.cityAbort?.abort();
    this.resizeObserver.disconnect();
    this.controls?.destroy();
    cancelAnimationFrame(this.raf);
    this.labels.clear();this.stream?.destroy();this.renderer.destroy();
    this.surface.remove();this.visible=[];
    for(const cancel of this.waiters)cancel();
    this.waiters.clear();this.listeners.clear();
  }
}
