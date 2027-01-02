import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {visibleCells,visitRequests,openingCells,limits,mobile}=await source('src/tiles/spatial.ts');
const {selectResidents,PageTable}=await source('src/tiles/pages.ts');
const {groundAt,overview}=await source('src/terrain.ts');

function view(model={}){
  // A graded bed straddles x=0. Both shoulders are high enough to hide
  // the paint when the 256 m sampling misses the bed at x=64.
  const width=513,height=257,step=32;
  const relief={x:-8192,y:0,step,width,height,values:new Int16Array(width*height).fill(8)};
  for(let j=0;j<height;j++)relief.values[j*width+258]=0;
  const surface={position:[64,1024,0],height:.28,radius:560,...model};
  return {city:{bounds:[-8192,0,8192,8192],landmarks:[surface],relief},
    target:[64,1024,0],mpp:10,focal:800,depth:()=>8000,intersects:()=>true,ground:()=>[64,1024]};
}
function requests(roots){
  const keys=[];
  visitRequests(roots,c=>keys.push(c.key));
  return keys;
}
test('a graded surface gets its native districts on both sides of a parent seam',()=>{
  const c=view(),g=c.city.relief;
  assert.ok(groundAt(overview(g),64,1024)>groundAt(g,64,1024)+.28);
  for(const budget of [limits,mobile]){
    const roots=visibleCells(c,budget);
    assert.deepEqual(requests(roots),['1/-1_0','0/-1_0','1/0_0','0/0_0']);
    assert.equal(openingCells(c,budget)[0].key,'1/0_0');
    const table=new PageTable(c.city.bounds);
    for(const n of [0,1,2]){
      const resident=new Set(['0/-1_0','0/0_0',...['1/-1_0','1/0_0'].slice(0,n)]);
      const {active,partial,missing}=selectResidents(roots,[],key=>resident.has(key));
      assert.equal(missing,0);
      assert.equal(partial.size,n);
      assert.equal(active.length,n+2);
      const mask=table.forCells(active)[1];
      assert.equal(mask.replaced(-64,1024),n>0);
      assert.equal(mask.replaced(64,1024),n>1);
      assert.equal(mask.replaced(64,4096),false);
    }
  }
});
test('ordinary, moving, off-screen and tiny landmarks leave the overview alone',()=>{
  const flat=view(),far=view(),away=view();
  delete flat.city.relief;
  far.depth=()=>50000;
  away.intersects=(_x,_y,r)=>r>1000;
  for(const c of [view({height:30}),view({radius:40}),view({motion:[{}]}),flat,far,away])
    assert.deepEqual(requests(visibleCells(c)),['0/-1_0','0/0_0']);
});
