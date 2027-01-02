import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {Stream}=await source('src/stream.ts');
const MiB=1024*1024;
const city={bounds:[-4096,-4096,4096,4096],landmarks:[],grounds:[]};

// Drive the real upload and eviction paths with sized batches, without
// allocating a city's worth of memory or needing a browser.
function scene(t,deviceMemory,quality='auto',coarse=false){
  for(const [name,value] of Object.entries({
    Worker:class{postMessage(){}terminate(){}},
    navigator:{deviceMemory},
    matchMedia:query=>({matches:query.includes('coarse')?coarse:!coarse})
  })){
    const prior=Object.getOwnPropertyDescriptor(globalThis,name);
    Object.defineProperty(globalThis,name,{configurable:true,value});
    t.after(()=>prior?Object.defineProperty(globalThis,name,prior):delete globalThis[name]);
  }
  const destroyed=[];
  const renderer={quality,upload:({key,bytes})=>({bytes,destroy(){destroyed.push(key);}})};
  const stream=new Stream(renderer,city,'/',()=>{},e=>{throw e;},'worker.js');
  t.after(()=>stream.destroy());
  const visit=(key,mb,width=1440,height=900)=>{
    stream.update({city,width,height});
    if(key)stream.uploads.push({
      job:{key,landmark:key.startsWith('m/')?key.slice(2):undefined},
      mesh:{key,bytes:mb*MiB,instances:[[],[],[]]}
    });
    stream.draw();
  };
  return {stream,visit,destroyed};
}

test('returning through 156 MiB of streets and landmarks needs no reuploads',t=>{
  const {stream,visit,destroyed}=scene(t,8);
  visit('streets',72);
  assert.equal(stream.retentionBudget,112*MiB);
  visit('m/block',24);
  assert.equal(stream.retentionBudget,136*MiB);
  visit('m/avenue',60);
  assert.equal(stream.retentionBudget,160*MiB);
  assert.equal(stream.budget,112*MiB,'the edge of a pan gets no extra room');
  assert.equal(stream.gpuBytes,156*MiB);
  assert.deepEqual(destroyed,[]);
  for(const key of ['streets','m/block','m/avenue'])assert.equal(stream.needs(key),false);
  visit('station',12);
  assert.deepEqual(destroyed,['streets']);
  assert.equal(stream.gpuBytes,96*MiB);
});

test('a larger reserve is bounded and disappears with its landmarks',t=>{
  const {stream,visit,destroyed}=scene(t,32);
  visit('m/skyline',162);
  visit('streets',85);
  assert.equal(stream.retentionBudget,272*MiB);
  assert.equal(stream.gpuBytes,247*MiB);
  visit('park',12);
  assert.equal(stream.gpuBytes,259*MiB);
  assert.deepEqual(destroyed,[]);
  visit('blocks',14);
  assert.deepEqual(destroyed,['m/skyline']);
  assert.equal(stream.retentionBudget,112*MiB);
  assert.equal(stream.gpuBytes,111*MiB);
});

test('a compact automatic map retains compressed responses without raising the touch GPU budget',t=>{
  const {stream,visit}=scene(t,8,'auto',true);
  visit('m/first',18,390,844);
  visit('m/second',20,390,844);
  assert.equal(stream.retentionBudget,44*MiB);
  assert.equal(stream.cache.limit,6*MiB);
  const chunk=new ArrayBuffer(2*MiB);
  stream.cache.remember('first',chunk);
  stream.cache.remember('second',chunk);
  assert.equal(stream.cache.copy('first').byteLength,2*MiB);
  stream.cache.remember('third',chunk);
  assert.equal(stream.cache.bytes,6*MiB);
  stream.cache.remember('fourth',chunk);
  assert.equal(stream.cache.bytes,6*MiB);
  assert(!stream.cache.has('second'));
});

test('a compact viewport gets its own byte limit after resize',t=>{
  const {stream,visit}=scene(t,16);
  visit(null,0);
  assert.equal(stream.cache.limit,12*MiB);
  visit(null,0,390,844);
  assert.equal(stream.cache.limit,6*MiB);
  visit(null,0);
  assert.equal(stream.cache.limit,12*MiB);
});

test('high quality on a large desktop can reuse a 330 MiB route',t=>{
  const {stream,visit,destroyed}=scene(t,16,'high');
  visit('streets',138);
  assert.equal(stream.retentionBudget,310*MiB);
  visit('m/bridge',12);
  assert.equal(stream.retentionBudget,322*MiB);
  visit('m/downtown',180);
  assert.equal(stream.budget,310*MiB);
  assert.equal(stream.retentionBudget,334*MiB);
  assert.deepEqual(destroyed,[]);
  visit('m/park',6);
  assert.deepEqual(destroyed,['streets']);
  assert.equal(stream.gpuBytes,198*MiB);
});

test('explicit low quality keeps the smaller compressed cache',t=>{
  const {stream,visit}=scene(t,16,'low',true);
  visit(null,0,390,844);
  assert.equal(stream.cache.limit,3*MiB);
  assert.equal(stream.retentionBudget,44*MiB);
});

test('evicted models cannot leave extra room for streets',t=>{
  const {stream,visit,destroyed}=scene(t,16);
  visit('m/bridge',60);
  visit('old street',16);
  visit('district',80);
  visit('new street',24);
  // Removing the bridge drops usage below the original trim target,
  // but the remaining 120 MiB must now fit the ordinary 112 MiB.
  assert.deepEqual(destroyed,['m/bridge','old street']);
  assert.equal(stream.gpuBytes,104*MiB);
  assert.equal(stream.retentionBudget,112*MiB);
});

test('shrinking a window reclaims old meshes and respects pins',t=>{
  const {stream,visit,destroyed}=scene(t,16);
  visit('m/block',72);
  visit('m/park',80);
  stream.pinned.add('m/park');
  visit(null,0,1038,789);
  assert.equal(stream.retentionBudget,92*MiB);
  assert.equal(stream.budget,44*MiB);
  stream.desktop.matches=false;
  visit(null,0,390,844);
  assert.equal(stream.retentionBudget,44*MiB);
  assert.deepEqual(destroyed,['m/block']);
  stream.unpin();
  visit(null,0,390,844);
  assert.equal(stream.gpuBytes,0);
  visit();
  assert.equal(stream.retentionBudget,112*MiB);
});

for(const [label,ram,quality,coarse,limit] of [
  ['missing memory hint',undefined,'auto',false,112],['small memory hint',4,'auto',false,112],
  ['touch tablet',32,'auto',true,44],['low quality',32,'low',false,44],['high quality on touch',32,'high',true,310],
  ['high quality at 8 GB',8,'high',false,310],['high quality without a hint',undefined,'high',false,310]
])test(label+' keeps its existing limit',t=>{
  const {stream,visit}=scene(t,ram,quality,coarse);
  visit('m/block',24);
  assert.equal(stream.retentionBudget,limit*MiB);
});
