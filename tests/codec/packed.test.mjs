// BK03 and BP03, the smaller copies that only the WebAssembly reads.
import assert from 'node:assert/strict';
import {hash} from 'node:crypto';
import {existsSync,readFileSync,readdirSync} from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';
import {gunzipSync,gzipSync} from 'node:zlib';
import {FORMAT,packer} from '../../scripts/pack.mjs';
import {source} from '../modules.mjs';
import {Kernel,binary,city,difference,typescript} from './compare.mjs';
import {runPool} from './pool.mjs';
import {randomTile,rng} from './random.mjs';

const codecWorker=new URL('./worker.mjs',import.meta.url);
const pack=await packer(),exact=b=>b.buffer.slice(b.byteOffset,b.byteOffset+b.length);
const cities=readdirSync('tiles').filter(c=>c!=='earth'&&existsSync(`tiles/${c}/city.json`));
// Fault injection and worker tests need a city with pavement tiles.
const fixture=cities.find(id=>existsSync(`tiles/${id}/paint`));
assert.ok(fixture);

// ALL=1 goes through every tile instead of every fiftieth.
test('packed tiles of every city draw the same mesh and are much smaller',{timeout:1800000},async()=>{
  const step=process.env.ALL?1:50;
  const jobs=[];
  for(const id of cities) {
    const {levels}=city(id);
    for(const level of levels) {
      const files=readdirSync(`tiles/${id}/${level}`).filter(f=>f.endsWith('.bkt')).sort();
      for(let i=0;i<files.length;i+=step)jobs.push({id,level,file:files[i]});
    }
  }
  const results=await runPool(codecWorker,jobs,{task:'packed-cities'});
  let before=0,after=0,kept=0,traps=0;
  for(const r of results){before+=r.before;after+=r.after;kept+=r.kept;traps+=r.traps;}
  assert.ok(after<before*.65,`${after} of ${before} bytes`);
  assert.ok(kept<10,kept+' kept');
  assert.equal(traps,0);
});

test('random tiles survive packing, whatever they hold',async()=>{
  const count=+(process.env.FUZZ||300);
  const seeds=Array.from({length:count},(_,seed)=>seed);
  const results=await runPool(codecWorker,seeds,{task:'packed-fuzz'});
  const packed=results.reduce((sum,r)=>sum+r.packed,0);
  assert.ok(packed>Math.floor(count/2),packed+' packed');
});

test('a tile that stops the encoder does not spoil the next one',()=>{
  const good=readFileSync('tiles/boston/3/0_0.bkt'),want=pack(good),bad=gunzipSync(good);
  let stopped=0;
  for(let i=9;i<4000&&stopped<3;i++) {
    const copy=Buffer.from(bad);copy[i]^=128;
    try {pack(gzipSync(copy,{level:1}));}
    catch {stopped++;assert.deepEqual(pack(good),want);}
  }
  assert.ok(stopped);
});

test('a damaged packed file never draws anything else',async()=>{
  const kernel=await Kernel.load(binary),r=rng(11),{terrain,ways}=city(fixture);
  kernel.city(terrain,ways);
  let rejected=0,total=0;
  for(const level of ['0','2','3','paint'])for(const f of readdirSync(`tiles/${fixture}/${level}`).slice(0,6)) {
    const small=pack(readFileSync(`tiles/${fixture}/${level}/${f}`));
    if(!small)continue;
    const want=kernel.tile(exact(small));
    for(let k=0;k<+(process.env.FUZZ||40);k++) {
      let bad=Buffer.from(small);
      if(k%4===0)bad=bad.subarray(0,Math.floor(r()*bad.length));
      else for(let n=0;n<=k%3;n++)bad[Math.floor(r()*(r()<.4?24:bad.length))]=Math.floor(r()*256);
      kernel.rest=0;
      const got=kernel.tile(exact(bad));
      total++;
      if(!got){rejected++;continue;}
      // Only the header isn't covered by the checksum of the contents.
      if(bad.subarray(0,9).equals(small.subarray(0,9)))assert.equal(difference(want,got),undefined);
    }
  }
  assert.ok(total>300&&rejected>total*.8,`${rejected} of ${total}`);
  kernel.rest=0;
});

test('published files stay readable: a new model or prior needs a new FORMAT',()=>{
  // If this fails, every file under k/FORMAT/ would decode to nothing. Raise
  // FORMAT and the magic word instead of changing the digest.
  const digest=hash('sha256',Buffer.concat(Array.from({length:40},(_,i)=>pack(gzipSync(new Uint8Array(randomTile(i).data),{level:1}))??Buffer.alloc(0))));
  assert.deepEqual({FORMAT,digest},{FORMAT:1,digest:'d55e0539059ca24cfc2478fea6d85240d04008651450d35bae248712ad8ce4bd'});
});

test('a worker says when it can unpack, and asks for the plain copy when it can not',async()=>{
  const small=pack(readFileSync('tiles/boston/3/0_0.bkt'));
  for(const works of [true,false]) {
    const replies=[];let wake;
    const self={postMessage(m){replies.push(m);wake?.();}};
    const until=async n=>{while(replies.length<n)await new Promise(done=>wake=done);};
    vm.runInContext(readFileSync('dist/worker.js','utf8'),vm.createContext({self,Blob,Response,DecompressionStream,TextDecoder,WebAssembly,
      fetch:async()=>works?new Response(readFileSync('dist/mesh.bin')):new Response('',{status:404})}));
    self.onmessage({data:{ways:[]}});
    self.onmessage({data:{id:1,data:exact(small)}});
    await until(1);
    assert.deepEqual({...replies[0]},{id:1,plain:true});
    self.onmessage({data:{code:'mesh.bin'}});
    if(works){await until(2);assert.equal(replies[1].ready,true);}
    else await new Promise(done=>setTimeout(done,50));
    const n=replies.length;
    self.onmessage({data:{id:2,data:exact(small)}});
    self.onmessage({data:{id:3,data:exact(small.subarray(0,500))}});
    await until(n+2);
    assert.equal(!!replies.find(m=>m.id===2).mesh,works);
    assert.equal(replies.find(m=>m.id===3).plain,true);
    assert.equal(replies.filter(m=>m.error).length,0);
  }
});

test('landmarks and overviews are never taken for packed tiles',async()=>{
  // One of each format in use, to a worker without the module.
  const kinds=new Map();
  for(const id of cities) {
    const {models}=city(id);
    for(const {file,position} of [...models,{file:'overview.bka'}]) {
      const data=gunzipSync(readFileSync(`tiles/${id}/${file}`)),kind=data.toString('latin1',0,4);
      if(!kinds.has(kind))kinds.set(kind,{data:exact(data),position,overview:!position});
    }
  }
  assert.ok(kinds.has('BM03'));
  const replies=[];let wake;
  const self={postMessage(m){replies.push(m);wake?.();}};
  vm.runInContext(readFileSync('dist/worker.js','utf8'),vm.createContext({self,Blob,Response,DecompressionStream,TextDecoder}));
  self.onmessage({data:{ways:[]}});
  let id=0;
  for(const job of kinds.values())self.onmessage({data:{id:++id,...job}});
  while(replies.length<kinds.size)await new Promise(done=>wake=done);
  for(const m of replies)assert.ok(m.mesh&&!m.plain,[...kinds.keys()][m.id-1]);
});

test('the stream asks for packed tiles once they can be read, and falls back',async()=>{
  const {Stream}=await source('src/stream.ts'),asked=[],{Worker:before,fetch:real}=globalThis;
  let missing=false,offline=false,stream;
  globalThis.Worker=class {postMessage(){}terminate(){}};
  globalThis.fetch=async url=>{asked.push(url);if(offline&&(offline==='all'||url.includes('/k/')))throw new TypeError('Failed to fetch');return missing&&url.includes('/k/')?new Response('',{status:404}):new Response(new ArrayBuffer(8));};
  const turn=()=>new Promise(done=>setTimeout(done,5));
  const errors=[],store={folders:['../../a/boston/'],packed:{format:1,folders:['../../../k/1/a/boston/']}};
  const say=data=>stream.worker.onmessage({data});
  const cell={x:0,y:0,size:512,level:3};
  const load=async key=>{asked.length=0;stream.queue=[{key,url:stream.tile(key),priority:0,cell}];stream.pump();await turn();return [...stream.messages.keys()].at(-1);};
  const P='https://t.test/p/a/boston/',K='https://t.test/k/1/a/boston/';
  try {
    stream=new Stream({},{bounds:[0,0,512,512],landmarks:[],store},'https://t.test/p/b/boston/',()=>{},e=>errors.push(e),'worker.js');
    const model={key:'m/landmarks/x.bkm',url:P+'landmarks/x.bkm',priority:0,cell,landmark:'x',position:[0,0,0]};
    stream.queue=[{key:'3/0_0',url:stream.tile('3/0_0'),priority:0,cell},model];
    assert.equal(stream.queue[0].url,P+'3/0_0.bkt','plain until the module is there');
    say({ready:true});
    assert.equal(stream.queue[0].url,K+'3/0_0.bkt');
    assert.equal(model.url,P+'landmarks/x.bkm','a landmark in the queue keeps its address');
    stream.queue=[];
    // Unreadable: the plain copy is fetched, and the packed one forgotten.
    let id=await load('3/0_1');
    assert.deepEqual(asked,[K+'3/0_1.bkt']);
    say({id,plain:true});await turn();
    assert.deepEqual(asked,[K+'3/0_1.bkt',P+'3/0_1.bkt']);
    say({id,mesh:{}});
    // Not there.
    missing=true;
    await load('3/0_2');
    assert.deepEqual(asked,[K+'3/0_2.bkt',P+'3/0_2.bkt']);
    missing=false;
    // Refused by a policy or a proxy.
    offline=true;
    await load('3/0_3');
    assert.deepEqual(asked,[K+'3/0_3.bkt',P+'3/0_3.bkt']);
    offline=false;
    assert.equal(stream.unpackable,2,'no answer says little about the file');
    missing=true;
    await load('3/0_6');
    missing=false;
    // Something else entirely, such as a page with status 200.
    id=await load('3/0_4');
    say({id,error:'Unsupported tile version'});await turn();
    assert.deepEqual(asked,[K+'3/0_4.bkt',P+'3/0_4.bkt']);
    await load('3/0_5');
    assert.deepEqual(asked,[P+'3/0_5.bkt'],'no more after four failures');
    assert.deepEqual(errors,[]);
    // A lost connection says nothing about packed tiles.
    stream.packs=true;stream.unpackable=0;offline='all';
    for(let i=0;i<6;i++)await load('3/7_'+i);
    assert.equal(errors.splice(0).length,6);
    offline=false;
    await load('3/8_0');
    assert.deepEqual(asked,[K+'3/8_0.bkt']);
    // The original is the last resort.
    id=[...stream.messages].find(([,r])=>r.job.key==='3/0_4')[0];
    say({id,error:'bad'});
    assert.equal(errors.length,1);
  } finally {globalThis.Worker=before;globalThis.fetch=real;}
});
