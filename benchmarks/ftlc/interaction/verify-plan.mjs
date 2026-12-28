import assert from 'node:assert/strict'
globalThis.location={search:''}
await import(new URL('../../../.cache/ftlc-interaction/trial.js',import.meta.url))
const w=globalThis.__tiltshiftTrial.pass
const cap=w.capacity(),data=new Float64Array(w.memory.buffer,Number(w.inputRows()),8*cap)
const cmd=new Int32Array(w.memory.buffer,Number(w.commandBuffer()),cap*3+3)
let seed=31,random=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296)
let total=0
for(let i=0;i<1200;i++){
 const n=i<2?i:i<5?cap:Math.floor(random()*290),z=i%24
 const off=[],active=[]
 for(let j=0;j<n;j++){
 const min=i===2?0:Math.floor(random()*14),max=i===2?0:14+Math.floor(random()*9),hidden=i===2?false:random()<.1,pre=i===2?true:random()<.15
 data.set([min,max,+hidden,+pre],8*j)
 if(!hidden&&z>=min&&(!max||z<max)){active.push(j);if(pre)off.push(j)}
 }
 for(let terrain=0;terrain<2;terrain++){
 const opaque=terrain?[]:[...active].reverse()
 const ref=[3+off.length,3+off.length+opaque.length,3+off.length+opaque.length+active.length,...off,...opaque,...active]
 const len=w.planFrame(n,z,terrain)
 assert.equal(len,ref.length);assert.deepEqual(Array.from(cmd.subarray(0,len)),ref)
 total++
 }
}
assert.equal(w.planFrame(cap+1,13,0),-1)
console.log({total,cap})
