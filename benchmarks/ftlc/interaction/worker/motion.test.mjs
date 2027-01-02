import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {pacing,motion} from './pacing.mjs';

async function fixture(t,period=8){
  const bytes=readFileSync('.cache/ftlc-interaction/worker/pacing.wasm');
  t.mock.method(globalThis,'fetch',async()=>new Response(bytes));
  const gate=await pacing(),events=[],calls=[];
  let now=0;
  const map={triggerRepaint(){calls.push('request')},_render(){calls.push('tiles')}};
  const control=motion(map,gate,e=>{events.push(e);calls.push('input')},()=>now);
  const tick=time=>{now=time;map._render(time)};
  for(let i=-20;i<=0;i++)tick(200+i*period);
  calls.length=0;
  return {events,calls,tick,...control};
}
const move=(x,timeStamp)=>({type:'mousemove',buttons:1,clientX:x,clientY:-x,timeStamp});
const finger=(x,timeStamp,id=1)=>{
  const p={identifier:id,clientX:x,clientY:x+1};
  return {type:'touchmove',timeStamp,touches:[p],changedTouches:[p],targetTouches:[p]};
};

test('one midpoint precedes tile work, followed by the exact endpoint',async t=>{
  const {input,events,tick,calls}=await fixture(t);
  input(move(0,200));
  tick(208);
  const end=move(20,216);
  input(end);
  tick(217);
  assert.deepEqual(events[1],move(10,216));
  assert.deepEqual(calls.slice(-3),['input','request','tiles']);
  tick(225);
  tick(233);
  assert.equal(events[2],end);
  assert.equal(events.length,3);
});

test('matching refresh, stale samples and long frames use raw positions',async t=>{
  const {input,events,tick}=await fixture(t,16);
  input(move(0,200));
  input(move(8,216));tick(217);
  input(move(10,248));tick(268);
  input(move(4,272));tick(273);
  assert.deepEqual(events.map(e=>e.clientX),[0,8,10,4]);
});

test('release, blur, reset and modified gestures never replay an old target',async t=>{
  const {input,events,tick,reset}=await fixture(t);
  input(move(0,200));tick(208);input(move(8,216));tick(216);
  input({type:'mouseup'});tick(224);
  assert.deepEqual(events.map(e=>e.clientX),[0,4,8,undefined]);
  input(move(10,230));input(move(18,246));reset();
  input({...move(99,249),ctrlKey:true});input({type:'blur'});tick(250);
  assert.deepEqual(events.slice(4).map(e=>e.clientX),[10,18,99,undefined]);
});

test('touch midpoint keeps identifiers and flushes before multitouch or cancellation',async t=>{
  const {input,events,tick}=await fixture(t);
  input(finger(0,200));tick(208);
  const end=finger(12,216);
  input(end);tick(216);
  assert.deepEqual(events[1],finger(6,216));
  const multi={...end,touches:[...end.touches,...finger(30,219,2).touches]};
  input(multi);input({type:'touchcancel'});tick(224);
  assert.equal(events[2],end);
  assert.equal(events[3],multi);
  assert.equal(events.length,5);
});

test('bursts preserve packet order and reversals never overshoot',async t=>{
  const {input,events,tick}=await fixture(t);
  input(move(0,200));tick(208);
  input(move(20,216));tick(216);
  input(move(4,220));input(move(-2,222));tick(224);
  assert.deepEqual(events.map(e=>e.clientX),[0,10,20,4,-2]);
});
