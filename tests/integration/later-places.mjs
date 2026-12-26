// Run after npm run site. The map opens with the places of one city and reads
// those of the other large ones later. Hold or break those files here.
import assert from 'node:assert/strict'
import {once} from 'node:events'
import {readFile} from 'node:fs/promises'
import {server} from '../../scripts/serve.mjs'
import {session,watch} from '../engine.mjs'

const site=process.env.SITE||'.cache/site'
const near=JSON.parse((await readFile(site+'/map.html','utf8')).match(/__NEAR__=(.*?)<\/script>/)[1])
const {catalog}=JSON.parse(await readFile(site+near.pairs['new-york'],'utf8'))
const later=Object.fromEntries(catalog.cities.filter(c=>c.later).map(c=>[c.later,c.id]))
const austin=JSON.parse(await readFile(site+catalog.cities.find(c=>c.id==='austin').later,'utf8'))

await session(async browser=>{
  const app=server({site}),[reply]=app.listeners('request')
  app.removeAllListeners('request')
  let rule
  app.on('request',(req,res)=>{
    const path=new URL(req.url,'http://localhost').pathname
    if(later[path])rule(later[path],res,()=>reply(req,res))
    else reply(req,res)
  })
  app.listen(0,'127.0.0.1')
  await once(app,'listening')
  const origin='http://127.0.0.1:'+app.address().port
  const open=async()=>{
    const page=await browser.newPage({viewport:{width:1000,height:700}})
    const errors=watch(page)
    await page.goto(origin+'/map?city=new-york&place=flatiron',{waitUntil:'commit'})
    return {page,errors}
  }
  const arrived=page=>page.waitForFunction(()=>window.map?.tiltshift?.city==='austin'&&!map.isMoving(),null,{timeout:30000})
  try{
    // The list is late. The choice waits for it, then the map flies there.
    let held=[],asked=[]
    // Hold just this one. A browser has only six connections to this server.
    rule=(id,_res,send)=>{asked.push(id);if(id==='austin')held.push(send);else send()}
    let {page,errors}=await open()
    await page.waitForFunction(()=>!!window.map?.tiltshift)
    assert.deepEqual(await page.locator('#city option').evaluateAll(all=>all.map(o=>o.value).filter(Boolean).sort()),
      ['new-york',...Object.values(later)].sort())
    await page.locator('#city').selectOption('austin')
    assert.equal(await page.locator('nav').isVisible(),false)
    assert.match(await page.locator('#notice').textContent(),/Opening/)
    for(const send of held.splice(0))send()
    await arrived(page)
    assert.equal(await page.locator('#place').inputValue(),austin.find(p=>p.group!=='detail').id)
    assert.equal(await page.locator('#notice').isVisible(),false)
    assert.deepEqual(asked.sort(),Object.values(later).sort())
    // The search knows the landmarks of all cities.
    await page.locator('#search input').fill('Lincoln Memorial')
    await page.locator('#search').getByText('Lincoln Memorial').first().waitFor()
    assert.deepEqual(errors,[])
    await page.close()

    // Neither a second choice nor a return may be overtaken by a late list.
    ;({page,errors}=await open())
    await page.waitForFunction(()=>!!window.map?.tiltshift)
    await page.locator('#city').selectOption('austin')
    await page.locator('#city').selectOption('new-york')
    for(const send of held.splice(0))send()
    await page.waitForTimeout(500)
    assert.equal(await page.locator('#city').inputValue(),'new-york')
    assert.equal(await page.evaluate(()=>map.tiltshift.city),'new-york')
    assert.deepEqual(errors,[])
    await page.close()

    // The complete catalog stands in for a missing file.
    rule=(_id,res)=>{res.writeHead(404);res.end()}
    ;({page}=await open())
    await page.waitForFunction(()=>!!window.map?.tiltshift)
    await page.locator('#city').selectOption('austin')
    await arrived(page)
    await page.close()

    // A choice before the scripts are ready.
    rule=(_id,_res,send)=>send()
    ;({page,errors}=await open())
    await page.waitForFunction(()=>!!document.getElementById('city')?.onchange)
    await page.locator('#city').selectOption('austin')
    await arrived(page)
    // WebKit says this when the first layout takes another pass. It is harmless.
    assert.deepEqual(errors.filter(e=>e!=='ResizeObserver loop completed with undelivered notifications.'),[])
  }finally{app.closeAllConnections();app.close()}
})
console.log('Places of other cities arrive later')
