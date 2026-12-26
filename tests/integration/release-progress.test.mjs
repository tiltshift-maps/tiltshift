import test from 'node:test'
import assert from 'node:assert/strict'
import {mkdtempSync,readFileSync,rmSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {elapsed,reporter,reportStep} from '../../scripts/release-progress.mjs'

const head='a'.repeat(40),base='https://api.github.com/repos/tiltshift-maps/tiltshift/'
function fixture(t){
  const events=[],checks=new Map(),dir=mkdtempSync(join(tmpdir(),'checks-'))
  t.after(()=>rmSync(dir,{recursive:true,force:true}))
  let clock=Date.parse('2026-12-26T01:00:00Z')
  function runner(extra={}){
    const temp=mkdtempSync(join(dir,'runner-'))
    const env={RELEASE_PROGRESS:'1',GITHUB_RUN_ID:'12',GITHUB_RUN_ATTEMPT:'1',PULL:'17',
      HEAD:head,GH_TOKEN:'secret',GITHUB_REPOSITORY:'tiltshift-maps/tiltshift',RUNNER_TEMP:temp,
      GITHUB_OUTPUT:join(temp,'out'),...extra}
    async function request(url,{method,body,headers}){
      assert.equal(headers.authorization,'Bearer secret')
      if(url===base+'actions/runs/12/attempts/1/jobs')
        return Response.json({jobs:[{name:'build',completed_at:'2026-12-26T01:01:10Z'}]})
      const data=JSON.parse(body)
      events.push({url,method,data})
      const id=method==='POST'?checks.size+1:Number(url.split('/').pop())
      checks.set(id,{...checks.get(id),...data})
      return Response.json({id})
    }
    const move=reporter(env,request,()=>clock)
    const carry=()=>readFileSync(env.GITHUB_OUTPUT,'utf8').trim().split('\n').at(-1).slice('progress='.length)
    return {move,carry,env}
  }
  return {events,checks,runner,tick:seconds=>clock+=seconds*1000}
}

test('report timed checks on the PR commit from trusted runners across a credential-free build',async t=>{
  const {runner,events,checks,tick}=fixture(t)
  const plan=runner()
  await plan.move('validate')
  tick(6)
  await plan.move('model')
  tick(89)
  const stage=runner({PREVIOUS_CHECK:plan.carry()})
  for(const step of ['verify','tiles','site','authors','stage','ready']){
    await stage.move(step)
    tick(4)
  }
  await runner({PREVIOUS_CHECK:stage.carry()}).move(null)
  assert.equal(checks.size,8)
  assert.match(checks.get(2).output.title,/1m 4s/)
  assert.equal(checks.get(2).completed_at,'2026-12-26T01:01:10.000Z')
  assert.equal(checks.get(8).name,'Release / 08 Ready to ship')
  for(const c of checks.values()){
    assert.equal(c.head_sha,head)
    assert.equal(c.conclusion,'success')
    assert.match(c.details_url,/actions\/runs\/12\/attempts\/1$/)
    assert.match(c.output.title,/\ds · success/)
    assert.notEqual(c.name,'Release queue')
  }
  assert.equal(events.length,16)
  assert.ok(events.every(({url,method})=>method==='POST'?url===base+'check-runs':method==='PATCH'&&url.startsWith(base+'check-runs/')))
  assert.ok(!JSON.stringify(events).includes('secret'))
})

test('prepared approval includes runner wait and closes only its own attempt',async t=>{
  const {runner,checks,tick}=fixture(t)
  const publish=runner()
  await publish.move('queue','success',{since:'2026-12-26T00:59:41Z'})
  const other=runner({PREVIOUS_CHECK:publish.carry(),GITHUB_RUN_ATTEMPT:'2'})
  await other.move(null,'failure')
  assert.equal(checks.get(1).status,'in_progress')
  await publish.move('merge')
  assert.match(checks.get(1).output.title,/19s/)
  tick(4)
  await publish.move('activate')
  tick(1)
  await publish.move('live')
  tick(2)
  await publish.move(null,'failure')
  assert.equal(checks.size,4)
  assert.equal(checks.get(3).conclusion,'success')
  assert.match(checks.get(4).output.title,/2s · failure/)
})

test('a superseded refresh, cancellation and a failed build never certify readiness',async t=>{
  const {runner,checks}=fixture(t)
  for(const status of ['neutral','cancelled','failure']){
    const step=runner()
    await step.move('model')
    await runner({PREVIOUS_CHECK:step.carry()}).move(null,status)
    assert.equal(checks.get(checks.size).conclusion,status)
  }
  assert.equal(checks.size,3)
  assert.equal(elapsed(900),'<1s')
  assert.equal(elapsed(60000),'1m 0s')
})

test('checks are optional, bounded and never run on the untrusted build runner',async t=>{
  const {runner,events}=fixture(t)
  for(const extra of [{GH_TOKEN:''},{RELEASE_PROGRESS:''},{HEAD:'main'},{PULL:'0'},{GITHUB_REPOSITORY:'other/repo'}])
    await runner(extra).move('model')
  assert.equal(events.length,0)
  const {env}=runner()
  await reporter(env,async()=>new Response('',{status:403}))('validate')
  await reporter(env,async()=>{throw Error('offline')})('verify')
  const workflow=readFileSync('.github/workflows/release.yml','utf8')
  const build=workflow.split('\n  build:\n')[1].split('\n  stage:\n')[0]
  assert.doesNotMatch(build,/checks: write|RELEASE_PROGRESS|release-progress\.mjs/)
  assert.match(build,/permissions: \{contents: read, actions: read\}/)
})

test('a combined catalog mirrors shared phases across only the accepted commits',async t=>{
  const {runner,checks,tick}=fixture(t)
  const stage=runner(),other='b'.repeat(40)
  await stage.move('verify')
  await stage.move('tiles','success',{members:[{head:other,number:'18',review:'private'},{head:'main',number:'19'}]})
  tick(3)
  await stage.move('queue')
  assert.doesNotMatch(stage.carry(),/private/)
  const publish=runner({PREVIOUS_CHECK:stage.carry()})
  await publish.move('queue')
  await publish.move('merge')
  await publish.move('activate')
  await publish.move('live')
  await publish.move(null)
  const peers=[...checks.values()].filter(c=>c.head_sha===other)
  assert.equal(peers.length,5)
  assert.equal(checks.size,11)
  assert.ok(peers.every(c=>c.conclusion==='success'&&c.output.summary.startsWith('PR #18 ')))
  assert.match(peers.at(-1).name,/Verify live/)
})

test('workflow handoffs reflect reuse, stale parents and readiness without authorizing publication',async()=>{
  const transition=(step,env)=>reportStep(step,env,async (...args)=>{seen=args})
  let seen
  for(const [step,env,expected] of [
    ['planned',{KIND:'model'},['model','success']],
    ['planned',{KIND:'model',ARTIFACT:'41'},[null,'success']],
    ['planned',{CATALOG:'103'},['queue','success']],
    ['planned',{RESULT:'failure'},[null,'failure']],
    ['staged',{OPERATION:'release'},['queue','success']],
    ['staged',{OPERATION:'stage'},['ready','success']],
    ['staged',{OBSOLETE:'true'},[null,'neutral']],
    ['staged',{OBSOLETE:'true',RESULT:'failure'},[null,'failure']],
    ['close',{RESULT:'cancelled'},[null,'cancelled']],
    ['close',{OBSOLETE:'true'},[null,'neutral']]
  ]){
    await transition(step,env)
    assert.deepEqual(seen,expected)
  }
})
