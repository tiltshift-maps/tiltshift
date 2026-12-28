import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {build} from 'esbuild';
import {windows} from '../../../scripts/height-parts.mjs';

/** Bundle the same map controls as the SDK build with a different moveend subscriber. */
export async function withSettling(html) {
  const entry='site/explore.js';
  const source=readFileSync(entry,'utf8');
  const match="map.on('moveend',event=>{";
  if(source.split(match).length!==2)throw Error('Unexpected moveend registration');
  const options={
    bundle:true,minify:true,legalComments:'none',target:['safari17','chrome114','firefox117'],
    format:'iife',write:false,external:['./instant/*','./worker/*','maplibre-gl'],supported:{'inline-script':true},
    define:{__TERRAIN__:JSON.stringify(await windows()),__COVER__:JSON.stringify(process.env.TILTSHIFT_COVER||true)}
  };
  const compiled=async text=>(await build({...options,stdin:{contents:text,resolveDir:resolve('site'),sourcefile:entry}})).outputFiles[0].text;
  const original=await compiled(source);
  if(!html.includes(original))throw Error('Rebuild the SDK before comparing the drag handler');
  const instrumented="import {publishViewAtRest} from '../benchmarks/ftlc/interaction/settle.js';\n"+
    source.replace(match,'publishViewAtRest(map,event=>{');
  const useWorker=process.env.FTLC_WORKER==='1';
  const bootstrap=`const openingMap=(async()=>{
    const supported=typeof Worker!=='undefined'&&typeof HTMLCanvasElement.prototype.transferControlToOffscreen==='function'&&
      !!navigator.gpu&&matchMedia('(hover:hover) and (pointer:fine)').matches;
    if(supported && !query.has('mainThread') && !query.has('locate') && !query.has('still') && options.renderer!=='webgl2'){
      try{return await (await import('./worker/host.mjs')).open(options)}
      catch(error){console.warn('Offscreen renderer unavailable',error)}
    }
    return createMap(options);
  })()`;
  if(useWorker&&!instrumented.includes('const openingMap=createMap(options)'))throw Error('Explorer bootstrap changed');
  const guarded=instrumented.replace('const openingMap=createMap(options)',bootstrap)
    .replace('const box=map.getContainer(),base=map.project(spot.center)',`const selected=map.selectedProjection?.()
    if(map.command&&!selected)return
    const box=map.getContainer(),base=selected?.base??map.project(spot.center)`)
    .replace('const aim=layer.viewFor(spot.id,city.value)','const aim=selected?.aim??layer.viewFor(spot.id,city.value)')
    .replace('!shown(layer.project(aim.center,aim.altitude))','!shown(selected?.pixel??layer.project(aim.center,aim.altitude))')
    .replace('const landmark=layer.landmarkAt([e.point.x,e.point.y])','const landmark=map.command?layer.lastClickedLandmark():layer.landmarkAt([e.point.x,e.point.y])')
    .replace('  const locating=addLocation(',`  const locating=map.command?(()=>{
    const button=$('locate').querySelector('button')||$('locate')
    button.disabled=false
    button.onclick=()=>{const url=new URL(location.href);url.searchParams.set('mainThread','1');url.searchParams.set('locate','1');location.assign(url)}
    return ()=>false
  })():addLocation(`)
    .replace('const query=new URLSearchParams(location.search)',`const query=new URLSearchParams(location.search)
    const resume=history.state?.standardMap
    if(resume)query.set('mainThread','1')
    function standardMap(action){
      history.replaceState({standardMap:action},'')
      location.reload()
    }`)
    .replace("if(query.has('renderer'))", "if(query.has('mainThread'))search.set('mainThread','1');if(query.has('renderer'))")
    .replace('if(!layer.landmarks.some',`if(map.command){standardMap({ride:true});return}
    if(!layer.landmarks.some`)
    .replace('    pin.fly(item)',`    if(map.command)standardMap({item})
    else pin.fly(item)`)
    .replace('\n  replay()\n',`\n  replay()
    if(!map.command&&resume?.item)pin.fly(resume.item)
    if(!map.command&&resume?.ride)ride.click()\n`);
  const replacement=await compiled(useWorker?guarded:instrumented);
  return html.replace(original,()=>replacement);
}
