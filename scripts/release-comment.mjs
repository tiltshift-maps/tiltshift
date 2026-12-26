// The comment with the release checkbox on a pull request. Only this
// script from main runs, never anything from the pull request.
//   offer             add or refresh the comment after a push
//   refresh           reprepare eligible PRs after the live parent moves
//   start             someone changed the comment. Start a release if the box is on
//   promote           authorize a signed build in the already queued publish job
//   report STATE      say how far a release is: queued, building, live or failed
import {setTimeout as sleep} from 'node:timers/promises'
import {spawnSync} from 'node:child_process'
import {appendFile,readFile} from 'node:fs/promises'
import {pathToFileURL} from 'node:url'

const mark=/^<!-- tiltshift release ([a-f0-9]{40}) -->/
const staged=/^<!-- prepared ([1-9]\d*) ([a-f0-9]{40}) -->$/m
const empty='- [ ] **Release to tiltshiftmaps.com**'
const model=/^(cities\/[a-z0-9-]+\/landmarks\/[a-z0-9-]+\/|examples\/[a-z0-9-]+\/(README\.md$|cities\/))/
export const bot='github-actions[bot]'

/** Select the model compiler when the whole pull request is a model change. */
export const releasable=files=>files.some(f=>f.includes('/landmarks/'))&&files.every(f=>model.test(f))

// Unreviewed forks get only the standard recipe and metadata layout.
// The planner repeats this check against Git, including deletions and renames.
const recipe=/^(?:examples\/[a-z0-9-]+\/)?cities\/[a-z0-9-]+\/landmarks\/[a-z0-9-]+\/(?:model\.(?:json|py)|source\.json|lot\.json)$/
const example=/^examples\/[a-z0-9-]+\/(?:README\.md|cities\/[a-z0-9-]+\/(?:city|source)\.json)$/
export const forkModel=files=>files.length<=100&&files.some(f=>recipe.test(f))&&files.every(f=>recipe.test(f)||example.test(f))

function elapsed(start,end){
  const seconds=Math.round((Date.parse(end)-Date.parse(start))/1000)
  if(!Number.isFinite(seconds)||seconds<0)return
  return (seconds>=60?Math.floor(seconds/60)+'m ':'')+seconds%60+'s'
}

// Derive destinations only from this PR's paths, even in a combined release.
// Names from public pages are display text only. Never use them as URLs.
async function liveLinks(files,request){
  const places=new Map()
  for(const {filename,status} of files){
    if(status==='removed')continue
    const match=/^(?:examples\/[a-z0-9-]+\/)?cities\/([a-z0-9-]+)\/landmarks\/([a-z0-9-]+)\//.exec(filename)
    if(match){
      const [,city,id]=match
      places.set(city+'/'+id,{city,id})
    }
  }
  const rows=await Promise.all([...places.values()].slice(0,100).map(async({city,id},i)=>{
    const url='https://tiltshiftmaps.com/map?city='+city+'&place='+id
    const title=slug=>slug.replace(/-/g,' ').replace(/\b[a-z]/g,c=>c.toUpperCase())
    let name=title(id),location=title(city.endsWith('-'+id)?city.slice(0,-id.length-1):city)
    if(i<8&&request)try{
      const response=await request(url,{redirect:'error',signal:AbortSignal.timeout(2500)})
      const label=response.ok&&/<meta property="og:title" content="([^"]{1,240})"/.exec(await response.text())?.[1]
      if(label&&label.includes(' · ')){
        const clean=s=>s.replaceAll('&amp;','&').replaceAll('&#39;',"'").replaceAll('&quot;','"')
          .replace(/[\r\n]/g,' ').replace(/[\\[\]*_`<>@~]/g,'\\$&')
        const split=label.lastIndexOf(' · ')
        name=clean(label.slice(0,split))
        location=clean(label.slice(split+3))
      }
    }catch{ /* A slow title lookup must never hide a verified release. */ }
    return '['+name+']('+url+') · '+location
  }))
  if(places.size>rows.length)rows.push('And '+(places.size-rows.length)+' more models')
  return rows.join('  \n')
}

function liveText(run,links,prepared,deployed){
  const status=links?'**🟢 Deployed successfully**\n\n'+links:'**Live on [tiltshiftmaps.com](https://tiltshiftmaps.com/map)**'
  const times=[prepared&&'Preparation '+prepared,deployed&&'Approval to live '+deployed].filter(Boolean)
  return status+'\n\n'+[...times,'[View deployment logs]('+run+')'].join(' · ')
}

export function comment(head,state='offer',run='',live){
  const at='`'+head.slice(0,7)+'`',box=`${empty}\n\nReview the changes first. Checking this box approves ${at} for testing, merge and production deployment. Requires write access.`
  const text={
    offer:box,
    queued:`**Queued ${at}** · [releases](${run})`,
    building:`**Building ${at}** · [progress](${run})\n\nThis takes a few minutes. Nothing is live yet.`,
    live:live??liveText(run),
    failed:`The last release stopped · [see why](${run})\n\n${box}`,
    stuck:`**Merged, but the site was not updated** · [see why](${run})\n\nChoose **Re-run failed jobs** there to try again.`
  }[state]
  if(!text)throw Error('Unknown state '+state)
  return `<!-- tiltshift release ${head} -->\n### Release\n\n${text}\n`
}

/** The commit to release, if this edit is someone ticking the box. */
export function ticked({action,comment:{body,user}={},changes,sender}){
  const head=mark.exec(body??'')?.[1],on=empty.replace('[ ]','[x]')
  if(action!=='edited'||!head||user?.login!==bot||sender?.type!=='User')return
  const lines=text=>(text??'').replaceAll('\r\n','\n').replace(/^- \[X\]/m,'- [x]').split('\n')
  // Nothing but the box may differ, so the comment still says what it did.
  if(!lines(changes?.body?.from).includes(empty)||!lines(body).includes(on))return
  if(lines(body).join('\n').replace(on,empty).trimEnd()!==lines(changes.body.from).join('\n').trimEnd())return
  return head
}

export function github(path,method='GET',data){
  const args=['api','--method',method,path]
  if(data)args.push('--input','-')
  else if(method==='GET')args.push('--paginate','--slurp')
  const {status,error,stdout,stderr}=spawnSync('gh',args,{encoding:'utf8',maxBuffer:64*1024*1024,input:data&&JSON.stringify(data)})
  if(error||status)throw error??Error(stderr.trim())
  if(!stdout.trim())return
  const out=JSON.parse(stdout)
  return method!=='GET'||data?out:Array.isArray(out[0])?out.flat():out[0]
}

// Both release paths share a refresh lock outside the production lock.
// Wait for other approvals, never for their own refresh or reporting jobs.
// Re-read main and the open PRs after waiting, even if a peer failed.
export async function settle(root,id,api=github,pause=sleep,rounds=36){
  const since=encodeURIComponent(new Date(Date.now()-2*3600000).toISOString())
  const active=workflow=>{
    const release=workflow==='release'
    const event=release?'workflow_dispatch':'issue_comment'
    const prefix=release?'Release pull request ':'Release checkbox '
    const query='?event='+event+'&created=%3E%3D'+since+'&per_page=100'
    const runs=api(root+'/actions/workflows/'+workflow+'.yml/runs'+query).workflow_runs
    return runs.some(r=>{
      if(String(r.id)===id||r.status==='completed'||!r.display_title.startsWith(prefix))return false
      const {jobs}=api(root+'/actions/runs/'+r.id+'/jobs')
      if(jobs.some(j=>j.name==='publish'&&j.status==='completed'))return false
      return !jobs.length||jobs.some(j=>!['finished','refresh'].includes(j.name)&&j.status!=='completed')
    })
  }
  try{
    for(let i=0;i<rounds;i++){
      if(!active('release')&&!active('release-comment'))return
      if(!i)console.log('Waiting for pending releases before refreshing idle PRs')
      await pause(15000)
    }
  }catch{console.warn('Queue status unavailable. Refreshing against current main.')}
}

export async function main([action,state],{repo,event,run,pull,preparedBase,api=github,request,nowISO=new Date().toISOString(),attempt='1'}){
  const root='repos/'+repo
  const timing=(id,end)=>{
    if(!/^[1-9]\d*$/.test(id??''))return
    try{
      const path=root+'/actions/runs/'+id
      const started=api(path)?.created_at
      if(!started)return
      const finished=end||api(path+'/jobs').jobs.find(j=>j.name==='stage'&&j.conclusion==='success')?.completed_at
      return elapsed(started,finished)
    }catch{return}
  }
  // A PR can keep its original base.sha across many successful merges.
  // The branch ref is the parent to compare with a refreshed preparation.
  const mainTip=()=>api(root+'/git/ref/heads/main').object.sha
  const mine=number=>api(`${root}/issues/${number}/comments?per_page=100`).find(c=>c.user.login===bot&&mark.test(c.body))
  const write=(old,number,body)=>old?api(`${root}/issues/comments/${old.id}`,'PATCH',{body}):api(`${root}/issues/${number}/comments`,'POST',{body})
  if(action==='offer'||action==='refresh'){
    const refresh=action==='refresh'
    const pulls=refresh||pull==='all'?api(root+'/pulls?state=open&base=main&per_page=100'):[api(root+'/pulls/'+pull)]
    const underway=new Set()
    if(refresh&&pulls.length){
      const tip=mainTip()
      const runs=api(root+'/actions/workflows/release.yml/runs?branch=main&event=workflow_dispatch&head_sha='+tip+'&per_page=100')
      for(const run of runs.workflow_runs)underway.add(run.display_title)
    }
    for(const {number,head,state:open,base,draft,user} of pulls){
      if(open!=='open'||base.ref!=='main'||draft)continue
      const old=mine(number),offer=comment(head.sha)
      if(refresh){
        // Don't reset an approval or schedule another attempt for the same
        // parent. The previous publication just invalidated ready bundles.
        const suffix=' pull request '+number+' at '+head.sha
        const ready=staged.exec(old?.body??'')
        const idle=ready&&mark.exec(old.body)[1]===head.sha&&old.body.includes(empty)
        if((old?.body!==offer&&!idle)||['Release','Stage','Prepare'].some(name=>underway.has(name+suffix)))continue
        if(idle)write(old,number,offer)
      }else{
        const previous=mark.exec(old?.body??'')?.[1]
        if(previous===head.sha&&!old.body.includes('You approve the result before'))continue
        write(old,number,offer)
      }
      const permission=api(root+'/collaborators/'+encodeURIComponent(user.login)+'/permission').permission
      const outside=!['admin','maintain','write'].includes(permission)
      const files=api(root+'/pulls/'+number+'/files?per_page=100')
      const paths=files.flatMap(f=>f.previous_filename?[f.previous_filename,f.filename]:[f.filename])
      if(outside&&!forkModel(paths))continue
      // Only pure model releases can stage immutable data with the main
      // publisher before approval. Code preflights have no release secrets.
      const operation=releasable(paths)?'stage':'prepare'
      api(root+'/actions/workflows/release.yml/dispatches','POST',{ref:'main',inputs:{pull_request:String(number),head:head.sha,operation,...(outside?{fork_model:'true'}:{})}})
    }
    return
  }
  if(action==='ready'){
    const now=api(root+'/pulls/'+pull),head=event.inputs.head
    if(now.state!=='open'||now.draft||now.base.ref!=='main'||now.head.sha!==head||mainTip()!==preparedBase)return
    const old=mine(pull)
    // A later push, click or failed release takes precedence.
    if(old?.body!==comment(head))return
    const id=run.split('/').pop()
    const duration=timing(id,nowISO)
    const note=`<!-- prepared ${id} ${preparedBase} -->\n**Ready to ship** · [Staged build](${run}) against \`${preparedBase.slice(0,7)}\`${duration?' · Preparation '+duration:''}\n\n`
    write(old,pull,comment(head).replace(empty,note+empty))
    return {ready:true}
  }
  if(action==='start'||action==='promote'){
    const head=ticked(event)
    if(!head)return
    const {number}=event.issue,{login}=event.sender,put=body=>write(event.comment,number,body)
    const {permission}=api(`${root}/collaborators/${login}/permission`)
    if(!['admin','maintain','write'].includes(permission))return put(comment(head))
    const now=api(`${root}/pulls/${number}`),ready=staged.exec(event.comment.body)
    // A re-run can resume a failed activation after the protected push.
    // The publisher still requires the signed commit to be the tip of main.
    const resume=action==='promote'&&Number(attempt)>1&&ready&&now.merged&&now.head.sha===head
    if((now.state!=='open'&&!resume)||now.draft||now.base.ref!=='main')return
    if(now.head.sha!==head)return put(comment(now.head.sha))
    const current=ready&&mainTip()===ready[2]
    // This hint can only select a slower route. Every sibling still has
    // to pass its own writer, checkbox, plan and revision checks.
    let together=false
    if(action==='promote'&&current&&!resume&&event.comment.updated_at){
      const at=Date.parse(event.comment.updated_at)
      try{
        const start=encodeURIComponent(new Date(at-20000).toISOString())
        const recent=api(root+'/actions/workflows/release-comment.yml/runs?event=issue_comment&per_page=50&created=%3E%3D'+start)
        if(recent.workflow_runs.some(r=>/^Release checkbox [1-9]\d*$/.test(r.display_title)&&
          r.display_title!=='Release checkbox '+number&&Math.abs(Date.parse(r.created_at)-at)<=20000&&
          (r.status!=='completed'||r.conclusion==='success'))){
          const files=api(root+'/pulls/'+number+'/files?per_page=100')
          together=forkModel(files.flatMap(f=>f.previous_filename?[f.previous_filename,f.filename]:[f.filename]))
        }
      }catch{console.warn('Could not check for overlapping clicks. Using the signed preparation.')}
    }
    if(action==='promote'&&(current&&!together||resume)){
      put(comment(head,'queued',run))
      return {approved:{head,prepared_run:ready[1],base:ready[2]}}
    }
    put(comment(head,'queued',`https://github.com/${repo}/actions/workflows/release.yml`))
    const inputs={pull_request:String(number),head}
    if(event.comment.updated_at)inputs.approved_at=event.comment.updated_at
    if(together)inputs.restage=true
    else if(current)inputs.prepared_run=ready[1]
    try{api(`${root}/actions/workflows/release.yml/dispatches`,'POST',{ref:'main',inputs})}
    catch(error){put(comment(head,'failed',run));throw error}
    return
  }
  if(action==='report'){
    const old=mine(pull)
    if(!old)return
    const now=api(`${root}/pulls/${pull}`),head=mark.exec(old.body)[1]
    // After a new push the comment offers that one instead.
    const approved=event.inputs?.head||mark.exec(event.comment?.body??'')?.[1]
    if(approved&&approved!==head)return
    let live
    if(state==='live'){
      let links
      try{links=await liveLinks(api(root+'/pulls/'+pull+'/files?per_page=100'),request)}
      catch{console.warn('Cannot read model paths for the release comment')}
      const body=event.comment?.body??''
      const prepared=staged.exec(body)?.[1]||event.inputs?.prepared_run
      const approved=event.comment?.updated_at||event.inputs?.approved_at
      const id=run.split('/').pop()
      let end=nowISO
      if(event.inputs&&/^[1-9]\d*$/.test(id))try{
        const jobs=api(root+'/actions/runs/'+id+'/jobs').jobs
        end=jobs.find(j=>j.name==='publish'&&j.conclusion==='success')?.completed_at||end
      }catch{ /* Use the reporting time if job metadata is unavailable. */ }
      const duration=/ · Preparation ((?:\d+m )?\d+s)$/m.exec(body)?.[1]||timing(prepared||id)
      live=liveText(run,links,duration,elapsed(approved,end))
    }
    return write(old,pull,comment(head,state==='failed'&&now.merged?'stuck':state,run,live))
  }
  throw Error('Use offer, refresh, ready, start, promote or report STATE')
}

if(import.meta.url===pathToFileURL(process.argv[1]||'').href){
  const {GITHUB_REPOSITORY:repo,GITHUB_EVENT_PATH:path,GITHUB_SERVER_URL:server,GITHUB_RUN_ID:id,PULL:pull}=process.env
  if(process.argv[2]==='refresh')await settle('repos/'+repo,id)
  const result=await main(process.argv.slice(2),{repo,pull,request:fetch,preparedBase:process.env.BASE,attempt:process.env.GITHUB_RUN_ATTEMPT,
    event:JSON.parse(await readFile(path,'utf8')),run:`${server}/${repo}/actions/runs/${id}`})
  if(result?.ready&&process.env.GITHUB_OUTPUT)await appendFile(process.env.GITHUB_OUTPUT,'ready=true\n')
  if(process.argv[2]==='promote'&&result?.approved){
    const {head,prepared_run,base}=result.approved
    await appendFile(process.env.GITHUB_OUTPUT,`head=${head}\nprepared_run=${prepared_run}\nbase=${base}\n`)
  }
}
