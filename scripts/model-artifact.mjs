// Only reuse artifacts produced by the approved release workflow on main.
import {execFileSync} from 'node:child_process'
import {isDeepStrictEqual} from 'node:util'
import {release} from './tiles.mjs'
import {previousHead} from './authorship.mjs'
import {appendFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'

const git=(...args)=>execFileSync('git',args,{encoding:'utf8',maxBuffer:32*1024*1024}).trim()
const api=path=>JSON.parse(execFileSync('gh',['api',path],{encoding:'utf8',maxBuffer:16*1024*1024}))
// A cached render is still decoded and audited by the current publisher.
// Only ignore paths known to have no effect on rendering or source checks.
const orchestration=/^(?:\.github\/workflows\/release(?:-comment)?\.yml|scripts\/(?:model-artifact|benchmark-model-render|release-batch|release-comment|release-queue|authorship|catalog-publish|promote)\.mjs|scripts\/build-fork-model\.sh|tests\/(?:integration\/[^/]+|authorship|release-comment)\.test\.mjs|AGENTS\.md|README\.md)$/
const generated=/^(?:cities\/[^/]+\/landmarks\/|examples\/[^/]+\/cities\/|site\/home\/license\/(?:records\/|downloads\/|portraits\/|buildings\.json$|datasets\.json$)|hosting\/lot-previews\.json$|hosting\/shares\/|site\/ui\/lots\.json$|tests\/website\/audit\.json$|tiles\.json$)/
const paths=(...refs)=>git('diff','--no-renames','--name-only','-z',...refs).split('\0').filter(Boolean)

function sameRegistrations(base,tip,head,modified){
  const registry='compiler/lot_surveys.json'
  const read=(ref,path)=>JSON.parse(git('show',ref+':'+path))
  const before=read(base,registry),after=read(tip,registry)
  const roots=new Set()
  for(const file of modified){
    if(/^examples\/[a-z0-9-]+\/README\.md$/.test(file))continue
    const city=file.match(/^((?:examples\/[a-z0-9-]+\/)?cities\/[a-z0-9-]+)\//)
    if(!city)return false
    roots.add(city[1])
  }
  // register() checks every dataset in the city, including newly added
  // registrations that shadow an existing key. Use the tested merge tree.
  if(!roots.size)return false
  const tree=git('merge-tree','--write-tree',base,head)
  for(const root of roots){
    const {datasets}=read(tree,root+'/source.json')
    if(!datasets||!Object.keys(datasets).length)return false
    for(const key of Object.keys(datasets))if(!isDeepStrictEqual(before[key],after[key]))return false
  }
  return true
}
export function compatible(base,tip,head){
  if(![base,tip,head].every(s=>/^[a-f0-9]{40}$/.test(s)))return false
  if(base===tip)return true
  if(git('merge-base',base,tip)!==base)return false
  const files=paths(base,tip),modified=paths(base+'...'+head)
  const targets=modified.map(path=>path.split('/').slice(0,path.startsWith('examples/')?2:4).join('/'))
  return files.every(path=>{
    if(path==='compiler/lot_surveys.json')return sameRegistrations(base,tip,head,modified)
    return orchestration.test(path)||path.startsWith('docs/')||path.startsWith('.agents/skills/')||
      generated.test(path)&&!targets.some(folder=>path===folder||path.startsWith(folder+'/'))
  })
}
export async function sameSurvey(base,tip){
  const pin=ref=>JSON.parse(git('show',ref+':tiles.json'))
  const before=pin(base),after=pin(tip)
  if(before.index===after.index)return true
  const landscape=files=>Object.fromEntries(Object.entries(files).filter(([name])=>
    name!=='catalog.json'&&!name.endsWith('/city.json')&&!name.includes('/landmarks/')).map(([name,record])=>[name,record[0]]))
  const [old,current]=await Promise.all([release(before),release(after)])
  return isDeepStrictEqual(landscape(old.files),landscape(current.files))
}

// Only a forward change on main can invalidate a previously reviewed build
// and request another one. Missing history, bad input and read errors fail closed.
export async function needsRebuild(base,tip,head){
  if(![base,tip,head].every(s=>/^[a-f0-9]{40}$/.test(s)))throw Error('Expected full model build revisions')
  if(base===tip)return false
  git('merge-base','--is-ancestor',base,tip)
  return !compatible(base,tip,head)||!await sameSurvey(base,tip)
}

// A job may finish between the artifact lookup and the status check. Read
// once more after observing completion before launching a duplicate build.
export async function waitForArtifact(read,pending,until){
  let id=await read()
  while(!id&&Date.now()<until){
    if(!await pending())return read()
    await new Promise(resolve=>setTimeout(resolve,10000))
    id=await read()
  }
  return id
}

// site.mjs determines the shape of every city's start files. Key the
// archive by the tested merge tree, not the workflow's main SHA (which can
// serve many different PRs). Individual files still require byte equality.
export function deliveryKey(tree){
  if(!/^[a-f0-9]{40}$/.test(tree))throw Error('Expected a merge tree')
  return 'delivery-br-v2-'+git('rev-parse','--verify',tree+':scripts/site.mjs')
}

export function deliverySeed(key,base,lookup){
  for(const name of new Set([key,base,'delivery-br-v1'])){
    const match=lookup(name).find(a=>a.name===name&&!a.expired&&a.workflow_run?.head_branch==='main')
    if(match)return {name,id:match.workflow_run.id}
  }
}

if(import.meta.url===pathToFileURL(process.argv[1]||'').href){
  const {GITHUB_REPOSITORY:repo,HEAD:head,BASE:tip,PULL:pull,GITHUB_RUN_ID:current}=process.env
  const kind=process.env.KIND||'model',tree=process.env.TREE
  const root='repos/'+repo+'/actions',name=kind==='code'?'code-'+pull+'-'+head+'-'+tree:'model-'+pull+'-'+head
  const workflow=api(root+'/workflows/release.yml')
  // Content is checked by decoding every entry against the file to ship.
  // A missing performance cache never blocks the full build.
  if(process.argv.includes('--wait'))try{
    const key=deliveryKey(tree)
    appendFileSync(process.env.GITHUB_OUTPUT,'delivery_key='+key+'\n')
    const seed=deliverySeed(key,deliveryKey(tip),name=>api(root+'/artifacts?per_page=100&name='+name).artifacts)
    if(seed){
      console.log('Compression cache '+seed.name+' from run '+seed.id+(seed.name===key?' (same site generator)':' (fallback)'))
      appendFileSync(process.env.GITHUB_OUTPUT,'delivery_run='+seed.id+'\ndelivery_name='+seed.name+'\n')
    }
  }catch(error){console.warn('Compression cache lookup failed. Building from source.')}
  const suffix=' pull request '+pull+' at '+head
  const titles=new Set(['Prepare'+suffix,'Stage'+suffix,'Release'+suffix])
  const eligible=async run=>run.workflow_id===workflow.id&&run.event==='workflow_dispatch'&&
    run.head_repository?.full_name===repo&&titles.has(run.display_title)&&
    (kind==='code'?run.head_sha===tip:compatible(run.head_sha,tip,head)&&await sameSurvey(run.head_sha,tip))
  async function cached(artifactName=name,exact=false){
    const {artifacts}=api(root+'/artifacts?per_page=100&name='+artifactName)
    for(const item of artifacts){
      if(item.expired||item.workflow_run?.head_branch!=='main')continue
      const run=api(root+'/runs/'+item.workflow_run.id)
      if(exact&&run.head_sha!==tip||!await eligible(run))continue
      if(kind==='code'||exact){
        const {jobs}=api(root+'/runs/'+run.id+'/jobs')
        if(!jobs.some(job=>job.name===(exact?'stage':'build')&&job.conclusion==='success'))continue
      }
      return run.id
    }
  }
  // If review and release arrive together, wait for the earlier render on
  // Linux. Only wait on lower run IDs, so concurrent requests cannot deadlock.
  async function pending(jobName='build'){
    const {workflow_runs}=api(root+'/workflows/release.yml/runs?branch=main&event=workflow_dispatch&per_page=100')
    for(const run of workflow_runs){
      if(run.id>=Number(current)||run.status==='completed'||!await eligible(run))continue
      if(jobName==='stage'&&(kind==='model'?run.display_title==='Prepare'+suffix:run.display_title!=='Prepare'+suffix))continue
      const {jobs}=api(root+'/runs/'+run.id+'/jobs')
      if(!jobs.some(job=>job.name===jobName&&job.status==='completed'))return true
    }
    return false
  }
  const until=process.argv.includes('--wait')?Date.now()+30*60000:0
  if((kind==='model'||process.env.STAGE_SITE==='true')&&process.env.OPERATION==='release'&&process.env.RESTAGE!=='true'){
    const live=await previousHead()
    const catalog='catalog-'+pull+'-'+head+'-'+tip+'-'+live.id
    const stage=live.revision===tip&&await waitForArtifact(()=>cached(catalog,true),()=>pending('stage'),until)
    if(stage){
      console.log('Reusing staged catalog from run '+stage)
      appendFileSync(process.env.GITHUB_OUTPUT,'catalog_run='+stage+'\ncatalog_name='+catalog+'\n')
      process.exit(0)
    }
  }
  const id=await waitForArtifact(()=>cached(),()=>pending(),until)
  if(id){
    console.log('Reusing '+kind+' artifact from run '+id)
    appendFileSync(process.env.GITHUB_OUTPUT,'run='+id+'\n')
  }
}
