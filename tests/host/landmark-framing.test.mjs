import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {Camera,fitLandmark,fitStreet,sanitized}=await source('src/camera.ts');
const {streetView}=await source('src/catalog.ts');
const city={origin:[-74,40.735],scale:[84420,111000],bounds:[-1000,-1000,1000,1000]};
const width=1024,height=1366,focal=1.58*height;
const camera=(v,c=city)=>new Camera(c,v,width,height);
const view={bearing:33,pitch:46,zoom:21.8,center:[-73.999,40.736],altitude:21};
function same(a,b,tolerance=1e-7){
  assert.equal(a.length,b.length);
  a.forEach((v,i)=>assert.ok(Math.abs(v-b[i])<tolerance,v+' != '+b[i]));
}

test('a tall viewport can still use the saved eye and direction at the zoom limit',()=>{
  const before=camera(view);
  const framed=fitLandmark(city,view,focal);
  const after=camera(sanitized(city,framed));
  assert.equal(framed.zoom,21.5);
  assert(framed.altitude>0&&framed.altitude<view.altitude);
  same(before.eye,after.eye);
  same(before.forward,after.forward);
  assert.deepEqual(view.center,[-73.999,40.736]);
});

test('when a street is too narrow for a longer lens, rise above the same eye position',()=>{
  for(const altitude of [0,4,9])for(const bearing of [-179,-23,0,90,140])for(const pitch of [0,42,66]){
    const v={...view,zoom:22.85,pitch,bearing,altitude};
    const start=camera(v);
    const capped=fitLandmark(city,v,focal);
    assert.equal(capped.zoom,21.5);
    assert.equal(capped.bearing,bearing);
    assert(capped.altitude<1e-9&&capped.pitch>=0&&capped.pitch<=pitch);
    const end=camera(capped);
    same(start.eye.slice(0,2),end.eye.slice(0,2));
    assert(end.eye[2]>start.eye[2]);
    const host=fitStreet(streetView(v,city,focal));
    same(end.eye,camera(host).eye);
    same(end.forward,camera(host).forward);
  }
});

test('ordinary presets, caller zoom overrides and arbitrary jumps keep their prior behavior',()=>{
  const v={...view,zoom:21.5};
  assert.equal(fitLandmark(city,v,focal),v);
  assert.equal(fitStreet(v),v);
  assert.equal(fitStreet(view,22),view);
  assert.equal(fitStreet(view,19),view);
  assert.equal(fitStreet(view,21.6).zoom,21.6);
  assert.equal(sanitized(city,view).pitch,view.pitch);
});

test('sliding an elevated focus accounts for the street grade beneath the new target',()=>{
  const slope={...city,relief:{width:2,height:2,x:-200,y:-200,step:400,values:[40,60,80,100]}};
  const fixed=fitLandmark(slope,view,focal);
  same(camera(view,slope).eye,camera(fixed,slope).eye);
});
