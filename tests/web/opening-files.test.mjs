import assert from 'node:assert/strict'
import test from 'node:test'
import {source} from '../modules.mjs'
import {surveyLinks} from '../../site/ui/survey-links.js'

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
globalThis.__NEAR__={pairs:{bay:bundle},later:{river:'/start/river.json'}}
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

test('the current page resolves shared place lists and still accepts inline paths',async t=>{
  let later=true
  const requests=serve(t,()=>Response.json({catalog:{...compact,cities:[compact.cities[0],{...other,later}]},city,fields}))
  for(const path of ['/start/river.json','/start/old.json']){
    startFiles('bay',options)
    const menu=await initialCatalog(loadCatalog)
    assert.equal(menu.cities[1].later,path)
    later='/start/old.json'
  }
  assert.deepEqual(requests,[bundle,bundle])
})

test('missing, truncated or mismatched opening files retry ordinary URLs',async t=>{
  const replies=[()=>Response.json({catalog:{...compact,cities:[compact.cities[0],{...other,id:'missing',later:true}]},city,fields}),
    ()=>{throw Error('offline')},()=>new Response('{'),()=>new Response(null,{status:404}),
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

test('a place in a survey without terrain or an overview only starts its manifest',async t=>{
  const requests=serve(t,()=>assert.fail('unexpected opening pair'))
  startFiles(undefined,{place:'rail'})
  assert.deepEqual(await read(),city)
  assert.deepEqual(requests,['/tiles/catalog.json','/tiles/bay/city.json'])
})

test('a survey with terrain and an overview still starts both files',async t=>{
  const requests=[]
  const supplied={...region,terrain:'terrain.bkh',overview:'overview.bka'}
  t.mock.method(globalThis,'fetch',async url=>{
    requests.push(url)
    if(url==='/tiles/catalog.json')return Response.json({version:1,cities:[supplied]})
    return Response.json(city)
  })
  startFiles(undefined,{place:'rail'})
  await initialCatalog(loadCatalog)
  assert.deepEqual(requests,['/tiles/catalog.json','/tiles/bay/city.json','/tiles/bay/terrain.bkh','/tiles/bay/overview.bka'])
})

test('an old city and place pair warms the matching survey even when a place ID repeats',async t=>{
  const requests=[]
  const moved={...region,id:'river',surveyContext:true,surveyOrigins:{old:['rail']}}
  t.mock.method(globalThis,'fetch',async url=>{
    requests.push(url)
    if(url==='/tiles/catalog.json')return Response.json({version:1,cities:[region,moved]})
    return Response.json({...city,id:'river'})
  })
  startFiles(undefined,{preferred:'old',place:'rail',preview:true})
  await initialCatalog(loadCatalog)
  assert.deepEqual(requests,['/tiles/catalog.json','/tiles/river/city.json'])
})

test('an opening pair keeps the source of deferred models without fetching the whole catalog',async t=>{
  const requests=[]
  const survey={...other,later:address,surveyContext:true,surveyOrigins:{old:['rail']}}
  t.mock.method(globalThis,'fetch',async url=>{
    requests.push(url)
    if(url===bundle)return Response.json({catalog:{version:1,cities:[compact.cities[0],survey]},city,fields})
    assert.equal(url,address)
    return Response.json([{...region.places[0],name:'Other station'}])
  })
  startFiles('bay',options)
  const {cities}=await initialCatalog(loadCatalog)
  const links=surveyLinks(cities)
  assert.deepEqual(links.resolve('old'),{city:'river',place:'rail'})
  assert.deepEqual(requests,[bundle])
  const destination=links.resolve('old','rail')
  const target=await fillPlaces(cities.find(c=>c.id===destination.city))
  assert.equal(target.places[0].name,'Other station')
  assert.equal(links.source(target.id,destination.place),'old')
  assert.equal(links.source('bay','rail'),'bay')
  assert.deepEqual(requests,[bundle,address])
})

import {packOpening,restoreOpening} from '../../site/ui/opening-columns.js'
const masks=[
  {ring:[[2,-3],[6,-3],[6,1],[2,1]],layers:['building']},
  {ring:[[2,-4],[7,-3],[6,2],[2,2]],layers:['shell']},
  {ring:[[-.019,5],[1,1],[3,3]],layers:['building','shell']}
]
function opening(){
  const landmarks=Array.from({length:8},(_,i)=>{
    const {id,name,center}=city.landmarks[i]??{id:'loft-'+i,name:'Loft '+i,center:[-74.00127014,40.851236]}
    return {id,name,group:'building',center:[...center],zoom:18.13,altitude:2,pitch:48,bearing:-25,
      position:[4+i,-1.001,i*.5],radius:20,height:16.88,file:'landmarks/'+id+'.bkm',
      order:40,frame:240,masks:structuredClone(masks),...(i===1?{motion:[1,2]}:{}),
      ...(i%2===0?{overview:'landmarks/'+id+'-small.bkm',detail:16}:{}),
    }
  })
  return {catalog:compact,fields,city:{...city,origin:[-73,40],scale:[84010.73,111031],landmarks}}
}

test('paired geometry preserves irregular masks, precision, menu order and optional fields',async t=>{
  const pair=opening(),original=JSON.stringify(pair)
  const text=packOpening(pair)
  assert.ok(text.length<original.length)
  const requests=serve(t,()=>new Response(text))
  startFiles('bay',options)
  assert.deepEqual(await read(),pair.city)
  assert.deepEqual(requests,[bundle])
  assert.equal(JSON.stringify(pair),original)
  const loaded=JSON.parse(text)
  restoreOpening(loaded.city)
  assert.equal(JSON.stringify(loaded),original)
  const [a,b]=loaded.city.landmarks
  assert.notEqual(a.masks[0].layers,b.masks[0].layers)
})

test('unrepresentable opening data keeps the original release file',()=>{
  for(const change of [
    m=>m.file='elsewhere.bkm',m=>m.position[0]=1.0001,m=>m.center[1]=1.000000011,
    m=>m.masks[0].ring[2][0]+=.00001,m=>m.overview='different.bkm',m=>delete m.height,
    m=>m.masks[0].future=true
  ]){
    const pair=opening()
    change(pair.city.landmarks[0])
    assert.equal(packOpening(pair),undefined)
  }
})

test('damaged columns retry both original URLs',async t=>{
  const text=packOpening(opening())
  const changes=[
    data=>data.format='future',data=>data.names.pop(),data=>data.d.pop(),
    data=>data.layers.length=0,data=>data.d.push(12),data=>data.d[1]=null,
    data=>data.extra[1]={id:'foreign'}
  ]
  const requests=serve(t,()=>{
    const bad=JSON.parse(text)
    changes.shift()(bad.city.landmarks)
    return Response.json(bad)
  })
  assert.ok(text)
  for(let i=changes.length;i>0;i--){
    startFiles('bay',options)
    assert.deepEqual(await read(),city)
    assert.deepEqual(requests.splice(0),[bundle,'/tiles/catalog.json','/tiles/bay/city.json'])
  }
})
