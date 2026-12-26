import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {groundMix,solidAt,survey}=await source('src/catalog.ts');
const host={getZoom:()=>17,getRoll:()=>0,getCenter:()=>({toArray:()=>[0,0]}),
  getCanvas:()=>({clientWidth:800,clientHeight:600}),unproject:()=>({toArray:()=>[0,0]})};
const region={bounds:[-4096,-4096,4096,4096],origin:[0,0],scale:[81000,111000],
  coverage:{width:32,height:32,values:Buffer.alloc(1024,255).toString('base64')},places:[]};

test('building-only surveys keep host streets even at the center of a large pack',()=>{
  const partial={...region,surveyContext:true};
  for(const zoom of [12,15,17,20]){
    assert.equal(groundMix(zoom,partial),0);
    assert.equal(solidAt(zoom,partial),Infinity);
  }
  assert.deepEqual(survey(host,[partial]),{region:partial,full:false});
});

test('ordinary city packs, explicitly complete packs and small lots keep their own ground',()=>{
  for(const full of [region,{...region,surveyContext:false}]){
    assert.equal(groundMix(17,full),1);
    assert.equal(survey(host,[full]).full,true);
  }
  assert.equal(groundMix(17,{...region,bounds:[-128,-128,128,128],surveyContext:true}),1);
});
