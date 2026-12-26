#!/usr/bin/env node
// Take the finished models on this branch live. One command compiles them,
// uploads the changed tiles, adds them to the license page, merges the pull
// request, deploys tiltshiftmaps.com and checks the result.
//   npm run release                 needs the keys in scripts/r2.mjs
//   npm run release -- --dry-run    stop before anything leaves this computer
// The Release workflow on GitHub splits this in two, so that a recipe never
// runs on a machine that has a key.
//   npm run release -- --build FOLDER --pull NUMBER      build, without a key
//   npm run release -- --publish FOLDER --pull NUMBER    take that build live
// Add --head COMMIT to stop if the pull request has anything newer.
import {phase} from './release-progress.mjs'
import {needsRebuild} from './model-artifact.mjs'
import {readPinned,release} from './tiles.mjs'
import {pushMain} from './release-queue.mjs'
import {spawn,spawnSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {existsSync} from 'node:fs'
import {appendFile,cp,readFile,readdir,rm} from 'node:fs/promises'
import {isDeepStrictEqual,parseArgs} from 'node:util'
import {measurements,screenshots} from './model-review.mjs'
import {pushReview,reviewText} from './model-pr.mjs'
import {accept,save} from './handoff.mjs'
import {checkInstalled} from './installed.mjs'
import {listLots,lotFolder,pendingLots,registry,uploadLot} from './lots.mjs'
import {previewFolder,previewIndex,publishPreviews,verifyCards} from './share-previews.mjs'
import {liveRelease,releaseNames} from './release-check.mjs'

const {values:{'dry-run':dry=false,build:made,publish:take,pull,head}}=parseArgs({options:{
  'dry-run':{type:'boolean'},build:{type:'string'},publish:{type:'string'},pull:{type:'string'},head:{type:'string'}}})
if([dry,made,take].filter(Boolean).length>1||!!pull!==!!(made||take)||pull&&!/^[1-9]\d*$/.test(pull)||head&&(!pull||!/^[a-f0-9]{40}$/.test(head))){
  console.error('Use npm run release [-- --dry-run | --build FOLDER --pull NUMBER | --publish FOLDER --pull NUMBER]')
  process.exit(1)
}
const started=Date.now()
const say=text=>console.log(`\n${String(Math.round((Date.now()-started)/1000)).padStart(3)} s · ${text}`)
// A recipe is code. It never runs with a key in its environment.
const bare=Object.fromEntries(Object.entries(process.env).filter(([k])=>!/^(AWS_|CLOUDFLARE_|GH_|GITHUB_)/.test(k)))
const run=(env,command,...args)=>new Promise((done,fail)=>{
  spawn(command,args,{stdio:'inherit',env}).on('error',fail)
    .on('close',code=>code?fail(Error(`${command} ${args.slice(0,2).join(' ')} failed`)):done())
})
const node=(...args)=>run(bare,process.execPath,...args)
const lotEnv=project=>({...bare,TILTSHIFT_PROJECT:'examples/'+project,TILTSHIFT_OUT:lotFolder(project)})
const read=(command,...args)=>{
  const {status,stdout,stderr,error}=spawnSync(command,args,{encoding:'utf8',maxBuffer:32*1024*1024})
  if(error||status)throw error??Error(`${command} ${args.slice(0,2).join(' ')} failed\n${stderr.trim()}`)
  return stdout.trim()
}
const git=(...args)=>read('git',...args)
const list=path=>readdir(path).catch(()=>[])
// What a release changes besides the model folders.
const shared=['tiles.json','site/home/license','tests/website/audit.json',registry,'hosting/shares',previewIndex]

/** Published models stay byte for byte as they are. Another computer can round
 * a few coordinates differently, and that is no reason to replace them. */
async function pending(){
  const found=[]
  for(const city of await list('cities')){
    if(!existsSync(`cities/${city}/city.json`))continue
    const listed=new Set(JSON.parse(await readFile(`tiles/${city}/city.json`,'utf8')).landmarks.map(m=>m.id))
    for(const id of await list(`cities/${city}/landmarks`)){
      const folder=`cities/${city}/landmarks/${id}/`,recipe=['model.py','model.json'].find(f=>existsSync(folder+f))
      if(/^[_.]/.test(id)||!recipe)continue
      const receipt=await readFile(`tiles/${city}/landmarks/${id}/source.json`,'utf8').then(JSON.parse,()=>undefined)
      const {build,...record}=receipt??{}
      const same=listed.has(id)&&build?.recipeSha256===createHash('sha256').update(await readFile(folder+recipe)).digest('hex')&&
        isDeepStrictEqual(record,JSON.parse(await readFile(folder+'source.json','utf8')))
      if(!same)found.push([city,id])
    }
  }
  return found
}
/** Compiled files of a model from another branch would count as part of this
 * release. They can always be compiled again. */
async function leftovers(){
  for(const city of await list('cities'))for(const id of await list(`tiles/${city}/landmarks`)){
    const at=`tiles/${city}/landmarks/${id}`
    if(existsSync(at+'/source.json')&&!existsSync(`cities/${city}/landmarks/${id}`))
      for(const file of [at,at+'.bkm',at+'-small.bkm'])await rm(file,{recursive:true,force:true})
  }
}
/** Bring the branch up to date and make sure it holds model folders only. */
async function prepare(){
  if(git('status','--porcelain'))throw Error('Commit or remove local changes first')
  let branch=git('branch','--show-current')
  if(!made)await (await import('./r2.mjs')).ready()
  if(pull){
    // This also works for a fork. Nothing from the pull request runs before
    // the check below, and the scripts then are the ones on main.
    branch='release-'+pull
    git('fetch','--quiet','origin','main',`+refs/pull/${pull}/head:refs/pull/${pull}`)
    if(head&&git('rev-parse','refs/pull/'+pull)!==head)throw Error('The pull request has newer commits. Read them and start a new release')
    git('checkout','--quiet','-B',branch,'refs/pull/'+pull)
  }else{
    if(!branch||branch==='main'||branch==='previews')throw Error('Commit the model on its own branch first')
    read('gh','auth','status')
    git('fetch','--quiet','origin','main')
  }
  // An earlier try may have left its release here. This one starts over.
  const base=git('merge-base','HEAD','origin/main')
  git('restore','--source',base,'--staged','--worktree','--',...shared.filter(f=>git('ls-tree',base,'--',f)))
  if(git('status','--porcelain'))git('commit','--quiet','-m','Start the release again')
  git('merge','--quiet','--no-edit','origin/main')
  const other=git('diff','--name-only','origin/main','HEAD').split('\n').filter(f=>f&&!/^(cities\/[^/]+\/landmarks\/[^/]+\/|examples\/[^/]+\/(README\.md$|cities\/))/.test(f))
  if(other.length)throw Error('A release holds model folders only. Move these to another pull request:\n'+other.join('\n'))
  // A link could lead the publishing job to a file outside the checkout.
  const links=git('ls-tree','-r','HEAD','--','cities','examples').split('\n').filter(l=>!/^100(644|755) blob /.test(l))
  if(links.length)throw Error('A release holds plain files only:\n'+links.join('\n'))
  return branch
}
/** What a build depends on. Other work can reach main in the meantime. */
const inputs=(tree='HEAD')=>git('rev-parse',...['tiles.json','cities','examples',registry,'compiler','tests/website','site/home/license'].map(f=>tree+':'+f)).replaceAll('\n',' ')
const venv=process.platform==='win32'?'.venv/Scripts/python.exe':'.venv/bin/python'
const python=process.env.PYTHON||(existsSync(venv)?venv:'python3')
async function page(models){
  // A skipped render must not silently re-use the previous model's portrait.
  const out='.cache/release-portraits'
  await rm(out,{recursive:true,force:true})
  const archive=made&&process.env.BULK_REVIEW_ARCHIVE
  const restored=archive&&read(python,'scripts/bulk-portraits.py','restore',archive,out,...models.map(m=>m.join('/')))==='restored'
  await Promise.all([
    run(bare,python,'tests/website/audit.py','--live','--changed'),
    restored?Promise.resolve():run({...bare,OUT:out},process.execPath,'tests/website/portraits.mjs',...models.map(m=>m[1]))
  ])
  for(const [city,id] of models)for(const theme of ['day','night']){
    const file=city+'/'+id+'-'+theme+'.webp'
    await cp(out+'/'+file,'site/home/license/portraits/'+file)
  }
  await node('tests/website/license.mjs')
  await node('tests/website/proof.mjs')
}
/** Compile a building on its own lot and look at it on the live map. */
async function compile({project,city,id,source}){
  await rm(lotFolder(project),{recursive:true,force:true})
  const env=lotEnv(project)
  await run(env,process.execPath,'scripts/model.mjs','sources')
  await run(env,python,'compiler/lot.py',city)
  if(git('status','--porcelain','--','examples/'+project))throw Error(`lot.json does not match the recipe. Run the model check for ${project} and commit it`)
  if(made && process.env.BULK_REVIEW_ARCHIVE){
    await run(env,python,'scripts/bulk-review.py','restore',process.env.BULK_REVIEW_ARCHIVE,project,source)
    return
  }
  await run(env,process.execPath,'scripts/model.mjs','shots',city,id)
  await rm(previewFolder(project),{recursive:true,force:true})
  await node('scripts/share-images.mjs','--lot',project,city,id)
}
// Each lot owns a separate compiler output, share directory and upload prefix.
async function processLots(lots,limit,work){
  const pending=lots.values()
  let error
  await Promise.all(Array.from({length:Math.min(limit,lots.length)},async()=>{
    for(const lot of pending){
      if(error)return
      try{await work(lot)}catch(e){error=e}
    }
  }))
  if(error)throw error
}
const onMap=async({project,city,id})=>(await measurements([[city,id]],{local:true,project:`examples/${project}/`}))[0]
const rows=async(models,lots)=>[...await measurements(models),...(await Promise.all(lots.map(({project,city,id})=>
  measurements([[city,id]],{project:`examples/${project}/`,tiles:lotFolder(project)})))).flat()]
async function merge(branch,names,review,images){
  git('add','--',...shared)
  if(git('diff','--cached','--name-only'))git('commit','--quiet','-m','Release '+names)
  const head=git('rev-parse','HEAD')
  const url=pushReview({branch,pull,review,images})
  if(pull){
    // One push puts the merge on main, or fails if main moved. GitHub then
    // marks the pull request as merged. A fork's own branch stays as it is.
    // Keep the reviewed PR tip as the second parent, even for a fork.
    // Generated portraits, tiles and records belong to the merge tree.
    const commit=git('commit-tree',head+'^{tree}','-p','origin/main','-p','refs/pull/'+pull,'-m',`Merge pull request #${pull}`,'-m','Add '+names)
    try{if(process.env.GITHUB_ACTIONS)pushMain(commit);else git('push','--quiet','origin',commit+':refs/heads/main')}
    catch(error){throw Error(error.message+'\nIf main changed in the meantime, run this again')}
    return
  }
  // GitHub needs a moment to see a new commit.
  for(let tries=1;;tries++){
    try{read('gh','pr','merge',url,'--merge','--match-head-commit',head);break}
    catch(error){
      if(tries===6)throw Error(error.message+'\nIf someone else published first, run this again')
      await new Promise(done=>setTimeout(done,2000))
    }
  }
}
async function live(models,lots){
  const site=(process.env.TILTSHIFT_SITE_URL||'https://tiltshiftmaps.com').replace(/\/$/,''),{id}=JSON.parse(await readFile('tiles.json','utf8'))
  // The built site has the full tile addresses, so compare with that.
  const text=path=>fetch(site+path,{cache:'no-store'}).then(r=>r.ok?r.text():'',()=>'')
  const code=await readFile('.cache/site/instant/chunk.js','utf8')
  for(let tries=1;;tries++){
    // A script comes through hosting/worker.js, unlike the pages.
    if(await liveRelease(models,{id,code,text,lots:lots.map(l=>l.tiles)}))break
    if(tries===30)throw Error('The deploy finished, but the site does not show this release yet. Check it by hand')
    await new Promise(done=>setTimeout(done,2000))
  }
  const index=JSON.parse(await readFile('.cache/share-index.json','utf8'))
  await verifyCards(site,index,[...models,...lots.map(({lot})=>[lot.id,lot.place.id])])
  for(const [city,model] of models)console.log(`${site}/map?city=${city}&place=${model}\n${site}/home/license/#${city}/${model}`)
  for(const {lot} of lots)console.log(`${site}/map?city=${lot.id}&place=${lot.place.id}`)
}
async function deploy(models,lots,back){
  say('Deploying')
  git('fetch','--quiet','origin','main')
  git('checkout','--quiet','--detach','origin/main')
  try{
    await run({...process.env,...take?{TILTSHIFT_MODEL_PUBLISH:'1'}:{}},process.execPath,'scripts/site.mjs','deploy')
    const listed=JSON.parse(await readFile(registry,'utf8'))
    await live(models,listed.filter(l=>lots.some(({project})=>project===l.project)))
  }finally{git('checkout','--quiet',back)}
  say('Live')
}
const merged=()=>{
  git('fetch','--quiet','origin','main',`+refs/pull/${pull}/head:refs/pull/${pull}`)
  return !spawnSync('git',['merge-base','--is-ancestor','refs/pull/'+pull,'origin/main']).status
}
/** The deploy failed after the merge, and this run repeats it. */
async function again(){
  const {models,lots=[]}=JSON.parse(await readFile(take+'/release.json','utf8'))
  if(!models.every(m=>m.length===2&&m.every(s=>/^[a-z0-9-]+$/.test(s))))throw Error('Unexpected model name in the build')
  git('checkout','--quiet','--detach','origin/main')
  await node('scripts/tiles.mjs',...(made||take?['pull','--models']:[]))
  await deploy(models,lots,'HEAD')
}
let prepared=false
async function main(){
  const batch=take&&process.env.MODEL_STAGE&&process.env.OPERATION==='release'&&process.env.BATCH_MODE==='true'
  if(batch){
    const {alreadyPublished}=await import('./release-batch.mjs')
    if(await alreadyPublished(pull,head))return appendFile(process.env.GITHUB_OUTPUT,'covered=true\n')
  }
  if(pull&&merged()){
    if(made||process.env.MODEL_STAGE)throw Error(`Pull request ${pull} is already merged`)
    return again()
  }
  if(take&&process.env.GITHUB_ACTIONS&&!process.env.MODEL_STAGE)await node('scripts/release-queue.mjs','verify')
  const branch=dry?undefined:await prepare()
  // Check before accepting files, downloading tiles or uploading anything.
  // Only the reporting job can dispatch another release.
  const built=take&&JSON.parse(await readFile(take+'/release.json','utf8'))
  const tip=take&&git('rev-parse','origin/main')
  if(take&&built.base&&await needsRebuild(built.base,tip,head)){
    if(!process.env.MODEL_STAGE||process.env.OPERATION!=='release')
      throw Error('The inputs to the model build changed. Start a new release.')
    say('Main changed the model inputs. Requesting a new build of the approved commit.')
    return appendFile(process.env.GITHUB_OUTPUT,'rebuild=true\n')
  }
  prepared=!dry
  // Main may have brought a new library. Find out before the long part.
  await checkInstalled()
  // Start from the pinned release. Everything else counts as a change.
  await node('scripts/tiles.mjs',...(made||take?['pull','--models']:[]))
  await node('scripts/model.mjs','sources')
  await leftovers()
  // One inventory instead of spawning Git once per standalone model.
  const trees=new Map(git('ls-tree','-rd','--format=%(path)%x09%(objectname)','HEAD','examples')
    .split('\n').map(line=>line.split('\t')))
  const models=await pending(),lots=await pendingLots(path=>{
    const id=trees.get(path)
    if(!id)throw Error('Missing committed lot '+path)
    return id
  }),from=pull&&inputs()
  const all=[...models,...lots.map(l=>[l.city,l.id])],names=releaseNames(all),members=[]
  if(!all.length)throw Error('Every model here is already live')
  let images,review
  if(take){
    say('Checking the build of '+names)
    let baseline,expected=from
    if(built.base&&built.base!==tip){
      const tree=git('merge-tree','--write-tree',built.base,head)
      expected=inputs(tree)
      const old=await release(JSON.parse(git('show',built.base+':tiles.json')))
      baseline=async file=>JSON.parse(await readPinned(old,file.slice('tiles/'.length)))
    }
    images=await accept(take,models,expected,lots,baseline)
    review=reviewText(await rows(models,lots))
    if(batch&&all.length===1){
      const {collect}=await import('./release-batch.mjs')
      const peers=await collect({base:tip,head,pull})
      const pins=new Map()
      for(const peer of peers){
        const {number,head:other,artifact,run,item,tree,built:receipt,dir}=peer
        const {project,city,id,folder}=item
        git('checkout',tree,'--',folder)
        const add=project?[]:[[city,id]]
        const isolated=project?[{project,city,id,source:git('rev-parse',tree+':examples/'+project+'/cities')}]:[]
        const original=git('merge-tree','--write-tree',receipt.base,other)
        // Always overlay a sibling's rows on the evolving catalog. The rest
        // must match its own pinned baseline, including same-city siblings.
        if(add.length&&!pins.has(receipt.base))
          pins.set(receipt.base,await release(JSON.parse(git('show',receipt.base+':tiles.json'))))
        const source=async file=>JSON.parse(await readPinned(pins.get(receipt.base),file.slice('tiles/'.length)))
        const pair=await accept(dir,add,inputs(original),isolated,source)
        members.push({number,head:other,artifact,run,item,tree,images:pair,review:reviewText(await rows(add,isolated))})
        models.push(...add)
        lots.push(...isolated)
      }
      if(members.length){
        await node('scripts/model.mjs','sources')
        say('Combined approved releases '+[pull,...members.map(m=>m.number)].join(', '))
      }
    }
    if(models.length){
      if((await pending()).length)throw Error('The build does not match its recipes')
      await run(bare,python,'tests/website/audit.py','--bundles')
      await node('tests/website/license.mjs')
    }
    await phase('tiles','success',{members})
    say('Uploading the tiles')
    if(models.length)await run(process.env,process.execPath,'scripts/tiles.mjs','publish','--models')
  }else{
    say('Building '+names)
    bare.TILTSHIFT_REVIEW_SITE='.cache/model-review-site'
    await node('scripts/build.mjs','--model-review')
    for(const [city,id] of models)await node('scripts/model.mjs','add',city,id)
    await processLots(lots,process.env.BULK_REVIEW_ARCHIVE?4:1,compile)
    review=reviewText(await rows(models,lots))
    // A lot was rendered on the live map while it was built.
    const local=dry||made
    // In isolated builds tiles.json stays pinned (dry-run). The gallery and
    // review use separate outputs. Never overlap a real upload with review.
    const capture=async()=>{images=await screenshots(models.length?review.rows[0]:await onMap(lots[0]),node)}
    if(!local||!models.length)await capture()
    if(models.length){
      say(local?'Making the license page':'Uploading the tiles and making the license page')
      // The upload is not visible to anyone until tiles.json is on main.
      const reviewDone=local?capture():Promise.resolve()
      const work=await Promise.allSettled([page(models),reviewDone.then(()=>run(local?bare:process.env,process.execPath,'scripts/tiles.mjs','publish',...local?['--dry-run']:[],...made?['--models']:[]))])
      const failed=work.find(w=>w.status==='rejected')
      if(failed)throw failed.reason
    }
    if(made)await save(made,models,from,images,lots,git('rev-parse','origin/main'))
    if(local)return say('Ready. Nothing was published')
  }
  await processLots(lots,12,async lot=>{lot.tiles=await uploadLot(lotFolder(lot.project))})
  if(lots.length){
    await listLots(lots)
    await publishPreviews(lots)
  }
  if(take&&process.env.MODEL_STAGE){
    const {stageCatalog}=await import('./catalog-publish.mjs')
    return stageCatalog(process.env.MODEL_STAGE,{shared,names,review,images,models,lots,members})
  }
  say('Merging')
  await merge(branch,names,review,images)
  await deploy(models,lots,branch)
}
try{await main()}catch(error){
  // Keep what was made so far in a commit. The next try replaces it.
  if(prepared){
    git('add','--',...shared)
    if(git('diff','--cached','--name-only'))git('commit','--quiet','-m','Unfinished release')
  }
  console.error('\n'+error.message);process.exitCode=1
}
