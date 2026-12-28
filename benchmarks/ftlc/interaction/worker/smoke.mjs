import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import {gestures} from './gestures.mjs';

const origin=process.argv[2]??'http://127.0.0.1:8796';
const browser=await chromium.launch({channel:'chrome'});
try{
  for(const mode of ['worker','startup','webgl2','mobile']){
    const page=await browser.newPage({viewport:{width:1440,height:900},hasTouch:mode==='mobile',isMobile:mode==='mobile'});
    const errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    page.on('response',r=>{if(r.url().startsWith(origin)&&r.status()>=400)errors.push(r.url())});
    if(mode==='startup')await page.route('**/ftlc/worker/pacing.wasm',r=>r.abort());
    await page.addInitScript(()=>{
      window.Worker=class extends Worker {
        constructor(url,options){
          super(url,options);
          if(options?.name==='Tiltshift renderer')window.renderer=this;
        }
      };
    });
    const ready=()=>page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0,null,{timeout:60000});
    const view=mode==='webgl2'?'-73.9855,40.754':'-75.1636,39.9526';
    await page.goto(origin+'/map?view='+view+',15.5,45,25,0'+(mode==='webgl2'?'&renderer=webgl2&light':''),{waitUntil:'domcontentloaded'});
    await ready();
    assert.equal(await page.evaluate(()=>!!map.command),mode==='worker',mode);
    assert.equal(await page.evaluate(()=>!!window.renderer),['startup','worker'].includes(mode),mode);
    if(mode==='worker'){
      assert.ok(await page.evaluate(()=>map.modules.includes('painting')&&map.modules.length===12));
      await gestures(page);
      await page.mouse.wheel(0,-180);
      await page.setViewportSize({width:1152,height:780});
      await page.waitForFunction(()=>!map.isMoving()&&Math.abs(map.getZoom()-15.5)>.01);
      await page.waitForTimeout(500);
      const lng=await page.evaluate(()=>map.getCenter().lng);
      assert.ok(Math.abs(lng+75.1636)>.00001);
      await page.evaluate(()=>renderer.dispatchEvent(new ErrorEvent('error',{message:'test renderer loss'})));
      await page.waitForURL(/mainThread=1/);
      await ready();
      assert.equal(await page.evaluate(()=>!!map.command),false);
      assert.ok(Math.abs(await page.evaluate(()=>map.getCenter().lng)-lng)<.0001);
    }
    assert.deepEqual(errors,[]);
    console.log(mode,await page.evaluate(()=>[map.tiltshift.backend,map.tiltshift.getStats().city,map.tiltshift.getStats().groundTiles]));
    await page.close();
  }
}finally{await browser.close()}
