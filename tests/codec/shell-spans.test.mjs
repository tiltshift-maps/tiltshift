import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from '../modules.mjs';

const {Mesh,UP}=await source('src/mesh.ts');
const rect=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
// Calling cut once per loop takes the scalar path. Compare the complete
// geometry, including interpolated UVs, material flags and triangle order.
function compare(build,rings,compact=false){
  const run=batch=>{
    const m=new Mesh(undefined,compact);
    build(m);
    if(batch)m.cut(rings,'shell');
    else for(const ring of rings)m.cut([ring],'shell');
    return m.finish();
  };
  assert.deepEqual(run(true),run(false));
}
function triangle(m,x,y,type,w=3){
  const v=(dx,dy)=>m.vertex(x+dx,y+dy,8+dx*.5,UP,type|0x1000000,dx,dy,5,9);
  m.raw(v(0,0),v(w,0),v(0,w));
}

test('shell masks preserve unaffected spans when an earlier span shrinks or expands',()=>{
  const rows=m=>{
    for(let i=0;i<1024;i++){
      const block=i>>5;
      triangle(m,4*(i%32),4*block,block===4?14:block===8?64:32+block%32);
    }
  };
  const masks=[
    rect(-1,-1,130,4), // remove the entire first span
    rect(124.5,122,1,8), // split at the far end
    rect(30,22,48,60),rect(25,30,53,11),rect(-1,0,129,12),
    rect(0,30,128,6),rect(256,256,10,10),rect(0,0,128,128)
  ];
  for(const compact of [true,false]){
    compare(rows,masks.slice(0,-1),compact);
    compare(rows,masks,compact);
  }
});

test('splits may grow the output index buffer before copying a skipped suffix',()=>{
  compare(m=>{
    for(let i=0;i<1024;i++)triangle(m,i<512?0:46,0,47,20);
  },[rect(1,1,4,4),rect(1,1,4,4),rect(0,0,2,2),rect(50,0,2,2),rect(30,18,10,5)]);
});

test('multiple oblique masks agree with independent cuts around span boundaries',()=>{
  let state=17;
  const random=()=>((state=(Math.imul(1664525,state)+1013904223)>>>0)/2**32);
  for(const size of [511,512,513,1025]){
    const triangles=Array.from({length:size},(_,i)=>[
      (i>>5)*4+random(),random()*5-2,[14,32,47,48,63,64,68][i%7],1+random()*3
    ]);
    const rings=Array.from({length:19},()=>{
      const x=random()*size/8-1,y=random()*6-2;
      return [[x,y],[x+3,y-1],[x+1,y+5],[x-2,y+3]];
    });
    compare(m=>{for(const t of triangles)triangle(m,...t)},rings);
  }
});
