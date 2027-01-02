import {Evented,Event as MapEvent,LngLat} from '../maplibre-webgpu/maplibre-gl.mjs';

// Only the explorer UI lives here. Camera, placement and all drawing run in renderer.mjs.
export async function open(options){
  const el=document.getElementById(options.container);
  if(!el)throw Error('Missing map container');
  if(!options.container||typeof options.container!=='string')throw Error('Worker trial needs an explorer container');
  const node=document.createElement('canvas');
  node.style.cssText='width:100%;height:100%;touch-action:none;display:block';
  node.tabIndex=0;
  node.setAttribute('aria-label','Map');
  const label=node.cloneNode();
  label.className='tiltshift-labels';
  label.tabIndex=-1;label.setAttribute('aria-hidden','true');
  label.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';

  const labels=label.transferControlToOffscreen();
  const canvas=node.transferControlToOffscreen();
  const worker=new Worker(new URL('./renderer.mjs',import.meta.url),{type:'module',name:'Tiltshift renderer'});
  el.append(node,label);
  const dimensions=()=>({width:el.clientWidth,height:el.clientHeight,dpr:devicePixelRatio,
    fine:matchMedia('(hover:hover) and (pointer:fine)').matches});
  const {onFirstView,terrainWindows,...settings}=options;
  const available=city=>options.catalog.cities.filter(r=>r.id===city);
  const map=new Evented(), layer=new EventTarget(), abort=new AbortController(),pending=new Map();
  let closed=false,opened=false,next=0,state,details,landmark,observer;
  const send=(method,...args)=>{if(!closed)worker.postMessage({method,args})};
  const call=(method,...args)=>new Promise((resolve,reject)=>{
    if(closed)return reject(Error('Map removed'));
    const id=++next;
    worker.postMessage({id,method,args});
    pending.set(id,{resolve,reject});
  });
  const dispose=(error=Error('Map removed'))=>{
    if(closed)return;
    closed=true;
    abort.abort();observer?.disconnect();worker.terminate();node.remove();label.remove();
    for(const item of pending.values())item.reject(error);
    pending.clear();
  };
  const ready=new Promise((resolve,reject)=>{
    const fatal=error=>{
      if(closed)return;
      dispose(error);
      if(!opened)return reject(error);
      console.error(error);
      // Recover once on fresh canvases. The standard renderer never opens this worker.
      const url=new URL(location.href);
      url.searchParams.set('mainThread','1');
      const {center,zoom,pitch,bearing,altitude=0}=state.view;
      url.searchParams.set('view',[...center,zoom,pitch,bearing,altitude].join(','));
      location.replace(url);
    };
    worker.onerror=e=>{e.preventDefault();fatal(Error(e.message||'Renderer failed'))};
    worker.onmessageerror=()=>fatal(Error('Unreadable renderer response'));
    worker.onmessage=({data})=>{
      if(closed)return;
      if(data.fatal)return fatal(Error(data.fatal));
      if(data.warning){console.warn(data.warning);return}
      if(data.state)state=data.state;
      if(data.details){
        details=data.details;
        map.style={tileManagers:details.attributions.map(attribution=>({used:true,getSource:()=>({attribution})}))};
      }
      if(data.ready){
        opened=true;
        map.modules=data.modules;
        map._getUIString=k=>data.locale[k]??k;
        layer.id=data.id;layer.backend=data.backend;
        resolve();
      }else if(data.id){pending.get(data.id)?.resolve(data.result);pending.delete(data.id)}
      if(data.region)layer.dispatchEvent(new Event('region'));
      if(data.kind){
        if(data.kind==='click')landmark=data.landmark;
        map.fire(new MapEvent(data.kind,{originalEvent:data.original?{}:undefined,point:data.point}));
      }
    };
    worker.postMessage({canvas,cppMatcher:new URLSearchParams(location.search).has('cppMatcher'),fast:!new URLSearchParams(location.search).has('deferInput'),size:dimensions(),labels,options:settings,origin:performance.timeOrigin},[canvas,labels]);
  });
  Object.defineProperties(layer,{
    regions:{get:()=>options.catalog.cities.filter(r=>details.regions.includes(r.id))},
    landCoverAttribution:{get:()=>details.credit},city:{get:()=>state.city}
  });
  Object.assign(layer,{
    getView:()=>state.view,getStats:()=>state.stats,whenIdle:()=>call('whenIdle'),
    lastClickedLandmark:()=>landmark?{id:landmark}:undefined
  });
  for(const method of ['setLabelOptions','show','setTime','setTheme'])layer[method]=(...args)=>{
    if(method==='show')send('catalog',available(args[1]?.city));
    send(method,...args);
    return layer;
  };
  Object.assign(map,{tiltshift:layer,command:call,getCanvas:()=>node,getContainer:()=>el,getCanvasContainer:()=>el,
    getCenter:()=>LngLat.convert(state.view.center),getZoom:()=>state.view.zoom,getBearing:()=>state.view.bearing,
    getPitch:()=>state.view.pitch,getCenterElevation:()=>state.view.altitude,isMoving:()=>state.moving,
    getMinZoom:()=>0,getMaxZoom:()=>21.5,selectedProjection:()=>details.point,
    getLayer:id=>id===layer.id?layer:undefined,getSource:id=>id==='bk-planet'&&state.planet,
    getGlobalState:()=>({'bk-streets':state.streets}),remove:()=>{map.fire(new MapEvent('remove'));dispose()}
  });
  for(const method of ['flyTo','jumpTo','resetNorth','stop','triggerRepaint','zoomTo']){
    map[method]=(...args)=>{send(method,...args.slice(0,method==='zoomTo'?2:1));return map};
  }
  let timer;
  try {
    await Promise.race([ready,new Promise((_,reject)=>{
      timer=setTimeout(()=>reject(Error('Worker initialization timed out')),20000);
    })]);
  } catch(error){dispose();throw error}
  finally{clearTimeout(timer)}

  const listen=(target,type,fn)=>target.addEventListener(type,fn,{signal:abort.signal,passive:false});
  let down=false, rawX, rawY;
  const raw='onpointerrawupdate' in window&&!new URLSearchParams(location.search).has('normalInput');
  const forward=e=>{
    if(e.type==='mousedown'){down=true;rawX=rawY=undefined}
    if(e.type==='pointerrawupdate'){
      if(!down||e.pointerType!=='mouse'||!e.buttons)return;
      rawX=e.clientX;rawY=e.clientY;
    }
    if(e.type==='mousemove'&&down&&raw&&Math.floor(rawX)===e.clientX&&Math.floor(rawY)===e.clientY)return;
    if(e.type==='mouseup'||e.type==='blur')down=false;
    if(e.type==='wheel'||e.type==='contextmenu')e.preventDefault();
    const r=node.getBoundingClientRect();
    const input={type:e.type==='pointerrawupdate'?'mousemove':e.type,timeStamp:e.timeStamp,clientX:e.clientX-r.left,clientY:e.clientY-r.top};
    for(const key of ['button','buttons','ctrlKey','metaKey','altKey','shiftKey','deltaMode','deltaY','deltaX','key','keyCode','code','detail'])input[key]=e[key];
    for(const key of ['touches','targetTouches','changedTouches'])if(e[key])input[key]=Array.from(e[key],t=>({
      identifier:t.identifier,clientX:t.clientX-r.left,clientY:t.clientY-r.top}));
    if(e.type==='pointerrawupdate')input.button=0;
    worker.postMessage({input});
  };
  if(raw)listen(window,'pointerrawupdate',forward);
  for(const type of ['mousedown','mousemove','mouseup','click','dblclick','mouseover','mouseout','contextmenu','wheel','keydown','keyup','touchstart','touchend','touchmove','touchcancel']) listen(node,type,forward);
  for(const type of ['mousemove','mouseup'])listen(window,type,e=>{if(down&&e.target!==node)forward(e)});
  listen(window,'blur',e=>{down=false;forward(e)});
  observer=new ResizeObserver(()=>worker.postMessage({size:dimensions()}));
  observer.observe(el);
  return map;
}
