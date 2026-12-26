import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {surveyMatcher}=await source('src/world.ts');
const city={origin:[0,0],scale:[1,1],surveyContext:true};
function building(x=0,height=8,id=1){
  const ring=[[x,0],[x+6,0],[x+6,6],[x,6],[x,0]];
  return {id,properties:{render_height:height},geometry:{type:'Polygon',coordinates:[ring]}};
}
function roof(x=0,h=20){
  return {field:{x,y:0,width:6,height:6,step:1,values:new Uint16Array(36).fill(h*10)}};
}
const noFetch=()=>{throw Error('queried unchanged vector tiles');};

test('replacement tracks uploads, evictions, offsets and finer page masks',()=>{
  const match=surveyMatcher(),first=roof(),second=roof(10);
  assert.deepEqual(match(city,[],false,()=>[building(),building(10,8,2)]),[]);
  assert.deepEqual(match(city,[first],false,noFetch),[1]);
  assert.deepEqual(match(city,[first,second],false,noFetch),[1,2]);
  assert.deepEqual(match(city,[second],false,noFetch),[2]);
  second.offset=[-10,0,0];
  assert.deepEqual(match(city,[second],false,noFetch),[1]);
  second.field.cover={replaced:()=>true};
  assert.deepEqual(match(city,[second],false,noFetch),[]);
  delete second.field.cover;
  assert.deepEqual(match(city,[second],false,noFetch),[1]);
});

test('all fragments must be covered even when a tile adds another copy of an id',()=>{
  const match=surveyMatcher(),b=[roof()];
  assert.deepEqual(match(city,b,true,()=>[building()]),[1]);
  assert.deepEqual(match(city,b,true,()=>[building(),building(10)]),[]);
  assert.deepEqual(match(city,b,true,()=>[building(10)]),[]);
  assert.deepEqual(match(city,b,true,()=>[building()]),[1]);
  assert.deepEqual(match({...city,origin:[20,0]},b,false,()=>[building()]),[]);
});

test('a low surveyed podium cannot hide a tall world tower',()=>{
  const match=surveyMatcher(),low=roof(0,42);
  assert.deepEqual(match(city,[low],true,()=>[building(0,30)]),[1]);
  assert.deepEqual(match(city,[low],true,()=>[building(0,98)]),[]);
  assert.deepEqual(match(city,[roof(0,95)],false,noFetch),[1]);
  assert.deepEqual(match(city,[{...low,landmark:'tower'}],false,noFetch),[1]);
  assert.deepEqual(match({...city,terrain:'terrain.bin'},[low],true,()=>[building(0,98)]),[1]);
});
