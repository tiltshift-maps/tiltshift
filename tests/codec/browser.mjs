// Run the built worker in a real browser, with and without a strict CSP, and
// compare its meshes with those of the TypeScript decoder in Node. Then send
// it a damaged file which runs out of memory, and check that it recovers.
//   npm run build && BROWSER=webkit node tests/codec/browser.mjs
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync,readdirSync,statSync} from 'node:fs';
import http from 'node:http';
import {chromium,firefox,webkit} from 'playwright';
import {packer} from '../../scripts/pack.mjs';
import {bytes,source} from '../modules.mjs';
import {Kernel,binary,city,decodeModel,decodeOverview,narrow,typescript} from './compare.mjs';

const {shareCorners}=await source('src/mesh.ts');
const {terrain,ways,masks,models}=city('new-york'),root='tiles/new-york/',rounds=+(process.env.ROUNDS||5);
const jobs=['0','1','2','3','paint'].flatMap(level=>{
  const files=readdirSync(root+level).filter(f=>f.endsWith('.bkt')).map(f=>[f,statSync(root+level+'/'+f).size]).sort((a,b)=>b[1]-a[1]);
  return [0,.05,.3].map(q=>files[Math.floor(q*files.length)][0]).map(file=>({path:level+'/'+file,masks:masks(level,file)}));
});
jobs.push(...models.map(({file,position})=>({path:file,position})),{path:'overview.bka',overview:true});
for(const [i,job] of jobs.entries()) {
  const data=bytes(root+job.path);
  const mesh=job.overview?decodeOverview(data):job.position?decodeModel(data,job.position,terrain):typescript(data,job.masks,terrain,ways);
  if(!job.masks)narrow(mesh);
  // Both worker paths share identical model corners before transfer.
  if(job.position)shareCorners(mesh);
  job.id=i+1;
  job.want=[mesh.vertices,mesh.indices,mesh.clusters,mesh.water,mesh.field?.values,mesh.wires,...mesh.instances].map(digest);
}
// The same tiles and landmarks once more, packed. Without the modules the
// worker asks for the plain copy.
const pack=await packer(),packed=new Map();
for(const job of jobs.filter(j=>!j.overview)) {
  const small=pack(readFileSync(root+job.path),!!job.position);
  if(!small)continue;
  packed.set('/'+root+job.path+'.packed',small);
  jobs.push({...job,id:jobs.length+1,path:job.path+'.packed',packed:true});
}
function digest(a) {
  return a&&createHash('sha256').update(a instanceof ArrayBuffer?new Uint8Array(a):new Uint8Array(a.buffer,a.byteOffset,a.byteLength)).digest('hex');
}

// Damage which TypeScript rejects and which traps the module at its limit.
const {unpackTile}=await source('src/wire.ts');
const bad=new Uint8Array(unpackTile(bytes('tiles/san-francisco/0/-1_0.bkt')).slice(0));
bad[68]^=32;
{
  const kernel=await Kernel.load(binary);
  kernel.city(terrain,ways);
  assert.equal(kernel.tile(bad.buffer),undefined);
  assert.equal(kernel.traps,1,'the damaged tile no longer traps');
  assert.throws(()=>typescript(bad.buffer,[],terrain,ways));
}

const policies={open:undefined,wasm:"script-src 'self' 'wasm-unsafe-eval'; worker-src blob:",strict:"script-src 'self'; worker-src blob:"};
const asked=[];
const server=http.createServer((req,res)=>{
  const url=new URL(req.url,'http://localhost'),policy=policies[url.pathname.slice(1)];
  if(policy)res.setHeader('Content-Security-Policy',policy);
  if(url.pathname==='/worker.js')res.end(readFileSync('dist/worker.js'));
  else if(/^\/(mesh|models)\.bin$/.test(url.pathname)){asked.push(url.pathname);res.end(readFileSync('dist'+url.pathname));}
  else if(url.pathname==='/bad.bkt')res.end(bad);
  else if(packed.has(url.pathname))res.end(packed.get(url.pathname));
  else if(url.pathname.startsWith('/tiles/')&&jobs.some(j=>url.pathname==='/'+root+j.path))res.end(readFileSync('.'+url.pathname));
  else {res.setHeader('Content-Type','text/html');res.end('<!doctype html><title>Decoder</title>');}
});
await new Promise(done=>server.listen(0,'127.0.0.1',done));
const family=process.env.BROWSER||'chromium';
const browser=await ({chromium,firefox,webkit})[family].launch({channel:family==='chromium'?process.env.CHANNEL:undefined});
/** In the page: decode everything a few times, one after another. */
async function run({jobs,terrain,ways,root,rounds}) {
  // Count the calls which build a mesh, and those which trap.
  const watch=`{const f=WebAssembly.compile,I=WebAssembly.Instance;let built=0,traps=0;
    WebAssembly.compile=b=>f.call(WebAssembly,b).catch(e=>{self.postMessage({compiled:false});throw e;});
    WebAssembly.Instance=function(m){
      const e={...new I(m).exports};
      for(const k of ['decode','overview','model']){const g=e[k];e[k]=(...a)=>{try{const v=g(...a);if(v)built++;return v;}catch(x){traps++;throw x;}finally{self.postMessage({built,traps});}};}
      self.postMessage({compiled:true});return {exports:e};};}`;
  const code=await (await fetch('/worker.js')).text();
  const worker=new Worker(URL.createObjectURL(new Blob([watch,code],{type:'text/javascript'})));
  let compiled,wake,fail,settle,count={built:0,traps:0};
  let settled=new Promise(done=>settle=done);
  worker.onmessage=({data})=>{if('compiled' in data){compiled=data.compiled;settle();}else if('built' in data)count=data;else if(!data.ready&&!data.unpacks)wake(data);};
  worker.onerror=e=>fail(Error(e.message));
  if(terrain.detail)terrain.detail.offsets=new Map(terrain.detail.offsets.map(([k,v])=>[k,Int16Array.from(v)]));
  worker.postMessage({grid:{...terrain,values:Int16Array.from(terrain.values)},ways});
  const hex=async a=>a&&[...new Uint8Array(await crypto.subtle.digest('SHA-256',a))].map(v=>v.toString(16).padStart(2,'0')).join('');
  const send=job=>new Promise((done,no)=>{wake=done;fail=no;worker.postMessage(job,[job.data]);});
  const results=[];
  // TypeScript builds meshes until the module is there.
  await send({...jobs[0],data:await (await fetch('/'+root+jobs[0].path)).arrayBuffer()});
  const early=count.built;
  worker.postMessage({code:new URL('/mesh.bin',location.href).href});
  await settled;
  settled=new Promise(done=>settle=done);
  worker.postMessage({models:new URL('/models.bin',location.href).href});
  await settled;
  await new Promise(done=>setTimeout(done,50));
  for(const {path,packed,...job} of jobs) {
    const data=await (await fetch('/'+root+path)).arrayBuffer(),times=[];
    let mesh;
    for(let k=0;k<rounds;k++) {
      const copy=data.slice(0),start=performance.now();
      const reply=await send({...job,data:copy});
      times.push(performance.now()-start);
      if(reply.error)throw Error(path+' '+reply.error);
      if(!!reply.plain!==!!(packed&&!compiled))throw Error(path+' '+(reply.plain?'asked for a plain copy':'was unpacked without the module'));
      mesh=reply.mesh;
    }
    if(!mesh){results.push({ms:0});continue;}
    const got=[mesh.vertices,mesh.indices,mesh.clusters,mesh.water,mesh.field?.values,mesh.wires,...mesh.instances];
    results.push({got:await Promise.all(got.map(hex)),ms:times.sort((a,b)=>a-b)[times.length>>1]});
  }
  const regular=count,errors=[],{path,...good}=jobs[0];
  for(let k=0;k<2;k++) {
    errors.push((await send({id:99,data:await (await fetch('/bad.bkt')).arrayBuffer()})).error);
    const reply=await send({...good,data:await (await fetch('/'+root+path)).arrayBuffer()});
    if(await hex(reply.mesh.vertices)!==results[0].got[0])throw Error('Wrong mesh after a trap');
  }
  return {compiled,results,early,regular,after:count,errors};
}
try {
  const plain={...terrain,values:[...terrain.values],detail:terrain.detail&&{...terrain.detail,offsets:[...terrain.detail.offsets].map(([k,v])=>[k,[...v]])}};
  for(const policy of Object.keys(policies)) {
    const page=await browser.newPage();
    await page.goto(`http://127.0.0.1:${server.address().port}/${policy}`);
    const {compiled,results,early,regular,after,errors}=await page.evaluate(run,{jobs:jobs.map(({want,...job})=>job),terrain:plain,ways:[...ways],root,rounds});
    const off=jobs.filter((job,i)=>results[i].got&&job.want.some((w,k)=>(w??null)!==(results[i].got[k]??null))).map(j=>j.path);
    const total=results.reduce((sum,r)=>sum+r.ms,0);
    console.log(`${family} ${policy}: WebAssembly ${compiled}, ${jobs.length-off.length} of ${jobs.length} files identical to Node, ${total.toFixed(1)} ms`);
    // The fallback uses the engine's own Math.hypot, which may round differently.
    if(compiled||family==='chromium')assert.deepEqual(off,[]);
    // Not every browser applies the policy of a page to WebAssembly in a worker.
    if(policy!=='strict')assert.equal(compiled,true);
    assert.equal(early,0);
    assert.ok(errors.length===2&&errors.every(Boolean),'a damaged tile is an error');
    if(compiled) {
      assert.deepEqual(regular,{built:rounds*jobs.length,traps:0});
      assert.deepEqual(after,{built:regular.built+2,traps:2},'the tile after a trap is built by the module');
    } else assert.equal(after.built,0);
    // A browser which won't compile the module doesn't download it either.
    assert.deepEqual(asked,compiled?['/mesh.bin','/models.bin']:[]);
    asked.length=0;
    await page.close();
  }
} finally {
  await browser.close();
  server.close();
}
