import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {Pace}=await source('src/tiles/pace.ts');
const {Stream}=await source('src/stream.ts');

test('small models can overlap round trips without opening the link to predictions',()=>{
  const pace=new Pace();
  for(let i=0;i<40;i++)pace.arrived(150,4000,'',true);
  assert.equal(pace.models,24);
  assert.equal(pace.roomy,false);
  pace.arrived(450,4000,'',true);
  assert.equal(pace.models,12);
  pace.stalled();pace.stalled();
  assert.equal(pace.models,6);
});

test('the model window ignores cache hits, slow responses, large transfers and other files',t=>{
  const pace=new Pace();
  pace.arrived(3,4000,'',true);
  pace.arrived(235,4000,'',true);
  pace.arrived(110,12000,'',true);
  pace.arrived(110,4000);
  t.mock.method(performance,'getEntriesByName',()=>[
    {startTime:performance.now(),encodedBodySize:4000,transferSize:300}
  ]);
  pace.arrived(110,4000,'https://tiles.test/cached.bkm',true);
  assert.equal(pace.models,6);
});

function scene(t){
  const messages=[];
  class Decoder {postMessage(packet){messages.push(packet);}terminate(){}}
  const old=globalThis.Worker;
  globalThis.Worker=Decoder;
  t.after(()=>{if(old)globalThis.Worker=old;else delete globalThis.Worker;});
  const city={bounds:[0,0,512,512],landmarks:[],store:{folders:['./'],packed:{format:1,folders:['packed/']}}};
  const stream=new Stream({},city,'https://tiles.test/',()=>{},assert.fail,'worker.js');
  t.after(()=>stream.destroy());
  stream.fetch=()=>new Promise(()=>{});
  stream.module='mesh.bin';
  stream.started=true;
  stream.pace.models=18;
  return {stream,city,messages};
}
const models=n=>Array.from({length:n},(_,i)=>({landmark:'b'+i,key:'m/'+i,priority:0}));
const ground=n=>Array.from({length:n},(_,i)=>({cell:{level:2},key:'2/'+i+'_0',priority:1}));

test('an extra slot never skips past ground or exceeds the upload limit',t=>{
  const {stream:s}=scene(t);
  s.queue=[...models(10),...ground(12)];
  s.uploads=Array(10).fill({});
  s.pump();
  assert.equal(s.busy.size,0);
  s.uploads=[];s.pump();
  assert.equal(s.busy.size,10);
  assert.ok(s.queue[0].cell);
  s.busy.clear();s.pump();
  assert.equal(s.busy.size,6);
});

test('opening, moving and recently paused views keep their normal request limits',t=>{
  const {stream:s}=scene(t);
  s.queue=models(40);
  s.started=false;s.pump();
  assert.equal(s.busy.size,2);
  s.started=true;s.transit={};s.pump();
  assert.equal(s.busy.size,2);
  s.transit=undefined;s.parallel=3;s.pump();
  assert.equal(s.busy.size,3);
  s.sweeping=true;s.parallel=8;s.pump();
  assert.equal(s.busy.size,8);
  s.sweeping=false;s.parallel=undefined;s.pump();
  assert.equal(s.busy.size,18);
});

test('only queued survey tiles can justify fetching a decoder on a busy connection',t=>{
  const {stream:s,city,messages}=scene(t);
  s.busy.set('m/0',{controller:new AbortController()});
  s.queue=[...models(15),...ground(5),{cell:{},key:'paint/9_4'}];
  s.accelerate();
  s.queue.push(...ground(6).slice(-1));
  s.started=false;s.accelerate();
  s.started=true;s.parallel=6;s.accelerate();
  s.parallel=undefined;s.transit={};s.accelerate();
  s.transit=undefined;city.store.packed.format=2;s.accelerate();
  city.store.packed.format=1;s.paused={};s.accelerate();
  const loads=()=>messages.filter(m=>m.code);
  assert.deepEqual(loads(),[]);
  s.paused=undefined;s.accelerate();s.accelerate();
  assert.deepEqual(loads(),[{code:'mesh.bin'}]);
  assert.ok(!s.packs);
  s.worker.onmessage({data:{ready:true}});
  assert.equal(s.queue[15].url,'https://tiles.test/packed/2/0_0.bkt');
  assert.equal(s.queue[0].url,undefined);
});

test('the reader of packed landmarks waits for enough of them on a slow link at rest',t=>{
  const {stream:s,city,messages}=scene(t),loads=()=>messages.filter(m=>m.models);
  const file=n=>Array.from({length:n},(_,i)=>({landmark:'b'+i,key:`m/landmarks/${i}.bkm`,url:`https://tiles.test/landmarks/${i}.bkm`,priority:0}));
  s.module=undefined;s.reader='models.bin';s.pace.heard=6;
  city.store.models={format:1,folders:['small/']};
  s.queue=[...ground(60),...file(47)];s.accelerate();
  s.queue=[...ground(6),...file(48)];
  s.started=false;s.accelerate();s.started=true;
  s.parallel=6;s.accelerate();s.parallel=undefined;
  s.transit={};s.accelerate();s.transit=undefined;
  s.paused={};s.accelerate();s.paused=undefined;
  s.twin={dead:false};s.accelerate();s.twin=undefined;
  s.pace.window=6;s.accelerate();s.pace.window=3;
  s.pace.heard=5;s.accelerate();s.pace.heard=6;
  city.store.models.format=2;s.accelerate();city.store.models.format=1;
  const {models}=city.store;delete city.store.models;s.accelerate();city.store.models=models;
  assert.deepEqual(loads(),[]);
  s.accelerate();s.accelerate();
  assert.deepEqual(loads(),[{models:'models.bin'}],'once');
  assert.equal(s.queue[6].url,'https://tiles.test/landmarks/0.bkm','plain until it is there');
  // Bytes from a shared cache may come first. They say nothing about the files.
  for(let i=0;i<9;i++)s.doubt(s.queue[6]);
  s.worker.onmessage({data:{unpacks:true}});
  assert.equal(s.queue[6].url,'https://tiles.test/small/landmarks/0.bkm');
  assert.equal(s.queue[0].url,undefined,'tiles have their own switch');
  for(let i=0;i<3;i++)s.doubt(s.queue[6]);
  assert.equal(s.queue[6].url,'https://tiles.test/small/landmarks/0.bkm');
  s.doubt(s.queue[6]);
  assert.equal(s.queue[6].url,'https://tiles.test/landmarks/0.bkm');
  assert.equal(s.unpackable,0);
});

test('a landmark is asked for once more, in the plain format, if its packed copy fails',async t=>{
  const {stream:s,city}=scene(t),{fetch:real}=globalThis,asked=[];
  t.after(()=>{globalThis.fetch=real;});
  delete s.fetch;
  city.store.models={format:1,folders:['small/']};
  let gone=false;
  globalThis.fetch=async url=>{asked.push(url.slice(19));return gone&&url.includes('/small/')?new Response('',{status:404}):new Response(new ArrayBuffer(8));};
  const turn=()=>new Promise(done=>setTimeout(done,5)),say=data=>s.worker.onmessage({data});
  const load=async file=>{asked.length=0;s.queue=[{key:'m/'+file,url:s.landmark(file),priority:0,landmark:'x',position:[0,0,0]}];s.pump();await turn();return [...s.messages.keys()].at(-1);};
  say({unpacks:true});
  let id=await load('landmarks/a.bkm');
  assert.deepEqual(asked,['small/landmarks/a.bkm']);
  assert.equal(s.received.models,8);
  say({id,plain:true});await turn();
  assert.deepEqual(asked,['small/landmarks/a.bkm','landmarks/a.bkm']);
  gone=true;
  await load('landmarks/b.bkm');
  assert.deepEqual(asked,['small/landmarks/b.bkm','landmarks/b.bkm']);
  await load('landmarks/c.bkm');await load('landmarks/d.bkm');await load('landmarks/e.bkm');
  assert.deepEqual(asked,['landmarks/e.bkm'],'no more after four failures');
});

test('a quiet connection can still start the decoder in a sparse view',t=>{
  const {stream:s,messages}=scene(t);
  s.accelerate();
  assert.equal(messages.at(-1).code,'mesh.bin');
});

test('a bad packed release also switches queued tiles back to their plain URLs',t=>{
  const {stream:s}=scene(t);
  const tile=ground(1)[0],model={...models(1)[0],url:'https://tiles.test/model.bkm'};
  s.queue=[tile,model];
  s.worker.onmessage({data:{ready:true}});
  for(let i=0;i<3;i++)s.doubt();
  assert.equal(tile.url,'https://tiles.test/packed/2/0_0.bkt');
  s.doubt();
  assert.equal(tile.url,'https://tiles.test/2/0_0.bkt');
  assert.equal(model.url,'https://tiles.test/model.bkm');
});

test('changing detail reverses the fallback and ranks only pending models',t=>{
  const {stream:s}=scene(t);
  const m={file:'full.bkm',overview:'small.bkm',id:'museum',radius:60,height:90,position:[0,0,0],group:'building'};
  const camera={target:[0,0,0],focal:800,mpp:1,near:.1,depth:()=>1200};
  const low=s.model(m,camera,false);
  assert.deepEqual(low,['m/small.bkm','m/full.bkm']);
  assert.equal(s.queue[0].url,'https://tiles.test/small.bkm');
  assert.equal(s.queue[0].roofHeight,90);
  s.queue=[];s.wanted.clear();s.resident.set(low[0],{batch:{destroy(){}}});
  assert.equal(s.model(m,camera,false),low);
  assert.deepEqual([...s.wanted],[low[0]]);
  assert.equal(s.queue.length,0);
  camera.depth=()=>300;
  const high=s.model(m,camera,false);
  assert.deepEqual(high,['m/full.bkm','m/small.bkm']);
  assert.equal(s.queue[0].url,'https://tiles.test/full.bkm');
  assert.equal(s.model(m,camera,false,2),high);
  assert.equal(s.queue.length,1);
  s.queue=[];s.wanted.clear();s.resident.clear();
  assert.equal(s.model(m,camera,false),high);
  assert.equal(s.queue.length,1,'eviction must allow a fresh request');
});
