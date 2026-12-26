import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {Pace}=await source('src/tiles/pace.ts');
const {Stream}=await source('src/stream.ts');

test('small models can overlap round trips without opening the link to predictions',()=>{
  const pace=new Pace();
  assert.equal(pace.models,24,'the first burst is already wide');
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
  pace.models=6;
  pace.arrived(3,4000,'',true);
  pace.arrived(90,4000);
  pace.arrived(235,4000,'',true);
  pace.arrived(110,12000,'',true);
  pace.arrived(110,4000);
  t.mock.method(performance,'getEntriesByName',()=>[
    {startTime:performance.now(),encodedBodySize:4000,transferSize:300}
  ]);
  pace.arrived(110,4000,'https://tiles.test/cached.bkm',true);
  assert.equal(pace.models,6);
});

test('a distant host is not a stalled one, and a stall still backs off',()=>{
  const pace=new Pace();
  for(let i=0;i<60;i++)pace.arrived(310+i%5*20,6000,'',true);
  assert.equal(pace.models,24);
  assert.equal(pace.roomy,false);
  // The link stops for two seconds, then recovers.
  for(let i=0;i<3;i++)pace.arrived(2300,6000,'',true,18);
  assert.equal(pace.models,6);
  for(let i=0;i<18;i++)pace.arrived(330,6000,'',true);
  assert.equal(pace.models,24);
  // It counts from the first answer, too.
  const cold=new Pace();
  cold.arrived(2300,6000,'',true);
  assert.equal(cold.models,12);
});

test('HTTP/1.1 keeps to the six connections of the browser',t=>{
  const pace=new Pace();
  let log=[{startTime:performance.now(),encodedBodySize:4000,transferSize:4300,nextHopProtocol:'h2'}];
  t.mock.method(performance,'getEntriesByName',()=>log);
  pace.arrived(150,4000,'https://old.test/a.bkt');
  assert.equal(pace.models,24);
  log[0].nextHopProtocol='http/1.1';
  pace.arrived(150,4000,'https://old.test/a.bkt');
  assert.equal(pace.models,6);
  for(let i=0;i<30;i++)pace.arrived(150,4000,'https://old.test/a.bkm',true);
  assert.equal(pace.models,6);
  // A later stream still knows once the timing log is full.
  log=[];
  const next=new Pace();
  for(let i=0;i<30;i++)next.arrived(150,4000,'https://old.test/b.bkm',true);
  assert.equal(next.models,6);
  const other=new Pace();
  other.arrived(150,4000,'https://tiles.test/b.bkm',true);
  assert.equal(other.models,24);
});

test('one quick answer does not make a distant host look stalled for good',()=>{
  // Without Timing-Allow-Origin this may have come from the disk cache.
  const pace=new Pace();
  pace.arrived(25,4000);
  for(let i=0;i<4;i++)pace.arrived(330,4000,'',true);
  assert.equal(pace.models,6);
  for(let i=0;i<40;i++)pace.arrived(330,4000,'',true);
  assert.equal(pace.models,24);
  assert.equal(pace.roomy,false);
});

test('slow extra models leave a wide window alone',()=>{
  const pace=new Pace();pace.window=24;
  for(let i=0;i<8;i++)pace.arrived(400,14000,'',true,18,true);
  // One that waits behind the whole burst does not count as late either.
  pace.arrived(5000,4000,'',true,18,true);
  assert.equal(pace.window,24);
  assert.equal(pace.models,24);
  pace.arrived(400,14000,'',true,18);
  assert.equal(pace.window,22);
});

test('a burst of 24 on a 1.5 Mbps link collapses neither limit',()=>{
  for(const first of ['usual','extra']){
    const pace=new Pace();pace.window=8;
    const order=Array.from({length:24},(_,i)=>first==='usual'?i>=6:i<18);
    order.forEach((extra,i)=>pace.arrived(150+(i+1)*6000/187.5,6000,'',true,18,extra));
    assert.equal(pace.models,24);
    assert.equal(pace.window,8);
    // So does a tile that shares the wire with them.
    pace.arrived(150+(18*6000+27000)/187.5,27000,'',false,18);
    assert.equal(pace.window,8);
    assert.equal(pace.models,24);
  }
  const pace=new Pace();pace.window=8;
  pace.arrived(882,6000,'',true);
  assert.equal(pace.window,4,'without company the same file is late');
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

test('extra models stay out of the way of ground and of a gesture',t=>{
  const {stream:s}=scene(t);
  const extra=()=>[...s.busy.values()].filter(r=>r.extra).length;
  s.pace.models=24;
  s.queue=models(40);s.pump();
  assert.equal(s.busy.size,24);
  assert.equal(extra(),18);
  // Six usual ones hold a gesture up as before, the others don't.
  for(const [key,r] of s.busy)if(!r.extra)s.busy.delete(key);
  s.queue=ground(3).map(job=>({...job,priority:0}));s.transit={};s.pump();
  assert.equal(s.busy.size,20);
  s.transit=undefined;s.parallel=3;s.pump();
  assert.equal(s.busy.size,21);
  // At rest again, more of them wait until the ground has arrived.
  s.parallel=undefined;s.busy.clear();
  s.queue=[...ground(1),...models(30)];s.pump();
  assert.equal(s.busy.size,6);
  assert.equal(extra(),0);
  s.busy.delete('2/0_0');s.pump();
  assert.equal(s.busy.size,24);
  // Without its extra slots a stalled link gets the usual six.
  s.busy.clear();s.pace.stalled();s.pace.stalled();
  s.queue=models(30);s.pump();
  assert.equal(s.busy.size,6);
});

test('an extra model that is left behind does not count as a stall',async t=>{
  const {stream:s}=scene(t),asked=[],real=globalThis.fetch;
  delete s.fetch;
  globalThis.fetch=(url,{signal})=>new Promise((_,no)=>{
    asked.push(url);signal.addEventListener('abort',()=>no(Error('aborted')));
  });
  t.after(()=>{globalThis.fetch=real;});
  s.pace.models=24;
  s.queue=models(24).map(m=>({...m,url:m.key}));s.pump();
  assert.equal(asked.length,24);
  assert.equal(s.extras.sent,18);
  // Let the camera leave all of them behind.
  s.module=undefined;
  const leave=()=>{
    s.renderer.quality='high';s.predictor.lead=()=>undefined;s.pump=s.wander=()=>{};
    s.update({city:s.city,target:[0,0,0],width:800,height:600,mpp:1,near:1,focal:800,depth:()=>100,intersects:()=>false,planes:[],view:{zoom:15}});
  };
  for(const r of s.busy.values())r.sent-=r.extra?5000:200;
  leave();
  assert.equal(s.busy.size,6);
  assert.equal(s.pace.models,24);
  await new Promise(done=>setTimeout(done));
  assert.equal(s.extras.done,18);
  for(const r of s.busy.values())r.sent-=5000;
  leave();
  assert.equal(s.pace.models,12);
});

test('a stream tells the pace how many extra models shared the wire',async t=>{
  const {stream:s}=scene(t),answer=new Map(),real=globalThis.fetch;
  delete s.fetch;
  globalThis.fetch=url=>new Promise(done=>answer.set(url,()=>done({ok:true,url,arrayBuffer:async()=>new ArrayBuffer(4000)})));
  t.after(()=>{globalThis.fetch=real;});
  const told=[];
  s.pace.arrived=(ms,bytes,url,model,beside,extra)=>told.push([url,beside,!!extra]);
  s.pace.models=24;
  s.queue=models(24).map(m=>({...m,url:m.key}));s.pump();
  const come=async key=>{answer.get(key)();await new Promise(done=>setTimeout(done));};
  await come('m/0');await come('m/23');
  assert.deepEqual(told,[['m/0',18,false],['m/23',18,true]]);
  // A file that starts now does not share the wire with the one that is done.
  s.queue=[{landmark:'late',key:'m/late',url:'m/late',priority:0}];s.busy.delete('m/0');s.pump();
  await come('m/late');
  assert.deepEqual(told[2],['m/late',17,false]);
});

test('the stream after a preview keeps a reduced model limit',t=>{
  const {stream:first}=scene(t),{stream:next}=scene(t);
  first.pace.models=6;next.pace.models=24;
  next.inherit(first);
  assert.equal(next.pace.models,6);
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

test('a dropped connection counts once, and only a lasting block stops packed files',async t=>{
  const {stream:s,city}=scene(t),{fetch:real}=globalThis;
  t.after(()=>{globalThis.fetch=real;});
  delete s.fetch;
  city.store.models={format:1,folders:['small/']};
  s.worker.onmessage({data:{unpacks:true}});
  const waiting=[],turn=()=>new Promise(done=>setTimeout(done,5));
  globalThis.fetch=url=>url.includes('/small/')?new Promise((answer,drop)=>waiting.push({
    drop:()=>drop(new TypeError('Failed to fetch')),answer:()=>answer(new Response(new ArrayBuffer(8)))})):Promise.resolve(new Response(new ArrayBuffer(8)));
  let n=0;
  const send=async count=>{
    await turn();
    for(let i=0;i<count;i++){
      const key='m/landmarks/'+n+++'.bkm',job={key,url:s.landmark(key.slice(2)),priority:0,landmark:key,position:[0,0,0]};
      void s.fetch({job,controller:new AbortController(),id:1000+n,sent:0});
    }
    await turn();
  };
  const end=async how=>{for(const w of waiting.splice(0))w[how]();await turn();};
  await send(24);await end('drop');
  assert.equal(s.modelPacks,true,'24 files on one connection');
  // A trip with many short gaps.
  for(let i=0;i<6;i++){await send(6);await end('drop');await send(1);await end('answer');}
  assert.equal(s.modelPacks,true);
  // Something lets only the ordinary files through.
  for(let i=0;i<3;i++){await send(6);await end('drop');}
  assert.equal(s.modelPacks,true);
  await send(6);await end('drop');
  assert.equal(s.modelPacks,false);
  assert.equal(s.unpackableModels,0);
  assert.equal(s.errors,0);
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
