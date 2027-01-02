import {TiltshiftMap} from './index';
import {Camera,fitStreet,mercator,spin} from './camera';
import {coverageAt,loadCatalog,local,openRegion,rootURL,solidAt,solidFootprint,pose as framePlace,streetView,type Catalog,type Loaded,type Region} from './catalog';
import {tileURL} from './tiles/store';
import {opening} from './opening';
import {cityCover,coverRoot,type Cover} from './cover';
import {loadGPU,wantsGPU} from './backend';
import {limits,mobile,modelAsset,openingCells,shownModels} from './tiles/spatial';
import type {Head} from './stream';
import {compactView} from './quality';
import {staging,type HeightWindow} from './tiles/elevations';
import type {CityManifest,LabelOptions,LngLat,Point,Theme,View} from './types';
import type {Map,Options} from './map';

// An embedded scene and an explorer can now share the preview modules
// across a navigation, without starting MapLibre on the first page.
export {loadCatalog,TiltshiftMap};
/** Live until createMap resolves. Bind the same controls to the final map then. */
export interface FirstView {
  getView():View;
  onMove(fn:(view:View)=>void):()=>void;
  zoomBy(delta:number):void;
  resetNorth():void;
  setTheme(theme:Theme):void;
  setLabels(on:boolean):void;
  setLabelOptions(options?:LabelOptions):void;
  show(place:string):void;
}
export interface InstantOptions extends Options {
  /** The preview can be dragged. With no preview, runs without an argument
   * right before the host map is returned. */
  onFirstView?:(view?:FirstView)=>void;
  /** Optional matched elevation partitions keyed by survey ID. */
  terrainWindows?:Record<string,HeightWindow[]>;
}

// The preview understands these. A map with any other option starts as usual,
// so that it never shows a camera or a style the real one would not.
const known=new Set<string>(['container','tiles','workerURL','quality','detailFade','sun','terrain','streetDetail','labels','labelOptions','theme',
  'catalog','id','onError','world','landCover','city','place','beforeId','adaptivePitch','center','zoom','pitch','bearing','elevation',
  'attributionControl','worldTerrain','renderer','onFirstView'] satisfies (keyof InstantOptions)[]);
const patience=5000; // milliseconds before MapLibre loads next to a slow preview
const wait=(ms:number)=>new Promise<void>(done=>setTimeout(done,ms));
const frame=()=>new Promise<number>(requestAnimationFrame);

/** Like createMap, with a draggable city on screen before MapLibre has been
 * downloaded. The promise resolves once MapLibre has taken over. */
export async function createMap({onFirstView,terrainWindows,...options}:InstantOptions):Promise<Map> {
  const catalog=options.catalog??await loadCatalog(options.tiles);
  let preview:Preview|undefined;
  // Two import paths in flight can download MapLibre twice on mobile WebKit.
  let pending:Promise<typeof import('./map')>|undefined;
  // The host asks for its WebGPU renderer only once it has a map. Start that
  // file at the same time, so it does not add a round trip of its own.
  const plain=!options.style&&!options.canvasContextAttributes;
  const library=()=>{
    if(!pending){
      pending=import('./map');
      if(wantsGPU(options.renderer,plain))loadGPU().catch(()=>{});
    }
    return pending;
  };
  let told=false,fault:{error:unknown}|undefined;
  const tell=(controller?:FirstView)=>{
    if(told)return;
    told=true;
    try{onFirstView?.(controller);}catch(error){fault={error};}
  };
  const check=()=>{if(fault)throw fault.error;};
  try {
    preview=open(options,catalog,terrainWindows);
    if(preview){
      const {shown,ready,controls}=preview;
      shown.then(()=>tell(controls),()=>{});
      // A stalled preview must not block a working host map. If the
      // metadata arrived, the host can still share its in-flight tiles.
      let timer:ReturnType<typeof setTimeout>|undefined;
      const patienceElapsed=new Promise<void>(resolve=>{timer=setTimeout(resolve,patience);});
      try{
        await Promise.race([shown,patienceElapsed.then(library).then(()=>
          Promise.race([ready,wait(patience).then(()=>{throw Error('The city is late.');})]))]);
      }finally{clearTimeout(timer);}
    }
  }catch(error){
    console.warn('Tiltshift starts without a preview.',error);
    preview?.close();preview=undefined;
  }
  let map:Map|undefined;
  try {
    check();
    // Build the host while the interactive preview streams detail. Its
    // data handover still waits for completion or a change of camera.
    const {createMap}=await library();
    await preview?.quiet();
    const current=preview&&{...preview.display,...pose(preview.controls.getView())};
    map=await createMap({...options,catalog,...current},preview);
    await preview?.settle(map).catch(error=>console.warn('Tiltshift cuts the handover short.',error));
    tell();check();
    return map;
  }catch(error){map?.remove();throw error;}
  finally{preview?.close();}
}

const pose=({center,zoom,pitch,bearing,altitude}:View)=>({center,zoom,pitch,bearing,elevation:altitude});
const near=(a:number,b:number,e=1e-6)=>Math.abs(a-b)<e;
const same=(a:View,b:View)=>near(a.zoom,b.zoom)&&near(a.pitch,b.pitch)&&near(spin(a.bearing-b.bearing),0)&&
  near(a.altitude,b.altitude,.01)&&near(a.center[0],b.center[0],1e-8)&&near(a.center[1],b.center[1],1e-8);

// The layer may be off the map during a context restoration.
const current=(host:Map):View=>({center:host.getCenter().wrap().toArray(),zoom:host.getZoom(),pitch:host.getPitch(),
  bearing:host.getBearing(),altitude:host.getCenterElevation()});
const lens=(city:CityManifest,view:View,width:number,height:number)=>new Camera(city,view,width,height,undefined,undefined,
  {focal:Math.max(1.58*height,.82*width),offset:[0,0],scale:mercator(city,view.center[1])});

/** A view that needs nothing but the city. Near its edge the world shows. */
function covered(region:Region,view:View,width:number,height:number,top=0) {
  if(!(view.zoom>=12&&view.zoom<=21.5&&view.pitch<=70&&view.altitude>=0&&view.altitude<=650))return false;
  const flat={...region,relief:undefined,landmarks:[]} as unknown as CityManifest;
  const c=lens(flat,view,width,height);
  const probes:Point[]=[],limit=solidAt(view.zoom,region);
  for(const x of [0,.5,1])for(const y of [top,.5,1]){
    const p=c.ground([x*width,y*height] as Point);
    if(!p.every(Number.isFinite)||coverageAt(region,p[0],p[1])<limit)return false;
    probes.push(p);
  }
  return solidFootprint(region,[0,2,8,6].map(i=>probes[i]),limit);
}

type Preview=NonNullable<ReturnType<typeof open>>;
// A snapshot needs neither a second graphics context nor a world handover
// when the whole viewport is inside one survey.
export async function drawStill({terrainWindows,catalog,...options}:InstantOptions){
  if(!catalog)return false;
  const preview=open(options,catalog,terrainWindows,true);
  if(!preview)return false;
  await preview.shown;
  await preview.finished();
  return true;
}

function open(options:Options,catalog:Catalog,windows?:InstantOptions['terrainWindows'],singleFrame=false) {
  if(options.style||Object.entries(options).some(([key,value])=>value!==undefined&&!known.has(key)))return;
  const box=typeof options.container==='string'?document.getElementById(options.container):options.container;
  if(!box?.clientWidth||!box.clientHeight)return;
  const {center,zoom,pitch,bearing=0,elevation=0}=options;
  if(center&&(!Array.isArray(center)||zoom===undefined||pitch===undefined))return;
  const start=opening(catalog,options.city,options.place,!!center,box);
  if(start.view&&[zoom,pitch,options.bearing,options.elevation].every(v=>v===undefined))
    start.view=fitStreet(start.view);
  const view:View|undefined=center?{center:[...center] as LngLat,zoom:zoom!,pitch:pitch!,bearing,altitude:elevation}:
    start.view&&{...start.view,...zoom===undefined?{}:{zoom},...pitch===undefined?{}:{pitch},...options.bearing===undefined?{}:{bearing},
      ...options.elevation===undefined?{}:{altitude:elevation}};
  if(!view)return;
  const region=catalog.cities.find(r=>{
    const [x,y]=local(r,view.center),[w,s,e,n]=r.bounds;
    return x>w&&x<e&&y>s&&y<n;
  });
  if(!region)return;
  // A high landmark shot can look over a bay. The city draws the water and
  // the streets of the far shore. Allow only its houses, in the top quarter
  // of the picture, to wait for world tiles. Keep the full test for
  // arbitrary cameras and views that show the city boundary up close.
  const own=!center&&!!options.place&&[zoom,pitch,options.bearing,options.elevation].every(v=>v===undefined);
  const {clientWidth:width,clientHeight:height}=box,whole=covered(region,view,width,height);
  if(!whole&&!(own&&view.pitch>=60&&view.zoom>=15&&covered(region,view,width,height,.28)))return;

  const veil=document.createElement('div'),events=new AbortController(),on={signal:events.signal,capture:true};
  // An opaque WebGL canvas is black until the first draw. Keep the
  // controls live but don't present an empty canvas or floating names.
  veil.style.cssText='position:absolute;inset:0;z-index:3;overflow:hidden;opacity:0';
  const position=box.style.position;
  if(getComputedStyle(box).position==='static')box.style.position='relative';
  box.append(veil);
  const request=new AbortController();
  const [x,y]=local(region,view.center);
  const margin=view.zoom>=16?1024:1536;
  const part=options.terrain!==false&&region.terrain&&!options.workerURL&&view.zoom>=15&&
    windows?.[region.id]?.find(({bounds:[w,s,e,n]})=>x>w+margin&&x<e-margin&&y>s+margin&&y<n-margin);
  const source=openRegion(rootURL(options.tiles),region,request.signal,!part&&options.terrain!==false,options.streetDetail!==false);
  const {tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,labelOptions,theme,adaptivePitch}=options;
  // The block in the middle can travel together with the elevations.
  const head:Head=new Map();
  const root=coverRoot(options.landCover);
  const cover=root?cityCover(root,region,compactView(quality??'auto',box.clientWidth,box.clientHeight),request.signal,!singleFrame):undefined;
  // The preview lasts a moment. Leave the full size to the map that follows.
  const brief:Cover|undefined=cover&&(async than=>than===undefined?cover():undefined);
  if(part){
    const staged=staging(part,source.root+region.terrain,source.city,request.signal,source.asset);
    source.city=staged.city;
    head.elevations=staged.elevations;
  }
  source.manifest.then(city=>{
    if(request.signal.aborted)return;
    const c=lens({...city,relief:undefined},view,box.clientWidth,box.clientHeight);
    const prime=(key:string,file:string)=>{
      const controller=new AbortController();
      request.signal.addEventListener('abort',()=>controller.abort(),{once:true});
      const data=source.asset(tileURL(city,source.root,file),controller.signal).then(r=>r.arrayBuffer());
      data.catch(()=>{});
      head.set(key,{data,controller});
    };
    const budget=compactView(quality??'auto',c.width,c.height)?mobile:limits;
    for(const {key} of openingCells(c,budget))prime(key,key+'.bkt');
    const models=shownModels(c);
    const nearest=models.sort((a,b)=>Math.hypot(x-a.position[0],y-a.position[1])-Math.hypot(x-b.position[0],y-b.position[1]))[0];
    const focus=!center?models.find(m=>m.id===(options.place??region.places[0]?.id)):nearest;
    if(focus&&(!center||Math.hypot(x-focus.position[0],y-focus.position[1])<Math.max(focus.radius,140))){
      const {file}=modelAsset(focus,c);
      prime(head.focus='m/'+file,file);
    }
  }).catch(()=>{});
  const seed=source.city.then(({city,bytes})=>({city,extra:bytes}));
  seed.catch(()=>{});
  let map:TiltshiftMap;
  try {
    map=new TiltshiftMap({container:veil,city:region.id,...view,tiles:region.tiles??tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,labelOptions,
      theme,adaptivePitch,interactive:!singleFrame},{city:seed,head,cover:singleFrame?cover:brief,singleFrame});
  } catch(error) {veil.remove();box.style.position=position;request.abort();throw error;}

  // Fingers and inertia. Nothing heavy may start during either.
  const fingers=new Set<number>();
  let moving=false,closed=false,last=0;
  const touched=()=>{last=performance.now();};
  // A touch stops a glide without a moveend. Any movement reports itself.
  veil.addEventListener('pointerdown',e=>{fingers.add(e.pointerId);moving=false;touched();},on);
  for(const type of ['pointerup','pointercancel'] as const)
    window.addEventListener(type,e=>{if(fingers.delete(e.pointerId))touched();},on);
  veil.addEventListener('wheel',touched,{...on,passive:true});
  let left=()=>{};
  const swiped=new Promise<void>(done=>{left=done;});
  map.on('move',()=>{moving=true;touched();left();});
  map.on('moveend',()=>{moving=false;touched();});
  let failed=(_:Error)=>{};
  const broken=new Promise<never>((_,reject)=>{failed=reject;});
  broken.catch(()=>{});
  map.on('error',e=>failed(e));
  const busy=()=>fingers.size>0||moving||performance.now()-last<150;
  // Building a map takes a moment. Wait for a pause, but not for ever.
  const quiet=async()=>{
    const end=performance.now()+1200;
    while(!closed&&(fingers.size||busy()&&performance.now()<end))await wait(30);
  };

  // The map leaves the far shore to the world. Keep the preview until it is
  // there, too. settle() limits the wait.
  const shore=async(host:Map)=>{
    if(whole||options.world===false)return;
    while(!closed&&!(host.getSource('bk-planet')&&host.isSourceLoaded('bk-planet')))await wait(30);
  };

  const display={theme:theme??'day',labels:labels!==false,labelOptions};
  let next:Map|undefined,live:Map|undefined;
  const controls:FirstView={
    getView:()=>live?.tiltshift.getView()??map.getView(),
    onMove:fn=>map.on('move',fn),
    zoomBy(delta){if(live)live.zoomTo(live.getZoom()+delta);else map.zoomBy(delta);},
    resetNorth(){if(live)live.resetNorth();else map.flyTo({bearing:0},{duration:450});},
    setTheme(value){
      display.theme=value;
      map.setTheme(value,{duration:360});next?.tiltshift.setTheme(value,{duration:360});
    },
    setLabels(on){
      display.labels=on;
      map.setLabels(on);next?.tiltshift.setLabels(on);
    },
    setLabelOptions(value){
      display.labelOptions=value;
      map.setLabelOptions(value);next?.tiltshift.setLabelOptions(value);
    },
    show(id){
      if(live){live.tiltshift.show(id,{city:region.id});return;}
      const place=region.places.find(m=>m.id===id);
      if(!place)throw Error('Unknown place '+id);
      const {clientWidth:w,clientHeight:h}=box;
      map.flyTo(fitStreet(streetView(framePlace(place,w,h),region,Math.max(1.58*h,.82*w))));
    }
  };
  const ready=Promise.race([map.ready,broken]);
  ready.catch(()=>{});
  const blank=()=>!map.getStats().groundTiles;
  const first=async()=>{
    await map.ready;
    while(!closed&&blank())await frame();
    if(!closed)veil.style.opacity='';
  };
  // Every visible tile has arrived. Give up waiting in a very long drag.
  const still=async()=>{
    const end=performance.now()+4000;
    while(!closed&&map.getStats().pending&&performance.now()<end)await wait(16);
  };
  const shown=Promise.race([first(),broken]);
  const complete=shown.then(still);
  complete.catch(()=>{});
  const extend=ready.then(()=>Promise.race([complete,swiped]));
  // Read the fallback for the next long drag once the view is complete, or
  // when somebody already heads elsewhere. The next map starts from it, too.
  const atlas=(async()=>{
    await extend;
    if(singleFrame)return;
    const data=await source.overview().catch(()=>undefined);
    if(data&&!closed)map.source?.backdrop(data.slice(0));
    return data;
  })();
  atlas.catch(()=>{});
  let handed=false;
  const data=(async():Promise<Loaded>=>{
    const loaded=await source.city;
    await ready;
    if(head.elevations&&!singleFrame){
      await extend;
      await head.elevations.finish();
      // A user may already have panned outside the first grid. Refresh the
      // lens in place without stopping a drag or starting a new flight.
      if(!closed&&last)map.resize();
    }
    return {...loaded,root:source.root,from:map.source,late:atlas,request,cover};
  })();
  data.catch(()=>{});
  return {
    shown,ready,complete,quiet,controls,display,region,data,finished:()=>map.whenIdle(),
    /** MapLibre wants an empty container. Within one task nobody sees this. */
    around:<T>(make:()=>T)=>{
      const focus=veil.contains(document.activeElement);
      // The host can start before the first block on a stalled connection.
      left();
      handed=true;
      veil.remove();
      try{return make();}
      finally{
        box.append(veil);
        if(focus)map.canvas.focus({preventScroll:true});
      }
    },
    /** Take over once the map has the tiles of the visible view. Somebody who
     * keeps swiping never leaves a long pause, so the next touch of a gliding
     * city can also go straight to the map. */
    async settle(host:Map) {
      next=host;
      if(host.tiltshift.getTheme()!==display.theme)host.tiltshift.setTheme(display.theme,{duration:0});
      host.tiltshift.setLabels(display.labels);
      if(display.labelOptions!==labelOptions)host.tiltshift.setLabelOptions(display.labelOptions);
      const start=performance.now(),layer=host.tiltshift;
      const follow=()=>host.jumpTo(pose(map.getView()));
      const loaded=()=>{const s=layer.getStats();return s.groundTiles>0&&!s.pending;};
      let caught=false,synced=0;
      const land=()=>{
        if(caught||veil.style.pointerEvents!=='none')return;
        caught=true;
        map.stop();follow();
      };
      for(const type of ['pointerdown','wheel'] as const)box.addEventListener(type,land,{...on,passive:true});
      while(!caught&&!closed){
        const free=!fingers.size,view=map.getView();
        // The map underneath draws, too. While the city glides, a few updates
        // a second are enough to keep its tiles close.
        if(free&&(moving?performance.now()-synced>150:!same(view,current(host)))){
          synced=performance.now();follow();await frame();
        }
        if(blank()&&free&&!moving&&layer.getStats().city&&same(map.getView(),current(host)))break;
        const able=free&&(loaded()||performance.now()-start>8000);
        veil.style.pointerEvents=able&&moving?'none':'';
        if(able&&!moving&&same(view,current(host))){
          // Let names and late detail settle if nobody is in a hurry.
          const at=last;
          await Promise.race([(async()=>{await Promise.all([layer.whenIdle(),shore(host)]);})().catch(()=>wait(2500)),wait(2500),(async()=>{while(last===at&&!closed)await frame();})()]);
          if(last===at)break;
        }
        await frame();
      }
      live=host;
      const focus=veil.contains(document.activeElement);
      veil.style.pointerEvents='none';
      if(focus)host.getCanvas().focus({preventScroll:true});
      // Under a finger the image must follow at once.
      if(caught){await Promise.race([host.once('render'),wait(100)]);return;}
      if(!blank())await veil.animate([{opacity:1},{opacity:0}],{duration:120,fill:'forwards'}).finished.catch(()=>{});
    },
    close() {
      if(closed)return;
      closed=true;
      failed(Error('The preview is closed.'));
      // From now on the overview belongs to the map, if there is one.
      if(!handed)request.abort();
      events.abort();
      // A phone has few contexts and little memory to spare for a second.
      const gl=map.canvas.getContext('webgl2');
      map.destroy();
      gl?.getExtension('WEBGL_lose_context')?.loseContext();
      veil.remove();
      if(box.style.position==='relative')box.style.position=position;
    }
  };
}
