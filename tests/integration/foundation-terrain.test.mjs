import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {foundationIndex,foundationWeight,foundationTerrain,terrarium}=await source('src/foundation-terrain.ts');
const square=(x,y,size)=>[[x-size,y-size],[x+size,y-size],[x+size,y+size],[x-size,y+size]];
const lot={id:'test',origin:[0,0],scale:[111320,111320],replace:[square(0,0,.0001)]};

test('level inside rigid foundations, then blend continuously into the original terrain',()=>{
  const rings=[square(0,0,10),square(80,0,5)];
  for(const x of [0,10,15,80])assert.equal(foundationWeight(rings,x,0),1);
  assert.equal(foundationWeight(rings,25,0),.5);
  for(const x of [35,45,110])assert.equal(foundationWeight(rings,x,0),0);
  assert.equal(foundationWeight(rings.slice().reverse(),25,0),.5);
});

test('the terrain index covers tile boundaries and honors later catalog additions',()=>{
  const regions=[{...lot,terrain:'survey.bkh'},{...lot,replace:undefined},{...lot,surveyContext:true}];
  const index=foundationIndex(()=>regions),mid=2**14;
  assert.equal(index({z:15,x:mid,y:mid}).length,0);
  regions.push(lot);
  for(const z of [14,15])for(const i of [-1,0])for(const j of [-1,0]){
    const [hit]=index({z,x:2**(z-1)+i,y:2**(z-1)+j});
    assert.equal(hit.region,lot);
  }
  assert.equal(index({z:13,x:4096,y:4096}).length,0);
  assert.equal(index({z:15,x:mid+1,y:mid}).length,0);
});

test('only matching public elevation requests are transformed',()=>{
  const f=foundationTerrain(()=>[lot]);
  assert.deepEqual(f.tile(terrarium+'15/16384/16384.png'),{z:15,x:16384,y:16384});
  for(const url of ['https://example.org/15/16384/16384.png',terrarium+'13/4096/4096.png',
    terrarium+'15/16390/16384.png',terrarium+'15/16384/16384.pbf'])assert.equal(f.tile(url),undefined);
});

test('a footprint crossing the dateline is local to the adjacent tiles',()=>{
  const region={...lot,origin:[179.99995,.0001],replace:[[[179.9998,.0002],[-179.99995,.0002],[-179.99995,0],[179.9998,0]]]};
  const index=foundationIndex(()=>[region]);
  for(const x of [32767,0])assert.equal(index({z:15,x,y:16383})[0].region,region);
  assert.equal(index({z:15,x:16384,y:16383}).length,0);
});
