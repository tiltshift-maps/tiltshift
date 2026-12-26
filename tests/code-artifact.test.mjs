import test from 'node:test'
import assert from 'node:assert/strict'
import {randomBytes} from 'node:crypto'
import {execFileSync} from 'node:child_process'
import {mkdtemp,mkdir,readFile,rm,stat,symlink,writeFile} from 'node:fs/promises'
import {dirname,join} from 'node:path'
import {fileURLToPath} from 'node:url'
import {tmpdir} from 'node:os'

test('restore only the tested site, indexes and ledger meshes into a fresh publish checkout',async t=>{
  const root=await mkdtemp(join(tmpdir(),'prepared-site-'))
  t.after(()=>rm(root,{recursive:true,force:true}))
  const checkout=join(root,'build'),publish=join(root,'publish'),bundle=join(root,'site.bundle')
  await mkdir(checkout)
  const git=(cwd,...args)=>execFileSync('git',args,{cwd,encoding:'utf8'}).trim()
  const put=async(path,body)=>{const file=join(checkout,path);await mkdir(dirname(file),{recursive:true});await writeFile(file,body)}
  git(checkout,'init','--quiet')
  git(checkout,'config','user.name','Release rehearsal')
  git(checkout,'config','user.email','release@example.test')
  await put('.gitignore','.cache/\ntiles/\n')
  const originalAsset=randomBytes(128*1024)
  await put('static.jpg',originalAsset)
  git(checkout,'add','.')
  git(checkout,'commit','-qm','base')
  const base=git(checkout,'rev-parse','HEAD')
  await put('code.js','export const model=1')
  git(checkout,'add','code.js')
  git(checkout,'commit','-qm','reviewed code')
  const head=git(checkout,'rev-parse','HEAD'),tree=git(checkout,'rev-parse','HEAD^{tree}')
  git(root,'clone','--quiet',checkout,publish)
  const inputs={...process.env,BASE:base,HEAD:head,TREE:tree}
  const script=fileURLToPath(new URL('../scripts/code-artifact.mjs',import.meta.url))
  const run=(cwd,action,env=inputs)=>execFileSync(process.execPath,[script,action,bundle],{cwd,env,stdio:'pipe'})
  const files={'.cache/site/static.jpg':originalAsset,'.cache/site/start.js':'compiled source','.cache/share-index.json':'[]',
    '.cache/building-shell.json':'{}','tiles/catalog.json':'{}','tiles/boston/city.json':'{}','tiles/boston/landmarks/hall.bkm':'mesh'}
  for(const [path,text] of Object.entries(files))await put(path,text)
  run(checkout,'save')
  assert.ok((await stat(bundle)).size<originalAsset.length/2,'the reviewed static asset is already in both checkouts')
  assert.throws(()=>run(publish,'restore',{...inputs,HEAD:base}),/different inputs/)
  assert.throws(()=>run(publish,'restore',{...inputs,TREE:head}),/different inputs/)
  run(publish,'restore')
  for(const [path,value] of Object.entries(files))assert.deepEqual(await readFile(join(publish,path)),Buffer.from(value))
  assert.equal(git(publish,'status','--porcelain'),'')
  assert.throws(()=>run(publish,'restore'),/fresh checkout/)
  await symlink('../../../static.jpg',join(checkout,'.cache/site/link'))
  run(checkout,'save')
  assert.throws(()=>run(publish,'restore'),/Unexpected entry/)
})

test('a release checkout without old file versions packs and restores a pull request from an outdated main',async t=>{
  const root=await mkdtemp(join(tmpdir(),'lean-site-'))
  t.after(()=>rm(root,{recursive:true,force:true}))
  const origin=join(root,'origin'),bundle=join(root,'site.bundle')
  const env={...process.env,GIT_AUTHOR_NAME:'Test',GIT_AUTHOR_EMAIL:'test@example.org',GIT_COMMITTER_NAME:'Test',GIT_COMMITTER_EMAIL:'test@example.org'}
  const git=(cwd,...args)=>execFileSync('git',args,{cwd,env,encoding:'utf8',stdio:'pipe'}).trim()
  const put=async(cwd,path,body)=>{const file=join(cwd,path);await mkdir(dirname(file),{recursive:true});await writeFile(file,body)}
  const commit=async(files,name)=>{
    for(const [path,body] of Object.entries(files))await put(origin,path,body)
    git(origin,'add','.')
    git(origin,'commit','-qm',name)
    return git(origin,'rev-parse','HEAD')
  }
  await mkdir(origin)
  git(origin,'init','-q','-b','main')
  git(origin,'config','commit.gpgsign','false')
  git(origin,'config','uploadpack.allowFilter','true')
  git(origin,'config','uploadpack.allowAnySHA1InWant','true')
  const current=randomBytes(128*1024),added=randomBytes(64*1024)
  await commit({'.gitignore':'.cache/\ntiles/\n','portrait.webp':randomBytes(128*1024)},'old main')
  git(origin,'switch','-qc','proposal')
  const head=await commit({'added.webp':added},'proposal')
  git(origin,'update-ref','refs/pull/1/head',head)
  git(origin,'switch','-q','main')
  const base=await commit({'portrait.webp':current},'new main')
  // The same fetch as the full checkouts in release.yml.
  const checkout=name=>{
    const cwd=join(root,name)
    git(root,'init','-q','-b','main',cwd)
    git(cwd,'remote','add','origin','file://'+origin)
    git(cwd,'fetch','-q','--no-tags','--filter=blob:none','--depth=2147483647','origin','+refs/heads/main*:refs/remotes/origin/main*')
    git(cwd,'checkout','-q','-B','main','refs/remotes/origin/main')
    git(cwd,'fetch','-q','origin','refs/pull/1/head')
    assert.equal(git(cwd,'rev-parse','--is-shallow-repository'),'false')
    assert.equal(git(cwd,'for-each-ref','--format=%(refname)','refs/remotes'),'refs/remotes/origin/main')
    return cwd
  }
  const build=checkout('build'),publish=checkout('publish')
  git(build,'merge','-q','--no-ff','--no-edit',head)
  const tree=git(build,'rev-parse','HEAD^{tree}')
  const script=fileURLToPath(new URL('../scripts/code-artifact.mjs',import.meta.url))
  const run=(cwd,action,extra={})=>execFileSync(process.execPath,[script,action,bundle],{cwd,env:{...env,BASE:base,HEAD:head,TREE:tree,...extra},stdio:'pipe'})
  const files={'.cache/site/portrait.webp':current,'.cache/site/added.webp':added,'.cache/site/start.js':'compiled source',
    '.cache/share-index.json':'[]','.cache/building-shell.json':'{}','tiles/catalog.json':'{}','tiles/boston/city.json':'{}',
    'tiles/boston/landmarks/hall.bkm':'mesh'}
  for(const [path,body] of Object.entries(files))await put(build,path,body)
  const trace=join(root,'trace')
  run(build,'save',{GIT_TRACE:trace})
  assert.doesNotMatch(await readFile(trace,'utf8'),/git fetch/,'saving does not download old file versions')
  assert.ok((await stat(bundle)).size<added.length/2,'files on main or in the pull request stay out of the bundle')
  run(publish,'restore')
  for(const [path,body] of Object.entries(files))assert.deepEqual(await readFile(join(publish,path)),Buffer.from(body))
  assert.equal(git(publish,'merge-tree','--write-tree',base,head),tree)
})
