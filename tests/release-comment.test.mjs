import test from 'node:test'
import assert from 'node:assert/strict'
import {bot,comment,main,releasable,settle,ticked} from '../scripts/release-comment.mjs'

const head='a'.repeat(40),newer='b'.repeat(40),repo='example/map',run='https://github.test/run'
const prepare=(head,operation='stage',extra={})=>['POST','actions/workflows/release.yml/dispatches',{ref:'main',inputs:{pull_request:'7',head,operation,...extra}}]
const tick=body=>body.replace('- [ ]','- [x]')
const edit=(body,from=comment(head),{user=bot,type='User'}={})=>({action:'edited',issue:{number:7},comment:{id:1,body,user:{login:user}},
  changes:{body:{from}},sender:{login:'maintainer',type}})

/** A pull request with its comments. Every write is recorded. */
function site({files=['cities/boston/landmarks/hall/model.py'],at=head,state='open',merged=false,permission='admin',body,draft=false,runs=[],tip=newer,reportedBase=tip}={}){
  const comments=body?[{id:1,body,user:{login:bot}}]:[],log=[]
  const pull={user:{login:'contributor'},number:7,head:{sha:at},state,merged,base:{ref:'main',sha:reportedBase},draft}
  const api=(path,method='GET',data)=>{
    if(method!=='GET')log.push([method,path.replace('repos/example/map/',''),data])
    if(path.includes('/git/ref/'))return {object:{sha:tip}}
    if(path.includes('/workflows/release.yml/runs?'))return {workflow_runs:runs}
    if(path.includes('/files'))return files.map(filename=>({filename}))
    if(path.includes('/permission'))return {permission}
    if(path.includes('/pulls?'))return [pull]
    if(path.endsWith('/pulls/7'))return pull
    if(method==='GET'&&path.includes('/comments'))return comments
  }
  return {api,log}
}

test('all ready pull requests get the checkbox and only model changes use the compiler',async()=>{
  assert.ok(releasable(['cities/boston/landmarks/hall/model.py','cities/boston/landmarks/hall/source.json']))
  assert.ok(releasable(['examples/tower/README.md','examples/tower/cities/town/city.json','examples/tower/cities/town/landmarks/tower/model.py']))
  assert.ok(!releasable(['cities/boston/landmarks/hall/model.py','scripts/site.mjs']))
  assert.ok(!releasable(['examples/tower/README.md']))
  assert.ok(!releasable(['examples/tower/run.sh','examples/tower/cities/town/landmarks/tower/model.py']))
  assert.ok(!releasable(['cities/boston/city.json']))
  const good=site();await main(['offer'],{repo,pull:'7',api:good.api})
  assert.deepEqual(good.log,[['POST','issues/7/comments',{body:comment(head)}],prepare(head)])
  const code=site({files:['src/map.ts']})
  await main(['offer'],{repo,pull:'7',api:code.api})
  assert.deepEqual(code.log,[...good.log.slice(0,1),prepare(head,'prepare')])
  for(const other of [{draft:true},{state:'closed'},{body:comment(head,'building',run)}]){
    const {api,log}=site(other);await main(['offer'],{repo,pull:'7',api});assert.deepEqual(log,[])
  }
  const mixed=site({files:['cities/boston/landmarks/hall/model.py','src/map.ts'],body:comment(head)})
  await main(['offer'],{repo,pull:'all',api:mixed.api})
  assert.deepEqual(mixed.log,[])
})

test('outside models stage on open and refresh, while code and mixed PRs wait for approval',async()=>{
  const model='examples/theatre/cities/town/landmarks/theatre/model.py'
  for(const permission of ['read','triage','none']){
    const files=[model,'examples/theatre/cities/town/city.json','examples/theatre/README.md']
    const fork=site({permission,files})
    await main(['offer'],{repo,pull:'7',api:fork.api})
    const isolated=prepare(head,'stage',{fork_model:'true'})
    assert.deepEqual(fork.log,[['POST','issues/7/comments',{body:comment(head)}],isolated])
    const refresh=site({permission,files,body:comment(head)})
    await main(['refresh'],{repo,api:refresh.api})
    assert.deepEqual(refresh.log,[isolated])
    for(const changes of [['src/map.ts'],[model,'scripts/site.mjs'],[model,'examples/theatre/cities/town/run.sh'],Array(101).fill(model)]){
      const code=site({permission,files:changes})
      await main(['offer'],{repo,pull:'7',api:code.api})
      assert.deepEqual(code.log,fork.log.slice(0,1))
    }
  }
})

test('a new production parent reprepares only idle eligible PRs without resetting approval',async()=>{
  const ready=site({files:['src/map.ts'],body:comment(head)})
  await main(['refresh'],{repo,api:ready.api})
  assert.deepEqual(ready.log,[prepare(head,'prepare')])
  for(const extra of [{body:comment(head,'building',run)},{body:comment(head,'failed',run)},
    {permission:'read',files:['src/map.ts']},{runs:[{display_title:'Prepare pull request 7 at '+head}]}]){
    const current=site({body:comment(head),...extra})
    await main(['refresh'],{repo,api:current.api})
    assert.deepEqual(current.log,[])
  }
})

test('a push clears the box and names the new commit',async()=>{
  const {api,log}=site({at:newer,body:tick(comment(head))})
  await main(['offer'],{repo,pull:'7',api})
  assert.deepEqual(log,[['PATCH','issues/comments/1',{body:comment(newer)}],prepare(newer)])
})

test('ticking the box starts one release of the commit it names',async()=>{
  const {api,log}=site()
  await main(['start'],{repo,event:edit(tick(comment(head)).replaceAll('\n','\r\n')),run,api})
  assert.match(log[0][2].body,/Queued `aaaaaaa`/)
  assert.deepEqual(log[1],['POST','actions/workflows/release.yml/dispatches',{ref:'main',inputs:{pull_request:'7',head}}])
  assert.equal(log.length,2)
})

test('anything other than a person ticking the bot\'s own box does nothing',()=>{
  const on=tick(comment(head))
  assert.equal(ticked(edit(on)),head)
  assert.equal(ticked(edit(on,comment(head,'failed',run))),undefined,'the text changed as well')
  assert.equal(ticked(edit(tick(comment(head,'failed',run)),comment(head,'failed',run))),head,'try again after a failure')
  assert.equal(ticked(edit(on,on)),undefined,'the box was on already')
  assert.equal(ticked(edit(comment(head),on)),undefined,'turned off')
  assert.equal(ticked(edit(on.replaceAll('a'.repeat(40),newer))),undefined,'another commit')
  assert.equal(ticked(edit(on,comment(head),{user:'contributor'})),undefined)
  assert.equal(ticked(edit(on,comment(head),{type:'Bot'})),undefined)
  assert.equal(ticked({...edit(on),action:'created'}),undefined)
})

test('no release without write access, after a new push or on a closed pull request',async()=>{
  for(const [setup,want] of [[{permission:'read'},comment(head)],[{permission:'triage'},comment(head)],[{draft:true}],[{at:newer},comment(newer)],[{state:'closed'}]]){
    const {api,log}=site(setup)
    await main(['start'],{repo,event:edit(tick(comment(head))),run,api})
    assert.deepEqual(log.map(l=>l[2].body),want?[want]:[])
  }
})

test('the comment follows the release and offers another try',async()=>{
  const report=async(state,setup,inputs={head})=>{
    const {api,log}=site({body:comment(head,'building',run),...setup})
    await main(['report',state],{repo,pull:'7',event:{inputs},run,api})
    return log[0]?.[2].body
  }
  assert.match(await report('building'),/Building/)
  assert.match(await report('live',{merged:true}),/map\?city=boston&place=hall/)
  assert.match(await report('live',{merged:true,files:['src/map.ts']}),/Live on/)
  assert.match(await report('failed'),/- \[ \] \*\*Release/)
  assert.match(await report('failed',{merged:true}),/Re-run failed jobs/)
  assert.equal(await report('building',{},{head:newer}),undefined,'a newer push has its own comment')
  assert.equal(await report('live',{body:undefined}),undefined,'started by hand, without a comment')
})

test('write, maintain and admin access can each queue the reviewed commit',async()=>{
  for(const permission of ['write','maintain','admin']){
    const {api,log}=site({permission,files:['src/map.ts']})
    await main(['start'],{repo,event:edit(tick(comment(head))),run,api})
    assert.equal(log[1][2].inputs.head,head)
  }
})

test('the queue pins the PR head, rejects closed or retargeted PRs and routes by file type',async()=>{
  const {route,checkPull}=await import('../scripts/release-queue.mjs')
  const pr={state:'open',head:{sha:head},base:{ref:'main'}}
  checkPull(pr,head)
  for(const change of [{state:'closed'},{draft:true},{base:{ref:'other'}},{head:{sha:newer}}])
    assert.throws(()=>checkPull({...pr,...change},head))
  assert.equal(route(['scripts/site.mjs']),'code')
  assert.equal(route(['cities/boston/landmarks/hall/model.py']),'model')
  assert.throws(()=>route(['cities/boston/landmarks/hall/model.py','scripts/site.mjs']))
})

test('only a writer approving the exact staged pair gets the promotion shortcut',async()=>{
  const announce=async extra=>{
    const {api,log}=site({body:comment(head),...extra})
    await main(['ready'],{repo,api,run:run+'/98',pull:'7',preparedBase:newer,event:{inputs:{head}}})
    return log
  }
  const ready=(await announce())[0][2].body
  assert.match(ready,/Ready to ship/)
  for(const extra of [{draft:true},{state:'closed'},{at:newer},{tip:head},{body:tick(comment(head))},{body:comment(head,'queued',run)}])
    assert.deepEqual(await announce(extra),[])
  for(const extra of [{},{permission:'read'},{tip:head},{at:newer}]){
    const {api,log}=site(extra)
    await main(['start'],{repo,api,event:edit(tick(ready),ready)})
    const dispatch=log.find(([method])=>method==='POST')
    if(extra.permission||extra.at)assert.equal(dispatch,undefined)
    else assert.deepEqual(dispatch[2].inputs,{pull_request:'7',head,...extra.tip?{}:{prepared_run:'98'}})
  }
  const next=site({body:ready,tip:'c'.repeat(40)})
  await main(['refresh'],{repo,api:next.api})
  assert.equal(next.log[0][2].body,comment(head))
  assert.deepEqual(next.log[1],prepare(head))
})

test('a checkbox dispatch includes the edit time for the exact approval',async()=>{
  const {api,log}=site({permission:'write'})
  const event=edit(tick(comment(head)))
  event.comment.updated_at='2026-12-25T12:12:14Z'
  await main(['start'],{repo,api,event})
  assert.deepEqual(log[1][2].inputs,{pull_request:'7',head,approved_at:event.comment.updated_at})
})

test('an exact prepared click authorizes one local promotion and no second workflow',async()=>{
  const announce=site({body:comment(head)})
  await main(['ready'],{repo,api:announce.api,run:run+'/98',pull:'7',preparedBase:newer,event:{inputs:{head}}})
  const ready=announce.log[0][2].body
  const event=edit(tick(ready),ready)
  for(const permission of ['admin','maintain','write']){
    const {api,log}=site({permission})
    const result=await main(['promote'],{repo,event,api,run})
    assert.deepEqual(result,{approved:{head,prepared_run:'98',base:newer}})
    assert.deepEqual(log,[['PATCH','issues/comments/1',{body:comment(head,'queued',run)}]])
  }
  for(const extra of [{permission:'read'},{permission:'triage'},{at:newer},{draft:true},{state:'closed'}]){
    const {api,log}=site(extra)
    assert.equal((await main(['promote'],{repo,event,api,run}))?.approved,undefined)
    assert.ok(!log.some(([method])=>method==='POST'))
  }
  const invalid=site()
  const tampered=edit(tick(ready).replace('prepared 98','prepared 99'),ready)
  assert.equal(await main(['promote'],{repo,event:tampered,api:invalid.api,run}),undefined)
  assert.deepEqual(invalid.log,[])
  const late=site({tip:'c'.repeat(40)})
  event.comment.updated_at='2026-12-25T12:12:14Z'
  assert.equal(await main(['promote'],{repo,event,api:late.api,run}),undefined)
  assert.deepEqual(late.log[1][2].inputs,{head,pull_request:'7',approved_at:event.comment.updated_at})
})

test('a failed activation resumes only for a re-run of the same merged approval',async()=>{
  const ready=comment(head).replace('- [ ]','<!-- prepared 98 '+newer+' -->\n- [ ]')
  const event=edit(tick(ready),ready)
  for(const setup of [{},{at:newer},{permission:'read'},{merged:false},{attempt:'1'}]){
    const {api}=site({state:'closed',merged:true,...setup})
    const result=await main(['promote'],{repo,event,api,run,attempt:setup.attempt??'2'})
    assert.equal(result?.approved?.head,Object.keys(setup).length?undefined:head)
  }
  const {api,log}=site({at:newer,body:comment(newer)})
  await main(['report','live'],{repo,event,api,run,pull:'7'})
  assert.deepEqual(log,[])
})

test('a refreshed PR uses the branch tip even when GitHub returns its earlier base',async()=>{
  const previous='c'.repeat(40)
  const current=site({reportedBase:previous,body:comment(head)})
  const announce={repo,run:run+'/98',pull:'7',preparedBase:newer,event:{inputs:{head}}}
  assert.deepEqual(await main(['ready'],{...announce,api:current.api}),{ready:true})
  const ready=current.log[0][2].body,event=edit(tick(ready),ready)
  assert.match(ready,/Ready to ship/)
  const result=await main(['promote'],{repo,api:current.api,run,event})
  assert.equal(result.approved.base,newer)
  const stale=site({reportedBase:newer,tip:previous,body:comment(head)})
  assert.equal(await main(['ready'],{...announce,api:stale.api}),undefined)
  assert.deepEqual(stale.log,[])
  assert.equal(await main(['promote'],{repo,api:stale.api,run,event}),undefined)
  assert.deepEqual(stale.log.at(-1)[2].inputs,{pull_request:'7',head})
})

test('nearby checked boxes route prepared models to staging without authorizing a sibling',async()=>{
  const offer=site({body:comment(head)})
  await main(['ready'],{repo,api:offer.api,run:run+'/98',pull:'7',preparedBase:newer,event:{inputs:{head}}})
  const body=offer.log[0][2].body,event=edit(tick(body),body)
  const at=event.comment.updated_at='2026-12-25T12:12:14Z'
  for(const [other,files,group] of [
    ['Release checkbox 8',['cities/boston/landmarks/hall/model.py'],true],
    ['Release checkbox 7',['cities/boston/landmarks/hall/model.py'],false],
    ['Release checkbox 8',['src/code.ts'],false]]){
    const s=site({files})
    const api=(path,...rest)=>path.includes('release-comment.yml/runs')?
      {workflow_runs:[{display_title:other,created_at:at,status:'queued'}]}:s.api(path,...rest)
    const result=await main(['promote'],{repo,api,run,pull:'7',event})
    if(group){
      assert.equal(result,undefined)
      assert.deepEqual(s.log.filter(([method])=>method==='POST').map(x=>x[2].inputs),[
        {pull_request:'7',head,approved_at:at,restage:true}])
    }else assert.equal(result.approved.prepared_run,'98')
  }
})

test('refresh waits through overlapping approvals including a failed publication and ignores other refreshes',async()=>{
  let waits=0
  const api=path=>{
    if(path.endsWith('/2/jobs'))return {jobs:[{name:'publish',status:waits?'completed':'in_progress',conclusion:waits?'failure':null}]}
    if(path.endsWith('/3/jobs'))return {jobs:[{name:'refresh',status:'queued'}]}
    if(path.endsWith('/4/jobs'))return {jobs:[{name:'publish',status:waits<2?'queued':'completed'}]}
    if(path.includes('release-comment.yml'))return {workflow_runs:[{id:4,display_title:'Release checkbox 4'}]}
    if(path.includes('release.yml'))return {workflow_runs:[1,2,3].map(id=>({id,display_title:'Release pull request '+id}))}
    throw Error(path)
  }
  await settle('root','1',api,async ms=>{assert.equal(ms,15000);waits++})
  assert.equal(waits,2)
  waits=0
  await settle('root','1',api,async()=>{waits++},1)
  assert.equal(waits,1)
})

test('the prepared checkbox keeps its timing and links directly to the published standalone model',async()=>{
  const path='examples/market/cities/saigon-market/landmarks/market/'
  const {api,log}=site({body:comment(head),files:[path+'model.py',path+'source.json']})
  const timed=(url,...args)=>url.endsWith('/actions/runs/98')?{created_at:'2026-12-26T07:26:26Z'}:api(url,...args)
  await main(['ready'],{repo,pull:'7',event:{inputs:{head}},run:run+'/98',api:timed,
    preparedBase:newer,nowISO:'2026-12-26T07:30:15Z'})
  const ready=log[0][2].body,event=edit(tick(ready),ready)
  assert.match(ready,/Preparation 3m 49s/)
  event.comment.updated_at='2026-12-26T07:44:22Z'
  const urls=[]
  await main(['report','live'],{repo,pull:'7',event,run,api,nowISO:'2026-12-26T07:44:47Z',
    request:async url=>{
      urls.push(url)
      return new Response('<meta property="og:title" content="Binh Tay Market · Ho Chi Minh City">')
    }})
  assert.deepEqual(urls,['https://tiltshiftmaps.com/map?city=saigon-market&place=market'])
  const body=log.at(-1)[2].body
  assert.ok(body.includes('[Binh Tay Market]('+urls[0]+') · Ho Chi Minh City'))
  assert.ok(body.includes('Preparation 3m 49s · Approval to live 25s · [View deployment logs]('+run+')'))
})

test('a release uses its own PR paths, handles missing metadata and excludes removed models',async()=>{
  const {api,log}=site({body:comment(head,'building',run)})
  const wrapped=(url,...args)=>{
    if(url.includes('/files?'))return [
      {filename:'cities/boston/landmarks/old/model.py',status:'removed'},
      {filename:'cities/boston/landmarks/city-hall/model.py'},
      {filename:'cities/boston/landmarks/park/source.json'}]
    if(url.endsWith('/99/jobs'))return {jobs:[{name:'publish',conclusion:'success',completed_at:'2026-12-26T07:44:47Z'}]}
    return api(url,...args)
  }
  await main(['report','live'],{repo,pull:'7',event:{inputs:{head,approved_at:'2026-12-26T07:44:22Z'}},
    run:run+'/99',api:wrapped,request:async()=>{throw Error('timeout')}})
  const body=log.at(-1)[2].body
  assert.match(body,/City Hall.*city=boston&place=city-hall/)
  assert.match(body,/city=boston&place=park/)
  assert.doesNotMatch(body,/place=old|NaN/)
  assert.match(body,/Approval to live 25s/)
})
