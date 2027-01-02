import {source} from './modules.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';

const {cluster,narrow,shareTerrain,RECORD}=await source('src/tiles/clusters.ts');
const {Ranges,clipPlanes}=await source('src/gl/ranges.ts');
const {CompressedCache}=await source('src/tiles/cache.ts');

test('a partial tile can reject faces without clipping a projecting roof',()=>{
  const identity=new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]);
  const planes=clipPlanes(identity);
  const vertices=[],indices=[];
  for(let i=0;i<3073;i++){
    const x=i%2?-.5:4;
    for(const [dx,y] of [[0,-.7],[.1,.1],[i===2?-4:.1,.56]]){
      vertices.push(x+dx,y,0,0);
      indices.push(indices.length);
    }
  }
  const mesh={vertices:new Float32Array(vertices).buffer,indices:new Uint32Array(indices),compact:true};
  cluster(mesh,-2,-2,8);
  assert.ok(mesh.clusters.length>=3*RECORD);
  assert.deepEqual([...mesh.indices].sort((a,b)=>a-b),indices);
  const ranges=new Ranges();
  for(const bytes of [2,4]){
    ranges.select(mesh.clusters,planes,bytes);
    assert.equal(ranges.indices,3*(1536+1));
    const drawn=new Set();
    for(let i=0;i<ranges.length;i++){
      const j=ranges.offsets[i]/bytes;
      for(const v of mesh.indices.slice(j,j+ranges.counts[i]))drawn.add(v);
    }
    for(let i=0;i<3073;i++)assert.equal(drawn.has(i*3),!!(i%2||i===2));
  }
});

test('compaction is lossless and never emits a restart sentinel',()=>{
  for(const count of [4097,65535,65536,70000]){
    const values=new Uint32Array(count*8);
    for(let i=0;i<values.length;i++)values[i]=i%2?i:0xfff07770+i;
    const original=values.slice();
    const all=Uint32Array.from({length:count},(_,i)=>i);
    const mesh={compact:false,vertices:values.buffer,indices:all};
    narrow(mesh);
    assert.equal(mesh.indices.BYTES_PER_ELEMENT,count<=65535?2:4);
    assert.deepEqual(new Uint32Array(mesh.vertices),original);
    const few=[count-1,0,count-3,0,3,count-2];
    mesh.indices=new Uint32Array(few);
    narrow(mesh);
    assert.equal(mesh.indices.BYTES_PER_ELEMENT,2);
    assert.equal(mesh.vertices.byteLength,5*32);
    for(let i=0;i<few.length;i++){
      const index=mesh.indices[i];
      assert.deepEqual(new Uint32Array(mesh.vertices,index*32,8),original.slice(few[i]*8,few[i]*8+8));
    }
  }
});

test('the compressed tier is byte bounded, LRU and safe to transfer',()=>{
  const lru=new CompressedCache(32);
  const a=Uint8Array.from({length:8},(_,i)=>i);
  lru.remember('a',a.buffer);
  lru.remember('b',new ArrayBuffer(20));
  const data=lru.copy('a');
  structuredClone(data,{transfer:[data]});
  assert.equal(data.byteLength,0);
  lru.remember('c',new ArrayBuffer(6));
  assert.equal(lru.copy('b'),undefined);
  assert.deepEqual(new Uint8Array(lru.copy('a')),a);
  assert.equal(lru.bytes,14);
  lru.clear();
  assert.equal(lru.bytes,0);
});

test('terrain shares only bit-identical corners and preserves draw order and ranges',()=>{
  const words=new Uint32Array(4098*4);
  for(let i=0;i<4098;i++)words.set([i%2,1,2,0xff123456],i*4);
  words[3]++; // same position, different packed material
  words[8]=0x80000000; // negative zero
  words[16]=0x7fc00001;
  words[24]=0x7fc00002;
  const indices=Uint32Array.from({length:4098},(_,i)=>4097-i);
  const clusters=new Float32Array([0,4098]);
  const mesh={compact:true,vertices:words.buffer,indices,clusters};
  shareTerrain(mesh);
  assert.equal(mesh.vertices.byteLength,6*16);
  assert.ok(mesh.indices instanceof Uint16Array);
  assert.equal(mesh.clusters,clusters);
  const out=new Uint32Array(mesh.vertices);
  for(let i=0;i<indices.length;i++){
    const a=indices[i]*4,b=mesh.indices[i]*4;
    assert.deepEqual(out.subarray(b,b+4),words.subarray(a,a+4));
  }
});

test('terrain keeps the primitive restart index reserved when narrowing',()=>{
  for(const count of [65535,65536]){
    const words=new Uint32Array(65538*4);
    for(let i=0;i<count;i++)words[4*i]=i;
    const mesh={compact:true,vertices:words.buffer,indices:Uint32Array.from({length:65538},(_,i)=>i)};
    shareTerrain(mesh);
    assert.equal(mesh.indices.BYTES_PER_ELEMENT,count===65535?2:4);
    assert.equal(mesh.indices[count-1],count-1);
    assert.equal(mesh.indices[count],0);
  }
});

test('terrain sharing leaves small, expanded and externally indexed meshes alone',()=>{
  for(const override of [{compact:false},{groundIndices:0},{field:{spans:[]}}, {vertices:new ArrayBuffer(48)}]){
    const mesh={compact:true,vertices:new ArrayBuffer(4098*16),indices:new Uint32Array([0,1,2]),...override};
    const {vertices,indices}=mesh;
    shareTerrain(mesh);
    assert.equal(mesh.vertices,vertices);
    assert.equal(mesh.indices,indices);
  }
});
