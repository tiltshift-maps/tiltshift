import {test} from 'node:test';
import assert from 'node:assert/strict';
import {EventEmitter} from 'node:events';
import {publishViewAtRest} from './settle.js';

function fixture(){
  const map = new EventEmitter(), win = new EventTarget(), element = new EventTarget();
  element.ownerDocument = {defaultView:win};
  map.isMoving = () => false;
  map.getCanvasContainer = () => element;
  const seen = [];
  publishViewAtRest(map, event => seen.push(event));
  function pointer(type,id=1){
    const target=type==='pointerdown'?element:win;
    target.dispatchEvent(Object.assign(new Event(type),{pointerId:id}));
  }
  return {pointer,map,seen};
}

test('an uninterrupted move publishes immediately with the original privacy flags',()=>{
  const {map,seen}=fixture(),event={geolocateSource:true};
  map.emit('moveend',event);
  assert.equal(seen[0],event);
});

test('replacing a glide with another drag skips the intermediate location',()=>{
  const {map,pointer,seen}=fixture();
  pointer('pointerdown');
  map.emit('moveend',{old:true});
  map.emit('movestart');
  pointer('pointerup');
  assert.deepEqual(seen,[]);
  map.emit('moveend',{final:true});
  assert.deepEqual(seen,[{final:true}]);
});

test('tap, cancel and blur release a stopped view once',()=>{
  for(const type of ['pointerup','pointercancel','blur']){
    const {map,pointer,seen}=fixture();
    pointer('pointerdown');
    map.emit('moveend',{tap:true});
    pointer(type);
    pointer('pointerup');
    assert.deepEqual(seen,[{tap:true}]);
  }
});

test('a pinch waits for both contacts and removal detaches window listeners',()=>{
  const {map,pointer,seen}=fixture();
  pointer('pointerdown',1);
  pointer('pointerdown',2);
  map.emit('moveend',{});
  pointer('pointerup',1);
  assert.equal(seen.length,0);
  pointer('pointerup',2);
  assert.equal(seen.length,1);
  pointer('pointerdown');
  map.emit('moveend',{});
  map.emit('remove');
  pointer('pointerup');
  assert.equal(seen.length,1);
});
