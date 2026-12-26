import test from 'node:test'
import assert from 'node:assert/strict'
import {hash} from 'node:crypto'
import {mkdir,mkdtemp,readFile,rm} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {firstScene,nearby,openingPair} from '../scripts/site.mjs'

test('the opening pair recovers every place in menu order and the complete served manifest',async t=>{
  const out=await mkdtemp(join(tmpdir(),'tiltshift-pair-'))
  t.after(()=>rm(out,{recursive:true,force:true}))
  await mkdir(out+'/start')
  const read=async file=>JSON.parse(await readFile(out+file,'utf8'))
  const first=JSON.parse(await readFile('dist/start/first.json','utf8'))
  const files=Object.fromEntries(Object.values(first).flatMap(home=>home.files.map(path=>
    [path.slice('/tiles/'.length),['asset',1,1]])))
  const near=await nearby(out,{pin:{id:'latest'},base:'https://tiles.example/p/',files,folders:['latest','old'],packed:1})
  const original=await read(near.files[near.host])
  assert.ok(near.pairs['new-york'])
  const large=new Set(original.cities.filter(c=>c.places.filter(p=>p.group!=='detail').length>=10).map(c=>c.id))
  assert.ok(large.size>1)
  const scene=await firstScene(out,near)
  assert.equal(scene.root,'https://tiles.example/p/latest/new-york/')
  assert.equal(scene.files['city.json'],near.pairs['new-york'])
  assert.equal(scene.files['terrain.bkh'],scene.root+'terrain.bkh')
  assert.equal(scene.files['overview.bka'],scene.root+'overview.bka')
  assert.equal(await firstScene(out,{pairs:{}}),undefined)
  for(const [id,file] of Object.entries(near.pairs)){
    const data=await readFile(out+file)
    assert.equal(file,'/start/'+hash('sha256',data).slice(0,20)+'.json')
    const {catalog,city,fields}=JSON.parse(data)
    const normal=await read(near.files[near.host.replace('catalog.json',id+'/city.json')])
    assert.deepEqual(city,normal)
    const region=catalog.cities.find(c=>c.id===id)
    region.places=region.places.map(i=>Object.fromEntries(fields.map(key=>[key,city.landmarks[i][key]])))
    const waiting=catalog.cities.filter(c=>c.later)
    assert.deepEqual(waiting.map(c=>c.id).sort(),[...large].filter(c=>c!==id).sort())
    for(const other of waiting){
      assert.deepEqual(other.places,[])
      other.places=await read(other.later)
      delete other.later
    }
    assert.deepEqual(catalog,original)
  }
})

test('a missing or differently described landmark leaves the original files in charge',()=>{
  const id='example',place={id:'stop',name:'Town Hall'}
  const catalog={cities:[{id,places:[place]}]}
  assert.equal(openingPair(catalog,{id,landmarks:[]}),undefined)
  assert.equal(openingPair(catalog,{id,landmarks:[{...place,name:'Station'}]}),undefined)
  assert.ok(openingPair(catalog,{id,landmarks:[{...place,height:40}]}))
  assert.deepEqual(catalog.cities[0].places,[place])
})
