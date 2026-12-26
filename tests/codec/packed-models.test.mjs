// BL01, the smaller copies of landmark models that only wasm/models.wasm reads.
import assert from 'node:assert/strict';
import {hash} from 'node:crypto';
import {existsSync,readFileSync,readdirSync} from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';
import {gunzipSync,gzipSync} from 'node:zlib';
import {MODELS,packer} from '../../scripts/pack.mjs';
import {source} from '../modules.mjs';
import {Kernel,binary,decodeModel,difference,narrow} from './compare.mjs';
import {rng} from './random.mjs';

const {Unpacker}=await source('src/models.ts');
const pack=await packer(),exact=b=>b.buffer.slice(b.byteOffset,b.byteOffset+b.length);
const module=()=>Unpacker.load(async()=>readFileSync('wasm/models.wasm'));
const files=readdirSync('tiles').flatMap(c=>{
  const dir=`tiles/${c}/landmarks`;
  return existsSync(dir)?readdirSync(dir).filter(f=>f.endsWith('.bkm')).map(f=>dir+'/'+f):[];
}).sort();
assert.ok(files.length>1000);

// Any counts and any bytes, in each of the three versions.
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

// ALL=1 goes through every model instead of every fortieth.
test('packed landmarks of every city come back byte for byte and draw the same',{timeout:1800000},async()=>{
  const unpacker=await module(),kernel=await Kernel.load(binary),place=[120.5,-80.25,3];
  let before=0,after=0,kept=0;
  for(const file of files.filter((_,i)=>process.env.ALL||i%40===0)) {
    const zipped=readFileSync(file),small=pack(zipped,true);
    before+=zipped.length;after+=(small??zipped).length;
    if(!small){kept++;continue;}
    const raw=gunzipSync(zipped),got=unpacker.unpack(exact(small));
    assert.ok(got&&raw.equals(Buffer.from(got)),file);
    const want=kernel.model(exact(raw),place),mesh=decodeModel(got,place);
    narrow(mesh);
    assert.ok(want,file);
    assert.equal(difference(want,kernel.model(got,place)),undefined,file);
    assert.equal(difference(want,mesh),undefined,file);
  }
  assert.ok(after<before*.75,`${after} of ${before} bytes`);
  assert.ok(kept<files.length/50,kept+' kept');
});

test('random models survive packing, whatever they hold',async()=>{
  const unpacker=await module();
  let packed=0;
  for(let seed=0;seed<+(process.env.FUZZ||400);seed++) {
    // A weak gzip, so that few of them stay as they are.
    const raw=random(seed),small=pack(gzipSync(raw,{level:0}),true);
    if(!small)continue;
    packed++;
    assert.ok(raw.equals(Buffer.from(unpacker.unpack(exact(small)))),'seed '+seed);
  }
  assert.ok(packed>200,packed+' packed');
});

test('a damaged, cut or foreign file is refused, and the next one is fine',async()=>{
  const unpacker=await module(),r=rng(5),int=n=>Math.floor(r()*n);
  const good=files.filter((_,i)=>i%500===7).map(f=>[gunzipSync(readFileSync(f)),pack(readFileSync(f),true)]).filter(g=>g[1]);
  assert.ok(good.length>3);
  for(let k=0;k<+(process.env.FUZZ||400);k++) {
    const [raw,small]=good[k%good.length];
    let bad=Buffer.from(small);
    if(k%5===0)bad=bad.subarray(0,int(bad.length));
    else if(k%5===1)bad[3]=48+[0,2,3,9][int(4)];
    else if(k%5===2)for(let i=0;i<8;i++)bad[4+i]=int(256);
    else if(k%5===3)bad[int(bad.length)]^=1<<int(8);
    else bad=Buffer.concat([bad.subarray(0,4),Buffer.from(Array.from({length:int(3000)},()=>int(256)))]);
    if(bad.equals(small))continue;
    const got=unpacker.unpack(exact(bad));
    // Never anything but the original.
    if(got)assert.ok(raw.equals(Buffer.from(got)),'case '+k);
    if(k%20===0)assert.ok(raw.equals(Buffer.from(unpacker.unpack(exact(small)))));
  }
  for(const other of [new ArrayBuffer(0),exact(Buffer.from('BL01')),exact(good[0][0]),exact(readFileSync(files[0]))])
    assert.equal(unpacker.unpack(other),undefined);
});

test('only the reader itself is taken for it, and only where it can run',async()=>{
  assert.ok(await module());
  for(const code of [readFileSync('wasm/mesh.wasm'),Buffer.from('<!doctype html>'),Buffer.alloc(0)])
    assert.equal(await Unpacker.load(async()=>code),undefined);
  assert.equal(await Unpacker.load(async()=>{throw Error('HTTP 404');}),undefined);
  // A policy without wasm-unsafe-eval refuses to compile. Don't download then.
  const {compile}=WebAssembly;let asked=0;
  WebAssembly.compile=async()=>{throw new WebAssembly.CompileError('blocked by CSP');};
  try{assert.equal(await Unpacker.load(async()=>{asked++;}),undefined);}finally{WebAssembly.compile=compile;}
  assert.equal(asked,0);
});

test('published models stay readable: a new model or prior needs a new MODELS',()=>{
  // If this fails, every file under l/MODELS/ would decode to nothing. Raise
  // MODELS and the magic word instead of changing the digest.
  const digest=hash('sha256',Buffer.concat(Array.from({length:40},(_,i)=>pack(gzipSync(random(i),{level:0}),true)??Buffer.alloc(0))));
  assert.deepEqual({MODELS,digest},{MODELS:1,digest:'8e34d2877a8690676ef52f3d59a5d7ce7fcfb089e15577824efa2f54acb18842'});
});

test('a worker says when it can unpack models, and asks for the plain copy when it can not',async()=>{
  const file=files.find(f=>f.endsWith('fenway-park-small.bkm')),small=pack(readFileSync(file),true),position=[0,0,0];
  for(const works of [true,false])for(const site of [undefined,{level:0}]) {
    const replies=[];let wake;
    const self={postMessage(m){replies.push(m);wake?.();}};
    const until=async n=>{while(replies.length<n)await new Promise(done=>wake=done);};
    vm.runInContext(readFileSync('dist/worker.js','utf8'),vm.createContext({self,Blob,Response,DecompressionStream,TextDecoder,WebAssembly,
      fetch:async()=>works?new Response(readFileSync('dist/models.bin')):new Response('',{status:404})}));
    self.onmessage({data:{ways:[]}});
    self.onmessage({data:{id:1,data:exact(small),position,site}});
    await until(1);
    assert.deepEqual({...replies[0]},{id:1,plain:true});
    self.onmessage({data:{models:'models.bin'}});
    if(works){await until(2);assert.equal(replies[1].unpacks,true);}
    else await new Promise(done=>setTimeout(done,50));
    const n=replies.length;
    self.onmessage({data:{id:2,data:exact(small),position,site}});
    self.onmessage({data:{id:3,data:exact(small.subarray(0,500)),position,site}});
    self.onmessage({data:{id:4,data:exact(readFileSync(file)),position,site}});
    await until(n+3);
    const reply=id=>replies.find(m=>m.id===id);
    assert.ok(reply(4).mesh);
    if(works)assert.equal(difference(reply(4).mesh.vertices.byteLength,reply(2).mesh.vertices.byteLength),undefined);
    else assert.equal(reply(2).plain,true);
    assert.equal(reply(3).plain,true);
    assert.equal(replies.filter(m=>m.error).length,0);
  }
});
