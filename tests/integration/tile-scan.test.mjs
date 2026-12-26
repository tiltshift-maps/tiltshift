import test from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync,spawnSync} from 'node:child_process'
import {mkdir,mkdtemp,rm,symlink,writeFile} from 'node:fs/promises'
import {tmpdir} from 'node:os'
import {join} from 'node:path'

const native=['linux','darwin'].includes(process.platform)&&spawnSync('rustc',['--version']).status===0
test('native inventory matches Node across edits, hidden files and unusual paths',{skip:!native},async t=>{
  const temp=await mkdtemp(join(tmpdir(),'tile-scan-')),root=join(temp,'tiles')
  t.after(()=>rm(temp,{recursive:true,force:true}))
  const suite=join(temp,'native-tests')
  execFileSync('rustc',['--edition=2021','--test','scripts/tile-scan.rs','-o',suite])
  execFileSync(suite)
  const run=mode=>execFileSync(process.execPath,['--input-type=module','-e',
    "import {local} from './scripts/tiles.mjs'; console.log(JSON.stringify(await local()))"],
    {encoding:'utf8',env:{...process.env,TILTSHIFT_OUT:root,TILTSHIFT_TILE_SCAN:mode}}).trim().split('\n').at(-1)
  await mkdir(join(root,'nested','.cache'),{recursive:true})
  await writeFile(join(root,'nested','.cache','ignore'),'hidden')
  await writeFile(join(root,'.DS_Store'),'hidden')
  await writeFile(join(root,'empty'),'')
  const path=join(root,'nested','Café 1\n2.bkt')
  await writeFile(path,Buffer.from([0,255,1]))
  const first=run('rust')
  assert.equal(first,run('node'))
  assert.deepEqual(Object.keys(JSON.parse(first)),['empty','nested/Café 1\n2.bkt'])
  await writeFile(path,Buffer.from([0,255,2]))
  assert.notEqual(run('rust'),first)
  assert.equal(run('rust'),run('node'))
  await symlink(path,join(root,'linked'))
  assert.equal(run('auto'),run('node'))
})

test('runner setup waits for the tile client, propagates failures and respects --no-tiles',{skip:process.platform==='win32'},async t=>{
  const temp=await mkdtemp(join(tmpdir(),'tile-setup-'))
  t.after(()=>rm(temp,{recursive:true,force:true}))
  await mkdir(join(temp,'.venv/bin'),{recursive:true})
  await mkdir(join(temp,'scripts'))
  await writeFile(join(temp,'npm'),'#!/bin/sh\nexit 0\n',{mode:0o755})
  await writeFile(join(temp,'.venv/bin/python'),'#!/bin/sh\nexit 0\n',{mode:0o755})
  await writeFile(join(temp,'scripts/tiles.mjs'),"console.log('scan started');process.exitCode=Number(process.env.FAIL)")
  const run=(fail,...args)=>spawnSync(process.execPath,[join(process.cwd(),'scripts/setup.mjs'),'--no-browser',...args],
    {cwd:temp,encoding:'utf8',env:{...process.env,PATH:temp+':'+process.env.PATH,GITHUB_ACTIONS:'true',FAIL:String(fail)}})
  const success=run(0)
  assert.equal(success.status,0)
  assert.match(success.stdout,/scan started[\s\S]*Ready/)
  const failure=run(1)
  assert.equal(failure.status,1)
  assert.doesNotMatch(failure.stdout,/Ready/)
  const skip=run(1,'--no-tiles')
  assert.equal(skip.status,0)
  assert.doesNotMatch(skip.stdout,/scan started/)
})
