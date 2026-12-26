// Only run from a clean main checkout. Never check out a candidate in the job
// with write access. Build the same merge tree again from the two approved IDs.
import {execFile,execFileSync} from 'node:child_process'
import {appendFileSync,readFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
import {setTimeout as sleep} from 'node:timers/promises'
import {phase} from './release-progress.mjs'
import {forkModel,releasable} from './release-comment.mjs'

const repo='tiltshift-maps/tiltshift'
const {HEAD:head,PULL:pull,BASE:base}=process.env
const run=(cmd,...args)=>execFileSync(cmd,args,{encoding:'utf8',maxBuffer:32*1024*1024}).trim()
const git=(...args)=>run('git',...args)
const api=path=>JSON.parse(run('gh','api',path))

export function checkPull(pr,sha){
  if(!/^[a-f0-9]{40}$/.test(sha)||pr.head.sha!==sha)throw Error('The PR changed. Check the new commit to release it.')
  if(pr.base.ref!=='main'||pr.draft||pr.state!=='open')throw Error('Expected an open, ready pull request targeting main')
}

export function route(files){
  if(!files.length)throw Error('No changes to release')
  if(releasable(files))return 'model'
  if(files.some(f=>/^(cities\/[^/]+\/landmarks\/|examples\/[^/]+\/cities\/)/.test(f)))
    throw Error('Separate model recipes from code changes so the model build can validate them independently.')
  return 'code'
}

// These inputs can change the built site but never the trusted Worker,
// its imports, Wrangler configuration, installed packages or tile inventory.
export function canStageSite(files){
  return files.length>0&&files.every(path=>
    /^(?:src\/|scripts\/|docs\/|tests\/|\.github\/|compiler\/|README\.md$|site\/(?:explore\.(?:css|js)|map\.html)$)/.test(path))
}

function current(){
  if(!/^[1-9]\d*$/.test(pull))throw Error('Expected a pull request number')
  const pr=api('repos/'+repo+'/pulls/'+pull)
  checkPull(pr,head)
  const tip=api('repos/'+repo+'/git/ref/heads/main').object.sha
  if(base&&tip!==base)throw Error('Main changed during the build. Start a new release.')
  return tip
}

// The release token cannot introduce a new workflow. GitHub accepts an
// existing path and blob on an upstream branch, but even a clean merge can
// produce a workflow that exists on neither parent. Catch it before build.
function checkWorkflows(tip,tree){
  const workflows=rev=>git('ls-tree','-rz','--format=%(objectname)%x09%(path)',rev,'--','.github/workflows/')
    .split('\0').filter(entry=>/\.ya?ml$/i.test(entry))
  const needed=new Set(workflows(tree))
  const include=rev=>{for(const entry of workflows(rev))needed.delete(entry)}
  include(tip)
  if(!needed.size)return
  // The publishing checkout holds only main, so fetch the other branches here.
  // A pull ref alone does not count.
  git('fetch','--quiet','--prune','--no-tags','--filter=blob:none','origin','+refs/heads/*:refs/remotes/origin/*')
  const refs=new Set(git('for-each-ref','--format=%(objectname)','refs/remotes/origin/').split('\n').filter(Boolean))
  if(refs.delete(head))include(head)
  for(const ref of refs){
    if(!needed.size)return
    include(ref)
  }
  if(needed.size)throw Error('GitHub requires the merged workflow on a branch in this repository. Merge main into the PR branch, push the combined workflow here and review the new commit.')
}

function candidate(){
  const tip=current()
  // The sparse planning checkout can predate a concurrent publication.
  // Compute against the observed main commit, never a moving branch name.
  if(tip!==git('rev-parse','HEAD')){
    if(base)throw Error('Publish checkout differs from the tested base')
    git('fetch','--quiet','origin','refs/heads/main')
    git('merge-base','--is-ancestor','HEAD',tip)
    git('merge-base','--is-ancestor',tip,'FETCH_HEAD')
    console.log('Main advanced. Planning against '+tip)
  }
  git('fetch','--quiet','origin','refs/pull/'+pull+'/head')
  if(git('rev-parse','FETCH_HEAD')!==head)throw Error('A newer commit arrived')
  const files=git('diff','--no-renames','--name-only','-z',tip+'...'+head).split('\0').filter(Boolean)
  if(process.env.FORK_MODEL==='true'){
    if(process.env.OPERATION!=='stage'||!forkModel(files))throw Error('Expected a model-only fork preparation')
    const modes=git('ls-tree','-r',head,'--',...files).split('\n')
    if(modes.some(line=>!/^100644 blob /.test(line)))throw Error('Fork preparation requires plain model files')
  }
  const kind=route(files)
  const tree=git('merge-tree','--write-tree',tip,head)
  if(!/^[a-f0-9]{40}$/.test(tree))throw Error('Unexpected merge tree')
  if(files.some(path=>path.startsWith('.github/workflows/')))checkWorkflows(tip,tree)
  return {kind,tree,base:tip,...(kind==='code'&&canStageSite(files)?{site:'true'}:{})}
}

// Publish the required check only on the exact, tested merge commit. The PR
// head never gets a passing queue check, even while production is deploying.
export function verifyChain(base,head,commit,members=[]){
  let parent=base
  for(const row of [...members,{head,commit}]){
    if(!/^[a-f0-9]{40}$/.test(row.commit)||git('show','-s','--format=%P',row.commit)!==parent+' '+row.head)
      throw Error('Expected a queued merge of the tested main revision')
    parent=row.commit
  }
}
export function pushMain(commit,members=[],confirm=undefined){
  if(!process.env.GITHUB_ACTIONS||!base||members.length&&!confirm)throw Error('Expected a queued merge of the tested main revision')
  verifyChain(base,head,commit,members)
  current()
  const ref='refs/heads/release-candidates/'+commit
  const push=target=>execFileSync('git',['push','--quiet','origin',target],{stdio:'inherit'})
  push(commit+':'+ref)
  try{
    run('gh','api','repos/'+repo+'/check-runs','--method','POST','-f','name=Release queue',
      '-f','head_sha='+commit,'-f','status=completed','-f','conclusion=success',
      '-f','details_url=https://github.com/'+repo+'/actions/runs/'+process.env.GITHUB_RUN_ID)
    for(const member of members)confirm(member)
    current()
    push(commit+':refs/heads/main')
  }finally{
    // Once the protected push has returned, cleanup can overlap activation.
    // Keep the child attached so the runner waits for cleanup before exit.
    execFile('git',['push','--quiet','origin',':'+ref],{timeout:30000},error=>{
      if(error)console.warn('Could not remove '+ref)
    })
  }
}

// Only a confirmed match can open the publication gate. Never repeat writes.
export async function waitForProduction(tip,read,wait=sleep){
  for(const delay of [0,1000,2000,4000,8000,16000]){
    if(delay)await wait(delay)
    const ledger=await read()
    if(ledger.revision===tip)return ledger
  }
  throw Error('Production did not catch up to main at '+tip)
}

export function requeue({restage=false}={}){
  const count=process.env.REPLAN_COUNT||'0'
  if(!/^[0-4]$/.test(count))throw Error('Automatic release retry limit reached. Check main and production.')
  // Preserve the pinned review archive through both rebuild and restage.
  // Every new build downloads and verifies it again for the same PR head.
  const dispatch=process.env.GITHUB_EVENT_NAME==='workflow_dispatch'&&process.env.GITHUB_EVENT_PATH
  const inputs=dispatch&&JSON.parse(readFileSync(dispatch,'utf8')).inputs
  const digest=inputs?.bulk_review
  if(digest&&(inputs.pull_request!==pull||inputs.head!==head||typeof digest!=='string'||!/^[a-f0-9]{64}$/.test(digest)))
    throw Error('Bulk review does not match the approved release inputs')
  run('gh','workflow','run','release.yml','--repo',repo,'--ref','main',
    '-f','pull_request='+pull,'-f','head='+head,'-f','replan_count='+(Number(count)+1),
    ...(process.env.APPROVED_AT?['-f','approved_at='+process.env.APPROVED_AT]:[]),
    ...(digest?['-f','bulk_review='+digest]:[]),
    ...(restage?['-f','restage=true']:[]))
  appendFileSync(process.env.GITHUB_OUTPUT,'restaged=true\n')
}

async function live(){
  const response=await fetch('https://tiltshiftmaps.com/api/authorship/head',{cache:'no-store',signal:AbortSignal.timeout(20000)})
  if(!response.ok)throw Error('Cannot verify the production revision')
  return response.json()
}

async function main(action){
  if(action==='plan'){
    const plan=candidate()
    for(const [name,value] of Object.entries(plan))appendFileSync(process.env.GITHUB_OUTPUT,name+'='+value+'\n')
  }else if(action==='rebuild'){
    // Recheck the approval before spending another attempt on the new main.
    if(process.env.OPERATION!=='release')throw Error('Only an approved release can request a rebuild')
    current()
    requeue()
  }else if(action==='merge'){
    // The preceding attempt may have pushed the tested tree before deployment failed.
    const pr=api('repos/'+repo+'/pulls/'+pull)
    if(pr.merged&&pr.head.sha===head&&pr.merge_commit_sha===git('rev-parse','HEAD')&&git('rev-parse','HEAD^{tree}')===process.env.TREE)return
    checkPull(pr,head)
    const tip=api('repos/'+repo+'/git/ref/heads/main').object.sha
    await waitForProduction(tip,live)
    if(tip!==base){
      requeue()
      console.log('Main advanced. Queued the code tests against its new parent.')
      return
    }
    await phase('merge')
    const {kind,tree}=candidate()
    if(kind!=='code'||tree!==process.env.TREE)throw Error('The tested merge no longer matches this PR')
    const commit=git('commit-tree',tree,'-p',base,'-p',head,'-m','Merge pull request #'+pull)
    pushMain(commit)
  }else if(action==='verify'){
    await waitForProduction(git('rev-parse','HEAD'),live)
  }else throw Error('Unknown release action')
}
if(import.meta.url===pathToFileURL(process.argv[1]||'').href)await main(process.argv[2])
