import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {chmod,mkdir,mkdtemp,readFile,rm,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {delimiter,join,resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import {waitForProduction} from '../../scripts/release-queue.mjs'

test('plan a second building against advancing main, retaining the first and rejecting conflicts',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'queue-race-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const git=(...args)=>execFileSync('git',args,{cwd:dir,encoding:'utf8'}).trim()
  git('init','-q','-b','main')
  git('config','user.name','Test')
  git('config','user.email','test@example.org')
  git('config','commit.gpgsign','false')
  git('remote','add','origin',dir)
  git('commit','-qm','start','--allow-empty')
  const start=git('rev-parse','HEAD')
  const building=async(id,body)=>{
    const folder='examples/'+id+'/cities/'+id+'/landmarks/'+id
    await mkdir(join(dir,folder),{recursive:true})
    await writeFile(join(dir,folder,'model.py'),body)
    git('add',folder)
    git('commit','-qm',id)
    return git('rev-parse','HEAD')
  }
  git('switch','-qc','proposal')
  const head=await building('landmark-81','approved')
  git('update-ref','refs/pull/206/head',head)
  git('switch','-q','main')
  const tip=await building('berlin-tv-tower','published')
  git('switch','-q','--detach',start)
  await writeFile(join(dir,'gh'),`#!/usr/bin/env node
const {TIP,APPROVED}=process.env
console.log(JSON.stringify(process.argv[3].endsWith('/main')?{object:{sha:TIP}}:
  {head:{sha:APPROVED},base:{ref:'main'},state:'open'}))`,{mode:0o755})
  const output=join(dir,'output')
  const plan=(extra={})=>execFileSync(process.execPath,[resolve('scripts/release-queue.mjs'),'plan'],{
    cwd:dir,stdio:'pipe',env:{...process.env,PATH:dir+delimiter+process.env.PATH,BASE:'',PULL:'206',
      HEAD:head,APPROVED:head,TIP:tip,GITHUB_OUTPUT:output,...extra}})
  const fork={FORK_MODEL:'true',OPERATION:'stage'}
  assert.throws(()=>plan({...fork,OPERATION:'release'}),/model-only fork/)
  plan(fork)
  const tree=git('merge-tree','--write-tree',tip,head)
  assert.equal(await readFile(output,'utf8'),'kind=model\ntree='+tree+'\nbase='+tip+'\n')
  assert.equal(git('rev-parse','HEAD'),start)
  assert.throws(()=>plan({APPROVED:tip}),/PR changed/)
  git('switch','-q','proposal')
  const file='examples/landmark-81/cities/landmark-81/landmarks/landmark-81/model.py'
  await chmod(join(dir,file),0o755)
  git('update-index','--chmod=+x',file)
  git('commit','-qm','executable')
  const bad=git('rev-parse','HEAD')
  git('switch','-q','--detach',start)
  git('update-ref','refs/pull/206/head',bad)
  assert.throws(()=>plan({...fork,HEAD:bad,APPROVED:bad}),/plain model files/)
  git('update-ref','refs/pull/206/head',head)
  git('switch','-q','main')
  const conflict=await building('landmark-81','different')
  git('switch','-q','--detach',start)
  assert.throws(()=>plan({TIP:conflict}),/merge-tree/)
  assert.equal(git('rev-parse','main'),conflict)
})

test('workflow preparation requires the merged bytes at the same path on an upstream branch',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'workflow-merge-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const git=(...args)=>execFileSync('git',args,{cwd:dir,encoding:'utf8'}).trim()
  git('init','-q','-b','main')
  git('config','user.name','Test')
  git('config','user.email','test@example.org')
  git('config','commit.gpgsign','false')
  git('remote','add','origin',dir)
  const path='.github/workflows/release.yml'
  await mkdir(join(dir,'.github/workflows'),{recursive:true})
  const write=async(name,timeout)=>{
    await writeFile(join(dir,path),'name: '+name+'\non: push\njobs:\n  build:\n    runs-on: ubuntu-latest\n    timeout-minutes: '+timeout+'\n')
    git('add',path)
    git('commit','-qm',name)
    return git('rev-parse','HEAD')
  }
  await write('Release',5)
  git('switch','-qc','proposal')
  const head=await write('Publish',5)
  git('update-ref','refs/pull/234/head',head)
  git('update-ref','refs/heads/proposal',head)
  git('switch','-q','main')
  const tip=await write('Release',10)
  git('update-ref','refs/heads/main',tip)
  const tree=git('merge-tree','--write-tree',tip,head)
  const combined=git('commit-tree',tree,'-p',tip,'-p',head,'-m','sync')
  git('update-ref','refs/pull/234/merge',combined)
  await writeFile(join(dir,'gh'),`#!/usr/bin/env node
const {TIP,HEAD}=process.env
console.log(JSON.stringify(process.argv[3].endsWith('/main')?{object:{sha:TIP}}:
  {head:{sha:HEAD},base:{ref:'main'},state:'open'}))`,{mode:0o755})
  const output=join(dir,'output')
  const plan=revision=>execFileSync(process.execPath,[resolve('scripts/release-queue.mjs'),'plan'],{
    cwd:dir,stdio:'pipe',env:{...process.env,PATH:dir+delimiter+process.env.PATH,BASE:'',PULL:'234',
      HEAD:revision,TIP:tip,GITHUB_OUTPUT:output}})
  // A successful synthetic merge is insufficient. A copy under a different
  // name on an upstream branch also cannot authorize this path.
  git('switch','-qc','renamed',combined)
  git('mv',path,'.github/workflows/other.yml')
  git('commit','-qm','rename')
  git('update-ref','refs/heads/renamed','HEAD')
  git('switch','-q','main')
  assert.throws(()=>plan(head),/Merge main into the PR branch/)
  await assert.rejects(readFile(output),{code:'ENOENT'})
  git('update-ref','refs/heads/reviewed',combined)
  plan(head)
  const expected='kind=code\ntree='+tree+'\nbase='+tip+'\nsite=true\n'
  assert.equal(await readFile(output,'utf8'),expected)
  git('update-ref','-d','refs/heads/reviewed')
  git('update-ref','refs/pull/234/head',combined)
  assert.throws(()=>plan(combined),/Merge main into the PR branch/)
  git('update-ref','refs/heads/proposal',combined)
  plan(combined)
  assert.equal(await readFile(output,'utf8'),expected+expected)
  assert.equal(git('rev-parse','HEAD'),tip)
})

test('wait only for the exact live revision and fail closed on persistent lag',async()=>{
  const delays=[],wait=async ms=>delays.push(ms)
  const read=async()=>({revision:delays.length===2?'new':'old',id:'parent'})
  assert.deepEqual(await waitForProduction('new',read,wait),{revision:'new',id:'parent'})
  assert.deepEqual(delays,[1000,2000])
  delays.length=0
  await assert.rejects(waitForProduction('missing',read,wait),/did not catch up/)
  assert.deepEqual(delays,[1000,2000,4000,8000,16000])
})

test('code publication keeps the approval pinned and stops after five redispatches',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'code-requeue-'))
  t.after(()=>rm(dir,{recursive:true,force:true}))
  const output=join(dir,'output'),dispatch=join(dir,'args'),mock=join(dir,'fetch.mjs')
  const head='a'.repeat(40),base='b'.repeat(40),tip='c'.repeat(40)
  await writeFile(mock,'globalThis.fetch=async()=>Response.json({revision:process.env.TIP})')
  await writeFile(join(dir,'gh'),`#!/usr/bin/env node
const args=process.argv.slice(2)
if(args[0]==='workflow')require('node:fs').appendFileSync(process.env.DISPATCH,JSON.stringify(args))
else if(args[0]==='api')console.log(JSON.stringify(args[1].endsWith('/main')?{object:{sha:process.env.TIP}}:
  {head:{sha:process.env.HEAD},base:{ref:"main"},state:"open"}))
else process.exit(2)`,{mode:0o755})
  const merge=count=>execFileSync(process.execPath,['--import',pathToFileURL(mock).href,resolve('scripts/release-queue.mjs'),'merge'],{
    cwd:dir,stdio:'pipe',env:{...process.env,PATH:dir+delimiter+process.env.PATH,BASE:base,HEAD:head,TIP:tip,
      PULL:'17',REPLAN_COUNT:count,GITHUB_OUTPUT:output,DISPATCH:dispatch}})
  merge('4')
  assert.throws(()=>merge('5'),/retry limit/)
  assert.throws(()=>merge('-1'),/retry limit/)
  assert.equal(await readFile(output,'utf8'),'restaged=true\n')
  assert.deepEqual(JSON.parse(await readFile(dispatch)),['workflow','run','release.yml','--repo','tiltshift-maps/tiltshift',
    '--ref','main','-f','pull_request=17','-f','head='+head,'-f','replan_count=5'])
})

test('a site release during model compilation requests a fresh build without publishing stale files',async t=>{
  const dir=await mkdtemp(join(tmpdir(),'model-stage-')),cwd=join(dir,'checkout')
  t.after(()=>rm(dir,{recursive:true,force:true}))
  await mkdir(cwd)
  const git=(...args)=>execFileSync('git',args,{cwd,encoding:'utf8'}).trim()
  git('init','-q','-b','main')
  git('config','user.name','Test')
  git('config','user.email','test@example.org')
  git('config','commit.gpgsign','false')
  git('init','--bare','-q',join(dir,'origin'))
  git('remote','add','origin',join(dir,'origin'))
  await writeFile(join(cwd,'tiles.json'),'{}')
  git('add','.')
  git('commit','-qm','survey')
  const base=git('rev-parse','HEAD')
  git('switch','-qc','school')
  const folder=join(cwd,'examples/school/cities/school/landmarks/school')
  await mkdir(folder,{recursive:true})
  await writeFile(join(folder,'model.py'),'raise Exception("must never run")')
  git('add','.')
  git('commit','-qm','school')
  const head=git('rev-parse','HEAD')
  git('push','-q','origin','HEAD:refs/pull/223/head')
  git('switch','-q','main')
  await writeFile(join(cwd,'gallery.js'),'// new site')
  git('add','.')
  git('commit','-qm','gallery')
  git('push','-q','origin','main')
  const tip=git('rev-parse','HEAD'),output=join(dir,'output'),dispatch=join(dir,'dispatch')
  await writeFile(join(dir,'release.json'),JSON.stringify({base}))
  const env={...process.env,AWS_ACCESS_KEY_ID:'local',AWS_SECRET_ACCESS_KEY:'local',MODEL_STAGE:join(dir,'catalog'),
    OPERATION:'release',GITHUB_OUTPUT:output,GITHUB_EVENT_NAME:'',PULL:'223',HEAD:head,BASE:'',REPLAN_COUNT:'1',APPROVED_AT:'2026-12-25T12:12:14Z'}
  const stage=(extra={})=>execFileSync(process.execPath,[resolve('scripts/release.mjs'),'--publish',dir,'--pull','223','--head',head],
    {cwd,stdio:'pipe',env:{...env,...extra}})
  assert.throws(()=>stage({OPERATION:'stage'}),/inputs to the model build changed/)
  stage()
  assert.equal(await readFile(output,'utf8'),'rebuild=true\n')
  assert.equal(git('rev-parse','main'),tip)
  await writeFile(join(dir,'gh'),`#!/usr/bin/env node
const args=process.argv.slice(2)
if(args[0]==='workflow')require('node:fs').appendFileSync(process.env.DISPATCH,JSON.stringify(args))
else if(args[0]==='api')console.log(JSON.stringify(args[1].endsWith('/main')?{object:{sha:process.env.TIP}}:
  {head:{sha:process.env.APPROVED},base:{ref:"main"},state:"open"}))
else process.exit(2)`,{mode:0o755})
  const report=(extra={})=>execFileSync(process.execPath,[resolve('scripts/release-queue.mjs'),'rebuild'],
    {cwd,stdio:'pipe',env:{...env,PATH:dir+delimiter+env.PATH,DISPATCH:dispatch,TIP:tip,APPROVED:head,...extra}})
  assert.throws(()=>report({APPROVED:tip}),/PR changed/)
  assert.throws(()=>report({OPERATION:'stage'}),/approved release/)
  assert.throws(()=>report({REPLAN_COUNT:'5'}),/retry limit/)
  report()
  assert.equal(await readFile(output,'utf8'),'rebuild=true\nrestaged=true\n')
  assert.deepEqual(JSON.parse(await readFile(dispatch)).slice(-8),
    ['-f','pull_request=223','-f','head='+head,'-f','replan_count=2','-f','approved_at='+env.APPROVED_AT])
  const source=join(dir,'event.json'),digest='a'.repeat(64)
  const event={GITHUB_EVENT_NAME:'workflow_dispatch',GITHUB_EVENT_PATH:source}
  const prepare=extra=>writeFile(source,JSON.stringify({inputs:{pull_request:'223',head,bulk_review:digest,...extra}}))
  await writeFile(dispatch,'')
  for(const extra of [{head:tip},{pull_request:'123'},{bulk_review:'arbitrary-path'}]){
    await prepare(extra)
    assert.throws(()=>report(event),/Bulk review does not match/)
  }
  assert.equal(await readFile(dispatch,'utf8'),'')
  await prepare()
  report(event)
  assert.deepEqual(JSON.parse(await readFile(dispatch)).slice(-6),
    ['-f','replan_count=2','-f','approved_at='+env.APPROVED_AT,'-f','bulk_review='+digest])
  await writeFile(dispatch,'')
  report({...event,GITHUB_EVENT_NAME:'issue_comment'})
  assert.equal(JSON.parse(await readFile(dispatch)).includes('bulk_review='+digest),false)
})

test('measure from approval through activation and ledger confirmation separately',async()=>{
  const {approvalTiming}=await import('../../scripts/authorship.mjs')
  const start='2026-12-25T12:12:14Z',click=Date.parse(start)
  assert.equal(approvalTiming(start,click+20500,click+25000,'76'),
    'Release from checkbox · staged\n\n- Cloudflare activation in 21s\n- Live revision recorded in 25s\n')
  assert.match(approvalTiming(start,click+173000,click+176000,''),/regular\n\n- Cloudflare activation in 173s/)
  for(const invalid of [undefined,'bad','2099-01-01']){
    assert.equal(approvalTiming(invalid,click+5,click+7,'76'),'')
  }
})

test('only a confirmed advance supersedes a site preview before restore',async t=>{
  const workflow=await readFile('.github/workflows/release.yml','utf8')
  const step=workflow.split('      - id: restore_site\n')[1].split('      - id: stage_site\n')[0]
  const guard=step.split('        run: |\n')[1].split('          git fetch')[0]
  const cwd=await mkdtemp(join(tmpdir(),'preview-base-'))
  t.after(()=>rm(cwd,{recursive:true,force:true}))
  const git=(...args)=>execFileSync('git',args,{cwd,encoding:'utf8'}).trim()
  git('init','-qb','main')
  const commit=()=>git('-c','user.name=Test','-c','user.email=test@example.org','commit','--no-gpg-sign','-qm','change','--allow-empty')
  commit()
  const first=git('rev-parse','HEAD')
  commit()
  const second=git('rev-parse','HEAD')
  const out=join(cwd,'outputs')
  const check=base=>execFileSync('bash',['-ec',guard+'echo restore'],{cwd,encoding:'utf8',
    env:{...process.env,BASE:base,GITHUB_OUTPUT:out},stdio:'pipe'}).trim()
  assert.equal(check(second),'restore')
  assert.match(check(first),/Skipping the superseded/)
  assert.equal(await readFile(out,'utf8'),'obsolete=true\n')
  git('checkout','-q',first)
  assert.throws(()=>check(second))
})
