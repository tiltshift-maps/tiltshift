import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {parentPort,workerData} from 'node:worker_threads';
import {gunzipSync,gzipSync} from 'node:zlib';
import {packer} from '../../scripts/pack.mjs';
import {bytes,source} from '../modules.mjs';
import {Kernel,binary,city,decodeModel,decodeOverview,difference,narrow,same,sameModel,sameOverview,typescript} from './compare.mjs';
import {randomModel,randomOverview,randomTerrain,randomTile,rng} from './random.mjs';

const exact=b=>b.buffer.slice(b.byteOffset,b.byteOffset+b.length);
const {task,items}=workerData;

if(task==='packed-cities') {
  const [pack,kernel]=await Promise.all([packer(),Kernel.load(binary)]);
  const loaded=new Map();
  let before=0,after=0,kept=0;
  for(const {id,level,file} of items) {
    let info=loaded.get(id);
    if(!info){info=city(id);loaded.set(id,info);}
    kernel.city(info.terrain,info.ways);
    const raw=readFileSync(`tiles/${id}/${level}/${file}`),small=pack(raw),at=`${id}/${level}/${file}`;
    before+=raw.length;after+=(small??raw).length;
    if(!small){kept++;continue;}
    const shapes=info.masks(level,file),got=kernel.tile(exact(small),shapes);
    assert.ok(got,at);
    const want=typescript(exact(Buffer.from(gunzipSync(raw))),shapes,info.terrain,info.ways);
    assert.equal(difference(want,got),undefined,at);
  }
  parentPort.postMessage({before,after,kept,traps:kernel.traps});
} else if(task==='packed-fuzz') {
  const [pack,kernel]=await Promise.all([packer(),Kernel.load(binary)]);
  let packed=0;
  for(const seed of items) {
    const {data,masks,ways}=randomTile(seed),terrain=randomTerrain(seed>>4);
    const small=pack(gzipSync(new Uint8Array(data),{level:1}));
    if(!small)continue;
    packed++;
    kernel.city(terrain,ways);
    assert.equal(difference(kernel.tile(data,masks),kernel.tile(exact(small),masks)),undefined,'seed '+seed);
  }
  parentPort.postMessage({packed});
} else if(task==='wasm-cities') {
  const kernel=await Kernel.load(binary);
  const loaded=new Map();
  for(const job of items) {
    let info=loaded.get(job.id);
    if(!info){info=city(job.id);loaded.set(job.id,info);}
    kernel.city(info.terrain,info.ways);
    if(job.kind==='overview') {
      sameOverview(kernel,bytes(`tiles/${job.id}/overview.bka`));
    } else if(job.kind==='model') {
      sameModel(kernel,bytes(`tiles/${job.id}/${job.file}`),job.position,info.terrain);
    } else {
      try {same(kernel,bytes(`tiles/${job.id}/${job.level}/${job.file}`),info.masks(job.level,job.file),info.terrain,info.ways);}
      catch(e) {e.message=`${job.id}/${job.level}/${job.file} ${e.message}`;throw e;}
    }
  }
  parentPort.postMessage({traps:kernel.traps});
} else if(task==='wasm-worker-runs') {
  const {shareCorners}=await source('src/mesh.ts');
  const {fixture,tileFiles}=workerData;
  const {terrain,ways,masks,models}=city(fixture);
  const jobs=tileFiles.map(({level,file},i)=>{
    const data=bytes(`tiles/${fixture}/${level}/${file}`);
    return {id:i+1,data,masks:masks(level,file),want:typescript(data,masks(level,file),terrain,ways)};
  });
  const {shareTerrain}=await source('src/tiles/clusters.ts');
  for(const job of jobs)shareTerrain(job.want);
  const {file,position}=models[0],model=bytes(`tiles/${fixture}/${file}`),overview=bytes(`tiles/${fixture}/overview.bka`);
  jobs.push({id:5,data:model,position,want:decodeModel(model,position,terrain)});
  jobs.push({id:6,data:overview,overview:true,want:decodeOverview(overview)});
  for(const job of jobs.slice(-2)) {
    narrow(job.want);
    if(job.position)shareCorners(job.want);
  }
  const code='https://example.test/mesh.bin';
  const messages=[{grid:terrain,ways:[...ways]},...jobs.map(({want,...job})=>job),{id:9,data:new Uint8Array([31,1,2]).buffer},{id:10,data:new ArrayBuffer(12)}];
  const {compile:real}=WebAssembly,zipped=readFileSync('dist/mesh.bin');
  const script=new vm.Script(readFileSync('dist/worker.js','utf8'));

  async function runWorker(globals,send,msgs,settled) {
    const replies=[];
    let wake;
    const self={postMessage(data){if(data.id!==undefined)replies.push(data);wake?.();}};
    const context=vm.createContext({self,Blob,Response,DecompressionStream,TextDecoder,...globals});
    script.runInContext(context);
    const until=async n=>{while(replies.length<n)await new Promise(done=>wake=done);};
    self.onmessage({data:msgs[0]});self.onmessage({data:msgs[1]});
    await until(1);
    if(send)self.onmessage({data:{code:send}});
    await settled;
    await new Promise(done=>setTimeout(done,20));
    for(const data of msgs.slice(2))self.onmessage({data});
    await until(msgs.length-1);
    return replies;
  }

  const options={
    module:{},
    cached:{},
    plain:{answer:()=>new Response(binary)},
    missing:{wasm:false},
    blocked:{async compile(){throw new WebAssembly.CompileError('blocked by CSP');}},
    absent:{answer:()=>new Response('Not found',{status:404})},
    page:{answer:()=>new Response('<!doctype html>')},
    offline:{async answer(){throw new TypeError('Failed to fetch');}},
    unknown:{send:''},
  };

  const results=[];
  for(const name of items) {
    const {answer=()=>new Response(zipped),compile=real,wasm=true,send=code}=options[name];
    let fetched=0,built=0,done;
    const settled=new Promise(ok=>done=ok);
    class Instance extends WebAssembly.Instance {
      get exports() {
        const e=super.exports,wrap=fn=>(...args)=>{built++;return e[fn](...args);};
        done();
        return {...e,decode:wrap('decode'),overview:wrap('overview'),model:wrap('model'),
          shared_model:name==='cached'?undefined:wrap('shared_model')};
      }
    }
    const globals={WebAssembly:wasm?{Instance,compile:c=>real(c).then(()=>compile(c)).catch(e=>{done();throw e;})}:undefined,
      async fetch(url) {
        assert.equal(url,code);fetched++;
        try {const reply=await answer();if(!reply.ok)done();return reply;} catch(e) {done();throw e;}
      }};
    if(!wasm||!send)done();
    const replies=await runWorker(globals,send,messages,settled);
    assert.equal(built,['module','cached','plain'].includes(name)?6:0,name);
    assert.equal(fetched,['missing','blocked','unknown'].includes(name)?0:1,name);
    for(const {id,want} of jobs)
      assert.equal(difference(structuredClone(want),structuredClone(replies.find(m=>m.id===id).mesh)),undefined,name);
    const errors=[...replies].sort((x,y)=>x.id-y.id).slice(-2).map(m=>m.error);
    results.push({name,errors});
  }
  parentPort.postMessage(results);
} else if(task==='wasm-random-tiles') {
  const kernel=await Kernel.load(binary);
  let decoded=0,declined=0,lastGroup=-1,terrain;
  for(const seed of items) {
    const group=seed>>4;
    if(group!==lastGroup){terrain=randomTerrain(group);lastGroup=group;}
    const {data,masks,ways}=randomTile(seed);
    kernel.city(terrain,ways);
    try {if(same(kernel,data,masks,terrain,ways,()=>declined++))decoded++;}
    catch(e) {e.message=`seed ${seed} ${e.message}`;throw e;}
  }
  parentPort.postMessage({decoded,declined,traps:kernel.traps});
} else if(task==='wasm-random-models') {
  const kernel=await Kernel.load(binary);
  let decoded=0,declined=0,lastGroup=-1,terrain;
  for(const seed of items) {
    const group=seed>>4;
    if(group!==lastGroup){terrain=randomTerrain(group);kernel.city(terrain,[]);lastGroup=group;}
    const {data,position}=randomModel(seed),decline=()=>declined++;
    try {
      if(sameModel(kernel,data,position,terrain,decline))decoded++;
      if(sameOverview(kernel,randomOverview(seed),decline))decoded++;
    } catch(e) {e.message=`seed ${seed} ${e.message}`;throw e;}
  }
  parentPort.postMessage({decoded,declined,traps:kernel.traps});
} else if(task==='packed-models-cities') {
  const {Unpacker}=await source('src/models.ts');
  const {shareCorners}=await source('src/mesh.ts');
  const [pack,unpacker,kernel]=await Promise.all([packer(),Unpacker.load(async()=>readFileSync('wasm/models.wasm')),Kernel.load(binary)]);
  const place=[120.5,-80.25,3];
  let before=0,after=0,kept=0;
  for(const file of items) {
    const zipped=readFileSync(file),small=pack(zipped,true);
    before+=zipped.length;after+=(small??zipped).length;
    if(!small)kept++;
    const raw=gunzipSync(zipped),got=small?unpacker.unpack(exact(small)):exact(raw);
    assert.ok(got&&raw.equals(Buffer.from(got)),file);
    const want=kernel.model(exact(raw),place),mesh=decodeModel(got,place);
    narrow(mesh);
    assert.ok(want,file);
    assert.equal(difference(want,kernel.model(got,place)),undefined,file);
    assert.equal(difference(want,mesh),undefined,file);
    shareCorners(mesh);
    assert.equal(difference(mesh,kernel.model(got,place,true)),undefined,file);
  }
  parentPort.postMessage({before,after,kept});
} else if(task==='packed-models-fuzz') {
  const {Unpacker}=await source('src/models.ts');
  const [pack,unpacker]=await Promise.all([packer(),Unpacker.load(async()=>readFileSync('wasm/models.wasm'))]);
  function random(seed) {
    const r=rng(seed),int=n=>Math.floor(r()*n),out=[];
    const u16=v=>out.push(v&255,v>>8&255),u32=v=>{u16(v&65535);u16(v>>>16);};
    const version=[2,3,5][int(3)],n=1+int(400),t=1+int(500),span=[3,200,65536][int(3)];
    out.push(66,77,48,48+version);u16(5+int(990));u32(n);u32(t);
    for(let i=0;i<8;i++)out.push(int(256));
    for(let i=0;i<3*n;i++)u16(int(span)-(span>>1));
    for(let i=0;i<t;i++)u32(int(2)?0xaabbcc40:int(2**32));
    let last=0;
    const zig=v=>{let x=v<0?-2*v-1:2*v;while(x>127){out.push(x&127|128);x>>=7;}out.push(x);};
    for(let i=0;i<t;i++){const f=[int(n),int(n),int(n)];zig(f[0]-last);zig(f[1]-f[0]);zig(f[2]-f[0]);last=f[0];}
    const some=(size,max)=>{const k=int(max);u16(k);for(let i=0;i<k*size;i++)out.push(int(256));};
    some(12,20);
    if(version>2)some(11,20);
    if(version>4)some(18,20);
    return Buffer.from(out);
  }
  let packed=0;
  for(const seed of items) {
    const raw=random(seed),small=pack(gzipSync(raw,{level:0}),true);
    if(!small)continue;
    packed++;
    assert.ok(raw.equals(Buffer.from(unpacker.unpack(exact(small)))),'seed '+seed);
  }
  parentPort.postMessage({packed});
} else {
  throw new Error('Unknown codec worker task: '+task);
}
