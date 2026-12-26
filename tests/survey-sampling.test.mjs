import test from 'node:test';
import assert from 'node:assert/strict';
import {source} from './modules.mjs';

test('row sampling matches the point-in-polygon rule on boundaries, holes and partial roofs',async()=>{
  const {surveyReplaces}=await source('src/survey-infill.ts');
  const {covered,inside}=await source('src/visibility.ts');
  const {replaced}=await source('src/access.ts');
  const box=[[0,0],[8,0],[8,8],[0,8],[0,0]];
  const hole=[[1.5,.5],[1.5,5.5],[5.5,5.5],[5.5,.5],[1.5,.5]];
  const cut=[[0,0],[8,0],[8,2.5],[3.5,2.5],[3.5,8],[0,8]];
  const diagonal=[[0,0],[8,8],[8,0],[0,0]];
  for(const rings of [[box],[box,hole],[cut],[diagonal],[diagonal.slice().reverse()]]){
    const field={x:0,y:0,width:8,height:8,step:1,values:new Uint16Array(64)};
    for(let n=0;n<=64;n++){
      let count=0,hits=0;
      for(let i=0;i<8;i++)for(let j=0;j<8;j++){
        const k=i+8*j,x=i+.5,y=j+.5;
        field.values[k]=(k*13)%64<n?90:0;
        if(inside(x,y,rings[0])&&!rings.slice(1).some(h=>inside(x,y,h))){
          count++;
          if(covered(field,x,y,1))hits++;
        }
      }
      assert.equal(surveyReplaces(rings,[{field}]),count>0&&hits/count>=replaced);
    }
  }
  assert.equal(surveyReplaces([],[]),false);
});

test('an unchanged outline reads current tile offsets, cover masks and heights',async()=>{
  const {surveyReplaces}=await source('src/survey-infill.ts');
  const rings=[[[10,10],[18,10],[18,18],[10,18]]];
  const field={x:0,y:0,width:2,height:8,step:1,values:new Uint16Array(16).fill(90)};
  const left={field,offset:[10,10,0]};
  const right={field,offset:[12,10,0]};
  // Two coincident batches cover 25% of this outline. Adjacent ones cover 50%.
  assert.equal(surveyReplaces(rings,[left,left]),false);
  assert.equal(surveyReplaces(rings,[left,right]),true);
  field.cover={replaced:x=>x>=1};
  assert.equal(surveyReplaces(rings,[left,right]),false);
  delete field.cover;
  right.offset=[18,10,0];
  assert.equal(surveyReplaces(rings,[left,right]),false);
  right.offset=[12,10,0];
  assert.equal(surveyReplaces(rings,[left,right]),true);
  field.values.fill(0);
  assert.equal(surveyReplaces(rings,[left,right]),false);
  assert.equal(surveyReplaces(rings,[]),false);
});
