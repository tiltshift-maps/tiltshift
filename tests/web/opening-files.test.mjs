import assert from 'node:assert/strict'
import test from 'node:test'
import {source} from '../modules.mjs'

const {loadCatalog,openRegion}=await source('src/catalog.ts')
const fields=['id','name','center']
const city={version:1,id:'bay',landmarks:[
  {id:'palace',name:'The Palace',center:[12,8],radius:110},
  {id:'rail',name:'Station',center:[5,1],motion:[1,2]}
],store:{folders:['../../old/bay/']}}
const region={id:'bay',coverage:{width:1,height:1,values:'/w=='},places:[
  {id:'rail',name:'Station',center:[5,1]},{id:'palace',name:'The Palace',center:[12,8]}
]}
const other={...region,id:'river',places:[]}
const catalog={version:1,cities:[region,other]}
const compact={version:1,cities:[{...region,places:[1,0]},other]}
const bundle='/start/pair.json'
globalThis.__NEAR__={pairs:{bay:bundle}}
const {startFiles,initialCatalog,fillPlaces}=await import('../../site/ui/startup.js')
delete globalThis.__NEAR__
const options={preview:true,windows:{bay:[],river:[]}}
function serve(t,pair){
  const requests=[]
  t.mock.method(globalThis,'fetch',async(url,{signal}={})=>{
    requests.push(url)
    if(url===bundle)return pair(signal)
    if(url==='/tiles/catalog.json')return Response.json(catalog)
    if(url==='/tiles/bay/city.json')return Response.json(city)
    if(url==='/tiles/river/city.json')return Response.json({...city,id:'river'})
    throw Error('Unexpected '+url)
  })
  return requests
}
async function read(id='bay'){
  const menu=await initialCatalog(loadCatalog)
  assert.deepEqual(menu,catalog)
  const region=menu.cities.find(r=>r.id===id)
  return openRegion('/tiles/',region,new AbortController().signal,false,true).manifest
}

test('one opening transfer preserves menu order, model metadata and release paths',async t=>{
  const requests=serve(t,()=>Response.json({catalog:compact,city,fields}))
  startFiles('bay',options)
  assert.deepEqual(await read(),city)
  assert.deepEqual(requests,[bundle])
})

test('missing, truncated or mismatched opening files retry ordinary URLs',async t=>{
  const replies=[()=>{throw Error('offline')},()=>new Response('{'),()=>new Response(null,{status:404}),
    ()=>Response.json({catalog:compact,fields,city:{...city,id:'river'}})]
  const requests=serve(t,()=>replies.shift()())
  while(replies.length){
    requests.length=0
    startFiles('bay',options)
    assert.deepEqual(await read(),city)
    assert.deepEqual(requests,[bundle,'/tiles/catalog.json','/tiles/bay/city.json'])
  }
})

test('a new destination can abort the combined request without losing its catalog',async t=>{
  let waiting
  const requests=serve(t,signal=>new Promise((_,reject)=>{
    waiting=signal
    signal.addEventListener('abort',()=>reject(signal.reason))
  }))
  const redirect=startFiles('bay',options)
  redirect('river')
  assert.ok(waiting.aborted)
  assert.deepEqual(await read('river'),{...city,id:'river'})
  assert.deepEqual(requests,[bundle,'/tiles/river/city.json','/tiles/catalog.json'])
})

test('place-only links keep the catalog-first path',async t=>{
  const requests=serve(t,()=>assert.fail('unexpected opening pair'))
  startFiles(undefined,{...options,place:'rail'})
  assert.deepEqual(await read(),city)
  assert.deepEqual(requests,['/tiles/catalog.json','/tiles/bay/city.json'])
})

const stop={id:'mill',name:'Mill',center:[1,2]},address='/start/mill.json'
const full={version:1,cities:[region,{...other,places:[stop]}]}
const open=async()=>{
  startFiles('bay',options)
  return (await initialCatalog(loadCatalog)).cities.find(c=>c.id==='river')
}
function deferred(t,reply){
  const requests=[]
  t.mock.method(globalThis,'fetch',async url=>{
    requests.push(url)
    if(url===bundle)return Response.json({catalog:{version:1,cities:[compact.cities[0],{...other,later:address}]},city,fields})
    return reply(url)
  })
  return requests
}

test('places of another city arrive once, in the region that the map already has',async t=>{
  const requests=deferred(t,()=>Response.json([stop]))
  const river=await open()
  assert.deepEqual(river.places,[])
  const [a,b]=await Promise.all([fillPlaces(river),fillPlaces(river)])
  assert.ok(a===river&&b===river)
  assert.deepEqual(river,full.cities[1])
  await fillPlaces(river)
  assert.deepEqual(requests,[bundle,address])
})

test('missing places come from the complete catalog, and a failure can be retried',async t=>{
  let online=false
  const requests=deferred(t,url=>{
    if(!online)throw Error('offline')
    return url===address?new Response(null,{status:404}):Response.json(full)
  })
  const river=await open()
  await assert.rejects(fillPlaces(river))
  assert.equal(river.later,address)
  online=true
  await fillPlaces(river)
  assert.deepEqual(river,full.cities[1])
  assert.deepEqual(requests,[bundle,address,'/tiles/catalog.json',address,'/tiles/catalog.json'])
})
