// The opaque city hides the early z13 roofs of the world map, so their
// tiles stay on the server. Whenever the city lets the world through
// again, each one has to arrive, also while the camera is still.
import assert from 'node:assert/strict';
import {PbfWriter} from 'pbf';
import {session,watch,webgpu} from '../engine.mjs';

// One roof covers every z13 tile. Nothing else is on the map.
const tile=new PbfWriter();
tile.writeMessage(3,(_,layer)=>{
  layer.writeVarintField(15,2);
  layer.writeStringField(1,'building');
  layer.writeVarintField(5,4096);
  layer.writeMessage(2,(_,feature)=>{
    feature.writeVarintField(3,3);
    feature.writePackedVarint(4,[9,0,0,26,8192,0,0,8192,8191,0,15]);
  });
});
const roof=Buffer.from(tile.finish());
// Midtown, well inside the survey.
const midtown='13/2413/3078',over={center:[-73.98,40.75],zoom:12.4,pitch:40,bearing:20};

await session(async(browser,origin,family)=>{
  const page=await browser.newPage({viewport:{width:700,height:500},reducedMotion:'reduce'});
  const errors=watch(page);
  let asked=[],overview=true;
  await page.route('https://tiles.openfreemap.org/**',route=>{
    const url=route.request().url();
    if(url.endsWith('/planet'))return route.fulfill({json:{
      tilejson:'3.0.0',tiles:['https://tiles.openfreemap.org/{z}/{x}/{y}.pbf'],minzoom:0,maxzoom:14
    }});
    const id=url.match(/(\d+\/\d+\/\d+)\.pbf/)[1];
    if(id.startsWith('13/'))asked.push(id);
    return route.fulfill({contentType:'application/x-protobuf',body:id.startsWith('13/')?roof:Buffer.alloc(0)});
  });
  await page.route('**/new-york/city.json',async route=>{
    const response=await route.fetch(),city=await response.json();
    if(!overview)delete city.overview;
    await route.fulfill({response,json:city});
  });
  const quiet=()=>page.waitForFunction(()=>map.isSourceLoaded('bk-blocks')&&map.areTilesLoaded()&&!map.tiltshift.getStats().pending);
  const move=async pose=>{
    await page.evaluate(async pose=>{const drawn=map.once('render');map.jumpTo(pose);await drawn;},pose);
    await quiet();
  };
  // Come from street level, where the city covers the whole screen.
  const open=async()=>{
    asked=[];
    await page.goto(origin+'/world.html?hide&view=-73.98,40.75,14.6,40,20');
    await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles);
    if(webgpu)assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu');
    await page.evaluate(()=>map.tiltshift.whenIdle());
    await page.evaluate(async pose=>{const drawn=map.once('render');map.jumpTo(pose);await drawn;},over);
    await page.waitForFunction(()=>map.getSource('bk-blocks'));
    await quiet();
  };
  const returns=async(what,change)=>{
    await open();
    assert.ok(asked.length,'the world outside the survey has no roofs');
    assert.ok(!asked.includes(midtown),'downloaded a hidden tile before '+what);
    const arrived=page.waitForResponse(r=>r.url().endsWith(midtown+'.pbf'),{timeout:5000});
    await change();
    await arrived.catch(()=>assert.fail('the roofs never came back after '+what));
    await quiet();
  };

  await returns('hiding the city',()=>page.evaluate(()=>map.setLayoutProperty('tiltshift','visibility','none')));
  await returns('limiting the city to closer zooms',()=>page.evaluate(()=>map.setLayerZoomRange('tiltshift',13,24)));
  await returns('removing the city',()=>page.evaluate(()=>map.removeLayer('tiltshift')));
  await returns('a steep tilt',()=>move({pitch:68}));
  assert.deepEqual(errors,[]);
  // A renderer that fails takes the city away without a camera move. The
  // center lies outside the survey, so the street names don't change either.
  await returns('a failed frame',async()=>{
    await move({center:[-74.03,40.79],pitch:50,bearing:135});
    assert.equal(await page.evaluate(()=>map.tiltshift.city),'new-york');
    assert.ok(!asked.includes(midtown),'downloaded a hidden tile across the river');
    await page.evaluate(()=>{
      const layer=map.tiltshift;
      layer.renderer.render=()=>{throw Error('Expected failure')};
      layer.invalidate();
    });
  });
  errors.length=0;

  // Zooming and turning over the city keeps the tile hidden.
  await open();
  for(const pose of [{zoom:12.02},{zoom:12.49,bearing:-90},{zoom:11.3},{zoom:11.8},{zoom:12.3,pitch:58}])await move(pose);
  assert.ok(!asked.includes(midtown),'a zoom over the city downloaded a hidden tile');

  // Without the overview a fast pan could reach the world. Keep its roofs.
  overview=false;
  await page.route('**/new-york/overview.bka',route=>route.fulfill({status:200,body:Buffer.alloc(0)}));
  await open();
  assert.ok(asked.includes(midtown),'skipped a tile that the city may still uncover');
  console.log(family,webgpu?'webgpu':'webgl2','covered roofs return');
});
