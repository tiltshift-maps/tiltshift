// A real renderer and decoder under a slow or broken connection. Hold
// responses at the server so browser caching cannot hide duplicate reads.
import assert from 'node:assert/strict';
import {once} from 'node:events';
import {statSync} from 'node:fs';
import {setTimeout as delay} from 'node:timers/promises';
import {server} from '../../scripts/serve.mjs';
import {session,watch,webgpu} from '../engine.mjs';

const host='/maplibre-webgpu/maplibre-gl.mjs';
await session(async(browser,_url,family)=>{
  const app=server(),[reply]=app.listeners('request');
  app.removeAllListeners('request');
  let rule;
  app.on('request',(req,res)=>{
    const {pathname}=new URL(req.url,'http://localhost');
    rule(pathname,res,()=>reply(req,res));
  });
  app.listen(0,'127.0.0.1');
  await once(app,'listening');
  const site='http://127.0.0.1:'+app.address().port;
  const phone={viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3};
  try{
    const requests=[],hold=[];
    let wait=true;
    const script=Promise.withResolvers();
    rule=(path,res,send)=>{
      requests.push(path);
      if(path==='/instant/chunk.js')script.resolve(send);
      else if(wait&&path===host)hold.push(send);
      else send();
    };
    const page=await browser.newPage(phone);
    const errors=watch(page);
    await page.goto(site+'/map?light&local&labels=0',{waitUntil:'commit'});
    await page.waitForFunction(()=>!!document.getElementById('light')?.onclick);
    await page.locator('#light').click();
    (await Promise.race([script.promise,delay(8000,null,{ref:false}).then(()=>{throw Error('Entry module not requested');})]))();
    await page.locator('#status').waitFor({state:'hidden'});
    assert.equal(await page.locator('body').evaluate(e=>e.classList.contains('night')),true);
    assert.ok(requests.indexOf('/tiles/new-york/landmarks/flatiron.bkm')>=0);
    await page.locator('#plus').click();
    await page.waitForTimeout(550);
    assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false);
    wait=false;
    for(const send of hold)send();
    await page.waitForFunction(()=>window.map?.tiltshift?.city==='new-york'&&!map.isMoving());
    const stats=await page.evaluate(()=>map.tiltshift.whenIdle());
    assert.equal(stats.errors,0);
    assert.ok(stats.groundTiles>0);
    assert.equal(await page.evaluate(()=>map.tiltshift.getTheme()),'night');
    assert.ok(await page.evaluate(()=>map.getZoom()>18.5));
    // A shared view without labels still opens without them.
    assert.equal(await page.evaluate(()=>new URLSearchParams(location.search).get('labels')),'0');
    const only=requests.filter(p=>/^\/(tiles|start)\//.test(p)||p.endsWith('/maplibre-gl.mjs'));
    assert.deepEqual(only.filter((p,i)=>only.indexOf(p)!==i),[]);
    assert.deepEqual(only.filter(p=>p.endsWith('/maplibre-gl.mjs')),[host]);
    const bytes=paths=>paths.reduce((n,p)=>n+statSync('.'+p).size,0);
    assert.ok(stats.modelBytes>=bytes(['/tiles/new-york/landmarks/flatiron.bkm']));
    assert.ok(stats.tileBytes>=bytes(['/tiles/new-york/3/0_0.bkt','/tiles/new-york/overview.bka']));
    assert.equal(stats.bytes,stats.terrainBytes+stats.modelBytes+stats.tileBytes);
    assert.ok(only.indexOf(host)>only.indexOf('/tiles/new-york/landmarks/flatiron.bkm'));
    assert.deepEqual(errors,[]);

    // Exercise the actual worker across the height boundary. Two jobs
    // share one expansion and match an ordinary unsplit decode byte for byte.
    const same=await page.evaluate(async()=>{
      const city=map.tiltshift.stream.city,grid=city.relief;
      const cases=[{file:'3/0_0.bkt'},{
        file:'landmarks/flatiron.bkm',position:city.landmarks.find(m=>m.id==='flatiron').position
      }];
      const work=await Promise.all(cases.map(async({file,position})=>({
        data:await (await fetch('/tiles/new-york/'+file)).arrayBuffer(),position
      })));
      const worker=new Worker('/worker.js');
      const result=new Map();
      let expanded=0;
      const send=grid=>worker.postMessage({grid,ways:[]});
      return new Promise((resolve,reject)=>{
        const timer=setTimeout(()=>{worker.terminate();reject(Error('stuck decoder'));},4000);
        worker.onerror=e=>reject(Error(e.message));
        worker.onmessage=({data:{id,error,mesh,expand}})=>{
          if(error)return reject(Error(error));
          if(expand){expanded++;setTimeout(()=>send(grid),40);return;}
          result.set(id,mesh);
          if(result.size===2)work.forEach((job,i)=>worker.postMessage({...job,id:i+2}));
          if(result.size===4){
            clearTimeout(timer);worker.terminate();
            const equal=(a,b)=>{
              const u=new Uint8Array(a),v=new Uint8Array(b);
              return u.length===v.length&&u.every((n,i)=>n===v[i]);
            };
            resolve({expanded,geometry:[0,1].every(i=>{
              const a=result.get(i),b=result.get(i+2);
              return equal(a.vertices,b.vertices)&&equal(a.indices.buffer,b.indices.buffer);
            })});
          }
        };
        send({...grid,window:[4000,4000,5000,5000]});
        work.forEach((job,id)=>worker.postMessage({...job,id}));
      });
    });
    assert.deepEqual(same,{expanded:1,geometry:true});
    await page.close();

    // Change the destination before the renderer or any city data arrives.
    // Old hints must release their network slots. Keep the catalog request.
    {
      const pending=[],paths=[];
      let wait=true;
      rule=(path,res,send)=>{
        paths.push(path);
        if(wait&&(path==='/instant/chunk.js'||path.startsWith('/tiles/new-york/')))pending.push(send);
        else send();
      };
      const page=await browser.newPage(phone),errors=watch(page);
      await page.addInitScript(()=>{
        const fetch=window.fetch.bind(window);
        window.fetch=(path,init)=>{
          if(path==='/tiles/new-york/city.json')window.originalCity=init.signal;
          if(path==='/tiles/boston/city.json')window.nextCity=init.signal;
          return fetch(path,init);
        };
      });
      await page.goto(site+'/map?local',{waitUntil:'commit'});
      await page.waitForFunction(()=>window.originalCity&&document.getElementById('city')?.onchange);
      await page.locator('#city').selectOption('boston');
      assert.ok(await page.evaluate(()=>originalCity.aborted&&!nextCity.aborted));
      assert.equal(await page.locator('#place').inputValue(),'fenway-park');
      assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false);
      wait=false;
      for(const send of pending)send();
      await page.waitForFunction(()=>window.map?.tiltshift?.city==='boston');
      await page.evaluate(()=>map.tiltshift.whenIdle());
      assert.equal(paths.filter(p=>p==='/tiles/catalog.json').length,1);
      assert.equal(paths.filter(p=>p==='/tiles/boston/city.json').length,1);
      assert.ok(!paths.includes('/tiles/new-york/overview.bka'));
      assert.deepEqual(errors,[]);
      await page.close();
    }

    // A named shot over the river can show the building before the far
    // shore. Arbitrary cameras near the boundary still start on the host.
    {
      const pending=[];
      let hold=true;
      rule=(path,res,send)=>{
        if(hold&&path===host)pending.push(send);
        else send();
      };
      const page=await browser.newPage(phone),errors=watch(page);
      await page.goto(site+'/map?place=edge&local',{waitUntil:'commit'});
      await page.locator('#status').waitFor({state:'hidden',timeout:7000});
      assert.equal(await page.locator('#map canvas[role="application"]').count(),1);
      assert.equal(await page.evaluate(()=>!!window.map?.tiltshift),false);
      hold=false;
      for(const send of pending)send();
      await page.waitForFunction(()=>window.map?.tiltshift?.city==='new-york');
      const view=await page.evaluate(async()=>{
        await map.tiltshift.whenIdle();
        const v=map.tiltshift.getView();
        return [...v.center,v.zoom,v.pitch,v.bearing,v.altitude].join(',');
      });
      await page.addInitScript(()=>{
        window.preview=false;
        new MutationObserver(()=>{window.preview||=!!document.querySelector('#map>div:not([class]) canvas[role="application"]');})
          .observe(document,{childList:true,subtree:true});
      });
      await page.goto(site+'/map?local&view='+view);
      await page.waitForFunction(()=>window.map?.tiltshift?.city==='new-york');
      await page.evaluate(()=>map.tiltshift.whenIdle());
      assert.equal(await page.evaluate(()=>window.preview),false);
      assert.deepEqual(errors,[]);
      await page.close();
    }

    for(const scenario of ['missing core','corrupt complement','stalled complement','late model']){
      const files=[],parts=[];
      let release;
      rule=(path,res,send)=>{
        files.push(path);
        if(path.startsWith('/start/')){
          parts.push(path);
          if(parts.length===1&&scenario==='missing core'){res.writeHead(200).end('');return;}
          if(parts.length===2&&scenario==='corrupt complement'){res.writeHead(200).end('bad file');return;}
          if(parts.length===2&&scenario==='stalled complement'){res.writeHead(200);res.write('no more');return;}
        }
        if(scenario==='late model'&&path.endsWith('/flatiron.bkm')){release=send;return;}
        send();
      };
      const page=await browser.newPage(phone),errors=watch(page);
      await page.goto(site+'/map?local',{waitUntil:'commit'});
      await page.locator('#status').waitFor({state:'hidden'});
      if(scenario==='late model'){
        assert.ok(release,'the central tile can open without its landmark');
        release();
      }
      if(scenario==='stalled complement')await page.locator('#place').selectOption('one-world-trade-center');
      await page.waitForFunction(()=>window.map?.tiltshift?.city==='new-york'&&!map.isMoving());
      const stats=await page.evaluate(()=>map.tiltshift.whenIdle());
      assert.equal(stats.errors,0,scenario);
      assert.ok(stats.groundTiles>0,scenario);
      assert.equal(files.filter(p=>p.endsWith('/terrain.bkh')).length,scenario==='late model'?0:1,scenario);
      if(webgpu){
        assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu',scenario);
        await page.evaluate(()=>map.tiltshift.device.queue.onSubmittedWorkDone());
      }else assert.equal(await page.evaluate(()=>map.tiltshift.renderer.gl.getError()),0,scenario);
      if(scenario==='stalled complement')assert.ok(await page.evaluate(()=>map.getCenter().lat<40.72));
      assert.deepEqual(errors,[],scenario);
      await page.close();
    }
    console.log(family,'early controls, exact decoder recovery, city fallback and a stalled crossing passed');
  }finally{app.close();app.closeAllConnections();}
});
