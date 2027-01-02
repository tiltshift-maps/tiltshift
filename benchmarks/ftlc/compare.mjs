import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import {preview} from './preview.mjs';

const rounds = Number(process.argv[2]||3);
const runs = {original:[],disabled:[],combined:[]};
const original = await preview(true), trial = await preview();
const browser = await chromium.launch({channel:'chrome'});
try {
  const names = Object.keys(runs);
  for (let i=0;i<rounds;i++) for (let j=0;j<names.length;j++) {
    const name = names[(i+j)%names.length];
    const page = await browser.newPage({viewport:{width:1440,height:900}});
    const errors = [];
    page.on('pageerror',e=>{console.error(e.message);errors.push(e.message);});
    await page.goto(name==='original'?original.url:trial.url+(name==='disabled'?'&noFTLC':''));
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
    await page.waitForTimeout(2000);
    const result = await page.evaluate(async()=>{
      const samples = [], render = map._render, layer = map.tiltshift;
      const ctx = map.painter.context;
      const initial = ctx.basemap?.stats.draws||0;
      map._render = function(...args) {
        const start = performance.now();
        try {return render.apply(this,args);}
        finally {samples.push(performance.now()-start);}
      };
      const end = map.once('moveend');
      map.easeTo({zoom:11,duration:2000,easing:t=>t,essential:true});
      await end;
      map._render = render;
      return {samples,backend:layer.backend,errors:layer.getStats().errors,zoom:map.getZoom(),
        city:layer.renderer.city?.passes||0,draws:(ctx.basemap?.stats.draws||0)-initial};
    });
    assert.deepEqual(errors,[]);
    assert.equal(result.backend,'webgpu');
    assert.equal(result.errors,0);
    assert.equal(result.zoom,11);
    assert.ok(result.samples.length>25);
    assert.equal(result.draws>0,name==='combined');
    assert.equal(result.city>0,name==='combined');
    runs[name].push(...result.samples);
    console.log(name,i+1,result.samples.length,'frames',result.draws,'FTLC basemap draws');
    await page.close();
  }
  for (const [name,a] of Object.entries(runs)) {
    a.sort((x,y)=>x-y);
    console.log(name,'p50 ms',(a[(a.length-1)>>1]+a[a.length>>1])/2,'p95 ms',a[Math.ceil(a.length*.95)-1]);
  }
} finally {
  await browser.close();
  original.close();
  trial.close();
}
