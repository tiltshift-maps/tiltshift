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

test('a neighboring survey fringe cannot take a city center in either catalog order',()=>{
  const center={...region,surveyContext:true};
  const fringe={...center,coverage:{...center.coverage,values:Buffer.alloc(1024,26).toString('base64')}};
  assert.equal(survey(host,[fringe,center]).region,center);
  assert.equal(survey(host,[center,fringe]).region,center);
  assert.equal(survey(host,[fringe]).region,fringe);
  assert.equal(survey(host,[fringe,region]).region,region);
});

test('actual source cells take precedence over a deep but empty survey margin',()=>{
  const full=Buffer.alloc(32);
  // Center is cell (8,8) in the half-resolution occupancy grid.
  full[17]=1;
  const empty={...region,surveyContext:true,coverage:{...region.coverage,occupied:Buffer.alloc(32).toString('base64')}};
  const island={...empty,coverage:{...region.coverage,values:Buffer.alloc(1024,90).toString('base64'),occupied:full.toString('base64')}};
  for(const cities of [[empty,island],[island,empty]])assert.equal(survey(host,cities).region,island);
});
