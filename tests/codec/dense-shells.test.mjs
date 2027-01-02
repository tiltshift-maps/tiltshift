import assert from 'node:assert/strict';
import test from 'node:test';
import {binary,Kernel,same} from './compare.mjs';

const rect=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];
const mask=(x,y,w,h)=>({layers:['shell'],ring:rect(x,y,w,h)});

// A grid of buildings in cell (-1,0). Each row crosses multiple 32-triangle
// boundaries. Spans can become empty, expand or be skipped in later cuts.
function grid(side) {
  const out=[66,75,48,49,3,255,255,0,0]; // BK01
  const word=n=>out.push(n&255,(n>>8)&255);
  const point=(x,y)=>{word((x+256)*16);word((y-256)*16);};
  for(let i=0;i<side*side;i++){
    const x=(i%side)*12-480,y=Math.floor(i/side)*12+16,h=88+i%79;
    out.push(3,i%5,i%256,4);
    word(h);point(x+4,y+4);word(1);
    word(h);word(1);word(4);
    for(const p of rect(x,y,8,8))point(...p);
  }
  return new Uint8Array(out).buffer;
}

test('shell batches preserve every vertex and index across successive cuts',async()=>{
  const kernel=await Kernel.load(binary);
  kernel.city(undefined,[]);
  const masks=[mask(-481,15,200,12),mask(-305,186,10,15),
    mask(-469,31,52,2),mask(-481,15,200,12),mask(-470,36,75,17),
    {layers:['shell'],ring:[[-451,54],[-411,68],[-425,95],[-470,82]]},
    mask(-479,176,10,3),mask(-385,159,7,19)];
  for(const side of [7,8,16]){
    const tile=grid(side);
    const original=same(kernel,tile,[]);
    assert.equal(original.buildings,side*side);
    for(const n of [1,4,5,masks.length]){
      const cut=same(kernel,tile,masks.slice(0,n));
      assert.notEqual(cut.indices.length,original.indices.length);
    }
    same(kernel,tile,[...masks,mask(-500,0,300,300)]);
    same(kernel,tile,[]);
  }
});

test('repeated early cuts reuse the tile scratch space',async()=>{
  const kernel=await Kernel.load(binary);
  kernel.city(undefined,[]);
  const tile=grid(32);
  // Each cut alters a wall or a roof near the beginning of the buffer.
  // Keeping each discarded suffix until tile end would cost over 50 MiB.
  const masks=Array.from({length:512},(_,i)=>
    mask(-481+(i%32)*12,17+Math.floor(i/32)*12,3,4));
  const result=same(kernel,tile,masks);
  assert.equal(result.buildings,1024);
  assert.ok(kernel.peak<24*1024*1024,`peak of ${kernel.peak} bytes`);
  same(kernel,grid(8),masks.slice(0,6));
});

test('successive roof cuts keep the clipped building and its neighbors selectable and tintable',async()=>{
  const kernel=await Kernel.load(binary);
  kernel.city(undefined,[]);
  for(const side of [3,16]){
    const tile=grid(side);
    const {field:before}=same(kernel,tile,[]);
    // Split the first roof twice. A later cut uses corners made by an earlier
    // cut. Cover both the scalar path and batches with a compacted vertex map.
    const masks=[mask(-481,17,3,4),mask(-480,19,4,2),mask(-481,15,2,10),
      mask(-479,16,2,2),mask(-479,17,1,1)];
    for(const count of [1,2,5]){
      const mesh=same(kernel,tile,masks.slice(0,count));
      const {owners,spans,values}=mesh.field;
      const used=new Set(owners);
      for(let i=1;i<=side*side;i++)assert.ok(used.has(i),'missing owner '+i);
      for(let i=0;i<owners.length;i++){
        assert.equal(!!owners[i],!!values[i]);
        if(before.owners[i]>1)assert.equal(owners[i],before.owners[i]);
      }
      // Painting a selected building fills exactly its vertex interval.
      const words=new Uint32Array(mesh.vertices);
      const mapped=new Uint16Array(words.length/8);
      for(let k=0;k<spans.length;k+=6)mapped.fill(1+k/6,spans[k+4],spans[k+5]);
      for(let j=0;j<mesh.indices.length;j+=3){
        const owner=mapped[mesh.indices[j]];
        assert.ok(owner);
        for(let n=j;n<j+3;n++){
          const v=mesh.indices[n];
          assert.equal(mapped[v],owner);
          assert.equal((words[v*8+4]>>>8)&255,owner-1);
        }
      }
    }
  }
});
