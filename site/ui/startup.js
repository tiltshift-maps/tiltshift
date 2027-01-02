// Fetch while the map modules load. Some browsers download a fetch
// preload again, even for an identical same-origin request.
import {surveyLinks} from './survey-links.js'
import {coveredCell} from './coverage.js'
import {restoreOpening} from './opening-columns.js'

let files,ready
const directory='/tiles/catalog.json'
// The deployed site has copies of the opening files at its own address. They
// share the connection of the page instead of waiting for the tile host's.
const {files:near={},host,pairs={},later={}}=typeof __NEAR__==='undefined'?{}:__NEAR__
// A release can send the known city's manifest and catalog together.
// Menu order need not match model order. Reconstitute the original two
// responses for the SDK. Other large cities only say where their places are.
async function unpack(response,id){
  if(!response)return
  const {catalog,city,fields}=await response.json()
  if(city.version!==1||city.id!==id||catalog.version!==1)return
  restoreOpening(city)
  // The page pins deferred lists once for all cities. Keep accepting older
  // bundles with inline paths. Incomplete indexes fall back to the full files.
  for(const c of catalog.cities)if(c.later===true){
    if(!Object.hasOwn(later,c.id)||!later[c.id])return
    c.later=later[c.id]
  }
  const region=catalog.cities.find(c=>c.id===id)
  region.places=region.places.map(i=>Object.fromEntries(fields.map(key=>[key,city.landmarks[i][key]])))
  return {catalog,city}
}

// With a preview, the overview can wait until the visible city is complete.
export function startFiles(city,{view,place,preferred,preview,windows,first,world}={}){
  // The page may collect these before the catalog has named a city.
  ready=undefined
  const early=files=new Map(),requests=new Map()
  const pair=city&&Object.hasOwn(pairs,city)?pairs[city]:undefined
  const start=(path,priority='auto',bundle)=>{
    const controller=new AbortController()
    requests.set(path,controller)
    const pending=fetch(bundle??near[path]??path,{signal:controller.signal,priority}).then(r=>r.ok?r:undefined,()=>undefined)
    const offer=(key,response)=>early.set(key,signal=>{
      if(signal?.aborted)controller.abort()
      else signal?.addEventListener('abort',()=>controller.abort(),{once:true})
      return response
    })
    if(bundle){
      // A missing file, a disconnect or an early change of city restores
      // the ordinary fetch path for both files.
      const opened=pending.then(r=>unpack(r,city)).catch(()=>undefined)
      // The SDK consumes these readers once and only calls json(). Avoid
      // serializing an entire city back to bytes just to parse it again.
      const reader=key=>opened.then(data=>data&&{ok:true,json:async()=>data[key]})
      offer(directory,reader('catalog'))
      offer(path,reader('city'))
    }else offer(path,pending)
    return pending
  }
  const region=(id,entry)=>{
    const root='/tiles/'+id+'/'
    start(root+'city.json','auto',redirected?undefined:pair)
    // A shared camera or place link has the catalog already. Some surveys
    // have buildings alone. Keep the early hints for known opening cities.
    if(!windows?.[id]&&(!entry||entry.terrain))start(root+'terrain.bkh')
    if(!preview&&(!entry||entry.overview))start(root+'overview.bka')
    const home=first?.[id]
    if(home&&!view&&(!place||home.id===place)&&innerWidth>=360&&innerHeight>=600){
      start(windows[id][0].core)
      // The opening packet holds the featured model followed by its
      // street tiles. Put those streets on the wire first.
      const [model,...streets]=home.files
      for(const file of streets)start(file,'high')
      start(model)
    }
  }
  // The next tiles do come from there. Not every browser follows a
  // preconnect hint, and a request without a body costs about as little.
  if(host)fetch(host,{method:'HEAD'}).catch(()=>{})
  let redirected=false
  const catalog=pair?undefined:start(directory)
  if(city){
    if(/^[a-z0-9-]+$/.test(city))region(city)
  }else if(view||place){
    // At city scale a shared camera often crosses the survey boundary,
    // even if its centre is inside. Start the host alongside the catalog.
    const wide=view&&view[2]<13
    if(wide)world?.()
    // The small catalog says which city, if any, a shared link opens on.
    ready=catalog.then(async response=>{
      if(!response?.ok)return
      const {cities}=await response.clone().json()
      if(redirected)return
      const target=!view&&preferred&&surveyLinks(cities).resolve(preferred,place).city
      const found=view?regionAt(cities,view):cities.find(c=>c.id===target&&c.places.some(p=>p.id===place))||
        cities.find(c=>c.places.some(p=>p.id===place))
      if(found&&/^[a-z0-9-]+$/.test(found.id))region(found.id,found)
      else if(view&&!wide)world?.()
    }).catch(()=>undefined)
  }
  // A different city chosen while the scripts load owns the connection.
  // Reuse the catalog, even if its request is still in progress.
  return id=>{
    redirected=true
    for(const [path,controller] of requests){
      if(path===directory)continue
      controller.abort()
      requests.delete(path)
      early.delete(path)
    }
    view=place=undefined
    if(/^[a-z0-9-]+$/.test(id))region(id)
  }
}

export function regionAt(cities,view){
  return cities.find(c=>covers(c,view))
}

function covers({origin,scale,bounds:[w,s,e,n],coverage},[lng,lat,zoom]){
  const x=(lng-origin[0])*scale[0],y=(lat-origin[1])*scale[1]
  if(!(zoom>11&&x>=w&&x<e&&y>=s&&y<n))return false
  const {width,height}=coverage
  return coveredCell(coverage,Math.floor((y-s)/(n-s)*height)*width+Math.floor((x-w)/(e-w)*width))
}

const arriving=new WeakMap()
/** Read the places of a city that the opening file left for later. Everybody
 * who asks shares one request. A failed one can be tried again. */
export function fillPlaces(region){
  if(!region?.later)return Promise.resolve(region)
  let pending=arriving.get(region)
  if(!pending){
    const read=async(path,pick)=>{
      const response=await fetch(path,{priority:'low'})
      const places=response.ok&&pick(await response.json())
      if(!Array.isArray(places)||!places.length)throw Error('Missing places of '+region.id)
      return places
    }
    // The complete catalog has them, too.
    pending=read(region.later,data=>data)
      .catch(()=>read(directory,data=>data.cities.find(c=>c.id===region.id)?.places))
      .then(places=>{
        region.places=region.lent?places.filter(p=>!region.lent.has(p.id)):places
        delete region.later
        return region
      }).finally(()=>arriving.delete(region))
    arriving.set(region,pending)
  }
  return pending
}

export async function initialCatalog(loadCatalog){
  const pending=files
  files=undefined
  await ready
  return loadCatalog(undefined,undefined,pending)
}
