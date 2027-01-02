import {chromium} from 'playwright';
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import assert from 'node:assert/strict';

// Compare independently built engines. No network assets or time-varying fades.
const browser = await chromium.launch({channel:'chrome'});
async function render(dir, backend, verify=false) {
  const page = await browser.newPage({viewport:{width:640,height:480}});
  const errors = [];
  page.on('pageerror',e=>{console.log(e.message.slice(0,130));errors.push(e.message)});
  await page.route('https://paint.test/**',r=>{
    const path = new URL(r.request().url()).pathname;
    if (path==='/') return r.fulfill({contentType:'text/html',body:'<style>*{margin:0}canvas{display:block}</style><div id="map" style="width:640px;height:480px"></div><script src="/trial.js"></script>'});
    if (!/^\/(trial.js|maplibre-webgpu\/[\w.-]+\.mjs)$/.test(path)) return r.abort();
    let body=readFileSync(resolve(dir,path.slice(1)),'utf8');
    if (verify && path==='/maplibre-webgpu/maplibre-gl.mjs') {
      body=body.replace('setPaintingModule(modules.painting)','setPaintingModule(modules.painting,globalThis.calls=new Uint32Array(256))');
    }
    return r.fulfill({contentType:'text/javascript',body});
  });
  await page.goto('https://paint.test/');
  const hashes=[];
  const info=await page.evaluate(async gpu=>{
    const ml=await import('/maplibre-webgpu/maplibre-gl.mjs');
    const device=gpu?await ml.requestWebGPUDevice():null;
    if(gpu&&!device)throw Error('Missing WebGPU device');
    const shapes=[
      ['Polygon',[[[-.9,-.7],[.2,-.7],[.2,.6],[-.9,.6],[-.9,-.7]]]],
      ['LineString',[[-1,0],[0,.75],[1,-.4]]],
      ['Point',[.32,.23]],['Point',[.5,-.31]]
    ];
    const features=shapes.map(([type,coordinates])=>({type:'Feature',properties:{},geometry:{type,coordinates}}));
    const map=window.map=new ml.Map({container:'map',webgpuDevice:device,zoom:7,center:[0,0],attributionControl:false,fadeDuration:0,
      style:{version:8,sources:{s:{type:'geojson',data:{type:'FeatureCollection',features}}},layers:[
        {id:'bg',type:'background',paint:{'background-color':'#223355'}},
        {id:'fill',type:'fill',source:'s',paint:{'fill-color':'#336611'}},
        {id:'walls',type:'fill-extrusion',source:'s',paint:{'fill-extrusion-color':'#55ee55','fill-extrusion-height':15000}},
        {id:'road',type:'line',source:'s',paint:{'line-color':'#ffdf22','line-width':6}},
        {id:'dots',type:'circle',source:'s',paint:{'circle-color':'#ee1188','circle-radius':16}}
      ]}});
    window.errors=[];
    map.on('error',e=>window.errors.push(e.error.message));
    await Promise.race([map.once('load'),new Promise((_,bad)=>setTimeout(()=>bad(Error(window.errors.join(','))),10000))]);
    map.addImage('square',{width:14,height:14,data:new Uint8Array(14*14*4).fill(255)});
    map.addLayer({id:'icons',type:'symbol',source:'s',layout:{'icon-image':'square'}});
    await Promise.race([map.once('idle'),new Promise((_,bad)=>setTimeout(()=>bad(Error(window.errors.join(','))),10000))]);
    return map.painter.context.basemap?.stats.draws;
  },backend==='webgpu');
  for(const camera of [null,{bearing:37,pitch:53,zoom:7.5},{center:[.34,-.23],zoom:8.3,pitch:30}]){
    if(camera)await page.evaluate(async c=>{map.jumpTo(c);await Promise.race([map.once('idle'),new Promise((_,bad)=>setTimeout(()=>bad(Error(window.errors.join(','))),10000))]);},camera);
    const pixels=await page.screenshot();
    hashes.push(createHash('sha256').update(pixels).digest('hex'));
  }
  if(verify) {
    const counts=await page.evaluate(()=>Array.from(window.calls||[]));
    assert.ok(counts.filter(x=>x>0).length>10,'Painter was not active');
  }
  errors.push(...await page.evaluate(()=>window.errors));
  assert.deepEqual(errors,[]);
  assert.equal(new Set(hashes).size,3);
  if(backend==='webgpu')assert.ok(info>0);
  await page.close();
  return hashes;
}
try {
  for (const backend of ['webgpu','webgl']) {
    const original=await render(process.argv[2],backend);
    const candidate=await render(process.argv[3],backend,true);
    console.log(backend,original.map((h,i)=>h===candidate[i]));
    assert.deepEqual(candidate,original);
  }
} finally {await browser.close();}
