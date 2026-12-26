import test from 'node:test';
import assert from 'node:assert/strict';
import {source,json} from './modules.mjs';

const {hasTerrain,bindTerrain}=await source('src/world-terrain.ts');
const {cities}=json('tiles/catalog.json');
const usTerrain=(...args)=>hasTerrain(...args,'us');

test('US local views use world terrain except inside survey frames',()=>{
  const lots=json('site/ui/lots.json');
  for(const id of ['jackson-hole','somerset','ann-arbor-burton','hualalai','paris-eiffel-tower']){
    const {lot}=lots.find(item=>item.lot.id===id);
    const domestic=id!=='paris-eiffel-tower';
    assert.equal(usTerrain(...lot.origin,18,[lot]),domestic,id);
    // The Michigan survey contains the standalone Burton Tower.
    assert.equal(usTerrain(...lot.origin,18,[...cities,lot]),domestic&&id!=='ann-arbor-burton',id);
  }
  for(const city of cities)assert.equal(usTerrain(...city.origin,16,cities),false,city.id);
  assert.equal(usTerrain(360-149.9,61.2,9,cities),true);
  assert.equal(usTerrain(-110.83,43.59,8.99,cities),false);
  assert.equal(usTerrain(139.7,35.7,16,cities),false);
});

test('survey replacement rings hide roofs without enabling world terrain',()=>{
  const frame={origin:[-83.74,42.28],scale:[83000,111000],bounds:[-3000,-3000,3000,3000],
    replace:[[[-83.74,42.28],[-83.741,42.28],[-83.741,42.281]]]};
  const city={...frame,surveyContext:true};
  for(const scope of ['us','global']){
    assert.equal(hasTerrain(...frame.origin,17,[frame],scope),true);
    assert.equal(hasTerrain(...city.origin,17,[city],scope),false);
    assert.equal(hasTerrain(-84,42.28,17,[city],scope),true);
  }
});

test('global terrain covers views abroad and still skips survey frames',()=>{
  const world=(...args)=>hasTerrain(...args,'global');
  const {lot}=json('site/ui/lots.json').find(item=>item.lot.id==='paris-eiffel-tower');
  assert.equal(world(...lot.origin,18,[...cities,lot]),true);
  for(const at of [[139.7,35.7],[-43.21,-22.95],[179.9,-16.8],[-110.83,43.59]]){
    assert.equal(world(...at,16,cities),true,String(at));
    assert.equal(world(...at,8.99,cities),false,String(at));
  }
  for(const city of cities)assert.equal(world(...city.origin,16,cities),false,city.id);
});

test('terrain follows settled moves and leaves caller-owned terrain alone',()=>{
  const events={},sources=new Map();
  let terrain=null,clamp=false,zoom=15,changes=0;
  const map={
    getCenter:()=>({lng:-110.83,lat:43.59}),getZoom:()=>zoom,
    getCenterClampedToGround:()=>clamp,setCenterClampedToGround:v=>clamp=v,
    getSource:id=>sources.get(id),addSource:(id,s)=>sources.set(id,s),removeSource:id=>sources.delete(id),
    getTerrain:()=>terrain,setTerrain:t=>{terrain=t;changes++},triggerRepaint(){},
    on:(k,f)=>events[k]=f,once:(k,f)=>events[k]=f,off:k=>delete events[k]
  };
  bindTerrain(map,cities,'us');
  assert.equal(sources.get(terrain.source).encoding,'terrarium');
  assert.equal(terrain.exaggeration,1.25);
  assert.equal(clamp,true);
  events.moveend();
  assert.equal(changes,1);
  zoom=7;
  events.moveend();
  assert.equal(terrain,null);
  assert.equal(clamp,false);
  assert.equal(sources.size,0);
  events.webglcontextlost();
  zoom=15;
  events.moveend();
  assert.equal(terrain,null);
  events['style.load']();
  assert.equal(terrain.exaggeration,1.25);
  zoom=7;
  terrain={source:'custom'};
  events.moveend();
  assert.equal(terrain.source,'custom');
  events.remove();
  assert.equal(events.moveend,undefined);
});
