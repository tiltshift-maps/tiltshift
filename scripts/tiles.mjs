#!/usr/bin/env node
// Built tiles live outside Git. tiles.json names the exact release that this
// commit needs, and every file is checked against its published hash.
//   npm run tiles                  download what is missing or different
//   npm run tiles -- check         compare the local folder with the release
//   npm run tiles -- publish       upload what changed as a new release
//   npm run tiles -- publish --dry-run
import {homedir} from 'node:os'
import {promisify} from 'node:util'
import {execFile,spawnSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {existsSync} from 'node:fs'
import {glob,mkdir,readFile,rename,stat,writeFile} from 'node:fs/promises'
import {dirname,extname,join,resolve,sep} from 'node:path'
import {fileURLToPath} from 'node:url'
import {FORMAT,MODELS,modeled,pack,tiled} from './pack.mjs'
import {copy,put,ready} from './r2.mjs'

const root=resolve(process.env.TILTSHIFT_OUT||'tiles'),lock='tiles.json'
const sha=data=>createHash('sha256').update(data).digest('hex')
const types={'.json':'application/json','.geojson':'application/geo+json','.webp':'image/webp'}

async function pool(items,n,work){
  const queue=[...items]
  await Promise.all(Array.from({length:n},async()=>{while(queue.length)await work(queue.shift())}))
}
/** Every file in the folder with its hash and size, in a fixed order. */
async function nodeInventory(){
  const names=[],out={}
  for await(const file of glob('**/*',{cwd:root}))
    if(!file.split(/[\\/]/).some(p=>p.startsWith('.'))&&(await stat(join(root,file))).isFile())names.push(file.replaceAll('\\','/'))
  names.sort()
  const found=new Map()
  await pool(names,32,async name=>{const data=await readFile(join(root,name));found.set(name,[sha(data),data.length])})
  for(const name of names)out[name]=found.get(name)
  return out
}
// TILTSHIFT_TILE_SCAN=node forces the portable path, rust makes native failures fatal.
// Compile once per source revision outside the tile tree. Only the scanner
// is cached. Every invocation still reads and hashes every visible file.
const execute=promisify(execFile)
async function nativeInventory(){
  const source=fileURLToPath(new URL('./tile-scan.rs',import.meta.url))
  const cache=join(process.env.RUNNER_TEMP||join(homedir(),'.cache'),'tiltshift-tools')
  const binary=join(cache,'scan-'+process.platform+'-'+process.arch+'-'+sha(await readFile(source)))
  const options={encoding:'utf8',maxBuffer:64*1024*1024}
  if(!existsSync(binary)){
    await mkdir(cache,{recursive:true,mode:0o700})
    const start=performance.now(),temp=binary+'.'+process.pid
    await execute('rustc',['--edition=2021','-C','opt-level=2',source,'-o',temp],options)
    await rename(temp,binary)
    if(process.env.GITHUB_ACTIONS)console.log('Compiled tile scanner in '+Math.round(performance.now()-start)+' ms')
  }
  const {stdout}=await execute(binary,[root],options)
  const fields=stdout.split('\0')
  if(fields.pop()!==''||fields.length%3)throw Error('Truncated tile inventory')
  const rows=new Map()
  for(let i=0;i<fields.length;i+=3){
    const name=fields[i],hash=fields[i+1],size=Number(fields[i+2])
    if(!name||!name.split('/').every(part=>part&&!part.startsWith('.'))||rows.has(name)||
      !/^[0-9a-f]{64}$/.test(hash)||!Number.isSafeInteger(size)||size<0)throw Error('Invalid tile inventory')
    rows.set(name,[hash,size])
  }
  return Object.fromEntries([...rows.keys()].sort().map(name=>[name,rows.get(name)]))
}

export async function local(mode=process.env.TILTSHIFT_TILE_SCAN){
  const start=performance.now()
  if(mode!=='node'&&['darwin','linux'].includes(process.platform)&&existsSync(root)){
    try{
      const files=await nativeInventory()
      if(process.env.GITHUB_ACTIONS||mode==='rust')
        console.log('Rust computed '+Object.keys(files).length+' file hashes in '+Math.round(performance.now()-start)+' ms')
      return files
    }catch(error){
      if(mode==='rust')throw error
      console.warn('Using Node for the full tile scan: '+error.message.split('\n')[0])
    }
  }
  return nodeInventory()
}
async function fetched(url){
  for(let tries=1;;tries++){
    try{
      const response=await fetch(url,{signal:AbortSignal.timeout(60000)})
      if(response.ok)return Buffer.from(await response.arrayBuffer())
      if(response.status===404||tries===4)throw Object.assign(Error(url+' returned HTTP '+response.status),{final:true,status:response.status})
    }catch(error){if(error.final||tries===4)throw error}
    await new Promise(done=>setTimeout(done,500*2**tries))
  }
}
/** The published list for this commit, checked against the hash in Git. A
 * file is [hash, bytes, folder], and folder 0 is the usual one. */
export async function release(pin){
  pin??=JSON.parse(await readFile(lock,'utf8'))
  const base=(process.env.TILTSHIFT_TILES_URL||pin.url).replace(/\/?$/,'/')+'p/'
  const data=await fetched(base+pin.id+'.json')
  if(sha(data)!==pin.index)throw Error('The published file list does not match '+lock)
  const list=parse(data,pin.id)
  for(const name of Object.keys(list.files))
    if(!resolve(root,name).startsWith(root+sep))throw Error('Unsafe path '+name)
  return {pin,...list,base}
}
// The first release was a plain list, with every file in its own folder. Later
// ones write their own folder as null, since the hash of the list names it.
export function parse(data,id){
  const doc=JSON.parse(data)
  return doc.version===2?{files:doc.files,folders:doc.folders.map(f=>f??id),packed:doc.packed,models:doc.models}:{files:doc,folders:[id]}
}
export const placed=({files,folders},name)=>folders[files[name][2]??0]+'/'+name
// The map reads these before or without a city.json, so every release has them.
export const front=name=>!/^[a-z0-9-]+\/(\d+|paint|landmarks)\//.test(name)
/** What the map needs to find the shared files of one city. The addresses are
 * relative, so that a mirror of the whole bucket works too. */
export function store({files,folders,packed,models},id,city){
  const names=Object.keys(files).filter(n=>n.startsWith(city+'/')&&!front(n)),count=new Map()
  for(const n of names){const f=folders[files[n][2]??0];count.set(f,(count.get(f)??0)+1)}
  const order=[...count.keys()].sort((a,b)=>count.get(b)-count.get(a)||(a<b?-1:1))
  if(!order.length||!packed&&!models&&order.length===1&&order[0]===id)return
  const other={}
  for(const n of names){const i=order.indexOf(folders[files[n][2]??0]);if(i)other[n.slice(city.length+1)]=i}
  const copies=(top,format)=>({format,folders:order.map(f=>`../../../${top}/${format}/${f}/${city}/`)})
  return {folders:order.map(f=>f===id?'./':`../../${f}/${city}/`),...order.length>1?{files:other}:{},
    ...packed?{packed:copies('k',packed)}:{},...models?{models:copies('l',models)}:{}}
}
// Added as text at the start, so a download can take out exactly this again.
const prefix=(list,id,name)=>{
  const found=/^([a-z0-9-]+)\/city\.json$/.exec(name),data=found&&store(list,id,found[1])
  return data?`{"store":${JSON.stringify(data)},`:''
}
export function samePrefix(old,list,id,name){
  return prefix(old,old.pin.id,name)===prefix(list,id,name)
}
const wrap=(data,head)=>head?Buffer.concat([Buffer.from(head),data.subarray(1)]):data
const unwrap=(data,head)=>head&&data.subarray(0,Buffer.byteLength(head)).equals(Buffer.from(head))?
  Buffer.concat([Buffer.from('{'),data.subarray(Buffer.byteLength(head))]):data

/** A file the way its release serves it. */
export const served=({pin,...list},name,data)=>wrap(data,prefix(list,pin.id,name))

const compare=(want,have)=>({
  need:Object.keys(want).filter(n=>have[n]?.[0]!==want[n][0]),
  extra:Object.keys(have).filter(n=>!want[n])})

// Survey blocks are immutable across a model-only release. The site needs
// five blocks for its driving example, plus the opening block of each city.
const driveTiles=new Set(['0/0_0','2/-1_-1','2/0_-1','2/-1_0','2/0_0'].map(s=>'new-york/'+s+'.bkt'))
export const modelInput=name=>!tiled(name)||driveTiles.has(name)
export async function readPinned(found,name){
  if(!Object.hasOwn(found.files,name))throw Error('Missing pinned tile '+name)
  const data=unwrap(await fetched(found.base+placed(found,name)),prefix(found,found.pin.id,name))
  if(sha(data)!==found.files[name][0])throw Error('Wrong contents for '+name)
  return data
}
async function differences(mode){
  const [found,have]=await Promise.all([release(),local()])
  const {files}=found
  const required=mode==='--models'?Object.fromEntries(Object.entries(files).filter(([n])=>modelInput(n)||Object.hasOwn(have,n))):files
  return {...found,...compare(required,have)}
}
// A busy runner can get an isolated denial amid thousands of successful
// public reads. Retry only those files once after the parallel downloads.
// Never change hosts, credentials or the pinned digest on a retry.
export async function pullFiles(names,limit,download){
  const deferred=[]
  await pool([...names],limit,async name=>{
    try{await download(name)}catch(error){
      if(error.status!==403||deferred.length>=3)throw error
      deferred.push(name)
    }
  })
  for(const name of deferred){
    console.warn('Retrying a public tile after HTTP 403: '+name)
    await download(name)
  }
}
async function pull(mode){
  const {need,extra,...found}=await differences(mode),{pin,files}=found
  const bytes=need.reduce((sum,n)=>sum+files[n][1],0)
  console.log(`Tiles ${pin.id} · ${need.length} of ${Object.keys(files).length} files to download · ${(bytes/1e6).toFixed(1)} MB`)
  let done=0
  await pullFiles(need,process.env.GITHUB_ACTIONS?12:48,async name=>{
    const data=await readPinned(found,name)
    const file=join(root,name),part=file+'.'+process.pid+'.part'
    await mkdir(dirname(file),{recursive:true})
    await writeFile(part,data)
    await rename(part,file)
    if(++done%5000===0)console.log(done+' files')
  })
  // Local work may be here on purpose, so leave it and say so.
  if(extra.length)console.log(`${extra.length} local files are not in this release, such as ${extra[0]}. Left in place.`)
  console.log('Tiles are ready')
}
async function check(mode){
  const {pin,need,extra}=await differences(mode)
  if(need.length||extra.length)throw Error(`${need.length} missing or changed and ${extra.length} extra files compared with ${pin.id}`)
  console.log('Tiles match '+pin.id)
}
/** Publish only what changed since the pinned release. The new folder has the
 * changed files and a small front, and leads to older folders for the rest.
 * A smaller copy of each tile goes to k/FORMAT/ and of each landmark model to
 * l/MODELS/, under the folder of the original. Those of older folders are
 * there already, except once per format. */
async function publish(...flags){
  const dry=flags.includes('--dry-run'),force=flags.includes('--allow-removals')
  const sparse=flags.includes('--models'),old=existsSync(lock)?await release():undefined
  if(sparse&&old?.packed!==FORMAT)throw Error('Changing tile formats needs a full tile release')
  if(flags.some(f=>!['--dry-run','--allow-removals','--models'].includes(f)))throw Error('Use publish [--dry-run] [--allow-removals]')
  // Nothing without a complete source record may reach the public address.
  if(existsSync('compiler/object_cli.py')){
    const env={...process.env}
    if(sparse){
      await mkdir('.cache',{recursive:true})
      env.TILTSHIFT_SURVEY_INDEX=resolve('.cache/release-survey.json')
      await writeFile(env.TILTSHIFT_SURVEY_INDEX,JSON.stringify(old.files))
    }
    const {status}=spawnSync(process.execPath,['scripts/model.mjs','sources','--release'],{stdio:'inherit',env})
    if(status)throw Error('The source check failed. Nothing was uploaded')
  }
  const have=await local()
  if(sparse){
    for(const [name,record] of Object.entries(old.files)){
      if(!tiled(name))continue
      if(have[name]&&have[name][0]!==record[0])throw Error('Model release changed survey tile '+name)
      have[name]=record.slice(0,2)
    }
    if(Object.keys(have).some(name=>tiled(name)&&!old.files[name]))throw Error('Model release added a survey tile')
  }
  const names=Object.keys(have).sort()
  if(!have['catalog.json'])throw Error('No catalog.json in '+root)
  const removed=old?Object.keys(old.files).filter(n=>!have[n]):[]
  if(removed.length&&!force)
    throw Error(`${removed.length} files of ${old.pin.id} are missing here, such as ${removed[0]}. Run npm run tiles first, or add --allow-removals`)
  const changed=names.filter(n=>old?.files[n]?.[0]!==have[n][0])
  if(old&&!changed.length&&!removed.length&&old.packed===FORMAT&&old.models===MODELS){console.log('Nothing changed since '+old.pin.id);return}
  const used=new Map()
  const where=name=>front(name)||old?.files[name]?.[0]!==have[name][0]?null:old.folders[old.files[name][2]??0]
  for(const n of names)used.set(where(n),(used.get(where(n))??0)+1)
  const folders=[...used.keys()].sort((a,b)=>used.get(b)-used.get(a)||(String(a)<String(b)?-1:1))
  const files=Object.fromEntries(names.map(n=>{const i=folders.indexOf(where(n));return [n,i?[...have[n],i]:have[n]]}))
  const index=JSON.stringify({version:2,folders,files,packed:FORMAT,models:MODELS}),id=sha(index).slice(0,16),list=parse(index,id)
  // Prepare the folder first. Then a failed upload can simply run again.
  const stage=resolve('.cache/release',id),own=names.filter(n=>where(n)===null)
  // The pinned hash excludes the city storage prefix. Only server-copy a
  // manifest if its relative addresses are also identical in this release.
  const changedSet=new Set(changed)
  const same=own.filter(n=>old&&!changedSet.has(n)&&samePrefix(old,list,id,n))
  const copies=new Set(same),send=own.filter(n=>!copies.has(n))
  await pool(own,32,async n=>{
    const file=join(stage,n)
    await mkdir(dirname(file),{recursive:true})
    await writeFile(file,wrap(await readFile(join(root,n)),prefix(list,id,n)))
  })
  await writeFile(stage+'.json',index)
  const fresh=(kind,format,known)=>names.filter(n=>kind(n)&&(where(n)===null||known!==format))
  const kinds={tiles:fresh(tiled,FORMAT,old?.packed),models:fresh(modeled,MODELS,old?.models)}
  const small=Object.values(kinds).flat()
  const spot=n=>`${modeled(n)?'l/'+MODELS:'k/'+FORMAT}/${where(n)??id}/${n}`,staged=n=>resolve('.cache/release',spot(n))
  const saved={}
  for(const kind in kinds)saved[kind]=await pack(kinds[kind],n=>readFile(join(root,n)),async(n,data)=>{
    await mkdir(dirname(staged(n)),{recursive:true})
    await writeFile(staged(n),data)
  })
  const size=(await Promise.all(send.map(n=>stat(join(stage,n))))).reduce((sum,s)=>sum+s.size,0)
  console.log(`Release ${id} · ${names.length} files · ${changed.length} changed · ${send.length} to upload · ${(size/1e6).toFixed(2)} MB`)
  for(const n of changed.slice(0,12))console.log('  '+n)
  if(changed.length>12)console.log(`  and ${changed.length-12} more`)
  for(const [kind,{files,before,after,kept,odd}] of Object.entries(saved)){
    if(files)console.log(`Packed ${files} ${kind} · ${(before/1e6).toFixed(2)} to ${(after/1e6).toFixed(2)} MB · ${kept} stay as they are`)
    if(odd.length)console.log(`Could not pack ${odd.length} ${kind}, such as ${odd[0]}. They stay gzip, but look at why`)
  }
  const pin=JSON.stringify({version:1,id,index:sha(index),files:names.length,
    bytes:names.reduce((sum,n)=>sum+have[n][1],0),url:old?.pin.url??'https://tiles.tiltshiftmaps.com/'},null,2)+'\n'
  if(dry){console.log('Prepared in '+stage+'. Nothing was uploaded');return}
  await ready()
  const to='p/'+id
  await pool(same,24,n=>copy(`p/${old.pin.id}/${n}`,to+'/'+n))
  await pool(send,24,async n=>put(to+'/'+n,await readFile(join(stage,n)),kind(n),forever))
  await pool(small,48,async n=>put(spot(n),await readFile(staged(n)),kind(n),forever))
  // Read it all back as a visitor would. The list goes last and marks a
  // complete release, and tiles.json never names an incomplete one.
  const base=(process.env.TILTSHIFT_TILES_URL||JSON.parse(pin).url).replace(/\/?$/,'/')+'p/'
  await pool(own,24,async n=>{
    if(!(await fetched(base+id+'/'+n)).equals(await readFile(join(stage,n))))throw Error('The public copy differs for '+n)
  })
  const top=base.replace(/p\/$/,'')
  await pool(small,48,async n=>{
    if(!(await fetched(top+spot(n))).equals(await readFile(staged(n))))throw Error('The public packed copy differs for '+n)
  })
  await put(to+'.json',index,'application/json',forever)
  if(sha(await fetched(base+id+'.json'))!==sha(index))throw Error('The public file list differs')
  await writeFile(lock,pin)
  console.log(`Published and verified ${base}${id}/\nCommit ${lock} with the model. The site shows it after the next deploy`)
}
const kind=name=>types[extname(name)]??'application/octet-stream'
const forever='public, max-age=31536000, immutable'
if(import.meta.main??process.argv[1]===fileURLToPath(import.meta.url)){
  const [command='pull',...args]=process.argv.slice(2),run={pull,check,publish}[command]
  try{
    if(!run)throw Error('Use pull, check or publish [--dry-run]')
    await run(...args)
  }catch(error){console.error(error.message);process.exitCode=1}
}
