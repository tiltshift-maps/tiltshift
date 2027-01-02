import {build} from 'esbuild'
import assert from 'node:assert/strict'
import fs from 'node:fs'
const bundle=await build({stdin:{contents:"export {installMesh,prepareModel} from './src/tiles/mesh-upload';export {MeshBatch} from './src/gpu/batch'",resolveDir:process.cwd()},format:'esm',platform:'node',bundle:true,write:false})
const {installMesh,prepareModel,MeshBatch}=await import('data:text/javascript;base64,'+Buffer.from(bundle.outputFiles[0].contents).toString('base64'))
installMesh(new WebAssembly.Module(fs.readFileSync('native/mesh.wasm')),true)
globalThis.GPUBufferUsage={VERTEX:1,INDEX:2}
let joined=0,total=0,seed=731
const r=()=>seed=(Math.imul(1664525,seed)+1013904223)>>>0
for(const n of [1,3,16,241,2048,65535,65536,262144])for(const T of [Uint16Array,Uint32Array])for(const plain of [0,1])for(const dup of [0,1]){
 const data=new Uint32Array(n*8)
 for(let i=0;i<n;i++){
  for(let j=0;j<(plain?5:8);j++)data[8*i+j]=r()
  if(dup&&i%3)data.copyWithin(8*i,8*(i-1),8*i)
 }
 const mesh={vertices:data.buffer,indices:T.from({length:n*3},()=>r()%n),instances:[],labels:[],field:{values:new Uint8Array()}}
 prepareModel(mesh)
 const got=structuredClone(mesh,{transfer:[...new Set([mesh.vertices,mesh.indices.buffer])]})
 const device={limits:{maxBufferSize:1<<28},createBuffer({size}){const a=new ArrayBuffer(size);return {size,getMappedRange:()=>a,unmap(){},destroy(){assert.ok(!this.dead);this.dead=true}}}}
 const batch=new MeshBatch(device,{upload(){}},got)
 const bytes=batch.vertices.getMappedRange()
 assert.equal(batch.vertices,batch.indices)
 assert.deepEqual(new Uint8Array(bytes,0,batch.vertexBytes),new Uint8Array(got.vertices,0,batch.vertexBytes))
 assert.deepEqual(new TFor(got.indices,bytes,batch.indexOffset),got.indices)
 function TFor(view,buf,offset){return new view.constructor(buf,offset,view.length)}
 assert.equal(batch.vertexCount,batch.vertexBytes/(got.prepared.plain?20:32))
 if(got.prepared.indexOffset)joined++
 batch.destroy();total++
}
console.log({total,joined})
