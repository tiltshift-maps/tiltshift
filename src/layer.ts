import {standaloneLot} from './lot';
import {usesSurveyInfill} from './survey-context';
import {sceneFor,selections} from './camera/selection';
import {SurveyWalls,type RetainedWall} from './camera/survey-walls';
import {ElevatedRoute} from './camera/elevated';
import {Ripples} from './gl/ripples';
import {Ambient} from './camera/ambient';
import {compactView,sceneScale} from './quality';
import {cityCover,coverCredit,coverRoot,dataCredit} from './cover';
import {Anchors,type AnchorOptions} from './anchors';
import {Surface,webgpu} from './gl/surface';
import {GroundOverlays,range,type PolylineOptions,type Polyline,type AreaOptions,type Area,type Path,type Boundary} from './overlays/ground';
import {Pointer,type PositionMarkerOptions} from './gl/pointer';
import type {MarkerStyle} from './gl/pointer/pose';
import {navigationMesh,type NavigationModel} from './gl/pointer/vehicle';
import {LngLat as Position,type CustomLayerInterface,type Map as Host,type Marker} from 'maplibre-gl';
import {Camera,clamp,displacement,ease,fitStreet,mercator,mix,rad,toGeo,toLocal} from './camera';
import {crowd,gather,type Member,type Site} from './neighbors';
import {compact,loadCatalog,loadRegion,local,pose,rootURL,sample,streetView,type Catalog,type Region,type Handover} from './catalog';
import {begin,end,Composite} from './gl/composite';
import {Renderer} from './gl/renderer';
import type {Batch,Compositor,Engine,HostDepth,PositionModel} from './gl/scene';
import type {HostFrame,Kit,Composite as WebGPUComposite,Pointer as WebGPUPointer,Renderer as WebGPURenderer} from './gpu';
import {Labels} from './labels';
import {Card,type Popover,type PopoverOptions,type PopoverTarget} from './overlays/popover';
import {BuildingPaint,type Building,type BuildingTarget,type Highlight,type HighlightOptions} from './overlays/buildings';
import {building,pick,zoomAnchor} from './pick';
import {Stream,traffic} from './stream';
import {groundAt} from './terrain';
import {loadGPU} from './backend';
import {metresPerPixel} from './camera/anchor';
import {StreetClearance} from './camera/clearance';
import type {RouteFollower} from './camera/follower';
import type {Animation,CityManifest,Landmark,LngLat,LabelOptions,MapOptions,Point,Stats,Theme,View} from './types';

export interface LayerOptions extends Pick<MapOptions,
  'tiles'|'workerURL'|'quality'|'detailFade'|'sun'|'terrain'|'streetDetail'|'labels'|'labelOptions'|'theme'> {
  id?:string;
  catalog?:Catalog;
  /** Optional US land color. Pass true for the public Tiltshift release
   * or a directory URL for your own copy. Omitted by default. */
  landCover?:boolean|string;
  onError?:(error:Error)=>void;
}
export interface MarkerOptions extends PositionMarkerOptions {
  /** Bind a navigation marker to the follower's progress and route heading. */
  follow?:RouteFollower;
  /** Road-scale artwork. Supplying a model implies kind: 'navigation'. */
  model?:NavigationModel;
}
export interface PositionBinding {
  /** Swap models in place. Width and heading changes reuse the current mesh. */
  update(options:Pick<MarkerOptions,'maxWidth'|'showHeading'|'model'>):void;
  /** Release the 3D artwork, leaving the original host marker in place. */
  remove():void;
}
type GL=WebGL2RenderingContext;
type Loaded=Awaited<ReturnType<typeof loadRegion>>;

// A standalone lot has one rigid model. MapLibre measures elevation from
// sea level, while the lot's geometry starts at its surveyed anchor.
function lotGround(map:Host,region:Region|undefined,ll:LngLat) {
  if(standaloneLot(region)&&!region.terrain&&map.getTerrain())return map.queryTerrainElevation(ll)??undefined;
}

function camera(map:Host,city:Loaded['city'],view:View,datum?:number) {
  const level=city.grounds?groundAt(city.relief,...toLocal(city,view.center)):0;
  if(datum||level)view={...view,altitude:view.altitude-(datum??0)-level};
  const canvas=map.getCanvas();
  const width=Math.max(1,canvas.clientWidth),height=Math.max(1,canvas.clientHeight);
  const {left=0,right=0,top=0,bottom=0}=map.getPadding();
  return new Camera(city,view,width,height,undefined,undefined,{
    focal:height*.5/Math.tan(map.getVerticalFieldOfView()*rad*.5),
    offset:[(left-right)/2,(top-bottom)/2],scale:mercator(city,view.center[1]),datum
  });
}

/** MapLibre owns the canvas, controls, picking of normal layers, and camera.
 * The detailed city is a single composited layer with its own depth buffer.
 * Hosts can draw lines, points, icons and controls over it as usual. */
export class TiltshiftLayer extends EventTarget implements CustomLayerInterface {
  readonly id:string;
  readonly type='custom';
  readonly renderingMode='2d';
  readonly ready:Promise<Catalog>;
  private directory?:Catalog;
  private root:string;
  private map?:Host;
  private overlay=document.createElement('canvas');
  private labels=new Labels(this.overlay);
  private showLabels:boolean;
  private renderer?:Engine;
  private pass?:Compositor;
  /** Loaded on first use, so a WebGL page never downloads it. */
  private gpu?:typeof import('./gpu');
  private kit?:Kit;
  private broken=false;
  private surface?:Surface;
  private ground?:GroundOverlays;
  private card?:Card;
  private stopInspect?:()=>void;
  private buildings=new BuildingPaint(()=>this.invalidate());
  private draped?:{ids:string[];before?:string};
  private anchors?:Anchors;
  private elevated=new Set<ElevatedRoute>();
  private streets=new StreetClearance();
  private pointer?:{marker:Marker;style:MarkerStyle;model?:PositionModel;binding:AnchorOptions;
    follow?:RouteFollower;limit:number;widening?:boolean;remove:()=>void};
  private stream?:Stream;
  private region?:Region;
  private request?:AbortController;
  private data?:Loaded;
  private landRoot?:string;
  private landRequest?:AbortController;
  private visible:Batch[]=[];
  private readonly surveyWalls=new SurveyWalls();
  private camera?:Camera;
  private destination?:View;
  private dirty=true;
  private changed=true;
  private moving=false;
  private full=false;
  private frames=0;
  private errors=0;
  private scale=1;
  private triangles=0;
  private calls=0;
  private theme:Theme;
  private night:number;
  private time=0;
  private water?:Ripples=new Ripples(seconds=>{
    const c=this.camera,map=this.map;
    if(!map||!c||!this.pass||this.dirty||!this.asleep||map.isMoving())return;
    const scale=1/clamp(c.mpp,.075,.28);
    this.pass.ripple(map.getCanvas(),seconds,scale/c.width,scale/c.height,this.night);
  });
  private ambient=new Ambient(()=>{
    // Repaint without restarting the map's loading/idle cycle.
    this.dirty=true;
    this.map?.triggerRepaint();
  });
  private lighting?:{from:number;to:number;start:number;duration:number};
  private alpha=0;
  private reveal?:number;
  private worldGround?:'loading'|'ready';
  /** @internal The stock street map can carry a mixed viewport while the
   * survey is incomplete. Never replace it with a sparse city overview. */
  setWorldGround(state:'loading'|'ready'|undefined){
    this.worldGround=state;
    this.invalidate();
  }
  /** The lots in the scene. The first one lends its frame to the others. */
  private sites:Site[]=[];
  /** A scene for more lots, or fewer. It replaces this one when complete. */
  private next?:{regions:Region[];request:AbortController;members?:Member[];stream?:Stream};
  private manifests=new Map<Region,Promise<Omit<Member,'region'|'level'>|undefined>>();
  private lone=new Set<Region>();
  private looked=0;
  private again?:number;
  private focus?:Region;
  /** @internal */
  get lots():readonly Region[]{return this.sites.map(s=>s.region);}
  /** @internal Let nearby buildings of the world map stand in front of these
   * lots. Only once the map has left out the building that a lot replaces,
   * or that one would hide the model. */
  setWorldDepth(ready:(region:Region)=>boolean){
    if(this.sites.every(s=>s.among===ready(s.region)))return;
    this.arrange(this.sites.map(s=>({...s,among:ready(s.region)})));
    this.map?.triggerRepaint();
  }
  private arrange(sites:Site[]){this.sites=sites;this.placed=false;}
  private placed=false;
  private asleep=false;
  private waiters=new Set<{resolve:(s:Stats)=>void;reject:(e:Error)=>void}>();

  constructor(private options:LayerOptions={}) {
    super();
    this.id=options.id??'tiltshift';
    this.root=rootURL(options.tiles);
    this.landRoot=coverRoot(options.landCover);
    this.theme=options.theme??'day';
    this.night=+(this.theme==='night');
    this.showLabels=options.labels!==false;
    this.labels.configure(options.labelOptions);
    this.ready=Promise.resolve(options.catalog??loadCatalog(this.root));
    this.ready.then(catalog=>{this.directory=catalog;this.move();},this.report);
    this.overlay.setAttribute('aria-hidden','true');
    this.overlay.className='tiltshift-labels';
    // A GPU crash clears this canvas too, possibly after the map is back.
    this.overlay.addEventListener('contextrestored',this.invalidate);
    this.overlay.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
  }
  get catalog(){return this.directory;}
  get city(){return this.stream&&(this.focus?.id??this.stream.city.id);}
  /** Everything that contributes to the current scene, for its credits. */
  get regions():readonly Region[]{return !this.stream||!this.region?[]:this.sites.length?this.lots:[this.region];}
  /** Show this HTML credit if you manage your own attribution control or map. */
  readonly dataAttribution=dataCredit;
  /** Include this HTML credit if you manage your own attribution control. */
  get landCoverAttribution(){return this.landRoot&&coverCredit(this.landRoot);}
  /** The graphics API of the host map, once the layer is on it. */
  get backend():'webgl2'|'webgpu'|undefined{return this.map&&(this.device?'webgpu':'webgl2');}
  get landmarks():readonly Landmark[]{return this.stream?.city.landmarks??[];}
  get surveyInfill(){return usesSurveyInfill(this.region);}
  get infillBatches():readonly Batch[]|undefined {
    return this.surveyInfill && this.alpha>.05 && !this.stream?.groundOnly ? this.visible : undefined;
  }
  get infillCity(){return this.surveyInfill?this.stream?.city:undefined;}
  private worldInfill=false;
  setWorldInfill(active:boolean){
    this.worldInfill=active;
    if(!active)this.surveyWalls.clear();
  }
  /** @internal Vertical faces on world buildings kept beside a survey. */
  setWorldWalls(city:CityManifest,walls:readonly RetainedWall[]){
    if(!this.worldInfill||city!==this.infillCity)return;
    this.surveyWalls.set(city,walls);
    this.invalidate();
  }
  get covered(){return this.full;}
  /** @internal The city whose ground hides the flat world inside its survey.
   * It needs the overview, or a fast pan can still uncover the world. */
  get opaqueRegion(){
    const {map}=this;
    if(!map||this.alpha!==1||!this.stream?.backed||this.surveyInfill||this.sites.length||
      map.getTerrain()||map.getLayer(this.id)?.isHidden(map.getZoom()))return;
    return this.region;
  }
  /** @internal Space occupied by local names in the stock world style. */
  get captions():Labels['placements']{return this.labels.placements;}
  getTheme(){return this.theme;}
  getView():View{
    const map=this.host();
    return {center:map.getCenter().wrap().toArray(),zoom:map.getZoom(),bearing:map.getBearing(),
      pitch:map.getPitch(),altitude:map.getCenterElevation()};
  }
  getStats():Stats{
    const s=this.stream,stats=traffic(s);
    stats.residentBytes+=this.surveyWalls.bytes;
    return {city:this.city??'',frames:this.frames,activeTiles:this.visible.length,groundTiles:s?.groundTiles??0,
      overview:s?.overview??false,refining:s?.refining??0,triangles:this.triangles,drawCalls:this.calls,
      ...stats,pending:s?.pending??+(!!this.request||!!this.data||!this.directory),
      errors:this.errors,renderScale:this.scale};
  }
  private host(){if(!this.map)throw Error('Add the layer to a map first');return this.map;}
  private report=(error:Error)=>{
    this.errors++;
    this.options.onError?.(error);
    this.dispatchEvent(new CustomEvent('error',{detail:error}));
  };
  private invalidate=()=>{
    this.asleep=false;this.dirty=true;
    this.map?.triggerRepaint();
  };
  private move=()=>{
    if(!this.map)return;
    this.water?.stop();
    this.changed=true;this.invalidate();
  };
  // A DEM can arrive or refine while the camera is stationary.
  private terrainData=(e:{sourceId:string})=>{
    if(standaloneLot(this.region)&&e.sourceId===this.map?.getTerrain()?.source)this.move();
  };
  private finish=()=>{this.destination=undefined;this.move();};
  private retry=()=>{
    this.lone.clear();
    if(this.stream)this.stream.retry();
    else this.region=undefined;
    this.move();
  };
  /** @internal What a preview of the first city has read. Used once. */
  preview?:Handover;
  private cover(full:boolean){
    if(this.full===full)return;
    this.full=full;
    this.dispatchEvent(new Event('coverage'));
  }
  private release() {
    this.water?.stop();
    this.ambient.pause();
    this.request?.abort();this.request=undefined;
    this.landRequest?.abort();this.landRequest=undefined;
    this.surveyWalls.clear();
    for(const route of this.elevated)route.release();
    this.stream?.destroy();this.stream=undefined;
    this.drop();this.sites=[];this.focus=undefined;
    clearTimeout(this.again);this.again=undefined;
    this.streets=new StreetClearance();
    this.pass?.destroy();this.pass=undefined;
    this.visible=[];this.data=undefined;this.camera=undefined;this.region=undefined;
    this.reveal=undefined;
    this.labels.clear();this.alpha=this.triangles=this.calls=0;
  }
  private enter(region?:Region) {
    this.release();
    if(!region){
      this.renderer?.destroy();this.renderer=undefined;
      this.dispatchEvent(new Event('region'));return;
    }
    this.region=region;
    if(compact(region))this.arrange([{region,level:0,among:false}]);
    const req=this.request=new AbortController();
    loadRegion(this.root,region,req.signal,this.options.terrain!==false,this.options.streetDetail!==false,
      this.preview?.region===region?this.preview.data:undefined)
      .then(result=>{
        if(!req.signal.aborted){this.data=result;this.changed=true;}
      }).catch(error=>{
        if(!req.signal.aborted){this.report(error);this.cover(false);}
      }).finally(()=>{
        if(!req.signal.aborted){this.request=undefined;this.invalidate();}
      });
    this.preview=undefined;
  }
  /** Compile shaders while the city's own files are on the way. */
  private async prepareGPU(device:GPUDevice) {
    try {
      const gpu=await loadGPU();
      if(this.device!==device)return;
      this.gpu=gpu;
      this.map?.triggerRepaint();
      const kit=new gpu.Kit(device,this.options.quality??'auto',this.night);
      await kit.ready;
      // The layer can leave the map and come back during the wait.
      if(this.device!==device||this.kit){kit.destroy();return;}
      this.kit=kit;
      this.invalidate();
    } catch(error) {
      if(this.device!==device)return;
      // The owner of the device can answer by giving it up for WebGL.
      if(!this.dispatchEvent(new CustomEvent('gpuerror',{detail:error,cancelable:true})))return;
      this.broken=true;
      this.report(error as Error);
      this.move();
    }
  }
  private device?:GPUDevice;
  onAdd(map:Host,_gl?:GL|null,...rest:unknown[]) {
    // A worker restart may replace the host style without a GL loss.
    if(this.map===map)this.detach(map,true);
    if(this.map)throw Error('A TiltshiftLayer belongs to one map');
    map.off('remove',this.dispose);
    map.on('remove',this.dispose);
    this.map=map;
    this.ambient.attach();
    this.water?.attach(map.getCanvas());
    map.on('styledata',this.refreshWater);
    this.device=(rest[0] as HostFrame|undefined)?.device;
    if(this.device)void this.prepareGPU(this.device);
    const canvas=map.getCanvas();
    canvas.after(this.overlay);
    map.on('move',this.move);map.on('resize',this.move);map.on('moveend',this.finish);
    map.on('terrain',this.move);map.on('sourcedata',this.terrainData);
    window.addEventListener('online',this.retry);
    this.ground?.restore();
    if(this.draped||this.ground)this.orderGround();
    this.move();
  }
  onRemove(map:Host,gl:GL|null) {
    // A WebGPU host passes no context. Its stand-in knows of a lost device.
    this.detach(map,(gl??map.painter.context.gl).isContextLost());
  }
  private detach(map:Host,recovering:boolean){
    this.ambient.detach();
    this.water?.detach();
    map.off('styledata',this.refreshWater);
    map.off('move',this.move);map.off('resize',this.move);map.off('moveend',this.finish);
    map.off('terrain',this.move);map.off('sourcedata',this.terrainData);
    window.removeEventListener('online',this.retry);
    this.map=undefined;
    this.pointer?.model?.destroy();
    if(this.pointer)this.pointer.model=undefined;
    if(!recovering&&map.style)this.surface?.set([],this.id);
    this.surface?.destroy();this.surface=undefined;
    this.release();
    this.renderer?.destroy();this.renderer=undefined;
    this.kit?.destroy();this.kit=this.gpu=this.device=undefined;this.broken=false;
    this.overlay.remove();
    // On context loss retain the CPU bindings, DOM anchors and outstanding
    // idle requests, but no GL handles. Recreate them with the next style.
    if(!recovering){
      map.off('remove',this.dispose);
      this.dispose();
    }
  }
  private dispose=()=>{
    if(this.map){this.detach(this.map,false);return;}
    this.stopInspect?.();this.closePopover();
    this.buildings.clear();
    this.elevated.clear();
    this.ground?.destroy();this.ground=undefined;
    this.draped=undefined;
    this.pointer?.remove();
    this.anchors?.destroy();this.anchors=undefined;
    for(const w of this.waiters)w.reject(Error('City layer removed'));
    this.waiters.clear();
  };
  setTheme(theme:Theme,animation:Animation={}) {
    this.theme=theme;
    const duration=!animation.essential&&matchMedia('(prefers-reduced-motion: reduce)').matches?
      0:animation.duration??720;
    const to=+(theme==='night');
    this.lighting=undefined;
    if(duration>0&&this.camera)this.lighting={from:this.night,to,start:performance.now(),duration};
    else this.night=to;
    this.dispatchEvent(new CustomEvent('theme',{detail:duration}));
    this.invalidate();return this;
  }
  /** Replace the 3D caption policy. Does not change host style layers. */
  setLabelOptions(options?:LabelOptions) {
    this.labels.configure(options);this.invalidate();return this;
  }
  setLabels(on:boolean) {
    this.showLabels=on;
    this.dispatchEvent(new CustomEvent('labels',{detail:on}));this.invalidate();return this;
  }
  setTime(seconds:number) {
    if(!Number.isFinite(seconds))throw RangeError('Invalid scene time');
    // Scripted scenes own their clock, including an explicit setTime(0).
    this.water?.detach();this.water=undefined;
    this.time=seconds;this.invalidate();return this;
  }
  viewFor(id:string,city?:string):View{
    return this.placeView(id,city).view;
  }
  private placeView(id:string,city?:string){
    const list=this.directory?.cities;
    const r=city?list?.find(c=>c.id===city):list?.find(c=>c.places.some(p=>p.id===id));
    const model=r?.places.find(p=>p.id===id);
    if(!r||!model)throw Error('Unknown place '+id);
    const canvas=this.host().getCanvas();
    const view=pose(model,canvas.clientWidth,canvas.clientHeight);
    const live=this.stream?.city;
    const motion=live?.landmarks.find(m=>m.id===id)?.motion;
    if(live&&motion) {
      const [x,y]=toLocal(live,view.center),[a,b,h]=displacement(motion,this.time);
      view.center=toGeo(live,[x+a,y+b]);
      view.altitude+=h+groundAt(live.relief,x,y)-groundAt(live.relief,x+a,y+b);
    }
    const f=canvas.clientHeight*.5/Math.tan(this.host().getVerticalFieldOfView()*rad*.5);
    const target=fitStreet(streetView(view,r,f),this.host().getMaxZoom());
    target.altitude+=lotGround(this.host(),r,target.center)??0;
    return {region:r,view:target};
  }
  show(id:string,options:Animation&{city?:string}={}) {
    const map=this.host();
    const {region,view}=this.placeView(id,options.city);
    selections.set(this,{region,center:view.center});
    const {altitude,...camera}=view;
    const from=this.getView(),canvas=map.getCanvas();
    const span=Math.max(1,canvas.clientWidth,canvas.clientHeight)*metresPerPixel(from.center[1],from.zoom);
    const distance=map.getCenter().distanceTo(new Position(...camera.center));
    const spans=distance/span;
    const far=distance>15000;
    const duration=options.duration??clamp(560+290*Math.log2(1+spans)+95*Math.abs(view.zoom-from.zoom),600,2450);
    const settings={...camera,elevation:altitude,duration,essential:options.essential};
    if(!duration)map.jumpTo(settings);
    else {
      if(spans>.6||far)map.flyTo({...settings,curve:1.2,easing:ease},{tiltshiftDestination:view});
      else map.easeTo(settings);
      if(map.isMoving()&&!far)this.destination=view;
    }
    return this;
  }
  /** Deck coordinates are [longitude, latitude, metres above landmark base].
   * Advance the 3D arrow in metres along the route. */
  addElevatedRoute(landmark:string,coordinates:Path){
    const route=new ElevatedRoute(landmark,coordinates.map(([lng,lat,z])=>{
      if(!Number.isFinite(z))throw RangeError('Expected a deck height');
      return [lng,lat,z];
    }));
    this.elevated.add(route);
    this.invalidate();
    return {
      elevation:(metres:number)=>route.elevation(range(metres,0,route.trip.length,'Route distance'),this.stream?.city),
      update:(metres:number)=>{
        range(metres,0,route.trip.length,'Route distance');
        route.update(metres);
        this.invalidate();
      },
      remove:()=>{
        this.elevated.delete(route);
        route.release();
        this.invalidate();
      }
    };
  }
  private orderGround=(manual=this.draped)=>{
    const map=this.host();
    this.surface??=new Surface(map,this.id);
    this.surface.set([...(this.ground?.ids??[]),...(manual?.ids??[])],manual?.before??(map.getLayer('bk-houses')?'bk-houses':this.id));
    this.invalidate();
  };
  /** Drape native layers above SDK areas and routes, in paint order.
   * Pass [] to clear only the manually draped set. */
  drape(ids:string|string[],before?:string) {
    const layers=typeof ids==='string'?[ids]:[...ids];
    this.orderGround({ids:layers,before:layers.length?before:undefined});
    this.draped=layers.length?{ids:layers,before}:undefined;
    return this;
  }
  private drawings(){return this.ground??=new GroundOverlays(this.host(),this.id,this.orderGround,this.buildings);}
  /** Trace longitude/latitude points on streets, below buildings and trees. */
  addPolyline(coordinates:Path,options:PolylineOptions={}):Polyline {
    return this.drawings().polyline(coordinates,options);
  }
  /** Drape a translucent polygon on the map. Open rings close automatically. */
  highlightArea(coordinates:Boundary,options:AreaOptions={}):Area {
    return this.drawings().area(coordinates,options);
  }
  /** Resolve a visible roof or facade at a MapLibre event point or [x,y]. */
  buildingAt(point:Point|{x:number;y:number}):Building|undefined {
    if(this.camera&&this.alpha>.45)
      return building(Array.isArray(point)?point:[point.x,point.y],this.camera,this.labels,this.visible);
  }
  /** Tint one building without changing the source data or covering nearby streets. */
  highlightBuilding(target:BuildingTarget,options:HighlightOptions={}):Highlight {
    if(Array.isArray(target))throw RangeError('Select a landmark ID or a building from buildingAt');
    this.checkTarget(target);
    return this.buildings.select(target,options);
  }
  private checkTarget(target:PopoverTarget){
    const map=this.host();
    if(typeof target==='string'){
      if(!target||this.directory&&!this.directory.cities.some(c=>c.places.some(p=>p.id===target)))
        throw RangeError('Unknown landmark '+target);
    }else if(!Array.isArray(target)){
      if(!target||!target.city||!Number.isFinite(target.height)||!Array.isArray(target.center))
        throw RangeError('Expected a building from buildingAt');
      range(target.center[0],-180,180,'Longitude');range(target.center[1],-85.051129,85.051129,'Latitude');
    }
    return map;
  }
  /** Show one card at a time. Replacing or closing it also releases its tint. */
  popover(target:PopoverTarget,options:PopoverOptions={}):Popover {
    const map=this.checkTarget(target);
    const card=new Card(map.getContainer(),target,options,this.buildings,this.invalidate,()=>{
      if(this.card===card)this.card=undefined;
    });
    this.closePopover();
    return this.card=card;
  }
  closePopover(){this.card?.remove();}
  /** Click or tap to inspect a building, or select empty space to dismiss.
   * The returned function stops this mode and closes its last card. */
  inspectBuildings(options:PopoverOptions|((building:Building)=>PopoverOptions|false)={}){
    const map=this.host();
    this.stopInspect?.();
    let card:Popover|undefined;
    const handler=({point}:{point:{x:number;y:number}})=>{
      const hit=this.buildingAt(point);
      if(!hit)return this.closePopover();
      const style=typeof options==='function'?options(hit):options;
      if(style)card=this.popover(hit,style);
    };
    map.on('click',handler);
    const stop=()=>{
      map.off('click',handler);card?.remove();
      if(this.stopInspect===stop)this.stopInspect=undefined;
    };
    return this.stopInspect=stop;
  }
  /** Keep a normal MapLibre Marker synchronized with terrain and visibility.
   * The returned function removes the adjustment and leaves the pin in place. */
  anchor(marker:Marker,options?:AnchorOptions) {
    this.anchors??=new Anchors(this.host());
    return this.anchors.add(marker,options);
  }
  /** Replace one attached MapLibre marker's artwork with a 3D model.
   * Supply a follower or drive the marker via setLngLat and setRotation.
   * Use the returned binding to change width or restore the original marker. */
  positionMarker(marker:Marker,options:MarkerOptions={}):PositionBinding {
    const {follow,model,kind=follow||model?'navigation':'location',size=kind==='navigation'?31:19,maxWidth=4.4,showHeading=kind==='navigation'}=options;
    if(follow&&kind!=='navigation')throw RangeError('A route follower needs a navigation marker');
    if(!Number.isFinite(maxWidth)||maxWidth<=0)throw RangeError('Maximum road width must be positive');
    if(!Number.isFinite(size)||size<16||size>96)throw RangeError('Marker size must be 16..96 CSS pixels');
    const map=this.host(),el=marker.getElement();
    if(!map.getContainer().contains(el))throw Error('Add the marker to this map first');
    if(model!==undefined&&kind!=='navigation')throw RangeError('A model needs a navigation marker');
    const style:MarkerStyle={kind,size,maxWidth,showHeading,art:navigationMesh(model??'arrow')};
    this.pointer?.remove();
    const binding={occlude:kind==='navigation'};
    // The host rewrites opacity as it tracks the globe's far side. Leave
    // that signal intact and suppress only the marker's original artwork.
    const unanchor=this.anchor(marker,binding),filter=el.style.filter;
    el.style.filter='opacity(0)';
    const move=()=>{
      if(follow)marker.setLngLat(follow.route.pointAt(follow.position)).setRotation(follow.route.bearingAt(follow.position));
    };
    const remove=()=>{
      if(this.pointer?.remove!==remove)return;
      follow?.removeEventListener('progress',move);
      follow?.removeEventListener('destroy',remove);
      this.pointer.model?.destroy();
      this.pointer=undefined;
      unanchor();el.style.filter=filter;
      this.refreshWater();
      this.map?.triggerRepaint();
    };
    const pointer:NonNullable<typeof this.pointer>={marker,binding,style,remove,follow,limit:maxWidth};
    this.water?.stop();
    this.pointer=pointer;
    follow?.addEventListener('progress',move);
    follow?.addEventListener('destroy',remove);
    move();
    map.triggerRepaint();
    return {remove,update:({maxWidth=pointer.limit,showHeading=style.showHeading,model})=>{
      if(this.pointer!==pointer||model===undefined&&maxWidth===pointer.limit&&showHeading===style.showHeading)return;
      if(!Number.isFinite(maxWidth)||maxWidth<=0)throw RangeError('Maximum road width must be positive');
      if(model!==undefined){
        if(kind!=='navigation')throw RangeError('A model needs a navigation marker');
        style.art=navigationMesh(model);
        pointer.model?.destroy();
        pointer.model=undefined;
      }
      pointer.limit=maxWidth;
      style.showHeading=showHeading;
      this.map?.triggerRepaint();
    }};
  }
  /** Resolve an elevated zoom anchor once, from the currently visible model. */
  zoomAnchor(point:Point) {
    if(this.camera&&this.alpha>.9)return zoomAnchor(point,this.camera,this.visible);
  }
  landmarkAt(point:Point) {
    if(this.camera&&this.alpha>.45)return pick(point,this.camera,this.labels,this.visible);
  }
  /** Projection adjusted for local terrain and building height. */
  project(ll:LngLat,altitude=0):Point {
    const c=this.camera,datum=c?.framing?.datum;
    if(datum!==undefined)altitude+=(this.host().queryTerrainElevation(ll)??datum)-datum-groundAt(c!.city.relief,...toLocal(c!.city,ll));
    if(c)return c.project(...toLocal(c.city,ll),altitude);
    const {x,y}=this.host().project(ll);return [x,y];
  }
  /** Resolves after the last local detail upload and final-quality render.
   * The host map's idle event is still authoritative for its other layers. */
  whenIdle():Promise<Stats> {
    this.host();
    if(this.asleep)return Promise.resolve(this.getStats());
    return new Promise((resolve,reject)=>this.waiters.add({resolve,reject}));
  }
  // Only an opaque, topmost city can present its cached colour alone.
  // Leave the canvas to MapLibre for routes, markers and mixed coverage.
  private refreshWater=()=>{
    const {map,camera:c,water}=this;
    if(!water)return;
    if(!map||!c||!this.asleep||!this.full||this.alpha!==1||this.pointer||this.surface?.result||
       map.getLayersOrder().at(-1)!==this.id||map.getLayoutProperty(this.id,'visibility')==='none'){
      water.stop();
      return;
    }
    water.show(c,this.visible,this.options.quality==='low'||compactView('auto',c.width,c.height));
  };
  private settle=()=>{
    if(this.asleep||this.labels.fading||this.pointer?.widening||this.dirty||this.request||this.data||this.next||this.again||this.stream?.pending||
      (!this.full&&this.worldGround==='loading')||
      (this.device&&!this.kit&&!this.broken)||
      this.map?.isMoving()||(!this.directory&&!this.errors))return;
    this.asleep=true;
    this.refreshWater();
    const stats=this.getStats();
    for(const w of this.waiters)w.resolve(stats);
    this.waiters.clear();
    this.dispatchEvent(new CustomEvent('idle',{detail:stats}));
  }
  prerender(gl:GL,args?:unknown) {
    const host=webgpu(args);
    const frames=this.frames,prior=this.camera;
    const streetsReady=this.stream&&!this.stream.groundOnly&&!this.stream.refining;
    this.prepare(gl,host);
    this.steer(gl,host);
    const {camera:c,pointer}=this;
    if(c&&this.showLabels&&this.alpha>.75){
      const ll=pointer?.marker.getLngLat().wrap().toArray();
      const moved=this.labels.reserve(ll&&c.project(...toLocal(c.city,ll)),pointer?.style.size);
      // In overview the marker moves across an otherwise static map.
      if(moved||this.frames!==frames){
        // Once the streets are in place, follow their names between searches
        // as during a gesture. Still lay out a new view and the final batch in full.
        const loading=streetsReady&&c===prior&&!!this.stream?.pending;
        this.labels.draw(c,this.visible,this.night,this.alpha,this.settle,this.moving||loading||moved&&this.frames===frames);
      }
    }
    this.surface?.prepare(!!(this.camera&&this.alpha&&this.renderer?.sceneDepth),this.full,host,this.gpu?.Capture);
  }
  /** Draw the position model for this frame, on either graphics API. */
  private steer(gl:GL,host?:HostFrame) {
    const {pointer,map}=this;
    if(!pointer||!map)return;
    const {marker}=pointer;
    if(!marker.getElement().isConnected){pointer.remove();return;}
    if(host&&!this.gpu)return;
    const point=marker.getLngLat(),ll=point.wrap().toArray();
    const {x,y}=map.project(point),canvas=map.getCanvas();
    const scene=this.camera&&this.renderer&&this.inside(ll)?
      {camera:this.camera,renderer:this.renderer}:undefined;
    const {style,limit,follow}=pointer;
    pointer.widening=false;
    style.maxWidth=!this.directory||this.request?Math.min(4.4,limit):limit;
    if(scene?.camera.city.pavement&&style.kind==='navigation'){
      const city=scene.camera.city,[east,north]=toLocal(city,ll);
      style.maxWidth=this.streets.width(this.visible,east,north,marker.getRotation(),limit);
      if(follow)style.maxWidth=Math.min(style.maxWidth,
        this.streets.alongRoute(this.visible,city,follow.route,follow.position,limit));
      const room=this.streets.arrival(this.visible,east,north,style.maxWidth,performance.now());
      if(room<style.maxWidth&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
        style.maxWidth=room;
        pointer.widening=true;
        this.asleep=false;
        // Repaint the marker alone. The city and its depth stay valid.
        map.triggerRepaint();
      }
    }
    if(!host)begin(gl);
    try {
      pointer.model??=host?new this.gpu!.Pointer(host,pointer.style):new Pointer(gl,pointer.style);
      if(host)(pointer.model as WebGPUPointer).host=host;
      pointer.model.prepare(canvas.clientWidth,canvas.clientHeight,{
        ll,pixel:[x,y],heading:marker.getRotation(),pitch:map.getPitch(),
        bearing:map.getBearing(),mpp:metresPerPixel(ll[1],map.getZoom()),night:scene?this.night:+(this.theme==='night')
      },scene);
      pointer.binding.occlude=pointer.model.onRoad;
    }finally{if(!host)end(gl);}
  }
  private prepare(gl:GL,host?:HostFrame){
    if(!this.dirty||!this.map||!this.directory)return;
    if(this.broken){this.dirty=false;this.release();this.cover(false);return;}
    const map=this.map,moving=map.isMoving();
    this.dirty=false;
    if(this.changed) {
      const choice=selections.get(this);
      const {region,near,wanted,full,preferred}=sceneFor(map,this.directory.cities,choice);
      // A flight may start a long way from the chosen building.
      if(choice&&!moving&&!preferred)selections.delete(this);
      const stay=near.some(n=>n.seen&&this.sites.some(site=>site.region===n.region));
      if(region!==this.region&&!stay)this.enter(region);
      if(wanted.length)this.meet(wanted);
      this.cover(full&&!!(this.request||this.stream||this.data));
    }
    if(!this.data&&!this.stream){this.warm(gl,map,host);return;}
    // The files of the city can arrive before its shaders are compiled.
    if(host&&!this.kit)return;
    if(!host)begin(gl);
    try {
      this.paint(gl,map,moving,host);
    } catch(error) {
      // A renderer whose shaders failed must not serve the next attempt.
      this.release();this.renderer?.destroy();this.renderer=undefined;
      this.cover(false);this.report(error as Error);
    } finally {
      if(!host)end(gl);
    }
  }
  /** Look for more lots after a pause, also when the camera is still. */
  private later(wait:number) {
    clearTimeout(this.again);
    this.again=window.setTimeout(()=>{this.again=undefined;this.move();},wait);
  }
  private drop() {
    this.next?.request.abort();this.next?.stream?.destroy();this.next=undefined;
  }
  private elevation(region:Region) {
    return lotGround(this.host(),region,region.origin);
  }
  /** Bring the lots around the view into one scene, with one camera and one
   * depth buffer. So they hide each other and share labels and selection. */
  private meet(near:Region[]) {
    const {map,region,sites}=this;
    if(!map||!region||!this.stream||this.request||this.data)return;
    if(sites.length>1&&near[0]!==this.focus&&!map.isMoving()){
      this.focus=near[0];
      this.dispatchEvent(new Event('region'));
    }
    const size=region.coverage.width;
    const wanted=near.filter(r=>!this.lone.has(r)&&r.coverage.width===size).slice(0,crowd);
    const have=this.next?.regions??this.lots;
    let fits=wanted.every(r=>have.includes(r));
    // The ground of the world can arrive or refine after the scene.
    if(fits&&!this.next&&sites.length>1&&!map.isMoving()){
      const base=(this.elevation(region)??0)-sites[0].level;
      fits=!sites.some(s=>Math.abs((this.elevation(s.region)??base+s.level)-base-s.level)>.15);
    }
    if(fits)return;
    const wait=this.looked+300-performance.now();
    if(wait>0){this.later(wait);return;}
    this.looked=performance.now();
    this.drop();
    // Keep the frame while it is near, so that nothing else has to change.
    const regions=wanted.includes(region)?[region,...wanted.filter(r=>r!==region)]:wanted;
    const next=this.next={regions,request:new AbortController()} as NonNullable<typeof this.next>;
    void Promise.all(regions.map(async r=>{
      let load=this.manifests.get(r);
      if(!load){
        const root=(r.tiles?rootURL(r.tiles):this.root)+r.id+'/';
        load=fetch(root+'city.json').then(async response=>{
          if(!response.ok)throw Error(root+'city.json returned HTTP '+response.status);
          return {root,city:await response.json()};
        }).catch(error=>{
          // The others can do without it. Ask again when back online.
          this.lone.add(r);this.manifests.delete(r);
          this.report(error);
          return undefined;
        });
        this.manifests.set(r,load);
      }
      const found=await load;
      return found?[{region:r,level:0,...found}]:[];
    })).then(found=>{
      if(next.request.signal.aborted)return;
      const members=found.flat();
      if(!members.length||members.every(m=>this.lots.includes(m.region))&&members.length===sites.length&&sites.length===1)this.next=undefined;
      else next.members=members;
      this.invalidate();
    });
  }
  /** Fill the next scene while this one stays on screen. */
  private advance(map:Host,moving:boolean) {
    const {next}=this;
    if(!next?.members)return;
    if(!next.stream){
      const heights=next.members.map(m=>this.elevation(m.region)),first=heights.find(h=>h!==undefined)??0;
      const lowest=Math.min(...heights.map(h=>h??first));
      next.members.forEach((m,i)=>{m.level=(heights[i]??first)-lowest;});
      next.stream=new Stream(this.renderer!,gather(next.members),'',this.invalidate,this.report,this.options.workerURL);
    }
    const {stream,members}=next,{city}=stream;
    const c=camera(map,city,this.getView(),this.datum(city,members[0]));
    c.sunAltitude=this.options.sun?.[1]??51;
    stream.update(c,moving);
    stream.draw();
    if(stream.pending||stream.groundOnly)return;
    this.stream!.destroy();
    this.stream=stream;this.next=undefined;
    this.region=members[0].region;
    this.arrange(members.map(({region,level})=>({region,level,
      among:!!this.sites.find(s=>s.region===region)?.among})));
    // Land color belongs to the bounds of a single region.
    this.landRequest?.abort();
    stream.cover(async()=>undefined);
    this.changed=true;
    this.dispatchEvent(new Event('region'));
  }
  /** Host elevation at the zero of the scene. */
  private datum(city:Loaded['city'],frame:{region:Region;level:number}) {
    const position=standaloneLot(frame.region)?city.landmarks[0]?.position:undefined;
    const ground=position&&lotGround(this.host(),frame.region,toGeo(city,[position[0],position[1]]));
    return ground===undefined?undefined:ground-frame.level;
  }
  private warmed?:AbortController;
  /** Compile WebGL shaders while the city's own files are on the way. */
  private warm(gl:GL,map:Host,host?:HostFrame) {
    if(host||this.pass||!this.request||!this.region||this.warmed===this.request)return;
    this.warmed=this.request;
    begin(gl);
    // A failure surfaces with the first frame that needs the renderer.
    try{this.setup(gl,map,this.region);}catch{}finally{end(gl);}
  }
  /** The renderer and compositor for the graphics API of the host. */
  private setup(gl:GL,map:Host,region:Region) {
    const quality=this.options.quality??'auto',{gpu,kit}=this;
    if(gpu&&kit){
      this.renderer??=new gpu.Renderer(kit,quality,this.options.detailFade);
      this.pass=new gpu.Composite(kit.device,region);
    }else{
      this.renderer??=new Renderer(map.getCanvas(),quality,gl,this.options.detailFade);
      this.pass=new Composite(gl,region);
    }
    return this.renderer;
  }
  private paint(gl:GL,map:Host,moving:boolean,host?:HostFrame) {
    if(this.data) {
      const {city,root,overview,bytes,from,late,request,cover}=this.data;
      this.data=undefined;
      const renderer=this.pass&&this.renderer||this.setup(gl,map,this.region!);
      if(renderer instanceof Renderer)renderer.check();
      if(this.pass instanceof Composite)this.pass.check();
      this.stream=new Stream(renderer,city,root,this.invalidate,this.report,this.options.workerURL,overview);
      if(this.sites.length)this.later(0);
      // A preview has already started its download. On a wider view,
      // let the street map and elevations use the connection first.
      if(this.landRoot){
        const canvas=map.getCanvas();
        const small=compactView(this.options.quality??'auto',canvas.clientWidth,canvas.clientHeight);
        this.stream.cover(cover??cityCover(this.landRoot,this.region!,small,(this.landRequest=new AbortController()).signal));
      }
      this.stream.terrainBytes=bytes;
      if(from)this.stream.inherit(from,late,request);
      this.dispatchEvent(new Event('region'));
    }
    if(host)(this.renderer as WebGPURenderer).host=(this.pass as WebGPUComposite).host=host;
    this.advance(map,moving);
    if(!this.placed){this.pass!.place(this.sites);this.placed=true;}
    const s=this.stream!;
    if(this.changed||!this.camera||this.moving!==moving){
      this.changed=false;
      const datum=this.region&&this.datum(s.city,{region:this.region,level:this.sites[0]?.level??0});
      this.camera=camera(map,s.city,this.getView(),datum);
      this.camera.sunAltitude=this.options.sun?.[1]??51;
      s.update(this.camera,moving,this.destination?camera(map,s.city,this.destination,datum):undefined);
    }
    const c=this.camera;
    const batches=this.visible=s.draw(this.streets.capture);
    const walls=!s.groundOnly&&this.surveyWalls.draw(this.renderer!,s.city);
    const scene=this.elevated.size||walls?batches.slice():batches;
    if(walls)scene.push(walls);
    for(const route of this.elevated)route.draw(this.renderer!,s.city,scene);
    const wait=!this.full&&!this.alpha&&this.worldGround&&(this.worldGround==='loading'||s.groundOnly||s.refining);
    if(wait||!s.groundTiles&&!s.overview){this.alpha=0;this.labels.clear();return;}
    const light=this.lighting;
    if(light) {
      const t=clamp((performance.now()-light.start)/light.duration,0,1);
      this.night=mix(light.from,light.to,ease(t));
      if(t<1)this.invalidate();else this.lighting=undefined;
    }
    this.moving=moving;
    const {width:w,height:h}=map.getCanvas();
    const scale=sceneScale(this.options.quality??'auto',c.width,c.height,w/c.width)*c.width/w;
    const output=this.pass!.target(Math.max(1,Math.round(w*scale)),Math.max(1,Math.round(h*scale)));
    this.scale=output.w/c.width;
    const paintRevision=this.buildings.apply(s,batches);
    const landCover=s.takeLand();
    let result;
    try{
      result=this.renderer!.render({camera:c,batches:scene,output,paintRevision,landCover,lots:this.sites.length>0,groundOnly:s.groundOnly,night:this.night,
        time:this.time,ambientTime:this.ambient.sample(c,batches,map.isZooming()),aperture:0,focus:1,sun:this.options.sun});
    }finally{landCover?.close();}
    if(this.renderer!.refining)this.invalidate();
    this.triangles=result.triangles+1;this.calls=result.drawCalls+1;
    this.frames++;
    // On a mixed view the street map is the previous image. Ease the
    // survey over it just as the renderer blends successive detail tiles.
    const alpha=ease(clamp((c.view.zoom-9.85)/1.75,0,1));
    if(!this.alpha&&!this.full&&this.worldGround==='ready'&&!moving&&
        !matchMedia('(prefers-reduced-motion: reduce)').matches)this.reveal??=performance.now();
    this.alpha=alpha;
    if(this.reveal!==undefined){
      const duration=clamp(this.options.detailFade??(this.options.quality==='high'?0:190),0,1000);
      const t=duration&&!moving?(performance.now()-this.reveal)/duration:1;
      if(t<1){this.alpha*=ease(t);this.invalidate();}
      else this.reveal=undefined;
    }
    if(this.showLabels&&this.alpha>.75) {
      const ratio=Math.min(2,Math.max(w/c.width,window.devicePixelRatio||1));
      const labelWidth=Math.round(c.width*ratio),labelHeight=Math.round(c.height*ratio);
      if(this.overlay.width!==labelWidth)this.overlay.width=labelWidth;
      if(this.overlay.height!==labelHeight)this.overlay.height=labelHeight;
    } else this.labels.clear();
  }
  private inside=(p:LngLat)=>this.alpha>.55&&(this.sites.length?this.lots:this.region?[this.region]:[]).some(r=>sample(r,...local(r,p))>95);
  // MapLibre measures depth in pixels from the camera. It reserves 14 steps
  // of 1/65536 at the far end for each layer, so flat layers stay behind.
  private hostDepth(c:Camera,args?:{nearZ:number;farZ:number}):HostDepth|undefined {
    const {map}=this;
    if(!map||!args||!(this.worldInfill&&this.surveyInfill)&&!this.sites.some(s=>s.among))return;
    const {nearZ:n,farZ:f}=args,k=(1-(map.getLayersOrder().length+2)*14/65536)*f/(f-n);
    return [k,k*n*c.distance/c.focal];
  }
  render(_gl:GL,args?:{nearZ:number;farZ:number}) {
    if(this.alpha&&this.pass&&this.camera)this.pass.draw(this.camera,this.alpha,
      this.surface?.result,this.renderer?.sceneDepth,this.hostDepth(this.camera,args));
    this.anchors?.draw(this.camera,this.visible,this.inside);
    this.card?.draw(this.alpha>.45?this.camera:undefined,this.visible,this.night>.5);
    const pointer=this.pointer;
    const el=pointer?.marker.getElement();
    if(el&&el.style.visibility!=='hidden'&&!el.classList.contains('maplibregl-marker-covered'))pointer?.model?.draw();
    this.settle();
  }
}
