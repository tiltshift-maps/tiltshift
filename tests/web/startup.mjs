// Count requests at the server. A browser's resource timing entries can
// include cache hits and are not proof of a second download.
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {session,watch} from '../engine.mjs';
import {server} from '../../scripts/serve.mjs';

const host='/maplibre-webgpu/maplibre-gl.mjs';
await session(async(browser,_origin,family)=>{
  const paths=[];
  const app=server();
  app.on('request',req=>{
    if(/^\/(tiles|start)\/.*\.(json|bkh|bka)$/.test(req.url)||req.url.endsWith('/maplibre-gl.mjs'))paths.push(req.url);
  });
  app.listen(0,'127.0.0.1');
  await once(app,'listening');
  const site='http://127.0.0.1:'+app.address().port;
  try{
    for(const [url,city] of [['/map','new-york'],['/speed.html','new-york'],['/map?city=boston','boston'],
      ['/map?city=austin&place=texas-state-capitol','austin'],
      ['/map?city=boston&view=-73.9712,40.7736,16.65,52,28,0','new-york'],
      ['/map?city=boston&view=-73.9712,40.7736,16.65','boston'],
      ['/world.html?view=-71.0589,42.3601,16,50,0,0','boston'],['/world.html?place=flatiron','new-york']]){
      paths.length=0;
      const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true});
      const errors=watch(page);
      await page.goto(site+url);
      await page.waitForFunction(id=>window.map?.tiltshift?.city===id,city);
      await page.evaluate(()=>map.tiltshift.whenIdle());
      const root='/tiles/'+city+'/';
      const parts=paths.filter(p=>/^\/start\/[a-f0-9]{20}\.bkh$/.test(p));
      const expected=['/tiles/catalog.json',root+'city.json',root+'overview.bka'];
      expected.push(host);
      if(url.startsWith('/map')){
        const nav=await page.locator('nav').boundingBox();
        const credits=await page.locator('#credits').boundingBox();
        assert.ok(nav.y+nav.height<credits.y,'landmark picker covers credits for '+url);
        assert.equal(new Set(parts).size,2,'one local grid and its complement for '+url);
        expected.push(...new Set(parts));
      }else expected.push(root+'terrain.bkh');
      assert.deepEqual(paths.slice().sort(),expected.sort(),url);
      assert.deepEqual(errors,[]);
      await page.close();
    }
    // A wide view starts the world host directly, without any city hints.
    const globe=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true});
    const worldErrors=watch(globe);
    paths.length=0;
    await globe.goto(site+'/map?local&view=2.35,48.85,3,0,0,0');
    await globe.waitForFunction(()=>window.map?.tiltshift&&map.loaded());
    assert.deepEqual(paths.slice().sort(),[host,'/tiles/catalog.json']);
    assert.equal(await globe.locator('#city').inputValue(),'');
    assert.equal(await globe.locator('nav').isVisible(),false);
    assert.equal(new URL(globe.url()).searchParams.has('place'),false);
    await globe.locator('#city').selectOption('boston');
    await globe.waitForFunction(()=>map.tiltshift.city==='boston'&&!map.isMoving());
    assert.equal(await globe.locator('#place').inputValue(),'fenway-park');
    assert.deepEqual(worldErrors,[]);
    await globe.close();
    // A failed hint can retry. Changing cities must still abort an early
    // download after the region has taken over the request.
    const page=await browser.newPage();
    const errors=watch(page);
    await page.addInitScript(()=>{
      const send=window.fetch.bind(window);
      window.catalogReads=0;
      window.fetch=(path,init)=>{
        if(path==='/tiles/catalog.json'&&++window.catalogReads===1)
          return Promise.reject(new TypeError('simulated disconnect'));
        if(path==='/tiles/new-york/overview.bka'&&!window.held){
          window.held=init.signal;
          return new Promise((_,reject)=>init.signal.addEventListener('abort',()=>reject(init.signal.reason)));
        }
        return send(path,init);
      };
    });
    await page.goto(site+'/map?local=1');
    await page.waitForFunction(()=>window.held&&window.map?.tiltshift?.covered);
    assert.equal(await page.evaluate(()=>window.catalogReads),2);
    await page.evaluate(()=>{map.jumpTo({center:[-71.0589,42.3601],zoom:16});});
    await page.waitForFunction(()=>window.held.aborted&&map.tiltshift.city==='boston');
    await page.evaluate(()=>{map.jumpTo({center:[-73.9712,40.7736],zoom:16});});
    await page.waitForFunction(()=>map.tiltshift.city==='new-york');
    const final=await page.evaluate(()=>map.tiltshift.whenIdle());
    assert.equal(final.errors,0);
    assert.deepEqual(errors,[]);
    await page.close();
    console.log(family,'one download per startup file, free camera, retry, abort and city return passed');
  }finally{app.close();app.closeAllConnections();}
});
