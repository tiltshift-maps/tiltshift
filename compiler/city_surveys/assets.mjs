// Stage published meshes for the survey build without running model recipes.
// Regional files are verified against tiles.json. Standalone assets are read
// at the immutable example URLs recorded by this checkout's lot directory.
import {createHash} from 'node:crypto'
import {mkdir, readFile, writeFile} from 'node:fs/promises'
import {dirname, join} from 'node:path'
import {release, readPinned} from '../../scripts/tiles.mjs'

const [name, out] = process.argv.slice(2)
const slug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/
if (!slug.test(name || '') || !out) throw Error('Pass SURVEY and a fresh asset directory')
const json = async path => JSON.parse(await readFile(path, 'utf8'))
const config = await json(new URL('./'+name+'.json', import.meta.url))
const lots = (await json('site/ui/lots.json')).filter(({lot}) => config.lots.includes(lot.name.split(',')[0]))
const found = await release()
const catalog = JSON.parse(await readPinned(found, 'catalog.json'))
const inputs = [...config.regions.map(id => ({id})), ...lots.map(({tiles,lot}) => ({id:lot.id,tiles,lot}))]
if (new Set(inputs.map(i=>i.id)).size !== inputs.length) throw Error('Duplicate site')
await mkdir(out)

async function get(url) {
  for (let i=0;;i++) {
    try {
      const r = await fetch(url, {signal:AbortSignal.timeout(30000), redirect:'error'})
      if (!r.ok) throw Error(url+' HTTP '+r.status)
      return Buffer.from(await r.arrayBuffer())
    } catch (err) {
      if (i===3) throw err
      await new Promise(done=>setTimeout(done, 500*2**i))
    }
  }
}

const files = {}
async function stage({id,tiles,lot}) {
  if (!slug.test(id) || (lot && !/^https:\/\/tiles\.tiltshiftmaps\.com\/examples\/[a-f0-9]+\/$/.test(tiles)))
    throw Error('Unexpected asset root for '+id)
  async function save(file) {
    if (file!=='city.json' && !/^landmarks\/[a-z0-9-]+\.bkm$/.test(file)) throw Error('Unexpected file '+file)
    const path = id+'/'+file
    const data = lot ? await get(tiles+path) : await readPinned(found,path)
    const target = join(out,path)
    await mkdir(dirname(target),{recursive:true})
    await writeFile(target,data,{flag:'wx'})
    files[path] = createHash('sha256').update(data).digest('hex')
    return data
  }
  const city = JSON.parse(await save('city.json'))
  if (city.id!==id || (lot && (city.landmarks.length!==1 || city.landmarks[0].id!==lot.place.id)))
    throw Error('Model directory mismatch '+id)
  const models = new Set(city.landmarks.flatMap(m=>[m.file,m.overview].filter(Boolean)))
  for (const model of models) await save(model)
}

const queue = inputs.slice()
await Promise.all(Array.from({length:6},async()=>{while(queue.length)await stage(queue.shift())}))
const cities = catalog.cities.filter(c=>config.regions.includes(c.id))
if (cities.length!==config.regions.length) throw Error('Unknown source region')
const index = {survey:name, release:found.pin.id, root:found.base+found.pin.id+'/', cities, lots,
  files:Object.fromEntries(Object.keys(files).sort().map(k=>[k,files[k]]))}
await writeFile(join(out,'assets.json'),JSON.stringify(index))
console.log(name, lots.length, 'standalone models,', cities.length, 'regional packs')
