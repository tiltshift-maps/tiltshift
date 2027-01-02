import test from 'node:test'
import assert from 'node:assert/strict'
import {hash} from 'node:crypto'
import {mkdir,mkdtemp,readFile,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {brotliDecompressSync} from 'node:zlib'
import {mapOpenings,openingPair} from '../../scripts/site.mjs'
import {restoreOpening} from '../../site/ui/opening-columns.js'
import {pack} from '../../scripts/delivery.mjs'
import worker from '../../hosting/worker.js'

async function folder(t){
  const dir=await mkdtemp(join(tmpdir(),'tiltshift-map-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  return dir
}

test('only the new map changes its opening URL, preserving all NYC models',async t=>{
  const dir=await folder(t)
  const start='/start/first.json'
  const catalog=JSON.parse(await readFile('tiles/catalog.json'))
  const city=JSON.parse(await readFile('tiles/new-york/city.json'))
  const source=JSON.stringify(openingPair(catalog,city))
  const near={pairs:{'new-york':start,other:'/start/other.json'},files:{},later:{}}
  await mkdir(dir+'/start')
  await writeFile(dir+start,source)
  const map=await mapOpenings(dir,near)
  const url=map.pairs['new-york'],text=await readFile(dir+url,'utf8')
  assert.equal(url,'/start/'+hash('sha256',text).slice(0,20)+'.json')
  assert.equal(near.pairs['new-york'],start)
  assert.equal(await readFile(dir+start,'utf8'),source)
  assert.equal(map.pairs.other,near.pairs.other)
  assert.ok(text.length<source.length)
  const pair=JSON.parse(text)
  restoreOpening(pair.city)
  assert.equal(JSON.stringify(pair),source)
  city.landmarks[0].file='unusual-path.bkm'
  await writeFile(dir+start,JSON.stringify(openingPair(catalog,city)))
  assert.equal(await mapOpenings(dir,near),near)
  const small={pairs:{}}
  assert.equal(await mapOpenings(dir,small),small)
})

test('precompress the two model directories with identity and range fallback',async t=>{
  const dir=await folder(t)
  await mkdir(dir+'/ui')
  const paths=['/ui/lots.json','/ui/surveys.json']
  const source=JSON.stringify({data:'x'.repeat(2200000)})
  for(const file of [...paths,'/ui/other.json'])await writeFile(dir+file,source)
  assert.equal(await pack(dir),2)
  await assert.rejects(readFile(dir+'/ui/other.json.br'),{code:'ENOENT'})
  for(const file of paths){
    for(const config of ['wrangler.preview.json','wrangler.jsonc']){
      const text=await readFile('hosting/'+config,'utf8')
      assert.ok(JSON.parse(text.replace(/^\s*\/\/.*$/gm,'')).assets.run_worker_first.includes(file))
    }
    const pathsSeen=[]
    const env={ASSETS:{fetch:async req=>{
      const path=new URL(req.url).pathname
      pathsSeen.push(path)
      return new Response(await readFile(dir+path))
    }}}
    const ask=headers=>worker.fetch(new Request('https://example.test'+file,{headers}),env)
    const reply=await ask({'accept-encoding':'gzip, br'})
    assert.equal(reply.headers.get('content-type'),'application/json')
    assert.equal(reply.headers.get('content-encoding'),'br')
    assert.equal(reply.headers.get('vary'),'Accept-Encoding')
    assert.equal(brotliDecompressSync(await reply.arrayBuffer()).toString(),source)
    assert.equal(await (await ask({'accept-encoding':'identity'})).text(),source)
    await ask({'accept-encoding':'br',range:'bytes=0-5'})
    assert.deepEqual(pathsSeen,[file+'.br',file,file])
  }
})
