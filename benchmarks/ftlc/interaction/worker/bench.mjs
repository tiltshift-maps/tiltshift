import {gestures} from './gestures.mjs';
import {chromium} from 'playwright';
import {mkdirSync, writeFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {preview} from '../../preview.mjs';

const host=process.argv[2]?null:await preview();
const root=process.env.OUT||'.cache/worker-samples';
mkdirSync(root,{recursive:true});
const trace=process.env.PRESENTATION==='1';
const browser=await chromium.launch({channel:'chrome',headless:!trace});
const modes=process.argv.slice(3);
if(!modes.length)modes.push('native','fast');
async function run(mode,round){
  const page=await browser.newPage({viewport:{width:1440,height:900}});
  const net=[],errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('requestfinished',req=>net.push([req.url().split('?')[0],req.timing()]));
  const url=new URL(host?.url||process.argv[2]);
  url.searchParams.set({native:'mainThread',fast:'earlyInput',cpp:'earlyInput',worker:'deferInput'}[mode],'1');
  if(mode==='cpp')url.searchParams.set('cppMatcher','1');
  await page.goto(url.href,{waitUntil:'domcontentloaded'});
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
  assert.equal(await page.evaluate(()=>!!map.command),mode!=='native','Unexpected renderer fallback');
  await page.waitForTimeout(1300);
  await page.waitForFunction(()=>Array.from(document.querySelector('#city')?.options||[])
    .some(option=>/philadelphia/i.test(option.text)));
  await page.evaluate(()=>{
    const city=document.querySelector('#city');
    city.value=Array.from(city.options).find(o=>/philadelphia/i.test(o.text)).value;
    city.dispatchEvent(new Event('change',{bubbles:true}));
  });
  await page.waitForFunction(()=>Math.abs(map.getCenter().lng+75.16)<.06&&Math.abs(map.getCenter().lat-39.95)<.06&&!map.isMoving());
  await page.evaluate(async()=>{
    const position={center:[-75.1636,39.9526],zoom:15.5,pitch:45,bearing:25};
    if(map.command)await map.command('jumpTo',position);
    else map.jumpTo(position);
  });
  await page.waitForTimeout(350);
  await page.waitForFunction(()=>{
    const s=map.tiltshift.getStats();
    return s.city==='philadelphia'&&s.groundTiles>0&&s.triangles>1000;
  });
  const file=root+'/'+mode+round+'.json';
  const session=trace&&await page.context().newCDPSession(page);
  if(session){
    await session.send('Tracing.start',{
      categories:'-*,cc,viz,benchmark,blink.user_timing,disabled-by-default-devtools.timeline.frame,graphics.pipeline,gpu,disabled-by-default-viz.quads,disabled-by-default-display.framedisplayed',
      transferMode:'ReturnAsStream',streamCompression:'gzip',streamFormat:'json'
    });
    await page.waitForTimeout(250);
  }
  const {origin,start}=await page.evaluate(async()=>{
    const origin=performance.timeOrigin;
    const {measure}=await import('./worker/measure.mjs');
    if(map.command)await map.command('start');
    else {window.sampler=measure(map,origin);window.sampler.start()}
    window.raf=[];
    requestAnimationFrame(function tick(){raf.push(performance.now());requestAnimationFrame(tick)});
    performance.mark('loop-start');
    return {origin,start:performance.now()};
  });
  const sent=await gestures(page);
  const end=await page.evaluate(()=>{performance.mark('loop-end');return performance.now()});
  if(session){
    await page.waitForTimeout(350);
    const done=new Promise(resolve=>session.once('Tracing.tracingComplete',resolve));
    await session.send('Tracing.end');
    const {stream}=await done;
    try{
      const chunks=[];
      while(true){
        const {data,base64Encoded,eof}=await session.send('IO.read',{handle:stream,size:1048576});
        chunks.push(Buffer.from(data,base64Encoded?'base64':'utf8'));
        if(eof)break;
      }
      writeFileSync(file+'.gz',Buffer.concat(chunks));
    }finally{
      await session.send('IO.close',{handle:stream});
    }
  }
  await page.waitForTimeout(3200);
  const data=await page.evaluate(async()=>({
    ...await(map.command?map.command('finish'):sampler.finish()),raf,title:document.title,
    url:location.href,workerError:window.workerError
  }));
  writeFileSync(file,JSON.stringify({sent,start,end,origin,...data,net,errors}));
  await page.close();
  assert.deepEqual(errors,[]);
  assert.ok(!data.workerError&&data.input.length>0&&data.after.draws>data.before.draws);
  assert.equal(data.after.backend,'webgpu');
  if(mode!=='native')assert.ok(data.nested.length>=2);
  console.log(file, data.drags, 'drag events');
}
try{
  for(let i=0;i<Number(process.env.ROUNDS||3);i++){
    for(let j=0;j<modes.length;j++)await run(modes[(i+j)%modes.length],i);
  }
}finally{
  await browser.close();
  host?.close();
}
