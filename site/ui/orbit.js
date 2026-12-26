import {pose,streetView} from '../../src/catalog.ts'

// Circle the chosen landmark until someone takes the map back.
const pace=9 // degrees a second, so a full circle takes 40 seconds
const approach=1400 // ms to center the landmark
const back=.5 // zoom levels wider than the landmark's own view, for room as it turns
const steepest=50 // degrees of pitch, to see over the neighbors

const mix=(a,b,t)=>a+(b-a)*t
/** Views around a place, by time. The map looks at the ground, so a point
 * up on a building has another center from every side. own is the view of
 * the place now, which adds the ground below it and the way it has moved. */
export function orbitPath(from,{place,region,own},width,height,focal){
  const base=pose(place,width,height),rest=streetView(base,region,focal).center
  const pitch=Math.min(from.pitch,steepest)
  const around=bearing=>streetView({...base,pitch,bearing,zoom:base.zoom-back},region,focal)
  return ms=>{
    const t=Math.min(1,ms/approach),e=t*t*(3-2*t)
    // Gather speed over the approach, then hold it.
    const bearing=from.bearing+pace*(ms<approach?ms*t/2:ms-approach/2)/1000
    const to=around(bearing)
    return {
      center:to.center.map((v,i)=>mix(from.center[i],v+own.center[i]-rest[i],e)),
      elevation:mix(from.elevation,own.altitude,e),
      zoom:mix(from.zoom,Math.min(from.zoom,to.zoom),e),pitch:mix(from.pitch,pitch,e),bearing
    }
  }
}

/** aim() gives the place to circle, if one is chosen, with its region and view. */
export function addOrbit(map,button,{aim,start,stop}){
  const surface=map.getContainer(),events=new AbortController(),{signal}=events
  let frame,held=false
  const label=on=>{
    button.setAttribute('aria-pressed',on)
    button.title=on?'Stop circling':'Circle landmark'
    button.setAttribute('aria-label',button.title)
  }
  const end=()=>{
    if(!frame)return
    cancelAnimationFrame(frame)
    frame=undefined
    label(false)
    stop()
  }
  button.onclick=()=>{
    if(frame)return end()
    const to=aim()
    if(!to)return
    start()
    map.stop()
    const {lng,lat}=map.getCenter()
    const from={center:[lng,lat],elevation:map.getCenterElevation(),zoom:map.getZoom(),pitch:map.getPitch(),bearing:map.getBearing()}
    const {clientWidth:w,clientHeight:h}=map.getCanvas()
    const path=orbitPath(from,to,w,h,h/2/Math.tan(map.getVerticalFieldOfView()*Math.PI/360))
    let ms=0,last
    const step=now=>{
      // Frames stop in a background tab. Continue from the same spot after.
      if(last!==undefined)ms+=Math.min(120,now-last)
      last=now
      frame=requestAnimationFrame(step)
      map.jumpTo(path(ms))
    }
    label(true)
    frame=requestAnimationFrame(step)
  }
  // Let go before the host sees the gesture. A jump would cancel its drag.
  for(const type of ['pointerdown','wheel','keydown'])
    surface.addEventListener(type,()=>{held=!!frame;end()},{capture:true,passive:true,signal})
  map.once('remove',()=>{events.abort();cancelAnimationFrame(frame);frame=undefined})
  label(false)
  return {stop:end,get active(){return !!frame},
    /** Whether the last touch only stopped the circle. */
    get held(){return held}}
}
