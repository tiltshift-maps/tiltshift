import test from 'node:test';
import assert from 'node:assert/strict';
import {PbfReader,PbfWriter} from 'pbf';
import {VectorTile} from '@mapbox/vector-tile';
import {source} from '../modules.mjs';

const {split,plotID}=await source('src/plots.ts');
const {lotRegion}=await source('src/lot.ts');

const n=2**14,at=[2.36,48.857],scale=[73300,111200];
const place=([lng,lat])=>[(lng+180)/360*n,(.5-Math.log(Math.tan(Math.PI/4+lat*Math.PI/360))/(2*Math.PI))*n];
const [x,y]=place(at).map(Math.floor);
const home=(id,dx)=>lotRegion({id,name:id,origin:[at[0]+dx/scale[0],at[1]],scale,attribution:[],
  place:{id,name:id,center:at,zoom:20,pitch:60,bearing:0,altitude:0},
  ground:[[-10,-15],[10,-15],[10,15],[-10,15]],replace:[[[-6,-5],[6,-5],[6,6],[-6,6]]]});
/** A rectangle in metres from the middle, clockwise on screen. */
const box=(l,b,r,t)=>[[l,t],[r,t],[r,b],[l,b]].map(([e,m])=>{
  const p=place([at[0]+e/scale[0],at[1]+m/scale[1]]);
  return [Math.round((p[0]-x)*4096),Math.round((p[1]-y)*4096)];
});
const zigzag=v=>v<0?-2*v-1:2*v;
const geometry=rings=>{
  const out=[];let px=0,py=0;
  for(const ring of rings){
    ring.forEach(([u,v],i)=>{
      if(!i)out.push(9);else if(i===1)out.push((ring.length-1)<<3|2);
      out.push(zigzag(u-px),zigzag(v-py));px=u;py=v;
    });
    out.push(15);
  }
  return out;
};
const layer=(name,features)=>(_,pbf)=>{
  pbf.writeVarintField(15,2);pbf.writeStringField(1,name);
  for(const {id,rings} of features)pbf.writeMessage(2,(_,p)=>{
    if(id!==undefined)p.writeVarintField(1,id);
    p.writePackedVarint(2,[0,0]);p.writeVarintField(3,3);p.writePackedVarint(4,geometry(rings));
  });
  pbf.writeStringField(3,'render_height');
  pbf.writeMessage(4,(_,p)=>p.writeVarintField(4,12));
  pbf.writeVarintField(5,4096);
};
const tile=(...layers)=>{
  const pbf=new PbfWriter();
  for(const l of layers)pbf.writeMessage(3,l);
  return pbf.finish().slice().buffer;
};
const read=(buffer,name='building')=>{
  const l=new VectorTile(new PbfReader(new Uint8Array(buffer))).layers[name];
  return Array.from({length:l.length},(_,i)=>{
    const f=l.feature(i);
    return {id:f.id,properties:f.properties,rings:f.loadGeometry().map(r=>r.slice(0,-1).map(p=>[p.x,p.y]))};
  });
};

const house=box(-6,-5,6,6),far=box(60,-5,80,10),block=box(-70,-30,-30,10),yard=box(-60,-20,-40,0).reverse();

test('a replaced building leaves the feature that it shares with others',()=>{
  const lot=home('home',0),raw=tile(layer('building',[{id:40,rings:[block,yard,house,far]},{id:50,rings:[box(20,20,30,30)]}]));
  const found=read(split(raw,x,y,[lot]));
  assert.deepEqual(found.map(f=>f.id),[40,plotID(lot),50]);
  assert.deepEqual(found[0].rings,[block,yard,far]);
  assert.deepEqual(found[1].rings,[house]);
  assert.ok(found.every(f=>f.properties.render_height===12));
  assert.ok(Number.isSafeInteger(plotID(lot)));
});

test('neighboring lots each take their own building',()=>{
  const lots=[home('a',0),home('b',70)],found=read(split(tile(layer('building',[{id:40,rings:[house,far]}])),x,y,lots));
  assert.deepEqual(found.map(f=>[f.id,f.rings]),[[plotID(lots[0]),[house]],[plotID(lots[1]),[box(64,-5,76,6)]]].map(
    ([id],i)=>[id,[i?far:house]]));
});

test('everything else in the tile keeps its bytes',()=>{
  const raw=tile(layer('water',[{id:1,rings:[house]}]),layer('building',[{id:40,rings:[block,far]}]));
  assert.deepEqual(new Uint8Array(split(raw,x,y,[home('home',0)])),new Uint8Array(raw));
});

test('a damaged tile is reported',()=>{
  const raw=tile(layer('building',[{id:40,rings:[house,far]}]));
  assert.throws(()=>split(raw.slice(0,-3),x,y,[home('home',0)]),/tile/);
});

test('a shared podium has its own coverage test without taking its neighbor or losing a hole',async()=>{
  const {replacedRoofs}=await source('src/world.ts');
  const lots=[home('west',-24),home('middle',0),home('east',24)];
  const podium=box(-48,-5,48,6),hole=box(9,-2,14,3).reverse();
  const raw=tile(layer('building',[{id:40,rings:[podium,hole,far]}]));
  assert.deepEqual(split(raw,x,y,lots.slice(0,2)),raw);
  assert.deepEqual(split(raw,x,y,[lots[0],lots[0],lots[1]]),raw);
  const result=split(raw,x,y,lots);
  const [neighbor,host]=read(result);
  assert.deepEqual(neighbor.rings,[far]);
  assert.equal(neighbor.id,40);
  assert.deepEqual(host.rings,[podium,hole]);
  assert.ok(Number.isSafeInteger(host.id)&&host.id!==40);
  assert.deepEqual(split(raw,x,y,[...lots].reverse()),result);
  const owner={...home('owner',0),replace:lots.flatMap(lot=>lot.replace)};
  assert.equal(read(split(raw,x,y,[...lots,owner]))[1].id,plotID(owner));
  const layerData=new VectorTile(new PbfReader(new Uint8Array(result))).layers.building;
  const roofs=[0,1].map(i=>{
    const f=layerData.feature(i).toGeoJSON(x,y,14);
    return {id:f.id,rings:[f.geometry.coordinates[0]]};
  });
  assert.deepEqual(replacedRoofs(lots,roofs),[host.id]);
  assert.deepEqual(replacedRoofs(lots.slice(1),roofs),[]);
  assert.deepEqual(replacedRoofs(lots,[...roofs,{...roofs[0],id:host.id}]),[]);
});

test('give an anonymous shared host an ID but retain existing IDs across clipped tiles',()=>{
  const lots=[home('west',-12),home('east',12)];
  const rings=[box(-30,-5,30,6)];
  const raw=tile(layer('building',[{id:40,rings}]));
  assert.deepEqual(split(raw,x,y,lots),raw);
  const [host]=read(split(tile(layer('building',[{rings}])),x,y,lots));
  assert.ok(Number.isSafeInteger(host.id));
  assert.deepEqual(host.rings,rings);
});
