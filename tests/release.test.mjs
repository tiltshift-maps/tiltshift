import test from 'node:test'
import assert from 'node:assert/strict'
import {execFile} from 'node:child_process'
import {createHash} from 'node:crypto'
import {createServer} from 'node:http'
import {mkdir,mkdtemp,readFile,rm,stat,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join,resolve} from 'node:path'
import {promisify} from 'node:util'
import {build} from 'esbuild'
import {address} from '../scripts/site.mjs'

const run=promisify(execFile),script=resolve('scripts/tiles.mjs')
async function setup(t){
  const dir=await mkdtemp(join(tmpdir(),'tiltshift-tiles-')),bucket=join(dir,'bucket')
  t.after(()=>rm(dir,{recursive:true}))
  const put=async(root,file,data)=>{
    await mkdir(join(root,file,'..'),{recursive:true})
    await writeFile(join(root,file),data)
  }
  await mkdir(bucket)
  // Enough of S3 to store and copy a file, next to the public address.
  const log=[],state={refuse:false}
  const server=createServer(async(q,r)=>{
    const path=decodeURIComponent(q.url.slice(1))
    if(path.startsWith('accounts/')){
      const good=q.headers.authorization==='Bearer example-token'
      return r.writeHead(good?200:401).end(good?'{"result":{"id":"token-id","status":"active"}}':'{}')
    }
    if(q.method==='PUT'){
      const parts=[];for await(const part of q)parts.push(part)
      if(state.refuse)return r.writeHead(403).end('<Error><Code>AccessDenied</Code></Error>')
      const file=path.replace('tiltshift-tiles/',''),from=q.headers['x-amz-copy-source']
      const data=from?await readFile(join(bucket,decodeURIComponent(from).replace('/tiltshift-tiles/',''))):Buffer.concat(parts)
      assert.equal(from?data.length>0:q.headers['x-amz-content-sha256']===createHash('sha256').update(data).digest('hex'),true)
      log.push({file,from,cache:q.headers['cache-control'],key:/Credential=([^/]+)/.exec(q.headers.authorization)[1]})
      await put(bucket,file,data)
      return r.writeHead(200).end()
    }
    const data=await readFile(join(bucket,path)).catch(()=>undefined)
    r.writeHead(data?200:404).end(data)
  })
  await new Promise(done=>server.listen(0,'127.0.0.1',done))
  t.after(()=>server.close())
  const url=`http://127.0.0.1:${server.address().port}/`
  const extra={}
  const call=(out,...args)=>run(process.execPath,[script,...args],{cwd:dir,env:{...process.env,
    TILTSHIFT_OUT:out,TILTSHIFT_TILES_URL:url,TILTSHIFT_S3:url.slice(0,-1),TILTSHIFT_CLOUDFLARE_API:url.slice(0,-1),
    AWS_ACCESS_KEY_ID:'example-id',AWS_SECRET_ACCESS_KEY:'example-secret',...extra}})
  const pin=async()=>JSON.parse(await readFile(join(dir,'tiles.json'),'utf8'))
  const source=join(dir,'source')
  await put(source,'catalog.json','{"version":1,"cities":[]}')
  await put(source,'earth/day/0/0/0.webp','earth')
  await put(source,'boston/city.json','{\n  "version": 1,\n  "id": "boston"\n}\n')
  await put(source,'boston/terrain.bkh','heights')
  for(let i=0;i<6;i++)await put(source,`boston/3/${i}_-4.bkt`,'tile '+i)
  await put(source,'boston/landmarks/fenway.bkm','ballpark')
  await put(source,'.DS_Store','ignored')
  return {dir,bucket,url,call,pin,put,source,log,state,extra}
}

test('a release downloads, repairs damage, keeps local work and rejects a wrong file',async t=>{
  const {dir,bucket,call,pin,put,source}=await setup(t),copy=join(dir,'copy')
  await call(source,'publish')
  const {id,files}=await pin()
  assert.equal(files,11)
  await put(copy,'boston/3/1_-4.bkt','damaged')
  await put(copy,'mine.txt','local work')
  await assert.rejects(call(copy,'check'),/11 missing or changed and 1 extra/)
  await call(copy)
  assert.equal(await readFile(join(copy,'boston/3/1_-4.bkt'),'utf8'),'tile 1')
  assert.equal(await readFile(join(copy,'mine.txt'),'utf8'),'local work')
  await rm(join(copy,'mine.txt'))
  await call(copy,'check')
  // A file that differs from the pinned hash must never reach the folder.
  await put(bucket,`p/${id}/catalog.json`,'{"version":2}')
  await rm(join(copy,'catalog.json'))
  await assert.rejects(call(copy),/Wrong contents for catalog.json/)
  await assert.rejects(readFile(join(copy,'catalog.json')),{code:'ENOENT'})
  await put(bucket,`p/${id}.json`,'{}')
  await assert.rejects(call(copy),/does not match tiles.json/)
})

test('a new model uploads a few files and shares the rest with older releases',async t=>{
  const {dir,bucket,url,call,pin,put,source}=await setup(t),copy=join(dir,'copy')
  await call(source,'publish')
  const first=(await pin()).id
  await call(source,'publish')
  assert.equal((await pin()).id,first,'nothing changed, so nothing is published')

  const manifest='{\n  "version": 1,\n  "id": "boston",\n  "landmarks": ["citgo"]\n}\n'
  await put(source,'boston/landmarks/citgo.bkm','sign')
  await put(source,'boston/city.json',manifest)
  const before=await readFile(join(dir,'tiles.json'),'utf8')
  assert.match((await call(source,'publish','--dry-run')).stdout,/2 changed · 2 to upload/)
  assert.equal(await readFile(join(dir,'tiles.json'),'utf8'),before)
  await call(source,'publish')
  const second=(await pin()).id
  await assert.rejects(stat(join(bucket,'p',second,'boston/3/0_-4.bkt')),{code:'ENOENT'})
  // What the map asks for before it knows of any other folder.
  for(const f of ['catalog.json','boston/terrain.bkh','earth/day/0/0/0.webp'])await stat(join(bucket,'p',second,f))

  // Change a file of the first release, then read a chain of three.
  await put(source,'boston/3/5_-4.bkt','rebuilt')
  await call(source,'publish')
  const third=(await pin()).id
  await call(copy)
  await call(copy,'check')
  assert.equal(await readFile(join(copy,'boston/city.json'),'utf8'),manifest,'the local manifest has no release details')

  // The map's own lookup finds the same bytes from the published manifest.
  const {outputFiles}=await build({entryPoints:['src/tiles/store.ts'],bundle:true,write:false,format:'esm'})
  const {tileURL}=await import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'))
  const root=`${url}p/${third}/boston/`
  const city=await (await fetch(root+'city.json')).json()
  for(const [file,id] of [['3/0_-4.bkt',first],['landmarks/fenway.bkm',first],['landmarks/citgo.bkm',second],['3/5_-4.bkt',third]]){
    const at=tileURL(city,root,file)
    assert.equal(at,`${url}p/${id}/boston/${file}`)
    assert.deepEqual(Buffer.from(await (await fetch(at)).arrayBuffer()),await readFile(join(source,'boston',file)))
  }
  assert.equal(tileURL({},'/tiles/boston/','3/0_-4.bkt'),'/tiles/boston/3/0_-4.bkt')

  // An incomplete local folder must not remove tiles from the public map.
  await rm(join(source,'boston/3/0_-4.bkt'))
  await assert.rejects(call(source,'publish'),/1 files of .* are missing here/)
  assert.equal((await pin()).id,third)
  await call(source,'publish','--allow-removals')
  assert.equal((await pin()).files,11)
})

test('every tile gets a packed copy, once per format',async t=>{
  const {bucket,url,call,pin,put,source,log}=await setup(t)
  const read=path=>readFile(join(bucket,path))
  // One real tile among files that only have the name of one.
  const real=await readFile('tiles/boston/3/0_0.bkt')
  await put(source,'boston/3/0_0.bkt',real)
  await call(source,'publish')
  const {id}=await pin(),index=JSON.parse(await read(`p/${id}.json`))
  assert.equal(index.packed,1)
  const small=await read(`k/1/${id}/boston/3/0_0.bkt`)
  assert.ok(small.subarray(0,4).equals(Buffer.from('BK03'))&&small.length<real.length*.75)
  assert.equal(String(await read(`k/1/${id}/boston/3/1_-4.bkt`)),'tile 1','a file that does not pack keeps its bytes')
  assert.equal(log.filter(l=>l.file.startsWith('k/')).length,7,'landmarks go elsewhere')

  // The same release as it was before packed copies existed.
  const plain=JSON.stringify({...index,packed:undefined}),old=createHash('sha256').update(plain).digest('hex')
  for(const {file} of [...log])if(file.startsWith(`p/${id}/`))await put(bucket,file.replace(id,old.slice(0,16)),await read(file))
  await put(bucket,`p/${old.slice(0,16)}.json`,plain)
  await writeFile(join(source,'../tiles.json'),JSON.stringify({...await pin(),id:old.slice(0,16),index:old}))
  log.length=0
  await call(source,'publish')
  const next=(await pin()).id,k=()=>log.filter(l=>l.file.startsWith('k/')).map(l=>l.file)
  assert.equal(k().length,7)
  assert.ok(k().every(f=>f.startsWith(`k/1/${old.slice(0,16)}/`)),'under the folder of the original')

  // From now on only new tiles are packed, and the map finds all of them.
  log.length=0
  await put(source,'boston/3/9_9.bkt',real)
  await call(source,'publish')
  const last=(await pin()).id
  assert.deepEqual(k(),[`k/1/${last}/boston/3/9_9.bkt`])
  const {outputFiles}=await build({entryPoints:['src/tiles/store.ts'],bundle:true,write:false,format:'esm'})
  const {packedURL}=await import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'))
  for(const release of [next,last]){
    const root=`${url}p/${release}/boston/`,city=await (await fetch(root+'city.json')).json()
    assert.equal(packedURL(city,root,'3/0_0.bkt'),`${url}k/1/${old.slice(0,16)}/boston/3/0_0.bkt`)
  }
  const root=`${url}p/${last}/boston/`,city=await (await fetch(root+'city.json')).json()
  assert.equal(packedURL(city,root,'3/9_9.bkt'),`${url}k/1/${last}/boston/3/9_9.bkt`)
  assert.equal(packedURL({},root,'3/9_9.bkt'),undefined)
  assert.equal(packedURL({store:{...city.store,packed:{...city.store.packed,format:2}}},root,'3/9_9.bkt'),undefined,'a format from the future')
  assert.equal(packedURL({store:{folders:['./']}},root,'3/9_9.bkt'),undefined)
  await call(source,'publish')
  assert.equal((await pin()).id,last,'nothing changed')
})

test('every landmark gets a packed copy, once per format and apart from tiles',async t=>{
  const {bucket,url,call,pin,put,source,log,dir}=await setup(t)
  const read=path=>readFile(join(bucket,path)),l=()=>log.filter(l=>l.file.startsWith('l/')).map(l=>l.file).sort()
  const k=()=>log.filter(l=>l.file.startsWith('k/')).length
  const {outputFiles}=await build({entryPoints:['src/tiles/store.ts'],bundle:true,write:false,format:'esm'})
  const {modelURL,packedURL,tileURL}=await import('data:text/javascript;base64,'+Buffer.from(outputFiles[0].contents).toString('base64'))
  const look=async(id,file)=>{
    const root=`${url}p/${id}/boston/`,city=await (await fetch(root+'city.json')).json()
    return {city,root,plain:tileURL(city,root,file),small:modelURL(city,root,file)}
  }
  const model='landmarks/fenway-park-small.bkm',real=await readFile('tiles/boston/'+model)
  await put(source,'boston/'+model,real)
  await call(source,'publish')
  const first=(await pin()).id,index=JSON.parse(await read(`p/${first}.json`))
  assert.deepEqual([index.packed,index.models],[1,1])
  assert.deepEqual(l(),[`l/1/${first}/boston/landmarks/fenway-park-small.bkm`,`l/1/${first}/boston/landmarks/fenway.bkm`])
  const small=await read(`l/1/${first}/boston/${model}`)
  assert.ok(small.subarray(0,4).equals(Buffer.from('BL01'))&&small.length<real.length*.75)
  assert.equal(String(await read(`l/1/${first}/boston/landmarks/fenway.bkm`)),'ballpark','a file that does not pack keeps its bytes')

  // The same release as it was before packed landmarks existed.
  const plain=JSON.stringify({...index,models:undefined}),old=createHash('sha256').update(plain).digest('hex'),before=old.slice(0,16)
  const strip=text=>text.replace(/,"models":\{[^}]*\}/,'').replaceAll(first,before)
  for(const {file} of [...log])if(file.startsWith(`p/${first}/`)){
    const data=await read(file)
    await put(bucket,file.replace(first,before),file.endsWith('city.json')?strip(String(data)):data)
  }
  await put(bucket,`p/${before}.json`,plain)
  const lock=join(dir,'tiles.json'),earlier=JSON.stringify({...await pin(),id:before,index:old})
  await writeFile(lock,earlier)
  assert.equal((await look(before,model)).small,undefined,'a new SDK with an older release')
  await call(join(dir,'copy'));await call(join(dir,'copy'),'check')

  // A release of models alone packs all of them once. Tiles stay out of it.
  log.length=0
  await call(source,'publish','--models')
  const next=(await pin()).id
  assert.deepEqual(l(),[`l/1/${before}/boston/landmarks/fenway-park-small.bkm`,`l/1/${before}/boston/landmarks/fenway.bkm`],'under the folder of the original')
  assert.equal(k(),0)
  assert.equal((await look(next,model)).small,`${url}l/1/${before}/boston/${model}`)
  await call(join(dir,'copy'));await call(join(dir,'copy'),'check')

  // Rename one, change another. Only those are packed.
  log.length=0
  await rm(join(source,'boston/landmarks/fenway.bkm'))
  await put(source,'boston/landmarks/park.bkm','ballpark')
  await assert.rejects(call(source,'publish','--models'),/1 files of .* are missing here/)
  await put(source,'boston/'+model,await readFile('tiles/boston/landmarks/fenway-park.bkm'))
  await call(source,'publish','--models','--allow-removals')
  const last=(await pin()).id
  assert.deepEqual(l(),[`l/1/${last}/boston/landmarks/fenway-park-small.bkm`,`l/1/${last}/boston/landmarks/park.bkm`])
  assert.equal(k(),0)
  const {city,root,small:at}=await look(last,model)
  assert.equal(at,`${url}l/1/${last}/boston/${model}`)
  assert.ok((await fetch(at)).ok)
  assert.equal(packedURL(city,root,'3/0_-4.bkt'),`${url}k/1/${before}/boston/3/0_-4.bkt`,'tiles as before')
  assert.equal(modelURL({store:{...city.store,models:{...city.store.models,format:2}}},root,model),undefined,'a format from the future')
  log.length=0
  await call(source,'publish')
  assert.deepEqual([(await pin()).id,log.length],[last,0],'nothing changed')

  // Back to the earlier pin: that release is still whole.
  await writeFile(lock,earlier)
  assert.equal((await fetch((await look(before,model)).plain)).ok,true)
  await call(join(dir,'back'));await call(join(dir,'back'),'check')
})

test('a failed upload leaves the pinned release alone and can run again',async t=>{
  const {call,pin,put,source,log,state}=await setup(t)
  await call(source,'publish')
  const {id}=await pin()
  await put(source,'boston/3/2_-4.bkt','new')
  state.refuse=true
  await assert.rejects(call(source,'publish'),/refused .*AccessDenied/)
  assert.equal((await pin()).id,id)
  state.refuse=false
  await call(source,'publish')
  assert.notEqual((await pin()).id,id)
  assert.match(log.at(-1).file,/^p\/[a-f0-9]{16}\.json$/,'the list is last and marks a complete release')
  assert.ok(log.filter(l=>!l.from).every(l=>l.cache.includes('immutable')))
  assert.ok(log.some(l=>l.from),'unchanged files are copied inside the bucket')
})

test('one Cloudflare token is enough to upload',async t=>{
  const {call,source,log,extra}=await setup(t)
  Object.assign(extra,{AWS_ACCESS_KEY_ID:'',AWS_SECRET_ACCESS_KEY:'',CLOUDFLARE_API_TOKEN:'wrong'})
  await assert.rejects(call(source,'publish'),/did not accept/)
  extra.CLOUDFLARE_API_TOKEN='example-token'
  await call(source,'publish')
  assert.ok(log.every(l=>l.key==='token-id'))
})

test('the site reads whole files from the folder that has them',()=>{
  const list={folders:['old','new'],files:{'catalog.json':['a',1,1],'boston/3/0_0.bkt':['b',1]}}
  const go=text=>address(text,list,'https://t/p/','new')
  assert.equal(go(`fetch("/tiles/catalog.json")`),`fetch("https://t/p/new/catalog.json")`)
  assert.equal(go(`["/tiles/boston/3/0_0.bkt"]`),`["https://t/p/old/boston/3/0_0.bkt"]`)
  assert.equal(go("(base='/tiles/')=>base"),"(base='https://t/p/new/')=>base")
  assert.equal(go(`tiles: <s>'/tiles/'</s>`),`tiles: <s>'/tiles/'</s>`)
})
