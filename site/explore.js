import {enableShare,viewport} from './ui/share.js'
import {isNight} from './ui/theme.js'
import {homes} from './ui/homes.js'
import {mapHeading,mapTitle} from './ui/title.js'
import {startFiles,initialCatalog,fillPlaces,regionAt} from './ui/startup.js'
import {addLocation} from './ui/location.js'
import {labelAreas} from './ui/label-areas.js'
import {worldCities,cityView,cityNear} from './ui/world-cities.js'
import {loadStations,placesFor,stationCredit} from './ui/places.js'
import {addSearch} from './ui/search.js'
import {addPin} from './ui/found.js'
import {fillStrip} from './ui/strip.js'

const $=id=>document.getElementById(id)
// Before anything measures the map.
fillStrip()
const city=$('city'),place=$('place'),status=$('status'),ride=$('ride'),drive=$('drive')
const query=new URLSearchParams(location.search)
const readView=()=>{
  const a=(query.get('view')||'').split(',').map(Number)
  if(a.length!==6||!a.every(Number.isFinite))return {}
  const [lon,lat,zoom,pitch,bearing,altitude]=a
  return {center:[lon,lat],zoom,pitch,bearing,altitude}
}
let viewpoint=readView()
const {windows,first}=typeof __TERRAIN__==='undefined'?{}:__TERRAIN__
const preferred=query.get('city'),placeId=query.get('place')
// These have a view but no pack, so they open like a shared camera.
if(!viewpoint.center)viewpoint=cityView(preferred)??viewpoint
// The menu lists cities with enough to explore. The other places open from the
// search, a link or a look around, and join the menu only while they are on.
const enough=10
let regions=worldCities,guest
function setCity(id=''){
  if(guest?.value!==id){guest?.remove();guest=undefined}
  const extra=!Array.from(city.options).some(o=>o.value===id)&&regions.find(c=>c.id===id)
  if(extra)city.add(guest=new Option(extra.name,extra.id))
  city.value=id
}
const near=()=>viewpoint.center&&cityNear(viewpoint.center,viewpoint.zoom)?.id
const opening=viewpoint.center?undefined:Array.from(city.options).find(o=>o.value===preferred)?.value||
  (preferred||placeId?undefined:city.value)
let redirect=startFiles(opening,{
  view:viewpoint.center&&[...viewpoint.center,viewpoint.zoom],place:placeId,preview:true,windows,first,
  // Use the same module as the SDK. Requesting the library separately
  // would make some phones download it twice.
  world:()=>import('./instant/map.js').catch(()=>{})
})
let night=isNight(query)
const labels=query.get('labels')!=='0'
let noticeTimer
function notify(text){
  const output=$('notice')
  clearTimeout(noticeTimer)
  output.textContent=text
  output.hidden=!text
  if(text)noticeTimer=setTimeout(()=>{output.hidden=true},4500)
}
function colors(){
  document.body.classList.toggle('night',night)
  $('light').title=night?'Day':'Night'
  $('light').setAttribute('aria-label',$('light').title)
}
colors()
// Preserve taps even before the catalog arrives. A later destination
// replaces any camera steps aimed at the previous one.
const taps=[]
for(const id of ['plus','minus','north','light','next','prev'])$(id).onclick=()=>taps.push(id)
let requested,locateRequested=false
// Typing works right away. A choice waits for the map if it has to.
let whereabouts=()=>city.value
const finder=addSearch($('search'),{city:()=>city.value,near:()=>whereabouts()})
$('locate').onclick=()=>{locateRequested=true}
function entitle(place){
  const name=city.selectedOptions[0]?.text||'World'
  document.title=mapTitle(name,place)
  $('heading').textContent=mapHeading(name,place)
}
function earlyMenu(id,placeId){
  const home=first?.[id]
  const known=home&&(!placeId||home.id===placeId)
  place.closest('nav').hidden=!known
  if(known)place.replaceChildren(new Option(home.name,home.id))
  // The page already names the place. A crawler may never get to the map.
  if(known||!placeId)entitle(known&&home.name)
}
if(opening)setCity(opening)
else{
  const waiting=new Option(viewpoint.center?'World':'Places','',true,true)
  waiting.disabled=waiting.hidden=true
  city.add(waiting,0)
  if(near())setCity(near())
}
earlyMenu(opening,placeId)
city.onchange=()=>{
  requested=city.value
  redirect(requested)
  earlyMenu(requested)
}
function replay(){
  const leaving=requested||taps.some(id=>id==='prev'||id==='next')
  for(const id of taps.splice(0))if(!leaving||!['plus','minus','north'].includes(id))$(id).click()
}
const north=bearing=>{$('north').firstElementChild.style.transform='rotate('+(-bearing)+'deg)'}
function styleControls(scene){
  $('light').onclick=()=>{
    night=!night;scene.setTheme(night?'night':'day')
    colors();updateURL()
  }
}
// Load the selected model's public credit history independently of drawing.
// A late response from the previous selection must never replace this one.
let creditKey,creditRequest
function loadCredits(){
  const key=city.value&&place.value?city.value+'/'+place.value:''
  if(!window.map||key===creditKey||!['tiltshiftmaps.com','www.tiltshiftmaps.com'].includes(location.hostname))return
  creditKey=key
  creditRequest?.abort()
  window.map.modelHistory=null
  if(!key)return
  creditRequest=new AbortController()
  fetch('/api/models/'+key+'/history',{signal:creditRequest.signal,priority:'low'})
    .then(response=>response.ok?response.json():null)
    .then(data=>{if(key===creditKey&&data?.model===key)window.map.modelHistory=data})
    .catch(()=>{}) // The map must also work offline and before the first import.
}
function updateURL(){
  loadCredits()
  ride.hidden=place.value!=='roosevelt-tram'
  const search=new URLSearchParams()
  if(city.value)search.set('city',city.value)
  if(place.value)search.set('place',place.value)
  if(viewpoint.center){
    viewport(search)
    const {center,zoom,pitch,bearing,altitude}=viewpoint
    search.set('view',[...center.map(n=>n.toFixed(6)),zoom.toFixed(3),pitch.toFixed(2),bearing.toFixed(2),altitude.toFixed(1)].join(','))
  }
  if(!night)search.set('light','')
  if(!labels)search.set('labels','0')
  if(query.has('local'))search.set('local','')
  if(query.has('renderer'))search.set('renderer',query.get('renderer'))
  // Safari throws after 100 updates in 10 seconds. The next move catches up.
  try{history.replaceState(null,'','?'+search)}catch{}
  drive.href='/navigation.html?'+new URLSearchParams({back:search.toString(),...(night?{theme:'night'}:{}),
    ...(query.has('local')?{local:''}:{}),...(query.has('renderer')?{renderer:query.get('renderer')}:{})})
  entitle(place.value&&place.selectedOptions[0].text)
}

// Reuse the attribution published with each city manifest.
function attribution(cities){
  const links=new Map()
  for(const region of cities)for(const item of region.attribution){
    const url=new URL(item.href)
    if(url.protocol!=='https:')continue
    const a=document.createElement('a')
    a.href=url.href;a.textContent=item.name;a.rel='noopener noreferrer';a.target='_blank'
    links.set(a.href,a.outerHTML)
  }
  return [...links.values()]
}

async function start(){
  const {createMap,loadCatalog,drawStill}=await import('./instant/instant.js')
  const catalog=await initialCatalog(loadCatalog)
  for(const home of homes())if(!catalog.cities.some(c=>c.id===home.id))catalog.cities.push(home)
  // The visitor may have picked another city before its places are here.
  for(let next;(next=catalog.cities.find(c=>c.id===requested))?.later;)await fillPlaces(next)
  redirect=undefined
  const cities=catalog.cities.filter(c=>c.places.length||c.later)
  finder.index(cities)
  if(requested)viewpoint=cityView(requested)??{}
  const at=viewpoint.center&&regionAt(catalog.cities,[...viewpoint.center,viewpoint.zoom])
  const region=viewpoint.center?at:cities.find(c=>c.id===(requested||preferred))||
    cities.find(c=>c.places.some(l=>l.id===placeId))||cities.find(c=>c.id==='new-york')||cities[0]
  let selected=requested?undefined:placeId
  // A shared camera does not imply selection of a nearby address.
  if(at&&!at.places.some(p=>p.id===selected))selected=undefined
  // A shared camera can be anywhere. Don't imply the selected city
  // supplied the data when the user opens a worldwide view.
  const world=new Option('World','')
  world.disabled=world.hidden=true
  regions=[...cities,...worldCities]
  guest=undefined
  const main=cities.filter(c=>c.later||c.places.filter(p=>p.group!=='detail').length>=enough)
  city.replaceChildren(world,...main.map(c=>new Option(c.name,c.id)))
  setCity(region?.places.length?region.id:near())
  function populate(id,browsing=false){
    const choices=cities.find(r=>r.id===city.value)?.places.filter(l=>l.group!=='detail'||l.id===id)??[]
    place.closest('nav').hidden=!choices.length
    const prompt=new Option('Explore landmarks','')
    prompt.disabled=prompt.hidden=true
    place.replaceChildren(prompt,...choices.map(l=>new Option(l.name,l.id)))
    place.value=choices.find(l=>l.id===id)?.id||(browsing?'':choices[0]?.id||'')
  }
  populate(selected,!!viewpoint.center)
  const step=amount=>{
    const n=place.length-1
    if(n<1)return
    const start=place.selectedIndex||(amount>0?0:1)
    place.selectedIndex=(start-1+amount+n)%n+1
    place.onchange()
  }
  let pendingPlace=false
  place.onchange=()=>{pendingPlace=true}
  // A city can be chosen before its places are here. The last choice wins.
  let filling
  const withPlaces=done=>{
    const next=cities.find(c=>c.id===city.value)
    filling=next?.later&&next
    if(!filling){done();return}
    populate()
    notify('Opening '+next.name+'…')
    fillPlaces(next).then(()=>{
      if(filling!==next)return
      filling=undefined
      notify('')
      done()
    },()=>{
      if(filling!==next)return
      filling=undefined
      notify('Could not load '+next.name+'. Choose it again to retry.')
    })
  }
  let filled
  const fillRest=()=>filled??=Promise.allSettled(cities.filter(c=>c.later).map(async c=>{
    await fillPlaces(c)
    // The map can get to a city before the list of its places does.
    if(city.value===c.id&&!filling&&!place.value)populate(undefined,true)
  })).then(list=>{if(list.length)finder.index(cities)})
  city.onchange=()=>withPlaces(()=>{populate();place.onchange()})
  const {altitude,...view}=viewpoint
  // The city can be dragged before the rest of the page is ready.
  let touched=false
  const drag=new AbortController()
  for(const type of ['pointerdown','wheel','keydown'])
    $('map').addEventListener(type,()=>{touched=true},{capture:true,passive:true,signal:drag.signal})
  let scene
  const policy=()=>({places:placesFor(city.value),destination:place.value||undefined,safeAreas:controls.areas})
  const refreshLabels=()=>scene?.setLabelOptions(policy())
  const controls=labelAreas($('map'),'header,.pane:not(#search),#credits,#strip',refreshLabels)
  // Only MapLibre needs this sheet. Give the first streets and their
  // landmark the connection until the preview draws. A stalled preview
  // can still fall back to MapLibre, so don't wait indefinitely.
  const css=document.createElement('link')
  css.rel='stylesheet'
  css.href='./maplibre-gl.css'
  const styleHost=()=>{
    clearTimeout(timer)
    if(!css.isConnected)document.head.append(css)
  }
  const timer=setTimeout(styleHost,1500)
  const options={
    container:'map',catalog,quality:'auto',renderer:query.get('renderer')||undefined,theme:night?'night':'day',labels,labelOptions:policy(),
    worldTerrain:query.has('local')?undefined:'global',
    landCover:query.has('local')?false:typeof __COVER__==='undefined'?true:__COVER__,
    city:region?.places.length?city.value:undefined,place:place.value||undefined,world:query.has('local')?false:undefined,...view,
    ...(view.center?{elevation:altitude}:{}),
    attributionControl:false,terrainWindows:windows,onFirstView(first){
      styleHost()
      if(!first)return
      fillRest()
      status.hidden=true
      scene=first
      refreshLabels()
      styleControls(first)
      north(first.getView().bearing)
      first.onMove(v=>{touched=true;north(v.bearing)})
      $('plus').onclick=()=>{if(!pendingPlace)first.zoomBy(1)}
      $('minus').onclick=()=>{if(!pendingPlace)first.zoomBy(-1)}
      $('north').onclick=()=>{if(!pendingPlace)first.resetNorth()}
      place.onchange=()=>{
        // A preview has just one city. Keep a cross-city destination for the host.
        pendingPlace=city.value!==region?.id
        if(pendingPlace){notify('Opening '+city.selectedOptions[0].text+'…');return}
        notify('')
        viewpoint={}
        refreshLabels()
        first.show(place.value)
      }
      $('next').onclick=()=>step(1)
      $('prev').onclick=()=>step(-1)
      if(pendingPlace)place.onchange()
      replay()
    }
  }
  if(query.has('still')){
    document.body.classList.add('still')
    if(await drawStill(options)){
      clearTimeout(timer)
      document.body.dataset.ready='yes'
      return
    }
  }
  const openingMap=createMap(options)
  // A world view has no preview. Start its stylesheet alongside the host.
  if(!$('map').querySelector('canvas'))styleHost()
  const map=await openingMap
  fillRest()
  const library=await import('maplibre-gl')
  drag.abort()
  window.map=map
  const layer=map.tiltshift
  scene=layer
  // Stops join the names once the opening view has everything it needs.
  layer.whenIdle().then(loadStations).then(refreshLabels).catch(e=>console.warn(e.message))
  map.once('remove',controls.remove)
  const bar=$('credits'),panel=$('source-panel')
  let credits,sourceText,privateView=false
  // MapLibre separates its sanitized credits with a text node. Keep each
  // provider's own wording and links together, including multi-link credits.
  function listSources(){
    const rows=[]
    let row=document.createElement('li')
    for(const item of sourceText.childNodes){
      if(item.nodeType===Node.TEXT_NODE&&item.textContent.trim()==='|'){
        rows.push(row)
        row=document.createElement('li')
      }else row.append(item.cloneNode(true))
    }
    if(row.hasChildNodes())rows.push(row)
    const list=$('source-list')
    list.replaceChildren(...rows)
    for(const link of list.querySelectorAll('a')){
      link.target='_blank'
      link.rel='noopener noreferrer'
    }
  }
  const updates=new MutationObserver(()=>{if(panel.open)listSources()})
  $('sources').onclick=()=>{
    // WebKit leaves focus on the map after a pointer click. Give the
    // native dialog a return target for Escape and the close button.
    $('sources').focus({preventScroll:true})
    listSources()
    panel.showModal()
  }
  panel.onclick=e=>{
    if(e.target!==panel)return
    const box=panel.getBoundingClientRect()
    if(e.clientX<box.left||e.clientX>box.right||e.clientY<box.top||e.clientY>box.bottom)panel.close()
  }
  // Show the map credits once on entry. Region changes update the panel
  // without restarting the timer or moving focus out of the dialog.
  bar.hidden=false
  bar.querySelector('span').hidden=query.has('local')
  const listeners=new AbortController()
  const collapse=()=>{
    bar.classList.add('settled')
    listeners.abort()
    clearTimeout(timeout)
  }
  const timeout=setTimeout(collapse,5000)
  for(const type of ['pointerdown','wheel','keydown'])
    $('map').addEventListener(type,collapse,{capture:true,passive:true,signal:listeners.signal})
  for(const id of ['plus','minus','north'])$(id).addEventListener('click',collapse,{signal:listeners.signal})
  controls.refresh()
  map.once('remove',()=>{
    collapse()
    updates.disconnect()
    credits?.onRemove()
    panel.close()
    bar.hidden=true
  })
  function credit(regions){
    updates.disconnect()
    credits?.onRemove()
    const customAttribution=attribution(regions)
    if(regions.length&&layer.landCoverAttribution)customAttribution.push(layer.landCoverAttribution)
    if(regions.length)customAttribution.push(stationCredit)
    credits=new library.AttributionControl({compact:false,customAttribution})
    // Keep MapLibre's sanitization, deduplication and live source updates.
    sourceText=credits.onAdd(map).querySelector('.maplibregl-ctrl-attrib-inner')
    updates.observe(sourceText,{childList:true})
    if(panel.open)listSources()
  }
  credit(region?[region]:[])
  $('locate').onclick=null
  const locating=addLocation(map,$('locate'),notify,library)
  if(locateRequested)void (async()=>{
    // Only act on the user's tap. The host checks the permission first.
    const button=$('locate').querySelector('button')
    for(let i=0;i<50&&button.disabled;i++)await new Promise(done=>setTimeout(done,100))
    if(button.isConnected&&!button.disabled&&!locating())button.click()
  })()
  const compass=()=>north(map.getBearing())
  let riding,clickTimer,choosing=false
  enableShare(map,()=>privateView||locating()||riding,notify)
  if(query.has('still')){
    document.body.classList.add('still')
    layer.whenIdle().then(()=>requestAnimationFrame(()=>document.body.dataset.ready='yes'))
  }
  map.on('resize',()=>{if(viewpoint.center&&!privateView&&!locating())updateURL()})
  const stopRide=()=>{
    cancelAnimationFrame(riding)
    riding=undefined
    ride.textContent='Ride the tram'
  }
  ride.onclick=async()=>{
    if(riding){stopRide();return}
    await layer.whenIdle()
    if(!layer.landmarks.some(l=>l.id===place.value&&l.motion))return
    let elapsed=0,last
    const step=t=>{
      // Frames stop in a background tab. Continue from the same spot after.
      if(last!==undefined)elapsed+=Math.min(120,t-last)
      last=t
      const f=Math.min(1,elapsed/14000)
      const {altitude,...v}=layer.setTime(f*14).viewFor('roosevelt-tram',city.value)
      map.jumpTo({...v,bearing:v.bearing+51*f*f*(3-2*f),elevation:altitude})
      if(f<1)riding=requestAnimationFrame(step)
      else {stopRide();viewpoint=layer.getView();updateURL()}
    }
    ride.textContent='Stop ride'
    riding=requestAnimationFrame(step)
  }
  map.on('rotate',compass)
  map.on('movestart',event=>{
    clearTimeout(clickTimer)
    if(event.geolocateSource)privateView=true
    if(event.originalEvent||event.geolocateSource)stopRide()
  })
  function clearDistantPlace(){
    if(!place.value||pendingPlace||riding||choosing)return
    const spot=cities.find(r=>r.id===city.value)?.places.find(p=>p.id===place.value)
    if(!spot)return
    const box=map.getContainer(),base=map.project(spot.center)
    const shown=([x,y])=>x>=0&&x<=box.clientWidth&&y>=0&&y<=box.clientHeight
    // A view can look at a point high above the ground, like a tram cabin.
    const aim=layer.viewFor(spot.id,city.value)
    if(!shown([base.x,base.y])&&!shown(layer.project(aim.center,aim.altitude))){
      place.value=''
      refreshLabels()
    }
  }
  map.on('moveend',event=>{
    // A lost graphics context takes the city off the map for a moment.
    if(!map.getLayer(layer.id))return
    clearDistantPlace()
    // A location fix should never turn into a share link.
    if(riding||privateView||event.geolocateSource||locating())return
    viewpoint=layer.getView()
    if(cityView(city.value)&&!near()){setCity();populate(undefined,true)}
    updateURL()
  })
  if(touched)viewpoint=layer.getView()
  clearDistantPlace();compass();updateURL()
  styleControls(layer)
  $('north').onclick=()=>map.resetNorth({duration:450})
  // Continue a burst of taps from its intended zoom. A finger, wheel or
  // named flight ends that movement and starts afresh at the visible view.
  let zoomTarget
  const stepZoom=(delta,event)=>{
    if(zoomTarget===undefined)map.stop()
    zoomTarget=Math.max(map.getMinZoom(),Math.min(map.getMaxZoom(),(zoomTarget??map.getZoom())+delta))
    map.zoomTo(zoomTarget,{duration:285,easeId:'steps'},{originalEvent:event})
  }
  map.on('moveend',()=>{zoomTarget=undefined})
  $('plus').onclick=e=>stepZoom(1,e)
  $('minus').onclick=e=>stepZoom(-1,e)
  const pin=addPin(map,library,labels)
  function go(){
    stopRide()
    pin.clear()
    finder.reset()
    viewpoint={}
    privateView=false
    refreshLabels()
    const target=cityView(city.value)
    if(target){
      const {altitude,...view}=target
      map.flyTo({...view,elevation:altitude,duration:3200})
      viewpoint=target
      updateURL()
      return
    }
    // A second choice can synchronously finish the previous flight.
    choosing=true
    try{layer.setTime(0).show(place.value,{city:city.value})}
    finally{choosing=false}
    updateURL()
  }
  city.onchange=()=>{
    setCity(city.value)
    withPlaces(()=>{populate();go()})
  }
  place.onchange=go
  $('next').onclick=()=>step(1)
  $('prev').onclick=()=>step(-1)
  map.on('click',e=>{
    clearTimeout(clickTimer)
    const landmark=layer.landmarkAt([e.point.x,e.point.y])
    if(!landmark||landmark.id===place.value&&!viewpoint.center)return
    // A double tap belongs to zoom. Don't launch two landmark flights first.
    if(!Array.from(place.options).some(o=>o.value===landmark.id))return
    clickTimer=setTimeout(()=>{place.value=landmark.id;go()},300)
  })
  map.on('dblclick',()=>clearTimeout(clickTimer))
  layer.addEventListener('region',()=>{
    credit(layer.regions)
    if(!filling&&layer.city&&city.value!==layer.city&&cities.some(r=>r.id===layer.city)&&!map.isMoving()){
      setCity(layer.city);populate(undefined,true);refreshLabels();updateURL()
    }
  })
  layer.addEventListener('error',()=>notify('Some map detail could not load.'))
  if(pendingPlace){pendingPlace=false;notify('');go()}
  // About 1 km is enough to prefer what is around the middle of the map. A
  // visitor's own location stays here, and gives no more than the city. From
  // further out the middle says little, and across the globe nothing.
  whereabouts=()=>{
    const own=privateView||locating(),zoom=map.getZoom()
    if((own||zoom<12)&&main.some(c=>c.id===layer.city))return layer.city
    if(own||zoom<6)return ''
    const {lng,lat}=map.getCenter().wrap(),digits=zoom<12?1:2
    return lng.toFixed(digits)+','+lat.toFixed(digits)
  }
  finder.connect(item=>{
    if(!item)return pin.clear()
    filling=undefined
    clearTimeout(clickTimer)
    const to=item.city??regionAt(cities,[...item.center,17])?.id??'',away=city.value!==to
    setCity(to)
    if(item.kind==='landmark'){populate(item.id);go();return}
    // An address is not one of the landmarks in the menu.
    if(away)populate(undefined,true)
    place.value=''
    stopRide()
    privateView=false
    refreshLabels()
    pin.fly(item)
  })
  replay()
  if(!status.hidden){
    // Let adjoining tiles join the first street tile for up to 80 ms.
    // Start the fade immediately if the grid is already complete.
    const grace=80
    let fade
    const streets=e=>{
      if(e.sourceId!=='bk-planet'||!e.tile)return
      map.off('sourcedata',streets)
      if(!touched&&!map.isMoving()&&!matchMedia('(prefers-reduced-motion: reduce)').matches)
        fade=map.getCanvas().animate([{opacity:0},{opacity:1}],{duration:120,delay:grace,fill:'backwards'})
    }
    const painted=()=>{
      const {frames,pending,errors}=layer.getStats()
      const waiting=map.getSource('bk-planet')?!map.getGlobalState()['bk-streets']:region&&pending
      if(!frames&&!errors&&waiting){map.once('render',painted);return}
      if(fade&&fade.currentTime<grace)fade.currentTime=grace
      status.hidden=true
      map.off('sourcedata',streets)
    }
    map.on('sourcedata',streets)
    // The host installs the world source in its own first-render callback.
    // A permanent render listener would run before that callback.
    map.once('render',painted)
    map.triggerRepaint()
  }
}
function failed(error){
  console.error(error)
  status.hidden=false
  status.replaceChildren('Unable to open this view. ')
  const link=document.createElement('a')
  link.href='/map';link.textContent='Reset map'
  status.append(link)
}
start().catch(failed)
