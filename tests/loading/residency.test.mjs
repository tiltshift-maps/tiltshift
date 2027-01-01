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
  visit('m/skyline',130);
  visit('streets',85);
  assert.equal(stream.retentionBudget,224*MiB);
  assert.equal(stream.gpuBytes,215*MiB);
  visit('park',12);
  assert.deepEqual(destroyed,['m/skyline']);
  assert.equal(stream.retentionBudget,112*MiB);
  assert.equal(stream.gpuBytes,97*MiB);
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
  ['touch tablet',32,'auto',true,44],['low quality',32,'low',false,44],['high quality',32,'high',true,310]
])test(label+' keeps its existing limit',t=>{
  const {stream,visit}=scene(t,ram,quality,coarse);
  visit('m/block',24);
  assert.equal(stream.retentionBudget,limit*MiB);
});
