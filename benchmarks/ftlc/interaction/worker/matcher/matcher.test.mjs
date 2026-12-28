import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {createMatcher} from './matcher.mjs';
import {verify} from './verify.mjs';

const bytes=readFileSync('.cache/ftlc-interaction/worker/match.wasm');
function roof(id,x,height){
  const rings=[[[x,0],[x+4,0],[x+4,4],[x,4]]];
  return {id,west:x,east:x+4,south:0,north:4,base:0,height,rings,clip:[-1,-1,20,20]};
}
test('FTLC preserves uncovered towers, page masks, distinct fragments and dirty fields',async()=>{
  const match=await createMatcher(bytes);
  const first=roof(1,0,20),tower=roof(2,0,100),outside=roof(1,10,20);
  const shapes=new Map([[1,[first,outside]],[2,[tower]]]);
  const field={x:0,y:0,step:1,width:4,height:4,values:new Uint16Array(16).fill(200)};
  const run=()=>match(shapes,[{field}],[first],[],true,.3);
  assert.deepEqual(run(),{hidden:[],walls:[tower]});
  field.values.fill(1000);
  assert.deepEqual(run(),{hidden:[2],walls:[]});
  field.cover={replaced:()=>true};
  assert.deepEqual(run(),{hidden:[],walls:[tower]});
  field.cover=undefined;
  assert.deepEqual(match(new Map([[1,[first]]]),[{field}],[first],[],true,.3).hidden,[1]);
});
test('verification rejects a mismatch and restores the reference cache',async()=>{
  const p=roof(1,0,5);
  const trial=verify(await createMatcher(bytes));
  trial.match(new Map([[1,[p]]]),[],[],[],true,.3);
  assert.equal(p.hidden,undefined);
  assert.throws(()=>trial.compare([1],[]),/diverged/);
});
