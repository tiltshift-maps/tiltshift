#!/usr/bin/env node
// Prepare tiltshiftmaps.com, which reads its tiles from the public release in
// tiles.json. Nothing here uploads tiles.
//   npm run site               build into .cache/site
//   npm run site -- serve      build, then look at it on this computer
//   npm run site -- deploy     build, then put it live
//   npm run site -- rehearse-prepared   bundle a restored release without publishing
//   npm run site -- search off  stop address search on the live site, or on
import {blockManifest} from './model-blocks.mjs'
import {spawnSync} from 'node:child_process'
import {hash} from 'node:crypto'
import {mkdirSync,writeFileSync} from 'node:fs'
import {cp,glob,readFile,rename,rm,writeFile} from 'node:fs/promises'
import {extname} from 'node:path'
import {fileURLToPath} from 'node:url'
import {build} from 'esbuild'
import {shell} from '../hosting/building.js'
import {directory,listedLot,sitemap} from '../hosting/search.js'
import stillModels from '../hosting/still-models.json' with {type:'json'}
import {lotRevisions} from './share-previews.mjs'
import {homes} from './homes.mjs'
import {compactCoverage} from '../site/ui/coverage.js'
import {packOpening} from '../site/ui/opening-columns.js'
import {pack} from './delivery.mjs'
import {modelInput,placed,pullFiles,readPinned,release,served} from './tiles.mjs'

/** Point every page at the release. A whole file goes straight to the folder
 * that has it. A code sample, marked up as <s>'/tiles/'</s>, stays as it is. */
export function address(text,list,base,id){
  return text.replace(/(?<!<s>)(["'`])\/tiles\/([\w./-]*)/g,(_,quote,path)=>
    quote+base+(list.files[path]?placed(list,path):id+'/'+path))
}
// The menu of the map lists every city with a file of its own, see site/explore.js.
const many=c=>c.places.filter(p=>p.group!=='detail').length>=10
// A named city needs the catalog and its manifest together. The catalog's
// places are a projection of the landmarks in menu order. Keep that order
// explicitly and let Brotli see just one copy of the names and coordinates.
// Only make the fast path when it reproduces the actual catalog exactly.
// The page names each deferred list once, so editing one large city
// does not invalidate the compressed opening files of every other city.
export function openingPair(catalog,city,later={}){
  const region=catalog.cities.find(r=>r.id===city.id)
  if(!region?.places.length)return
  const fields=Object.keys(region.places[0])
  const byId=new Map(city.landmarks.map((model,i)=>[model.id,i]))
  const indices=region.places.map(place=>byId.get(place.id))
  if(indices.includes(undefined))return
  const check=indices.map(i=>Object.fromEntries(fields.map(key=>[key,city.landmarks[i][key]])))
  if(JSON.stringify(check)!==JSON.stringify(region.places))return
  const cities=catalog.cities.map(r=>r===region?{...r,places:indices}:
    Object.hasOwn(later,r.id)?{...r,places:[],later:true}:r)
  return {catalog:{...catalog,cities},city,fields}
}

/** A first visit has no connection to the tile host yet. Copy what the map
 * opens with next to the page, and say which address each copy stands for.
 * Of the opening tiles that is the landmark and its block. The map can ask for
 * the others again, and only finds them in the cache at their own address. */
export async function nearby(out,found,first){
  const {pin,base}=found,near={},pairs={}
  const catalog=JSON.parse(await readFile('tiles/catalog.json','utf8'))
  const {cities}=catalog
  const copy=async(data,extension)=>{
    const file='/start/'+hash('sha256',data).slice(0,20)+extension
    await writeFile(out+file,data)
    return file
  }
  // Nearly all places are in a few cities. A map opens with those of its own
  // city and reads the rest after the first view. An unchanged list keeps its
  // address, and so its place in the browser cache, from release to release.
  const later={}
  for(const c of cities)if(many(c))later[c.id]=await copy(JSON.stringify(c.places),'.json')
  first??=await openingFiles()
  const names=['catalog.json',...cities.map(c=>c.id+'/city.json'),
    ...Object.values(first).flatMap(home=>home.files.slice(0,2).map(f=>f.replace(/^\/tiles\//,'')))]
  // Only survey blocks are absent from a sparse checkout. Fetch them in
  // parallel but assemble the embedded index in the original catalog order.
  const blocks=new Map()
  if(process.env.TILTSHIFT_MODEL_PUBLISH==='1'){
    await pullFiles(names.filter(name=>!modelInput(name)),12,async name=>{
      blocks.set(name,await readPinned(found,name))
    })
  }
  for(const name of names){
    const bytes=blocks.get(name)??await readFile('tiles/'+name)
    let data=served(found,name,bytes)
    if(name.endsWith('/city.json')&&process.env.TILTSHIFT_MODEL_BLOCKS!=='0'){
      data=await blockManifest(data,found,out)
    }
    const url=base+(/\.json$/.test(name)?pin.id+'/'+name:placed(found,name))
    near[url]=await copy(data,extname(name))
    if(name.endsWith('/city.json')){
      const pair=openingPair(catalog,JSON.parse(data),later)
      if(pair)pairs[pair.city.id]=await copy(JSON.stringify(pair),'.json')
    }
  }
  return {host:base+pin.id+'/catalog.json',files:near,pairs,later}
}

// Keep nearby()'s files for older clients and the embedded home preview.
// Only this release's map knows how to decode the smaller NYC response.
export async function mapOpenings(out,near){
  const path=near.pairs['new-york']
  if(!path)return near
  const pair=JSON.parse(await readFile(out+path,'utf8'))
  const text=packOpening(pair)
  if(!text)return near
  const name='/start/'+hash('sha256',text).slice(0,20)+'.json'
  await writeFile(out+name,text)
  return {...near,pairs:{...near.pairs,'new-york':name}}
}

// Share the immutable manifest with /map. Knowing the two other names
// at build time lets the landing page start them in the same round trip.
export async function firstScene(out,near){
  const id='new-york',pair=near.pairs[id]
  if(!pair)return
  const {city}=JSON.parse(await readFile(out+pair,'utf8'))
  const root=new URL(id+'/',near.host).href
  const files={'city.json':pair}
  for(const file of [city.terrain,city.overview])if(file)files[file]=root+file
  return {root,files}
}
/** Add visit counts to the public pages. Without a token there are none. */
export async function analytics(out,config){
  if(!config.token)return 0
  const license=(await readFile('node_modules/posthog-js/LICENSE','utf8')).trim().replaceAll('*/','* /')
  await build({entryPoints:['hosting/analytics.js'],outfile:out+'/hello.js',bundle:true,minify:true,format:'iife',
    legalComments:'none',target:['safari17','chrome114','firefox117'],banner:{js:'/*! posthog-js\n'+license+'\n*/'},
    define:{__TOKEN__:JSON.stringify(config.token)}})
  let count=0
  for await(const file of glob('**/*.html',{cwd:out})){
    // This page only draws stills.
    if(file==='render.html')continue
    const html=await readFile(out+'/'+file,'utf8')
    if(!html.includes('<title>'))throw Error('Missing title in '+file)
    await writeFile(out+'/'+file,html.replace('<title>',()=>'<script async fetchpriority="low" src="/hello.js"></script>\n<title>'))
    count++
  }
  return count
}
// Bundle only known asset paths. A missing portrait falls back to a map
// still without making a second request on every visit.
export async function shareIndex(out,files){
  const {cities}=JSON.parse(await readFile('tiles/catalog.json'))
  const lots=homes(),revisions=await lotRevisions(out,lots)
  for(const home of lots)if(!cities.some(c=>c.id===home.id))cities.push({...home,listed:listedLot(home.id)})
  // Each model states its own license. Its folder is also the public source.
  const sources=new Map()
  for await(const file of glob(['cities/*/landmarks/*/source.json','examples/*/cities/*/landmarks/*/source.json'])){
    const [city,,id]=file.split(/[\\/]/).slice(-4)
    const {license,description}=JSON.parse(await readFile(file,'utf8'))
    sources.set(city+'/'+id,{license,source:file.replaceAll('\\','/').replace('/source.json','')})
    // The page for a building shows the notes that come with its model.
    const record=out+'/home/license/records/'+city+'/'+id+'.json',text=await readFile(record,'utf8').catch(()=>'')
    if(text){
      const data=JSON.parse(text)
      if(files[city+'/landmarks/'+id+'.bkm']?.[0]!==data.sha256)throw Error('Stale catalog record: '+city+'/'+id)
      await writeFile(record,JSON.stringify({...data,description})+'\n')
    }
  }
  const assets=new Set()
  for await(const file of glob(['share/*/*.jpg','home/license/portraits/*/*.webp','home/license/records/*/*.json'],{cwd:out}))assets.add(file)
  // Pages for buildings state the MIT license, so nothing else gets one.
  const recorded=base=>sources.get(base)?.license==='MIT'&&assets.has('home/license/records/'+base+'.json')
  return cities.filter(c=>c.places.length).map(({id,name,origin,scale,bounds,coverage,places,listed})=>({
    id,name,origin,scale,bounds,coverage:compactCoverage(coverage),...listed===false?{listed}:{},places:places.map(({id:key,name,center})=>{
      const base=id+'/'+key
      const pair=(prefix,ext)=>['day','night'].every(t=>assets.has(prefix+base+'-'+t+ext))
      const lot=revisions.get(base)
      const revision=lot??files[id+'/landmarks/'+key+'.bkm']?.[0].slice(0,16)
      const portrait=pair('home/license/portraits/','.webp')
      if(!lot&&(!revision||!portrait||!assets.has('home/license/records/'+base+'.json')))
        throw Error('Missing catalog preview: '+base)
      const still=pair('share/','.jpg')
      const stale=!lot&&still&&revision&&stillModels[base]!==revision
      return {id:key,name,center,portrait,still,revision,...stale?{stale:true}:{},
        ...sources.get(base),...recorded(base)?{record:true}:{}}
    })
  }))
}

const openingFiles=async()=>JSON.parse(await readFile('dist/start/first.json','utf8'))

export async function stage(out,consumeBuild=false){
  // Capture the relative paths before address() rewrites the staged JSON.
  const first=await openingFiles()
  const found=await release(),{pin,files,folders,base}=found,list={files,folders}
  await writeFile('.cache/authorship.json','{}')
  await rm(out,{recursive:true,force:true})
  // Model staging owns a clean, disposable build with no SDK declarations.
  // Move the gallery and portraits once instead of copying them twice.
  if(consumeBuild)await rename('dist',out)
  else await cp('dist',out,{recursive:true,filter:f=>!/^dist[\\/]types([\\/]|$)/.test(f)})
  for(const file of ['NOTICE.md','hosting/_headers','hosting/_redirects','hosting/robots.txt'])await cp(file,out+'/'+file.split('/').pop())
  let changed=0
  for await(const file of glob('**/*.{html,js,mjs,css,json}',{cwd:out})){
    const text=await readFile(out+'/'+file,'utf8'),next=address(text,list,base,pin.id)
    if(next===text)continue
    await writeFile(out+'/'+file,next)
    changed++
  }
  await cp('hosting/shares',out+'/share',{recursive:true})
  const index=await shareIndex(out,files)
  await writeFile('.cache/share-index.json',JSON.stringify(index))
  await writeFile(out+'/sitemap.xml',sitemap(index))
  const gallery=out+'/home/license/index.html',grid='<div id="buildings" class="grid"></div>'
  const listing=await readFile(gallery,'utf8')
  if(!listing.includes(grid))throw Error('Missing building gallery')
  await writeFile(gallery,listing.replace(grid,()=>grid+'\n  '+directory(index)))
  // Cached HTML can still request the old JPEG. Only those image requests
  // need a redirect. No image jobs run during deployment.
  const redirects=[]
  for(const city of index)for(const p of city.places)if(p.stale&&p.portrait){
    for(const theme of ['day','night']){
      const base=city.id+'/'+p.id+'-'+theme
      redirects.push('/share/'+base+'.jpg /home/license/portraits/'+base+'.webp?v='+p.revision+' 302')
    }
  }
  if(redirects.length)await writeFile(out+'/_redirects','\n'+redirects.join('\n')+'\n',{flag:'a'})
  const near=await nearby(out,found,first),page=out+'/map.html',html=await readFile(page,'utf8')
  if(!html.includes('<title>'))throw Error('Missing map page title')
  const openings=await mapOpenings(out,near)
  await writeFile(page,html.replace('<title>',()=>
    `<script>__NEAR__=${JSON.stringify(openings)}</script>\n<title>`))
  const scene=await firstScene(out,near)
  if(scene){
    const home=out+'/index.html',text=await readFile(home,'utf8')
    await writeFile(home,text.replace('<title>',()=>
      `<script>__SCENE__=${JSON.stringify(scene).replaceAll('<','\\u003c')}</script>\n<title>`))
  }
  const counted=await analytics(out,JSON.parse(await readFile('hosting/analytics.json','utf8')))
  await writeFile('.cache/building-shell.json',JSON.stringify(shell(await readFile(gallery,'utf8'))))
  // Last, since the copies must hold the final contents.
  const small=await pack(out)
  console.log(`Site ready in ${out} · tiles ${pin.id} in ${changed} files · ${small} compressed · ${counted?'visit counts on '+counted+' pages':'no visit counts, hosting/analytics.json has no token'}`)
}
const run=(command,args)=>{
  const {status,error}=spawnSync(command,args,{stdio:'inherit'})
  if(error||status)throw error??Error(command+' failed')
}
function wrangler(...args){
  run('npx',['wrangler@4.176.0',...args,'--config','hosting/wrangler.jsonc',
    // Automation has a token instead of a person's login.
    ...process.env.CLOUDFLARE_API_TOKEN?[]:['--profile','tiltshift']])
}
// A secret outlasts deploys, so search stays off until somebody turns it on.
function toggleSearch(off){
  if(!off)return wrangler('secret','delete','SEARCH_OFF')
  const file='.cache/search-off.json'
  mkdirSync('.cache',{recursive:true})
  writeFileSync(file,'{"SEARCH_OFF":"1"}')
  wrangler('secret','bulk',file)
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
  const [action='build',...rest]=process.argv.slice(2)
  try{
    if(action==='search'&&rest.length===1&&['on','off'].includes(rest[0])){
      toggleSearch(rest[0]==='off')
      process.exit()
    }
    const rehearsal=action==='rehearse-prepared',prepared=action==='deploy-prepared'||rehearsal
    const deploy=action==='deploy'||action==='deploy-prepared'
    if(rest.length||!['build','serve','deploy','deploy-prepared','rehearse-prepared'].includes(action))throw Error('Use npm run site -- [serve|deploy|deploy-prepared|rehearse-prepared|search on|search off]')
    // The live site must match a commit that others can find.
    if(deploy){
      const git=(...args)=>spawnSync('git',args,{encoding:'utf8'}).stdout.trim()
      if(git('status','--porcelain'))throw Error('Commit or remove local changes before a deploy')
      run('git',['fetch','--quiet','origin','main'])
      if(git('rev-parse','HEAD')!==git('rev-parse','origin/main'))throw Error('Deploy from the current main branch')
    }
    const out='.cache/site'
    if(!prepared){
      // The opening views read tiles from disk, so they must be this release.
      const model=process.env.TILTSHIFT_MODEL_PUBLISH==='1'
      run(process.execPath,['scripts/tiles.mjs','check',...model?['--models']:[]])
      await rm('dist',{recursive:true,force:true})
      // The Worker serves pack()'s final variants. Only library builds need
      // declarations and precompression of the intermediate files.
      run('npm',['run','--silent',model?'build:fast':'build'])
      await stage(out,model)
    }
    if(action==='serve'){
      const {server}=await import('./serve.mjs')
      const site=server({site:out}).listen(0,'127.0.0.1',()=>console.log('http://127.0.0.1:'+site.address().port+'/'))
    }
    if(deploy||rehearsal){
      const {prepareLedger,previousHead,recordLive}=await import('./authorship.mjs')
      const {phase}=await import('./release-progress.mjs')
      if(deploy)await phase('authors')
      const ledger=await prepareLedger(await previousHead())
      await writeFile(out+'/authorship-deployment.txt',ledger.release.id)
      if(deploy)await phase('activate')
      run('npx',['wrangler@4.176.0','deploy','--config','hosting/wrangler.jsonc',
        // Automation has a token instead of a person's login.
        ...rehearsal?['--dry-run','--outdir','.cache/worker-rehearsal']:process.env.CLOUDFLARE_API_TOKEN?[]:['--profile','tiltshift']])
      if(deploy){
        await phase('live')
        await recordLive(ledger)
      }
    }
  }catch(error){console.error(error.message);process.exitCode=1}
}
