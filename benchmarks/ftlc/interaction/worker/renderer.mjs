import {surface} from './surface.mjs';
import {measure} from './measure.mjs';
function fail(error){postMessage({fatal:String(error?.stack||error)})}
self.addEventListener('error',e=>fail(e.error||e.message));
self.addEventListener('unhandledrejection',e=>fail(e.reason));
let motion;
let map,port,size,measurements,settings,shift,selection;
const nested=[];
function info(){
  const layer=map.tiltshift;
  return {view:layer.getView(),moving:map.isMoving(),city:layer.city,stats:layer.getStats(),
    streets:map.getGlobalState()['bk-streets'],planet:!!map.getSource('bk-planet')};
}
function details(){
  const layer=map.tiltshift;
  const result={regions:layer.regions.map(r=>r.id),credit:layer.landCoverAttribution,
    attributions:Object.values(map.style.tileManagers).filter(x=>x.used||x.usedForTerrain)
      .map(x=>x.getSource().attribution).filter(Boolean)};
  if(selection){
    const region=settings.catalog.cities.find(r=>r.id===selection.city);
    const place=region?.places.find(p=>p.id===selection.id);
    if(place){
      const aim=layer.viewFor(place.id,region.id);
      result.point={aim,base:map.project(place.center),pixel:layer.project(aim.center,aim.altitude)};
    }
  }
  return result;
}
async function boot(data){
  if(data.cppMatcher){
    const {createMatcher}=await import('./matcher/matcher.mjs');
    const response=await fetch(new URL('./matcher/match.wasm',import.meta.url));
    if(!response.ok)throw Error('Rebuild with FTLC_MATCHER=1');
    self.__roofTrial={match:await createMatcher(await response.arrayBuffer())};
  }
  const {canvas,labels,options,origin}=data;
  shift=origin-performance.timeOrigin;
  size=data.size;
  port=surface(canvas,size,labels);
  const NativeWorker=self.Worker;
  self.Worker=class extends NativeWorker {
    constructor(url,opts){super(url,opts);nested.push(String(url).startsWith('blob:')?'blob':new URL(url,location).pathname)}
  };
  await import('../trial.js');
  await import('../instant/instant.js');
  const {createMap}=await import('../instant/map.js');
  settings=options;
  if(options.place)selection={id:options.place,city:options.city};
  map=await createMap({...options,container:port.root,trackResize:false});
  if(map.tiltshift.backend!=='webgpu'||typeof self.requestAnimationFrame!=='function'||!self.__tiltshiftTrial.modules.painting){
    throw Error('WebGPU, FTLC and worker animation frames are required');
  }
  if(!port.claimed())throw Error('Renderer did not attach to transferred canvas');
  if(data.fast){
    const pacing=await import('./pacing.mjs');
    motion=pacing.motion(map,await pacing.pacing(),event=>port.dispatch(map,event));
  }
  const layer=map.tiltshift;
  map.on('error',e=>postMessage({warning:e.error?.message}));
  for(const kind of ['movestart','moveend','rotate','resize','drag','click','dblclick']){
    map.on(kind,e=>postMessage({kind,state:info(),details:kind==='moveend'?details():undefined,
      original:!!e.originalEvent,point:e.point,landmark:kind==='click'?layer.landmarkAt([e.point.x,e.point.y])?.id:undefined}));
  }
  let last=-Infinity;
  map.on('render',()=>{
    const t=performance.now();
    if(t-last>=75){last=t;postMessage({kind:'render',state:info()})}
  });
  layer.addEventListener('region',()=>postMessage({region:true,state:info(),details:details()}));
  layer.addEventListener('error',e=>postMessage({warning:String(e.detail)}));
  postMessage({ready:true,backend:layer.backend,state:info(),details:details(),id:layer.id,
    locale:map._locale,modules:Object.keys(self.__tiltshiftTrial.modules)});
}
async function command(data){
  if(data.canvas)return boot(data);
  if(data.size){motion?.reset();Object.assign(size,data.size);self.devicePixelRatio=size.dpr;map.resize();return}
  if(data.input){
    data.input.timeStamp+=shift;
    if(motion)motion.input(data.input);
    else port.dispatch(map,data.input);
    return;
  }
  const {method,args=[],id}=data;
  const layer=map.tiltshift;
  let result;
  switch(method){
  case 'catalog':
    for(const region of args[0]){
      const known=settings.catalog.cities.find(r=>r.id===region.id);
      if(known)Object.assign(known,region);
      else settings.catalog.cities.push(region);
    }
    break;
  case 'project':result=map.project(...args);break;
  case 'viewFor':case 'buildingAt':case 'landmarkAt':result=layer[method](...args);break;
  case 'show':
    selection={id:args[0],city:args[1]?.city};
    layer.show(...args);break;
  case 'setLabelOptions':
    if(!args[0].destination)selection=undefined;
    layer.setLabelOptions(...args);break;
  case 'setTime':case 'setTheme':layer[method](...args);break;
  case 'jumpTo':case 'flyTo':case 'zoomTo':case 'resetNorth':case 'stop':case 'triggerRepaint':
    if(method!=='triggerRepaint')motion?.reset();
    map[method](...args);break;
  case 'whenIdle':await layer.whenIdle();break;
  case 'start':
    measurements??=measure(map,performance.timeOrigin+shift);
    measurements.start();break;
  case 'finish':result={...measurements.finish(),nested};break;
  case 'remove':map.remove();self.close();return;
  default:throw Error('Unknown rendering operation '+method);
  }
  if(id)postMessage({id,result,state:info()});
}
self.onmessage=({data})=>command(data).catch(fail);
