import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {mkdirSync,mkdtempSync,rmSync,writeFileSync} from 'node:fs'
import {join,dirname,resolve} from 'node:path'
import {tmpdir} from 'node:os'
import {pathToFileURL} from 'node:url'

test('reuse a city render across publisher changes and unrelated registry edits only',t=>{
  const cwd=mkdtempSync(join(tmpdir(),'render-deps-'))
  t.after(()=>rmSync(cwd,{recursive:true,force:true}))
  const git=(...args)=>execFileSync('git',args,{cwd,encoding:'utf8'}).trim()
  git('init','-qb','main')
  git('config','user.name','Test')
  git('config','user.email','test@example.org')
  git('config','commit.gpgsign','false')
  function commit(files){
    for(const [name,data] of Object.entries(files)){
      mkdirSync(dirname(join(cwd,name)),{recursive:true})
      writeFileSync(join(cwd,name),JSON.stringify(data))
    }
    git('add','.')
    git('commit','-qm','test')
    return git('rev-parse','HEAD')
  }
  const registry='compiler/lot_surveys.json',model='cities/nyc/landmarks/walk/model.py'
  const base=commit({[registry]:{local:['nyc',{}]},'cities/nyc/source.json':{datasets:{local:{},another:{}}},'tiles.json':{index:'same'}})
  git('switch','-qc','proposed')
  const head=commit({[model]:'approved'})
  const module=pathToFileURL(resolve('scripts/model-artifact.mjs')).href
  function rebuild(files){
    git('switch','-q','--detach',base)
    const tip=commit(files)
    const source='import {needsRebuild} from '+JSON.stringify(module)+';console.log(await needsRebuild(...process.argv.slice(1)))'
    return execFileSync(process.execPath,['--input-type=module','-e',source,base,tip,head],{cwd,encoding:'utf8'}).trim()==='true'
  }
  assert.equal(rebuild({[registry]:{local:['nyc',{}],new:['saigon',{}]},'docs/lot-surveys.md':'added'}),false)
  assert.equal(rebuild({'scripts/release-queue.mjs':1,'scripts/authorship.mjs':2,'scripts/build-fork-model.sh':3,'tests/authorship.test.mjs':4,'.github/workflows/release-refresh.yml':5}),false)
  assert.equal(rebuild({'scripts/code-artifact.mjs':1,'tests/code-artifact.test.mjs':2}),false)
  assert.ok(rebuild({[registry]:{local:['nyc',{terms:'changed'}]}}))
  assert.ok(rebuild({[registry]:{local:['nyc',{}],another:['nyc',{}]}}))
  assert.ok(rebuild({[registry]:{}}))
  for(const file of [model,'src/gl/render.ts','tests/website/portraits.mjs','compiler/provenance.py','scripts/model.mjs','wasm/mesh.wasm','package-lock.json'])
    assert.ok(rebuild({[file]:'changed'}),file)
})

test('only reuse a city manifest when every storage prefix still resolves',async()=>{
  const {samePrefix}=await import('../../scripts/tiles.mjs')
  const files={'nyc/landmarks/a.bkm':['a',5],'nyc/city.json':['b',6]}
  const old={pin:{id:'yesterday'},files,folders:['shared'],packed:'v1'}
  assert.ok(samePrefix(old,old,'today','nyc/city.json'))
  assert.equal(samePrefix(old,{...old,folders:['another']},'today','nyc/city.json'),false)
  assert.equal(samePrefix({...old,folders:['yesterday']},{...old,folders:['yesterday']},'today','nyc/city.json'),false)
  assert.equal(samePrefix(old,{...old,packed:'v2'},'today','nyc/city.json'),false)
})

test('a new live revision after building the site can only replan a confirmed forward movement',async()=>{
  const {stageParent}=await import('../../scripts/catalog-publish.mjs')
  const history=['A','B','C']
  const ancestor=(a,b)=>history.includes(a)&&history.indexOf(a)<=history.indexOf(b)
  assert.equal(await stageParent('B',{revision:'B'},()=>assert.fail(),ancestor),'current')
  assert.equal(await stageParent('A',{revision:'B'},()=> 'C',ancestor),'advanced')
  assert.equal(await stageParent('B',{revision:'A'},()=> 'B',ancestor),'behind')
  await assert.rejects(stageParent('B',{revision:'X'},()=> 'C',ancestor),/expected history/)
  await assert.rejects(stageParent('B',{revision:'C'},()=> 'A',ancestor),/expected history/)
})

test('retry isolated tile 403s after the queue drains, never skip verification',async()=>{
  const {pullFiles}=await import('../../scripts/tiles.mjs')
  const calls=[],denied=Object.assign(Error('denied'),{status:403})
  await pullFiles(['a','b','c'],1,async key=>{
    calls.push(key)
    if(calls.length===1)throw denied
  })
  assert.deepEqual(calls,['a','b','c','a'])
  await assert.rejects(pullFiles(['a'],1,async()=>{throw denied}),/denied/)
  let count=0
  await assert.rejects(pullFiles(['a'],1,async()=>{count++;throw Error('Wrong contents')}),/Wrong contents/)
  assert.equal(count,1)
})
