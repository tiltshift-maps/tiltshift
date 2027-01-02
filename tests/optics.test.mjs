import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';

const {Camera,dot}=await source('src/camera.ts');
const {reflection}=await source('src/gl/reflection.ts');
const city={origin:[-74,40.7],scale:[84500,111000],landmarks:[]};
const view={center:city.origin,altitude:6,bearing:19,pitch:61,zoom:19};
const c=new Camera(city,view,600,368);
const close=(a,b)=>assert.ok(Math.abs(a-b)<1e-6,JSON.stringify({a,b}));

const slope={...city,bounds:[-200,-200,200,200],
  relief:{step:100,width:2,height:2,x:0,y:0,values:new Int16Array([8,16,20,28])}};
const lens={eye:[-74,40.7,1.5],target:[-73.999,40.7005,14],fieldOfView:17.4};

test('a shot can look up and anchor both endpoints above a sloping street',()=>{
  for(const datum of ['city','ground']){
    const shot={...lens,datum};
    const v=Camera.fromShot(slope,shot,1000,560);
    const h=datum==='city'?0:2+.845*2+.555*3;
    close(v.eye[2],datum==='city'?1.5:3.5);
    close(v.target[2],14+h);
    close(v.eye[0],0);close(v.eye[1],0);
    close(v.target[0],84.5);close(v.target[1],55.5);
    assert.ok(v.view.pitch>90);
    assert.ok(v.shot.visibility>=1450);
    assert.equal(shot.visibility,undefined);
    const resized=Camera.fromShot(slope,v.shot,390,844);
    close(resized.focal/v.focal,844/560);
    close(resized.distance,v.distance);
    const p=resized.project(84.5,55.5,resized.view.altitude);
    close(p[0],195);close(p[1],422);
    const mirror=new Camera(slope,v.view,v.width,v.height,1,v.shot);
    close(mirror.focal,v.focal);
    close(v.eye[2]+mirror.eye[2],2);
    close(mirror.far,v.far);
  }
});

test('a shot rejects invalid optics and cannot mutate in place after framing',()=>{
  for(const change of [{datum:'map'},{eye:[0,0,0]},{target:lens.eye},{target:[0,0,0]},
    {target:[1,2,NaN]},{visibility:99},{visibility:30001},{fieldOfView:3},{fieldOfView:111}]){
    assert.throws(()=>Camera.fromShot(slope,{...lens,...change},390,844),RangeError);
  }
  const input=structuredClone(lens);
  const framed=Camera.fromShot(slope,input,390,844);
  input.eye[1]=0;
  input.target[2]=0;
  assert.equal(framed.shot.eye[1],40.7);
  assert.equal(framed.shot.target[2],14);
});

test('a point and its reflection meet exactly on the water',()=>{
  for(const level of [0,8.9,-13.5]) {
    const m=new Camera(city,view,c.width,c.height,level);
    close(c.eye[2]+m.eye[2],2*level);
    close(dot(m.forward,m.up),0);
    const a=c.project(8,1,level),b=m.project(8,1,level);
    close(a[0],b[0]);close(a[1],b[1]);
    const p=c.project(3,2,level-5),q=m.project(3,2,level+5);
    close(p[0],q[0]);close(p[1],q[1]);
  }
});

test('a vertical mirror leaves the plane fixed and flips the eye',()=>{
  const m=new Camera(city,view,c.width,c.height,[1,0,-1]);
  close(c.eye[0]+m.eye[0],2);
  close(c.eye[2],m.eye[2]);
  const a=c.project(1,0,4),b=m.project(1,0,4);
  close(a[0],b[0]);close(a[1],b[1]);
});

test('the modeled basin wins over a coarser, lower water polygon',()=>{
  const pooled=[
    {water:new Float32Array([0,0,8.4,12,350])},
    {landmark:'basin',water:new Float32Array([1,0,9.2,11,169,-1,0,9.2,12,179])}
  ];
  const optics=reflection(c,pooled,true);
  close(optics.plane[2],9.2);
  assert.ok(optics.water);
  assert.equal(reflection(c,[]),undefined);
  assert.equal(reflection(new Camera(city,{...view,pitch:0},600,368),pooled),undefined);
  assert.equal(reflection(c,[{water:new Float32Array([75000,0,0,21,240])}]),undefined);
});

test('map ground separation is bounded by the pixel footprint and disabled for shots',()=>{
  for(const [w,h] of [[390,844],[900,620],[1920,1080]]){
    for(const zoom of [11,14,16,19]){
      const camera=new Camera(city,{...view,zoom},w,h);
      const {near,far,focal,groundBiasLimit:q}=camera;
      const b=2*near*far/(far-near);
      assert.ok(q>0 && q/(b-q)*focal<=1/12);
    }
    assert.equal(Camera.fromShot(slope,lens,w,h).groundBiasLimit,0);
  }
});
