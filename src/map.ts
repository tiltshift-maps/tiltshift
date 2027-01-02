/// <reference types="geojson" preserve="true" />
// The host's declarations use the GeoJSON namespace even when an app
// opts out of automatic ambient types. The standalone scene stays separate.
import {Map as HostMap,LngLat as Position,type GeoJSONSource,type Map as LibreMap,type MapOptions} from 'maplibre-gl';
import {bindTerrain,type WorldTerrain} from './world-terrain';
import {plots} from './plots';
import {standaloneLot} from './lot';
import {TiltshiftLayer,type LayerOptions} from './layer';
import {compactView} from './quality';
import {coverRoot,coverCredit,dataCredit} from './cover';
import {fitStreet} from './camera';
import {selections} from './camera/selection';
import {bindRotation} from './camera/rotate';
import {bindCamera} from './camera/host';
import {profile} from './camera/perspective';
import {loadCatalog,type Handover} from './catalog';
import {opening} from './opening';
import {orbitLayer} from './gl/orbit';
import {patient,wantsGPU,type Backend} from './backend';
import {bindWorld,OPENFREEMAP,worldStyle,type WorldSource} from './world';

export {lotRegion,type Lot} from './lot';
export {TiltshiftLayer,type LayerOptions,worldStyle,OPENFREEMAP,loadCatalog};
export type {PositionBinding,MarkerOptions as PositionMarkerOptions} from './layer';
export type {NavigationModel,NavigationPart,NavigationOBJ} from './gl/pointer/vehicle';
export type {PolylineOptions,Polyline,AreaOptions,Area,Path,Boundary} from './overlays/ground';
export type {Building,BuildingTarget,HighlightOptions,Highlight} from './overlays/buildings';
export type {Popover,PopoverOptions,PopoverTarget} from './overlays/popover';
export type {WorldSource};
export {RouteCamera,type RouteFrame,type FollowFrame} from './camera/route';
export {RouteFollower,type FollowOptions,type FollowMode} from './camera/follower';
export type {AnchorOptions} from './anchors';
export type {RouteFix} from './camera/motion';
export type {Catalog,Region,Place} from './catalog';
export type {LabelArea,LabelCategory,LabelNavigation,LabelOptions,LabelPoint,Landmark,View,Theme,Stats,LngLat,Point,Quality,Sun} from './types';

export interface Options extends MapOptions, LayerOptions {
  /** A preferred start city. Pan, zoom or fly anywhere after initialization. */
  city?:string;
  place?:string;
  /** A TileJSON URL or OpenMapTiles-compatible vector source. Supply style
   * instead for a different schema, a raster basemap or an existing product. */
  world?:WorldSource;
  /** Elevation tiles on the default style, everywhere or only for US views. */
  worldTerrain?:WorldTerrain;
  /** Optional ID of the first host layer above the city. */
  beforeId?:string;
  /** 'auto' uses WebGPU on desktops and WebGL 2 on phones and tablets, with a
   * `style` of your own or with `canvasContextAttributes`. WebGPU needs a
   * MapLibre build with that backend, see docs/webgpu.md. WebGL 2
   * takes over without one, without a suitable GPU, and when the device is
   * lost. Read `map.tiltshift.backend` for the outcome. */
  renderer?:Backend;
  /** Frame touch, wheel and control zooms by ground span. Enabled unless
   * the caller supplies transformCameraUpdate or requests a fixed angle. */
  adaptivePitch?:boolean;
}

/** The part of the MapLibre fork that upstream does not have yet. It hangs
 * on the class because bundlers reject a name the npm package lacks. */
type DeviceSource={requestWebGPUDevice?:(features?:GPUFeatureName[])=>Promise<GPUDevice|null>};
export type Map=LibreMap&{readonly tiltshift:TiltshiftLayer};

// The host fetches and indexes GeoJSON even when all its layers are hidden.
// Natural Earth only draws below z6.5. Leave five zoom levels of lead time
// on a trip out of a city. Keep world openings and caller styles unchanged.
function laterEarth(style:ReturnType<typeof worldStyle>){
  const spec=style.sources['bk-earth'];
  if(spec?.type!=='geojson'||typeof spec.data!=='string')return;
  const url=spec.data;
  spec.data={type:'FeatureCollection',features:[]};
  let source:GeoJSONSource|undefined;
  return (map:LibreMap)=>{
    // Restoring a graphics context replaces the style's sources. Rebind
    // to the new instance without registering another zoom listener.
    const first=!source;
    source=map.getSource<GeoJSONSource>('bk-earth');
    if(!first||!source)return;
    const load=()=>{
      if(map.getZoom()>12)return;
      map.off('zoom',load);
      if(source&&source===map.getSource('bk-earth'))void source.setData(url);
    };
    map.on('zoom',load);
    map.once('remove',()=>map.off('zoom',load));
    load();
  };
}

/** Resolve when callers can safely add regular MapLibre sources and layers. */
export async function createMap(options:Options):Promise<Map>;
/** @internal A preview in the same container steps aside for the constructor
 * and hands over the data of its city. */
export async function createMap(options:Options,preview?:Handover&{around<T>(make:()=>T):T;quiet():Promise<void>}):Promise<Map>;
export async function createMap(options:Options,preview?:Handover&{around<T>(make:()=>T):T;quiet():Promise<void>}):Promise<Map>{
  const {tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,labelOptions,theme='day',catalog,id,onError,
    world=OPENFREEMAP,worldTerrain,landCover,city,place,beforeId,style,renderer,adaptivePitch=true,...host}=options;
  const directory=await (catalog??loadCatalog(tiles));
  const el=typeof options.container==='string'?document.getElementById(options.container):options.container;
  if(!el)throw Error('Map container not found');
  const {region,view:preset}=opening(directory,city,place,!!host.center,el);
  const view=preset&&[host.zoom,host.pitch,host.bearing,host.elevation].every(v=>v===undefined)?
    fitStreet(preset,host.maxZoom??undefined):preset;
  const {altitude=0,...start}=view??{center:[0,20] as [number,number],zoom:1.2,altitude:0};
  if(adaptivePitch&&!host.transformCameraUpdate&&!style&&!view&&host.pitch===undefined&&
      host.zoom!==undefined&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    const latitude=Position.convert(host.center??start.center).lat;
    host.pitch=profile({width:el.clientWidth,height:el.clientHeight},latitude)(host.zoom);
  }
  const stock=style?undefined:worldStyle(tiles,theme);
  const settings:MapOptions&{webgpuDevice?:GPUDevice|null}={
    maxPitch:70,maxZoom:21.5,centerClampedToGround:false,
    // A diagonal drag should not reverse its yaw as it crosses the horizon.
    dragRotate:host.aroundCenter===undefined?{around:'center',movement:'linear'}:true,
    pixelRatio:Math.min(devicePixelRatio||1,compactView(quality??'auto',el.clientWidth,el.clientHeight)?1.5:2),
    canvasContextAttributes:{powerPreference:'high-performance'},
    ...start,elevation:altitude,...host,style:style??stock
  };
  const relief=(worldTerrain==='us'||worldTerrain==='global')&&!style&&world!==false;
  const apart=style?undefined:plots(()=>directory.cities,host.transformRequest,relief);
  if(apart)settings.transformRequest=apart.route;
  const earth=stock&&!settings.bounds&&!settings.hash&&(settings.zoom??0)>12?laterEarth(stock):undefined;
  const cover=coverRoot(landCover);
  if(settings.attributionControl!==false){
    const custom=settings.attributionControl?.customAttribution??'<a href="https://maplibre.org/" target="_blank">MapLibre</a>';
    settings.attributionControl={...settings.attributionControl,
      customAttribution:[...(typeof custom==='string'?[custom]:custom),dataCredit,...(cover?[coverCredit(cover)]:[])]};
  }
  const plain=!style&&!host.canvasContextAttributes;
  const device=wantsGPU(renderer,plain)?await patient((HostMap as DeviceSource).requestWebGPUDevice?.()):undefined;
  settings.webgpuDevice=device;
  // Somebody may have started to drag while the GPU answered.
  if(device!==undefined)await preview?.quiet();
  const make=()=>new HostMap(settings);
  let map:Map;
  try{map=(preview?preview.around(make):make()) as Map;}
  catch(error){device?.destroy();throw error;}
  // The map draws with this device but does not own it.
  if(device)map.once('remove',()=>device.destroy());
  if(apart)map.once('remove',apart.remove);
  const layer=new TiltshiftLayer({tiles,workerURL,quality,detailFade,sun,terrain,streetDetail,labels,labelOptions,theme,
    id,catalog:directory,onError,landCover:cover});
  layer.preview=preview;
  if(region&&(place||standaloneLot(region))){
    const target=preview?opening(directory,city,place,false,el).view:view;
    if(target)selections.set(layer,{region,center:target.center});
  }
  Object.defineProperty(map,'tiltshift',{value:layer});
  // Without its shaders the city goes back to WebGL, as after a lost device.
  if(device)layer.addEventListener('gpuerror',e=>{
    e.preventDefault();
    console.warn('Tiltshift continues with WebGL 2.',(e as CustomEvent).detail);
    device.destroy();
  });
  const lens=()=>{
    const h=Math.max(1,el.clientHeight),w=el.clientWidth;
    const fov=2*Math.atan(h/(2*Math.max(1.58*h,.82*w)))*180/Math.PI;
    if(Math.abs(map.getVerticalFieldOfView()-fov)>.001)map.setVerticalFieldOfView(fov);
  };
  lens();map.on('resize',lens);
  // A context restoration recreates the host style. Reinsert the custom
  // layer at the same level, without losing user layers above it.
  const install=()=>{
    if(!style&&!map.getLayer('bk-atmosphere'))map.addLayer(orbitLayer(map),'bk-countries');
    if(!map.getLayer(layer.id))map.addLayer(layer,beforeId);
    earth?.(map);
  };
  await new Promise<void>((resolve,reject)=>{
    const error=(e:{error:unknown})=>{cleanup();map.remove();reject(e.error);};
    const cleanup=()=>{map.off('error',error);map.off('style.load',loaded);};
    const loaded=()=>{cleanup();resolve();};
    if(map.isStyleLoaded()){resolve();return;}
    map.on('error',error);map.on('style.load',loaded);
  });
  install();
  if(relief)bindTerrain(map,directory.cities,worldTerrain!);
  bindRotation(map,host);
  if(adaptivePitch&&!host.transformCameraUpdate)bindCamera(map,layer,host);
  // Restoration starts an asynchronous style rebuild. The native route
  // layers and insertion points become available on its next style.load. The
  // event also reports the move to WebGL after the loss of a GPU device.
  map.on('webglcontextrestored',()=>{map.once('style.load',install);});
  if(!style){
    const sync=bindWorld(map,layer,world,labels,tiles,cover);
    map.once('render',sync);
  }
  return map;
}
