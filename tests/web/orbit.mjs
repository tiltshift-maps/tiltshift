import assert from 'node:assert/strict'
import {session,watch} from '../engine.mjs'

// The button circles the chosen landmark until someone takes the map back.
await session(async(browser,origin)=>{
  const run=async viewport=>{
    const page=await browser.newPage({viewport}),errors=watch(page)
    await page.goto((process.env.ORIGIN||origin)+'/map?local&place=flatiron')
    await page.waitForFunction(()=>window.map?.tiltshift?.city&&!map.isMoving())
    await page.evaluate(()=>map.tiltshift.whenIdle())
    const orbit=page.locator('#orbit')
    const view=()=>page.evaluate(()=>({bearing:map.getBearing(),zoom:map.getZoom(),pitch:map.getPitch(),
      // Pixels from the middle of the map to the middle of the building.
      off:(()=>{
        const layer=map.tiltshift,r=layer.regions.find(r=>r.id==='new-york'),m=layer.landmarks.find(l=>l.id==='flatiron')
        if(!r||!m)return Infinity
        const box=map.getContainer()
        const [x,y]=layer.project([r.origin[0]+m.position[0]/r.scale[0],r.origin[1]+m.position[1]/r.scale[1]],m.height/2)
        return Math.hypot(x-box.clientWidth/2,y-box.clientHeight/2)
      })(),
      url:new URLSearchParams(location.search).get('view'),place:document.getElementById('place').value}))
    const turning=()=>orbit.getAttribute('aria-pressed').then(v=>v==='true')
    const still=async message=>{
      assert.equal(await turning(),false,message)
      const a=await view();await page.waitForTimeout(300)
      assert.equal((await view()).bearing,a.bearing,message)
    }
    const [x,y]=[viewport.width/2,viewport.height/2]

    // Start from a view of one's own, closer and off to a side.
    await page.evaluate(async()=>{map.easeTo({zoom:map.getZoom()+.5,pitch:52,duration:100,essential:true});await map.once('moveend')
      map.panBy([90,60],{duration:100,essential:true});await map.once('moveend')})
    const before=await view()
    assert.ok(before.off>60)
    await orbit.click()
    assert.ok(await turning())
    await page.waitForTimeout(2500)
    const during=await view(),turned=(during.bearing-before.bearing+360)%360
    assert.ok(turned>8&&turned<32,'turned '+turned)
    assert.ok(during.zoom<before.zoom-.6,'steps back from a close view')
    assert.ok(Math.abs(during.pitch-50)<.01,'looks over the neighbors')
    // The point it circles is up on the building, so every side has it in the middle.
    const wide=.06*Math.max(viewport.width,viewport.height)
    assert.ok(during.off<wide,'centered, '+during.off)
    await page.waitForTimeout(5000)
    const later=await view()
    assert.ok(later.off<wide,'still centered, '+later.off)
    assert.ok(Math.abs(later.zoom-during.zoom)<.01,'holds the zoom')
    assert.equal(during.url,before.url,'the link waits for the end')

    await orbit.click()
    await still('the button stops it')
    const after=await view()
    assert.ok(Math.abs(+after.url.split(',')[4]-after.bearing)<.02,'the link has the last view')

    // A tap only stops. It doesn't fly back to the landmark's own view.
    await orbit.click();await page.waitForTimeout(400)
    await page.mouse.click(x,y);await page.waitForTimeout(500)
    await still('a tap stops it')
    const tapped=await view()
    assert.ok(Math.abs(tapped.zoom-after.zoom)<.01&&Math.abs(tapped.pitch-after.pitch)<.01,'stays where it stopped')

    // Someone further out keeps that distance.
    await page.evaluate(async()=>{map.easeTo({zoom:map.getZoom()-1,duration:100,essential:true});await map.once('moveend')})
    const far=await view()
    await orbit.click();await page.waitForTimeout(1800)
    assert.ok(Math.abs((await view()).zoom-far.zoom)<.01,'never moves in')
    await orbit.click()

    // A drag takes over at once.
    await orbit.click();await page.waitForTimeout(1200)
    await page.mouse.move(x,y);await page.mouse.down()
    const held=await view()
    await page.mouse.move(x+40,y+20,{steps:6});await page.mouse.up()
    await page.waitForFunction(()=>!map.isMoving())
    await still('a drag stops it')
    assert.ok((await view()).off>held.off+15,'the drag moves the map')

    await orbit.click();await page.waitForTimeout(400)
    await page.locator('#north').click()
    await page.waitForFunction(()=>!map.isMoving())
    assert.ok(Math.abs((await view()).bearing)<.01,'the compass still points north')
    await still('the compass stops it')

    await orbit.click();await page.waitForTimeout(400)
    const near=await view()
    await page.locator('#plus').click()
    await page.waitForFunction(()=>!map.isMoving())
    assert.ok((await view()).zoom>near.zoom+.9,'the zoom button works')
    await still('the zoom button stops it')

    await orbit.click();await page.waitForTimeout(400)
    await page.locator('#next').click()
    await page.waitForFunction(()=>!map.isMoving())
    assert.notEqual((await view()).place,'flatiron')
    await still('the next landmark stops it')

    await page.evaluate(async()=>{const {lng,lat}=map.getCenter();map.easeTo({center:[lng-.02,lat],duration:100,essential:true});await map.once('moveend')})
    assert.equal(await orbit.isDisabled(),true,'nothing to circle')
    const bar=await page.locator('nav').boundingBox()
    assert.ok(bar.x>=0&&bar.x+bar.width<=viewport.width,'the bar fits')
    assert.deepEqual(errors,[])
    await page.close()
  }
  const results=await Promise.allSettled([{width:1280,height:800},{width:390,height:844},{width:320,height:568}].map(run))
  const failed=results.filter(r=>r.status==='rejected').map(r=>r.reason)
  failed.forEach(e=>console.error(e))
  assert.equal(failed.length,0)
  console.log('The view circles a landmark until it is touched')
})
