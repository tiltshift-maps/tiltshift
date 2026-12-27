// Which renderer a page picks by itself, and what it does without a GPU.
// Needs a WebGPU adapter. BROWSER=webkit runs it in WebKit.
import {strict as assert} from 'node:assert';
process.env.RENDERER='auto';
const {session,watch}=await import('../engine.mjs');

const phone={viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,hasTouch:true};
const desktop={viewport:{width:1000,height:700}};
const place='city=new-york&place=flatiron&local';
// The test build of WebKit reports an older Safari, so say which one to be.
const safari=version=>{
  Object.defineProperty(navigator,'vendor',{value:'Apple Computer, Inc.',configurable:true});
  Object.defineProperty(navigator,'userAgent',{value:'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko)'+
    (version&&` Version/${version} Safari/605.1.15`),configurable:true});
};
const cases=[
  ['the map','/map?'+place,'webgpu'],
  ['the map at night','/map?theme=night&'+place,'webgpu'],
  ['the world','/world.html?'+place,'webgpu'],
  ['the drive','/navigation.html?local','webgpu'],
  ['the speed test','/speed.html','webgpu'],
  ['a phone','/map?'+place,'webgl2',{screen:phone}],
  ['a tablet','/map?'+place,'webgl2',{screen:{...phone,viewport:{width:1024,height:768},deviceScaleFactor:2}}],
  ['an explicit choice','/map?renderer=webgl2&'+place,'webgl2'],
  ['an automatic choice by name','/map?renderer=auto&'+place,'webgpu'],
  ['a phone that asks','/map?renderer=webgpu&'+place,'webgpu',{screen:phone}],
  ['Firefox','/map?'+place,'webgl2',{setup:()=>Object.defineProperty(navigator,'userAgent',{value:'Mozilla/5.0 Firefox/150.0'})}],
  ['Safari 27.2','/map?'+place,'webgl2',{safari:'27.2'}],
  ['Safari 27.2 that asks','/map?renderer=webgpu&'+place,'webgpu',{safari:'27.2'}],
  ['Safari 27.3','/map?'+place,'webgpu',{safari:'27.3.1'}],
  ['Safari 28','/map?'+place,'webgpu',{safari:'28.0'}],
  ['a web view','/map?'+place,'webgl2',{safari:''}],
  ['no WebGPU','/map?'+place,'webgl2',{setup:()=>{
    Object.defineProperty(navigator,'gpu',{value:undefined});
    // WebGL-only browsers also lack WebGPU constructors and usage constants.
    for(const key of Object.getOwnPropertyNames(window))if(key.startsWith('GPU'))Reflect.deleteProperty(window,key);
  }}],
  ['no adapter','/map?'+place,'webgl2',{setup:()=>{GPU.prototype.requestAdapter=async()=>null;}}],
  ['a broken adapter','/map?'+place,'webgl2',{setup:()=>{GPU.prototype.requestAdapter=()=>Promise.reject(Error('simulated'));}}],
  ['a silent driver','/map?'+place,'webgl2',{setup:()=>{GPU.prototype.requestAdapter=()=>new Promise(()=>{});}}],
  ['a lost device','/map?'+place,'webgpu',{lose:true}]
];
await session(async(browser,origin,family)=>{
  if(family==='webkit'){
    const create=browser.newPage.bind(browser);
    browser.newPage=async options=>{const page=await create(options);await page.addInitScript(safari,'27.3');return page;};
  }
  const run=async([name,path,backend,{screen=desktop,setup,lose,safari:version}={}])=>{
    const page=await browser.newPage(screen),errors=watch(page),hosts=[];
    page.on('request',r=>{if(/maplibre-gl\.mjs/.test(r.url()))hosts.push(new URL(r.url()).pathname);});
    if(version!==undefined)await page.addInitScript(safari,version);
    if(setup)await page.addInitScript(setup);
    if(lose)await page.addInitScript(()=>{
      const request=GPUAdapter.prototype.requestDevice;
      GPUAdapter.prototype.requestDevice=async function(...args){return window.device=await request.apply(this,args);};
    });
    await page.goto(origin+path);
    const settle=async()=>{
      await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0,null,{timeout:60000});
      await page.evaluate(()=>map.tiltshift.whenIdle());
    };
    await settle();
    const state=()=>page.evaluate(()=>[map.tiltshift.backend,map.tiltshift.getStats().errors]);
    assert.deepEqual(await state(),[backend,0],name);
    assert.deepEqual([...new Set(hosts)],['/maplibre-webgpu/maplibre-gl.mjs'],name+' loads only the bundled MapLibre build');
    if(lose){
      await page.evaluate(()=>device.destroy());
      await page.waitForFunction(()=>map.tiltshift.backend==='webgl2');
      await settle();
      await page.click('#light');
      await page.evaluate(()=>map.tiltshift.whenIdle());
      assert.deepEqual(await state(),['webgl2',0],name);
    }
    assert.deepEqual(errors,[],name);
    console.log(family,name,backend);
    await page.close();
  };
  // A drag that starts while the GPU answers keeps its image and its end.
  const drag=async()=>{
    const page=await browser.newPage(desktop),errors=watch(page);
    await page.addInitScript(()=>{
      const request=GPU.prototype.requestAdapter;
      window.answer=new Promise(done=>{window.go=done;});
      GPU.prototype.requestAdapter=async function(...args){window.asked=true;await answer;return request.apply(this,args);};
      // The map adds its own container class as soon as it is constructed.
      window.built=()=>document.getElementById('map').classList.contains('maplibregl-map');
    });
    await page.goto(origin+'/map?'+place);
    await page.waitForFunction(()=>window.asked);
    await page.mouse.move(500,350);await page.mouse.down();await page.mouse.move(530,360,{steps:4});
    await page.evaluate(()=>go());
    await page.waitForTimeout(700);
    assert.equal(await page.evaluate(()=>built()),false,'the map waits for the end of the drag');
    await page.mouse.move(560,370,{steps:4});await page.mouse.up();
    await page.waitForFunction(()=>window.map?.tiltshift);
    await page.evaluate(()=>map.tiltshift.whenIdle());
    assert.equal(await page.evaluate(()=>map.tiltshift.backend),'webgpu');
    assert.deepEqual(errors,[]);
    console.log(family,'a drag during the start');
    await page.close();
  };
  await drag();
  // A style or context attributes of the app's own keep WebGL.
  {
    const page=await browser.newPage(desktop);
    await page.goto(origin+'/world.html?'+place);
    await page.waitForFunction(()=>window.map?.tiltshift);
    assert.deepEqual(await page.evaluate(async()=>{
      const {createMap}=await import('./map.js'),out=[];
      for(const extra of [{},{style:{version:8,sources:{},layers:[]}},{canvasContextAttributes:{preserveDrawingBuffer:true}}]){
        const container=document.body.appendChild(document.createElement('div'));
        container.style.cssText='position:fixed;inset:0';
        const m=await createMap({container,place:'flatiron',world:false,...extra});
        out.push(m.tiltshift.backend);m.remove();
      }
      return out;
    }),['webgpu','webgl2','webgl2']);
    console.log(family,'an app with its own style');
    await page.close();
  }
  // Four pages at a time keep the GPU busy without starving any of them.
  const queue=[...cases];
  await Promise.all(Array.from({length:4},async()=>{for(let c;c=queue.shift();)await run(c);}));
});
