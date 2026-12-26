import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdir,mkdtemp,readFile,rm,writeFile} from 'node:fs/promises'
import {delimiter,dirname,join,resolve} from 'node:path'
import {tmpdir} from 'node:os'
import {pathToFileURL} from 'node:url'
import {canStageSite} from '../../scripts/release-queue.mjs'
import {workerVersion} from '../../scripts/promote.mjs'

test('preparation is limited to changes outside the Worker, its imports and data',()=>{
  assert.ok(canStageSite(['src/map.ts','site/map.html','tests/site.mjs','scripts/build.mjs']))
  for(const file of ['hosting/site.js','hosting/wrangler.jsonc','site/ui/title.js','site/home/license/record.js',
    'site/ui/lots.json','tiles.json','examples/a/model.py','package-lock.json','.npmrc'])
    assert.equal(canStageSite(['src/map.ts',file]),false)
})

test('a lookup cannot switch traffic and a failed deployment is never retried here',async()=>{
  const version='1'.repeat(36),requests=[]
  const request=async(url,options)=>{
    requests.push([new URL(url).pathname,options.method,options.body])
    return new Response('',{status:options.method==='GET'?404:503})
  }
  assert.equal(await workerVersion(version,false,request),false)
  await assert.rejects(workerVersion(version,true,request),/503/)
  assert.equal(requests.length,2)
  assert.ok(requests[0][0].endsWith('/versions/'+version))
  assert.equal(requests[0][1],'GET')
  assert.equal(requests[0][2],undefined)
  assert.ok(requests[1][0].endsWith('/deployments'))
  assert.deepEqual(JSON.parse(requests[1][2]),{strategy:'percentage',versions:[{version_id:version,percentage:100}]})
})

test('promote the staged commit from a sparse checkout without executing candidate scripts',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'promote-site-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const cwd=join(dir,'source'),remote=join(dir,'origin'),publish=join(dir,'publish')
  const folder=join(dir,'artifact'),events=join(dir,'events'),output=join(dir,'output')
  const file=async(path,body,options)=>{
    await mkdir(dirname(path),{recursive:true})
    await writeFile(path,body,options)
  }
  await mkdir(cwd)
  const git=(...args)=>execFileSync('git',args,{cwd,encoding:'utf8',stdio:'pipe'}).trim()
  git('init','--bare','-q','-b','main',remote)
  git('-C',remote,'config','uploadpack.allowFilter','true')
  git('init','-q','-b','main')
  git('config','user.name','Test')
  git('config','user.email','test@example.com')
  git('config','commit.gpgsign','false')
  git('remote','add','origin',remote)
  await file(join(cwd,'hosting/wrangler.jsonc'),'{"account_id":"test","name":"test"}')
  const directory=JSON.stringify([{tiles:'https://tiles.tiltshiftmaps.com/examples/1234/',lot:{id:'lot',place:{id:'tower'}}}])
  await file(join(cwd,'site/ui/lots.json'),directory)
  await file(join(cwd,'.cache/site/ui/lots.json'),directory)
  await file(join(cwd,'tiles.json'),'{"id":"map-v1"}')
  git('add','.')
  git('commit','-qm','base')
  git('push','-q','origin','main')
  const base=git('rev-parse','HEAD')
  git('switch','-qc','pr')
  await file(join(cwd,'scripts/untrusted.mjs'),'throw Error("not executed")')
  git('add','.')
  git('commit','-qm','proposal')
  const head=git('rev-parse','HEAD'),tree=git('rev-parse','HEAD^{tree}')
  git('push','-q','origin','HEAD:refs/pull/12/head')
  git('switch','-q','main')
  await file(join(cwd,'tiles/catalog.json'),'{"cities":[{"id":"town"}]}')
  await file(join(cwd,'tiles/town/city.json'),'{"id":"town","landmarks":[{"id":"hall"}]}')
  await file(join(cwd,'.cache/site/instant/chunk.js'),'bundle')
  await file(join(dir,'gh'),`#!/usr/bin/env node
const a=process.argv.slice(2),e=process.env
if(a[0]==='workflow')require('fs').appendFileSync(e.EVENTS,'requeue\\n')
else if(a[1]==='--paginate')process.exit(0)
else if(a[1].endsWith('/main'))console.log(JSON.stringify({object:{sha:e.BASE}}))
else if(a[1].endsWith('/pulls/12'))console.log(JSON.stringify({number:12,user:{id:1},state:'open',base:{ref:'main'},head:{sha:e.HEAD}}))
else if(a[1].endsWith('/check-runs'))require('fs').appendFileSync(e.EVENTS,'check\\n')
else process.exit(9)`,{mode:0o755})
  await file(join(dir,'npx'),`#!/usr/bin/env node
if(process.argv[4]!=='upload')process.exit(2)
require('fs').writeFileSync(process.env.WRANGLER_OUTPUT_FILE_PATH,JSON.stringify({type:'version-upload',version_id:'a'.repeat(36)}))`,{mode:0o755})
  const mock=join(dir,'mock.mjs')
  await file(mock,`import {appendFileSync} from 'node:fs'
const e=process.env
let markers=0
globalThis.fetch=async(url,options)=>{
  const path=new URL(url).pathname
  if(path==='/examples/1234/lot/city.json')return Response.json({id:'lot',landmarks:[{id:'tower'}]})
  if(path==='/ui/lots.json'){
    appendFileSync(e.EVENTS,'directory\\n')
    return new Response(e.DIRECTORY)
  }
  if(path==='/api/authorship/head')return Response.json({id:e.PARENT,revision:e.BASE})
  if(path.includes('/versions/'))return Response.json({success:true,result:{id:'a'.repeat(36)}})
  if(path.endsWith('/deployments')){
    appendFileSync(e.EVENTS,'activate\\n')
    return Response.json({success:true,result:{id:'live'}})
  }
  if(path==='/map'){
    appendFileSync(e.EVENTS,'map\\n')
    return new Response('map-v1')
  }
  if(path==='/instant/chunk.js')return new Response('bundle')
  if(path==='/authorship-deployment.txt'){
    appendFileSync(e.EVENTS,'marker\\n')
    return new Response(++markers===1?'old':e.ID)
  }
  if(path==='/api/authorship/commit'){
    appendFileSync(e.EVENTS,'ledger\\n')
    return Response.json({id:e.ID})
  }
  throw Error('unexpected request '+path)
}`)
  const env={...process.env,PATH:dir+delimiter+process.env.PATH,BASE:base,HEAD:head,TREE:tree,PULL:'12',
    CLOUDFLARE_API_TOKEN:'test',GITHUB_ACTIONS:'true',GITHUB_RUN_ID:'30',GITHUB_OUTPUT:output,
    DIRECTORY:directory,EVENTS:events,PARENT:'first',REPLAN_COUNT:'0',PREPARED_RUN:'',DOWNLOAD:'success'}
  const args=['--import',pathToFileURL(mock).href,resolve('scripts/catalog-publish.mjs'),folder]
  execFileSync(process.execPath,[...args,'stage-site'],{cwd,env,stdio:'pipe'})
  assert.equal(git('rev-parse','HEAD'),base)
  const plan=JSON.parse(await readFile(join(folder,'catalog.json')))
  assert.equal(plan.tree,tree)
  assert.equal(await readFile(join(folder,'site/ui/lots.json'),'utf8'),directory)
  assert.equal(JSON.parse(await readFile(join(cwd,'.cache/authorship.json'))).revision,plan.commit)
  git('clone','--no-local','--filter=blob:none','--sparse',remote,publish)
  git('-C',publish,'sparse-checkout','set','hosting')
  const promote=extra=>execFileSync(process.execPath,args,{cwd:publish,stdio:'pipe',
    env:{...env,ID:plan.id,GITHUB_RUN_ID:'35',PREPARED_RUN:'30',...extra}})
  assert.throws(()=>promote({PREPARED_RUN:'31'}),/signed receipt/)
  assert.throws(()=>promote({HEAD:base}),/different PR revision/)
  promote({PARENT:'other'})
  promote({DOWNLOAD:'failure'})
  // A valid pre-fix receipt can still be missing the verification input.
  const sign=()=>execFileSync(process.execPath,['--input-type=module','-e',
    "import {signCatalog} from './scripts/promote.mjs';await signCatalog(process.argv[1])",folder],{env})
  await rm(join(folder,'site/ui/lots.json'))
  sign()
  promote()
  await file(join(folder,'site/ui/lots.json'),directory)
  sign()
  assert.equal(git('-C',remote,'rev-parse','main'),base)
  promote()
  assert.equal(git('-C',remote,'rev-parse','main'),plan.commit)
  assert.equal(git('-C',remote,'for-each-ref','--format=%(refname)','refs/heads/release-candidates/'),'')
  assert.equal(git('-C',publish,'rev-parse','HEAD'),base)
  assert.equal(await readFile(events,'utf8'),'requeue\nrequeue\nrequeue\ncheck\nactivate\nmarker\nmarker\nmap\ndirectory\nledger\nmap\ndirectory\n')
})
