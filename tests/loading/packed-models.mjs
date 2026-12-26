// Serve a release with packed landmarks over loopback, as if on a slow link.
// Use the real worker and its own fetch of models.bin, in each browser.
// Arguments pick some of the cases.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {once} from 'node:events';
import {setTimeout as sleep} from 'node:timers/promises';
import {server} from '../../scripts/serve.mjs';
import {MODELS,packer} from '../../scripts/pack.mjs';
import {session,watch} from '../engine.mjs';

const pack=await packer();
const city=JSON.parse(readFileSync('tiles/new-york/city.json'));
const base='/tiles/new-york/',dense='-73.981,40.7546,15.1,61,-10',quiet='-73.9535,40.5748,16,50,0';
// Every way in which a file can go wrong, in turn.
const damage=[
  b=>b.subarray(0,b.length>>1),
  b=>{b[b.length>>1]^=64;return b;},
  b=>{b[3]=50;return b;}, // BL02, a version from the future
  b=>b.subarray(0,0),
  b=>b.fill(0),
  b=>{b[6]^=1;return b;}, // the checksum
];
/** What each case asks for. `reader` says if the module should be fetched. */
const cases={
  plain:{store:false,reader:false},
  packed:{reader:true,packed:true},
  one:{reader:true,packed:true,spoil:n=>n===0},
  damaged:{reader:true,spoil:()=>true},
  missing:{reader:true,gone:true},
  dropped:{reader:true,packed:true,cut:n=>n>=12&&n<18}, // every download at that moment
  blocked:{reader:true,cut:()=>true},
  future:{format:MODELS+1,reader:false},
  'no module':{reader:true,module:404},
  'not a module':{reader:true,module:'<!doctype html>'},
  'another module':{reader:true,module:readFileSync('dist/mesh.bin')},
  csp:{reader:false,csp:"script-src 'self' 'unsafe-inline' blob:; worker-src 'self' blob:"},
  quick:{reader:false,delay:0},
  quiet:{view:quiet,reader:false},
};
const only=process.argv.slice(2);

await session(async(browser,_,family)=>{
  let reference;
  for(const [mode,{store=true,format=MODELS,view=dense,delay=300,reader,packed:used,spoil,gone,cut,module,csp}] of Object.entries(cases)){
    if(only.length&&mode!=='plain'&&!only.includes(mode))continue;
    const site=server(),[serve]=site.listeners('request');
    const plain=[],packed=[],modules=[];
    let bytes=0,saved=0;
    site.off('request',serve);
    site.on('request',async(req,res)=>{
      const path=req.url.split('?')[0];
      if(csp&&path.endsWith('.html'))res.setHeader('Content-Security-Policy',csp);
      if(path===base+'city.json'){
        res.setHeader('Content-Type','application/json');
        return res.end(JSON.stringify({...city,store:{folders:['./'],...store?{models:{format,folders:['small/']}}:{}}}));
      }
      if(path.endsWith('/models.bin')){
        modules.push(path);
        if(module===404)return res.writeHead(404).end();
        if(module)return res.end(module);
      }
      if(/\.bk[mt]$/.test(path))await sleep(delay);
      if(path.startsWith(base+'small/')){
        const name=path.slice((base+'small/').length),data=readFileSync('tiles/new-york/'+name),small=pack(data,true);
        packed.push(name);
        if(gone)return res.writeHead(404).end();
        if(cut?.(packed.length-1)){
          res.writeHead(200,{'Content-Length':data.length}).write(data.subarray(0,99));
          return setTimeout(()=>res.destroy(),20);
        }
        const n=packed.length-1,body=spoil?.(n)?damage[n%damage.length](Buffer.from(small??data)):small??data;
        bytes+=body.length;saved+=data.length-body.length;
        return res.end(body);
      }
      if(path.endsWith('.bkm'))plain.push(path.slice(base.length));
      serve(req,res);
    });
    site.listen(0,'127.0.0.1');
    await once(site,'listening');
    const page=await browser.newPage({viewport:{width:1440,height:900},deviceScaleFactor:1});
    try{
      const errors=watch(page);
      await page.goto('http://127.0.0.1:'+site.address().port+'/world.html?local&view='+view);
      await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0,null,{timeout:60000});
      const {stats,visible}=await page.evaluate(async()=>{
        const layer=map.tiltshift;
        await layer.whenIdle();
        return {stats:layer.getStats(),visible:layer.visible.map(b=>[b.landmark,b.count,b.bytes])};
      });
      assert.equal(stats.errors,0);
      assert.equal(stats.pending,0);
      // A missing file and a refused compilation leave a note in the console.
      if(!gone&&!cut&&!module&&!csp)assert.deepEqual(errors,[]);
      // Not every browser applies the policy of a page to a worker.
      const loads=csp&&family!=='chromium'?modules.length:Number(reader);
      assert.equal(modules.length,loads,mode+' asked for the module '+modules.length+' times');
      if(mode==='plain')reference=visible;
      else if(view===dense)assert.deepEqual(visible,reference);
      if(used)assert.ok(packed.length>20&&saved>0,'packed models reached the worker');
      if(!loads||module)assert.equal(packed.length,0);
      if(spoil||gone){
        // Each bad one came again in the plain format, once. Four switch it off.
        const bad=packed.filter((_,i)=>gone||spoil(i));
        for(const name of bad)assert.equal(plain.filter(p=>p===name).length,1,name);
        if(bad.length>1)assert.ok(bad.length>=4&&bad.length<40,bad.length+' bad files before the switch');
      }
      if(mode==='dropped')assert.ok(packed.length>100,'one drop must not stop packed files');
      if(mode==='blocked')assert.ok(packed.length>=4&&packed.length<60,packed.length+' files cut off before the switch');
      assert.equal(new Set(plain).size,plain.length);
      console.log(family,mode+':',plain.length,'plain,',packed.length,'packed,',saved,'bytes saved,',modules.length,'module,',visible.length,'visible batches');
    }finally{
      await page.close();
      site.close();site.closeAllConnections();
    }
  }
});
