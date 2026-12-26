import assert from 'node:assert/strict';
import {existsSync,readFileSync,readdirSync,statSync} from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';
import {gunzipSync,gzipSync} from 'node:zlib';
import {bytes,source} from '../modules.mjs';
import {Kernel,binary,city,decodeModel,decodeOverview,difference,narrow,same,sameModel,sameOverview,typescript} from './compare.mjs';
import {randomModel,randomOverview,randomTerrain,randomTile,rng} from './random.mjs';
import {binaries,compile,compiler,record} from '../../scripts/wasm.mjs';

const {unpackTile}=await source('src/wire.ts');
const {shareCorners}=await source('src/mesh.ts');
const cities=readdirSync('tiles').filter(c=>c!=='earth'&&existsSync(`tiles/${c}/city.json`));
// Fault injection and worker tests need a city with pavement tiles.
const fixture=cities.find(id=>existsSync(`tiles/${id}/paint`));
assert.ok(fixture);
/** The largest tile of a level, then more spread over the sizes. */
function sample(id,level,n) {
  const dir=`tiles/${id}/${level}/`;
  const files=readdirSync(dir).filter(f=>f.endsWith('.bkt')).map(f=>[f,statSync(dir+f).size]).sort((a,b)=>b[1]-a[1]);
  return [...new Set(Array.from({length:n},(_,i)=>files[Math.floor(i/n*files.length)][0]))].map(f=>[f,bytes(dir+f)]);
}

test('real files of every city are identical in both decoders',async()=>{
  const kernel=await Kernel.load(binary);
  for(const id of cities) {
    const {terrain,ways,masks,models,levels}=city(id);
    kernel.city(terrain,ways);
    sameOverview(kernel,bytes(`tiles/${id}/overview.bka`));
    for(const {file,position} of models)sameModel(kernel,bytes(`tiles/${id}/${file}`),position,terrain);
    for(const level of levels)for(const [file,data] of sample(id,level,6)) {
      try {same(kernel,data,masks(level,file),terrain,ways);}
      catch(e) {e.message=`${id}/${level}/${file} ${e.message}`;throw e;}
    }
  }
  assert.equal(kernel.traps,0);
});

test('random tiles agree with every command, mask, terrain and replaced road',async()=>{
  const kernel=await Kernel.load(binary);
  let decoded=0,declined=0,terrain;
  for(let seed=0;seed<+(process.env.FUZZ||300);seed++) {
    if(seed%16===0)terrain=randomTerrain(seed>>4);
    const {data,masks,ways}=randomTile(seed);
    kernel.city(terrain,ways);
    try {if(same(kernel,data,masks,terrain,ways,()=>declined++))decoded++;}
    catch(e) {e.message=`seed ${seed} ${e.message}`;throw e;}
  }
  assert.ok(decoded>200&&declined<decoded/20,declined+' declined');
  assert.equal(kernel.traps,0);
});

test('random models and overviews agree with every material and list',async()=>{
  const kernel=await Kernel.load(binary);
  let decoded=0,declined=0,terrain;
  for(let seed=0;seed<+(process.env.FUZZ||300);seed++) {
    if(seed%16===0){terrain=randomTerrain(seed>>4);kernel.city(terrain,[]);}
    const {data,position}=randomModel(seed),decline=()=>declined++;
    try {
      if(sameModel(kernel,data,position,terrain,decline))decoded++;
      if(sameOverview(kernel,randomOverview(seed),decline))decoded++;
    } catch(e) {e.message=`seed ${seed} ${e.message}`;throw e;}
  }
  assert.ok(decoded>400&&declined<decoded/10,`${decoded} decoded, ${declined} declined`);
  assert.equal(kernel.traps,0);
});

/** Cut short, or with a few wrong bytes, mostly near the start. */
function damage(base,k,r) {
  const copy=new Uint8Array(base.slice(0));
  if(k%4===0)return copy.slice(0,Math.floor(r()*copy.length)).buffer;
  for(let n=0;n<1+k%3;n++)copy[Math.floor(r()*(r()<.3?60:copy.length))]=Math.floor(r()*256);
  return copy.buffer;
}
test('damaged files are rejected exactly when TypeScript rejects them',async()=>{
  const kernel=await Kernel.load(binary),r=rng(7),rounds=+(process.env.FUZZ||1200)/100;
  const {terrain,ways,models}=city(fixture);
  kernel.city(terrain,ways);
  const tiles=['0','2','3','paint'].flatMap(level=>sample(fixture,level,12).map(([,data])=>data)).filter(d=>d.byteLength<60000);
  let rejected=0,declined=0,total=0;
  const decline=()=>declined++,tally=mesh=>{total++;if(!mesh)rejected++;};
  for(const data of tiles)for(const base of [data,unpackTile(data)])for(let k=0;k<rounds;k++)
    tally(same(kernel,damage(base,k,r),[],terrain,ways,decline));
  const small=models.map(m=>({...m,data:bytes(`tiles/${fixture}/${m.file}`)})).sort((a,b)=>a.data.byteLength-b.data.byteLength)[0];
  for(let k=0;k<10*rounds;k++) {
    tally(sameModel(kernel,damage(small.data,k,r),small.position,terrain,decline));
    const {data,position}=randomModel(k);
    tally(sameModel(kernel,damage(data,k,r),position,terrain,decline));
    tally(sameOverview(kernel,damage(randomOverview(k),k,r),decline));
  }
  assert.ok(rejected>total/4&&rejected<total&&declined<total/50,`${rejected} rejected, ${declined} declined of ${total}`);
});

test('a trap or a large tile leaves a fresh instance behind',async()=>{
  const kernel=await Kernel.load(binary),{terrain,ways}=city(fixture);
  kernel.city(terrain,ways);
  const [[,data]]=sample(fixture,'3',1),want=typescript(data,[],terrain,ways);
  const first=kernel.exports;
  kernel.exports={...first,decode(){throw new WebAssembly.RuntimeError('unreachable');}};
  assert.equal(kernel.tile(data),undefined);
  assert.equal(difference(want,kernel.tile(data)),undefined);
  assert.notEqual(kernel.exports,first);
  kernel.exports.memory.grow(1024);
  assert.equal(difference(want,kernel.tile(data)),undefined);
  assert.equal(kernel.exports,undefined);
  assert.equal(difference(want,kernel.tile(data)),undefined);
  assert.ok(kernel.exports.memory.buffer.byteLength<64*2**20);
});

test('a run of traps only leaves the next files to TypeScript',async()=>{
  const kernel=await Kernel.load(binary),{terrain,ways}=city(fixture);
  kernel.city(terrain,ways);
  const [[,data]]=sample(fixture,'3',1),want=typescript(data,[],terrain,ways);
  const trap=()=>{kernel.exports={...kernel.exports??kernel.open(),decode(){throw new WebAssembly.RuntimeError('unreachable');}};};
  for(let i=0;i<4;i++){trap();assert.equal(kernel.tile(data),undefined);}
  let left=0;
  kernel.exports=undefined;
  while(!kernel.tile(data))assert.ok(++left<100,'never recovers');
  assert.ok(left>10,'a module which keeps trapping is not tried on every file');
  assert.equal(difference(want,kernel.tile(data)),undefined);
  // A new city starts afresh.
  for(let i=0;i<3;i++){trap();kernel.tile(data);}
  kernel.city(terrain,ways);
  assert.equal(difference(want,kernel.tile(data)),undefined);
});

test('a mask with a layer from a newer city is left to TypeScript',async()=>{
  const kernel=await Kernel.load(binary),{terrain,ways}=city(fixture);
  kernel.city(terrain,ways);
  const [[file,data]]=sample(fixture,'3',1),[,i,j]=/(-?\d+)_(-?\d+)/.exec(file).map(v=>512*v);
  const ring=[[i,j],[i+512,j],[i+512,j+512],[i,j+512]];
  assert.ok(same(kernel,data,[{ring,layers:['building']}],terrain,ways));
  for(const layer of ['later','constructor'])assert.equal(kernel.tile(data,[{ring,layers:['building',layer]}]),undefined);
  assert.ok(kernel.tile(data));
});

/** Run the built worker in a context of its own. The first file goes ahead,
 * and the others follow once `settled` says how the module fared. */
async function worker(globals,code,[setup,first,...rest],settled) {
  const replies=[];
  let wake;
  const self={postMessage(data){replies.push(data);wake?.();}};
  const context=vm.createContext({self,Blob,Response,DecompressionStream,TextDecoder,...globals});
  vm.runInContext(readFileSync('dist/worker.js','utf8'),context);
  const until=async n=>{while(replies.length<n)await new Promise(done=>wake=done);};
  self.onmessage({data:setup});self.onmessage({data:first});
  await until(1);
  if(code)self.onmessage({data:{code}});
  await settled;
  await new Promise(done=>setTimeout(done,20));
  for(const data of rest)self.onmessage({data});
  await until(rest.length+1);
  return replies;
}
test('the worker draws the same map with, without and before the module',async()=>{
  const {terrain,ways,masks,models}=city(fixture);
  const jobs=['0','2','3','paint'].map((level,i)=>{
    const [[file,data]]=sample(fixture,level,1);
    return {id:i+1,data,masks:masks(level,file),want:typescript(data,masks(level,file),terrain,ways)};
  });
  const {file,position}=models[0],model=bytes(`tiles/${fixture}/${file}`),overview=bytes(`tiles/${fixture}/overview.bka`);
  jobs.push({id:5,data:model,position,want:decodeModel(model,position,terrain)});
  jobs.push({id:6,data:overview,overview:true,want:decodeOverview(overview)});
  for(const job of jobs.slice(-2)){
    narrow(job.want);
    if(job.position)shareCorners(job.want);
  }
  const code='https://example.test/mesh.bin';
  const messages=[{grid:terrain,ways:[...ways]},...jobs.map(({want,...job})=>job),{id:9,data:new Uint8Array([31,1,2]).buffer},{id:10,data:new ArrayBuffer(12)}];
  const {compile:real}=WebAssembly,zipped=readFileSync('dist/mesh.bin');
  /** Runs the worker and says how often the module was fetched and used. */
  async function run({answer=()=>new Response(zipped),compile=real,wasm=true,send=code}={}) {
    let fetched=0,built=0,done;
    const settled=new Promise(ok=>done=ok);
    class Instance extends WebAssembly.Instance {
      get exports() {
        const e=super.exports,wrap=name=>(...args)=>{built++;return e[name](...args);};
        done();
        return {...e,decode:wrap('decode'),overview:wrap('overview'),model:wrap('model')};
      }
    }
    const globals={WebAssembly:wasm?{Instance,compile:c=>real(c).then(()=>compile(c)).catch(e=>{done();throw e;})}:undefined,
      async fetch(url) {
        assert.equal(url,code);fetched++;
        try {const reply=await answer();if(!reply.ok)done();return reply;} catch(e) {done();throw e;}
      }};
    if(!wasm||!send)done();
    return {replies:await worker(globals,send,messages,settled),fetched:()=>fetched,built:()=>built};
  }
  const runs={
    module:await run(),
    plain:await run({answer:()=>new Response(binary)}),
    missing:await run({wasm:false}),
    blocked:await run({async compile(){throw new WebAssembly.CompileError('blocked by CSP');}}),
    absent:await run({answer:()=>new Response('Not found',{status:404})}),
    page:await run({answer:()=>new Response('<!doctype html>')}),
    offline:await run({async answer(){throw new TypeError('Failed to fetch');}}),
    unknown:await run({send:''}),
  };
  const sorted=a=>[...a].sort((x,y)=>x.id-y.id),errors=r=>sorted(r.replies).slice(-2).map(m=>m.error);
  for(const [name,result] of Object.entries(runs)) {
    // The first file goes ahead of the module. Five good ones and one bad
    // one reach it, and the other bad one can't be unzipped.
    assert.equal(result.built(),['module','plain'].includes(name)?6:0,name);
    assert.equal(result.fetched(),['missing','blocked','unknown'].includes(name)?0:1,name);
    // Arrays from another context have constructors of their own.
    for(const {id,want} of jobs)
      assert.equal(difference(structuredClone(want),structuredClone(result.replies.find(m=>m.id===id).mesh)),undefined,name);
    assert.deepEqual(errors(result),errors(runs.missing));
  }
  assert.match(errors(runs.module)[1],/Unsupported tile version/);
});
test('the module is fetched after the first tile, once nothing is on the wire',async()=>{
  const {Stream}=await source('src/stream.ts'),sent=[],wire=[],{Worker:before,fetch:real}=globalThis;
  let stream;
  globalThis.Worker=class {postMessage(m){sent.push(m);}terminate(){}};
  globalThis.fetch=()=>new Promise(done=>wire.push(()=>done(new Response(new ArrayBuffer(8)))));
  const turn=()=>new Promise(done=>setTimeout(done,5));
  const land=async()=>{wire.shift()();await turn();},asked=()=>sent.filter(m=>m.code).length;
  const reply=id=>stream.worker.onmessage({data:{id,mesh:{}}});
  try {
    stream=new Stream({},{bounds:[0,0,512,512],landmarks:[]},'/',()=>{},e=>{throw e;},'worker.js',new ArrayBuffer(8));
    // The tests bundle to a data URL, which has no neighbours.
    stream.module='mesh.bin';
    reply(1);
    assert.equal(asked(),0,'the overview is not enough');
    stream.queue=['3/0_0','3/0_1','3/1_0','3/1_1'].map(key=>({key,url:key,priority:0}));
    stream.pump();
    await land();
    reply(2);
    assert.equal(wire.length,3);
    await land();await land();
    assert.equal(asked(),0,'a tile is on the wire');
    await land();
    assert.equal(asked(),1,'three files wait for the decoder');
    for(const id of [3,4,5])reply(id);
    assert.equal(asked(),1);
  } finally {globalThis.Worker=before;globalThis.fetch=real;}
});
test('the SDK points at the module beside it, and the package ships it',()=>{
  const {files,exports}=JSON.parse(readFileSync('package.json','utf8'));
  for(const name of ['mesh','models']){
    assert.ok(files.includes(`dist/${name}.bin`)&&exports[`./${name}.bin`]===`./dist/${name}.bin`);
    assert.ok(readFileSync(`dist/instant/${name}.bin`).equals(readFileSync(`dist/${name}.bin`)));
  }
  assert.ok(gunzipSync(readFileSync('dist/models.bin')).equals(readFileSync('wasm/models.wasm')));
  assert.ok(gunzipSync(readFileSync('dist/mesh.bin')).equals(binary));
  for(const name of ['map','tiltshift']) {
    // Bundlers look for this exact form.
    for(const file of ['mesh','models'])assert.ok(readFileSync(`dist/${name}.js`,'utf8').includes(`new URL("./${file}.bin",import.meta.url)`));
  }
  for(const name of ['map','tiltshift','worker'])assert.match(readFileSync(`dist/${name}.js`,'utf8'),/Copyright \(c\) \d+, Mapbox/);
});

test('a build without cargo fails rather than reuse an older binary',()=>{
  const {PATH}=process.env;
  process.env.PATH='/nowhere';
  try {assert.throws(compile,/cargo build failed/);} finally {process.env.PATH=PATH;}
});
test('the checked-in binary belongs to its source',{timeout:300000},t=>{
  assert.equal(readFileSync('wasm/mesh.sha256','utf8').replaceAll('\r\n','\n'),record(binaries()),'wasm/ has changed. Run npm run wasm');
  assert.ok(gzipSync(binary).length<80000);
  if(!compiler())return t.skip('compared by digest only, without this version of Rust');
  assert.deepEqual(compile(),binaries(),'wasm/ is stale. Run npm run wasm');
});
