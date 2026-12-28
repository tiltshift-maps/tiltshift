import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {pacing,coalesce} from './pacing.mjs';
import {measure} from './measure.mjs';

test('FTLC gate coalesces bursts, rejects stale events, and never blocks release',async t=>{
  const bytes=readFileSync('.cache/ftlc-interaction/worker/pacing.wasm');
  t.mock.method(globalThis,'fetch',async()=>new Response(bytes));
  const gate=await pacing();
  gate.tick(0);gate.tick(16.67);
  assert.equal(gate.immediate(10,9,0),0);
  assert.equal(gate.immediate(10,9,1),1);
  assert.equal(gate.immediate(11,10,1),0);
  assert.equal(gate.immediate(27,25,1),1);
  assert.equal(gate.immediate(100,30,1),0);
  let rendered=0,scheduled=0;
  const request=new AbortController();
  const map={_frameRequest:request,triggerRepaint(){scheduled++},_render(){rendered++;this.triggerRepaint()}};
  const input=coalesce(map,await pacing());
  input({type:'mousemove',buttons:1,timeStamp:performance.now()});
  assert.ok(request.signal.aborted);
  assert.equal(rendered,1);
  assert.equal(scheduled,0);
  input({type:'mouseup'});
  assert.equal(rendered,2);
  assert.equal(scheduled,1);
  map.triggerRepaint();
  assert.equal(scheduled,2);
});

test('a stalled drag flushes queued work once without waiting for another animation tick',t=>{
  t.mock.timers.enable({apis:['setTimeout']});
  let rendered=0,scheduled=0;
  const map={_frameRequest:new AbortController(),triggerRepaint(){scheduled++},_render(){rendered++}};
  const input=coalesce(map,{immediate:(_now,_time,pending)=>pending});
  input({type:'touchmove',timeStamp:performance.now()});
  map.triggerRepaint();
  map.triggerRepaint();
  t.mock.timers.tick(17);
  assert.equal(rendered,1);
  t.mock.timers.tick(1);
  assert.equal(rendered,2);
  assert.equal(scheduled,0);
  map.triggerRepaint();
  assert.equal(scheduled,1);
  t.mock.timers.tick(100);
  assert.equal(rendered,2);
});

test('idle, cancelled and removed maps have no deferred draw',t=>{
  t.mock.timers.enable({apis:['setTimeout']});
  for(const end of ['idle','touchcancel','blur','remove']){
    let rendered=0,scheduled=0;
    const map={_frameRequest:new AbortController(),triggerRepaint(){scheduled++},_render(){rendered++}};
    const input=coalesce(map,{immediate:(_now,_time,pending)=>pending});
    input({type:'mousemove',buttons:1,timeStamp:performance.now()});
    if(end!=='idle')map.triggerRepaint();
    if(end==='remove')map._removed=true;
    else if(end!=='idle')input({type:end});
    t.mock.timers.tick(100);
    assert.equal(rendered,1);
    assert.equal(scheduled,end==='remove'||end==='idle'?0:1);
  }
});

test('input timestamps from a different time origin stay comparable',t=>{
  const listeners={};
  const layer={renderer:{upload(){}},getStats:()=>({}),backend:'webgpu'};
  const map={tiltshift:layer,painter:{context:{}},getCenter:()=>({toArray:()=>[0,0]}),getZoom:()=>15,
    on:(type,fn)=>{listeners[type]=fn},_render(){layer.renderer.upload()}};
  const frame=globalThis.requestAnimationFrame,cancel=globalThis.cancelAnimationFrame;
  t.after(()=>{
    if(frame)globalThis.requestAnimationFrame=frame;else delete globalThis.requestAnimationFrame;
    if(cancel)globalThis.cancelAnimationFrame=cancel;else delete globalThis.cancelAnimationFrame;
  });
  globalThis.requestAnimationFrame=()=>1;
  globalThis.cancelAnimationFrame=()=>{};
  const sample=measure(map,performance.timeOrigin-3000);
  sample.start();
  const timeStamp=performance.now()-12;
  listeners.drag({originalEvent:{timeStamp}});
  map._render();
  const data=sample.finish();
  assert.equal(data.input[0][0],timeStamp+3000);
  assert.ok(data.input[0][1]>=12);
  assert.equal(data.after.uploads,1);
});

test('fresh input takes the queued repaint and supersedes its deadline',t=>{
  t.mock.timers.enable({apis:['setTimeout']});
  let rendered=0;
  const map={_frameRequest:new AbortController(),triggerRepaint(){assert.fail('unexpected native request')},
    _render(){rendered++;this.triggerRepaint()}};
  const input=coalesce(map,{immediate:(_now,_time,pending)=>pending});
  const drag=()=>input({type:'mousemove',buttons:1,timeStamp:performance.now()});
  drag();
  t.mock.timers.tick(16);
  drag();
  t.mock.timers.tick(2);
  assert.equal(rendered,2);
  map._frameRequest=new AbortController();
  t.mock.timers.tick(16);
  assert.equal(rendered,2,'defer to the existing animation request');
  assert.equal(map._frameRequest.signal.aborted,false);
});


test('release presents a coalesced final move once, even when the next animation tick is late',t=>{
  t.mock.timers.enable({apis:['setTimeout']});
  for(const [move,end] of [['mousemove','mouseup'],['touchmove','touchend']]){
    let position=1,scheduled=0;
    const frames=[];
    const map={_frameRequest:new AbortController(),triggerRepaint(){scheduled++},_render(){frames.push(position)}};
    const input=coalesce(map,{immediate:()=>frames.length===0});
    input({type:move,buttons:1,timeStamp:performance.now()});
    t.mock.timers.tick(7);
    position=2;
    map.triggerRepaint();
    input({type:move,buttons:1,timeStamp:performance.now()});
    assert.deepEqual(frames,[1]);
    input({type:end});
    assert.deepEqual(frames,[1,2]);
    assert.equal(scheduled,0);
    input({type:end});
    t.mock.timers.tick(30);
    assert.deepEqual(frames,[1,2]);
    map.triggerRepaint();
    assert.equal(scheduled,1);
  }
});
