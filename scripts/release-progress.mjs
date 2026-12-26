// Advisory checks only. No release decisions use these IDs or conclusions.
// The runner which executes PR code never receives a check-writing token.
import {appendFileSync,existsSync,readFileSync,writeFileSync} from 'node:fs'
import {join} from 'node:path'
import {pathToFileURL} from 'node:url'

const names={
  validate:'01 Validate PR', model:'02 Build model', verify:'03 Verify model',
  restore:'03 Verify website', tiles:'04 Prepare tiles', site:'05 Build website', authors:'06 Verify authorship',
  stage:'07 Stage deployment', ready:'08 Ready to ship', queue:'09 Wait for release slot',
  merge:'10 Merge', activate:'11 Activate', live:'12 Verify live'
}
const iso=t=>new Date(t).toISOString()
export function elapsed(ms){
  const n=Math.floor(Math.max(0,ms)/1000)
  return n<1?'<1s':(n>=60?Math.floor(n/60)+'m ':'')+n%60+'s'
}

export function reporter(env,request=fetch,now=Date.now){
  const {GITHUB_REPOSITORY:repo,HEAD:head,GITHUB_RUN_ID:run,GITHUB_RUN_ATTEMPT:attempt,
    GH_TOKEN:token,RUNNER_TEMP:dir,PULL:pull}=env
  const key=[run,attempt,pull,head].join('-')
  const url='https://github.com/'+repo+'/actions/runs/'+run+'/attempts/'+attempt
  // The build has no checks permission. Recover the real finish time on
  // the next trusted runner so its checkout isn't charged to compilation.
  async function buildEnd(fallback){
    try{
      const response=await request('https://api.github.com/repos/'+repo+'/actions/runs/'+run+'/attempts/'+attempt+'/jobs',{
        headers:{authorization:'Bearer '+token},redirect:'error',signal:AbortSignal.timeout(2000)
      })
      if(response.ok){
        const build=(await response.json()).jobs.find(j=>j.name==='build')
        const end=Date.parse(build?.completed_at)
        if(Number.isFinite(end)&&build.conclusion!=='skipped')return Math.min(end,fallback)
      }
    }catch{ /* Job metadata is optional. */ }
    return fallback
  }
  async function send(data,id){
    const response=await request('https://api.github.com/repos/'+repo+'/check-runs'+(id?'/'+id:''),{
      method:id?'PATCH':'POST',headers:{authorization:'Bearer '+token,'content-type':'application/json'},
      redirect:'error',signal:AbortSignal.timeout(3000),body:JSON.stringify(data)
    })
    if(!response.ok)throw Error('HTTP '+response.status)
    if(!id)return (await response.json()).id
  }
  // A handoff lives on the trusted runner or in a trusted job output. Never
  // look up a check by name alone. Two refreshes can target the same commit.
  return async function move(next,conclusion='success',{since,members=[]}={}){
    if(!env.RELEASE_PROGRESS||!token||!dir||repo!=='tiltshift-maps/tiltshift'||
      !/^[1-9]\d*-[1-9]\d*-[1-9]\d*-[a-f0-9]{40}$/.test(key))return
    try{
      const path=join(dir,'release-check-'+key+'.json')
      const local=existsSync(path)
      const old=JSON.parse(local?readFileSync(path,'utf8'):env.PREVIOUS_CHECK||'null')
      if(next==='queue'&&old?.key===key&&old.phase==='queue')return
      const at=now(),start=Date.parse(since)
      let started=Number.isFinite(start)&&start<=at?start:at
      const output=(title,target)=>({title,summary:'PR #'+target.number+' · `'+target.head.slice(0,7)+'` · [View this run]('+url+')'})
      const writes=[]
      let targets=[{number:pull,head}]
      if(old?.key===key&&names[old.phase]){
        const build=!local&&['model','site'].includes(old.phase)
        const end=build?Math.max(old.started,await buildEnd(at)):at
        if(build&&next==='queue')started=end
        const title=names[old.phase].slice(3)+' · '+elapsed(end-old.started)+' · '+conclusion
        targets=old.targets
        for(const target of targets)if(Number.isSafeInteger(target.id)){
          writes.push(send({status:'completed',completed_at:iso(end),conclusion,output:output(title,target)},target.id))
        }
      }
      // A combined catalog shares the remaining work. Only use the validated
      // member identities, never their artifact paths or review contents.
      if(next==='tiles')for(const {number,head} of members){
        if(/^[1-9]\d*$/.test(number)&&/^[a-f0-9]{40}$/.test(head))targets.push({number,head})
      }
      let current=null
      if(names[next]){
        const name='Release / '+names[next]
        current={key,phase:next,started,targets:targets.map(({number,head})=>({number,head}))}
        for(const target of current.targets){
          writes.push(send({name,head_sha:target.head,external_id:key+'-'+next+'-'+target.number,details_url:url,
            status:'in_progress',started_at:iso(started),output:output(names[next].slice(3)+' in progress',target)})
            .then(id=>{target.id=id}))
        }
      }
      const results=await Promise.allSettled(writes)
      writeFileSync(path,JSON.stringify(current))
      if(env.GITHUB_OUTPUT)appendFileSync(env.GITHUB_OUTPUT,'progress='+JSON.stringify(current)+'\n')
      for(const r of results)if(r.status==='rejected')console.warn('Could not update release check:',r.reason.message)
    }catch{console.warn('Release checks unavailable. Continuing the release.')}
  }
}

export const phase=reporter(process.env)
export async function reportStep(step,env,update=phase){
  const {RESULT,OBSOLETE,KIND,ARTIFACT,CATALOG,OPERATION,APPROVED_AT}=env
  const result=RESULT==='cancelled'?'cancelled':RESULT==='failure'?'failure':OBSOLETE==='true'?'neutral':'success'
  switch(step){
    case 'planned':
      await update(result!=='success'?null:CATALOG?'queue':ARTIFACT?null:KIND==='model'?'model':'site',result)
      break
    case 'staged':
      await update(result!=='success'?null:OPERATION==='release'?'queue':'ready',result)
      break
    case 'publishing':
      // Prepared checkboxes acquire the production lock before a runner starts.
      // Include that wait without spinning up a second runner just for timing.
      await update('queue','success',{since:APPROVED_AT})
      break
    case 'close':await update(null,result);break
    default:await update(step,result)
  }
}

if(import.meta.url===pathToFileURL(process.argv[1]||'').href)await reportStep(process.argv[2],process.env)
