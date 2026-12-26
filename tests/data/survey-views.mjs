// Render the same camera with the pinned map and with the candidate survey.
// Run node scripts/build.mjs --model-review first. No source models execute.
import {mkdir,readFile,writeFile} from 'node:fs/promises'
import {resolve} from 'node:path'
import {chromium} from 'playwright'
import {server} from '../../scripts/serve.mjs'

const [assets,pack,output] = process.argv.slice(2)
const baseline = JSON.parse(await readFile(resolve(assets,'assets.json')))
const catalog = JSON.parse(await readFile(resolve(pack,'catalog.json')))
const [city] = catalog.cities
const receipt = JSON.parse(await readFile(resolve(pack,city.id,'source.json')))
if (catalog.cities.length!==1 || !city.surveyContext || receipt.survey!==baseline.survey)
  throw Error('Expected the matching city survey')
const camera = process.env.VIEW ? JSON.parse(process.env.VIEW) : city.home
const service = server({tiles:resolve(pack),site:'.cache/model-review-site'})
await new Promise(done=>service.listen(0,'127.0.0.1',done))
const root = 'http://127.0.0.1:'+service.address().port
let browser
let firstCamera
try {
  browser = await chromium.launch({channel:process.env.CHANNEL || 'chrome',headless:true})
  await mkdir(output,{recursive:true})
  for (const version of ['before','after']) {
    const page = await browser.newPage({viewport:{width:960,height:640},deviceScaleFactor:1})
    const errors = [], models = new Set()
    page.on('pageerror',e=>errors.push(e.message))
    page.on('response',r=>{
      if (r.status()>=400) errors.push(r.url()+' '+r.status())
      if (r.ok() && r.url().endsWith('.bkm')) models.add(r.url().split('/').pop().replace(/(-small)?\.bkm$/,''))
    })
    await page.route(root+'/review',r=>r.fulfill({contentType:'text/html',body:`<!doctype html>
      <meta charset="utf-8"><script type="importmap">{"imports":{"maplibre-gl":"/maplibre-gl.mjs"}}</script>
      <link rel="stylesheet" href="/maplibre-gl.css"><style>html,body,#map{margin:0;width:100%;height:100%}</style>
      <div id="map"></div>`}))
    await page.goto(root+'/review')
    await page.evaluate(async ({baseline,catalog,camera,version})=>{
      const {createMap,lotRegion} = await import('/map.js')
      const survey = version==='after'
      const directory = survey ? catalog : {version:1,cities:[
        ...baseline.cities.map(c=>({...c,tiles:baseline.root})),
        ...baseline.lots.map(({lot,tiles})=>lotRegion(lot,tiles))
      ]}
      const {altitude,...view} = camera
      const map = await createMap({container:'map',catalog:directory,tiles:location.origin+'/tiles/',
        ...view,elevation:altitude,theme:'day',renderer:'webgl2',interactive:false,labels:false,
        attributionControl:false,landCover:false,fadeDuration:0,adaptivePitch:false,
        canvasContextAttributes:{antialias:true,preserveDrawingBuffer:true}})
      window.reviewErrors = []
      map.on('error',e=>window.reviewErrors.push(String(e.error)))
      // Settled frames can reuse a retained target (just one compositing
      // triangle). Require a real scene draw for each theme before accepting it.
      let peakTriangles = 0
      map.on('render',()=>{peakTriangles=Math.max(peakTriangles,map.tiltshift.getStats().triangles)})
      window.capture = async theme=>{
        peakTriangles=theme==='day'?map.tiltshift.getStats().triangles:0
        if (theme==='night') map.tiltshift.setTheme('night')
        const layer = map.tiltshift
        const deadline = performance.now()+60000
        let stable=0
        while (performance.now()<deadline) {
          await new Promise(done=>setTimeout(done,120))
          const stats = layer.getStats()
          if (stats.errors || window.reviewErrors.length) throw Error(JSON.stringify([stats,window.reviewErrors]))
          if (!map.getSource('bk-planet') || !map.getGlobalState()['bk-streets'] || !map.areTilesLoaded() || !map.loaded() || stats.pending || stats.refining) {
            stable=0
            continue
          }
          if (++stable>=5) {
            const final = await Promise.race([layer.whenIdle(),new Promise((_,reject)=>
              setTimeout(()=>reject(Error('SDK idle timeout')),12000))])
            if (final.errors || final.pending || final.refining || !map.loaded()) continue
            if (survey && (final.city!==catalog.cities[0].id || !final.groundTiles ||
                !final.tileBytes || !final.activeTiles || peakTriangles<=1))
              throw Error('Survey missing '+JSON.stringify(final))
            return {camera:{center:map.getCenter().toArray(),zoom:map.getZoom(),pitch:map.getPitch(),
              bearing:map.getBearing()},stats:final,peakTriangles}
          }
        }
        throw Error('Incomplete render '+JSON.stringify(layer.getStats()))
      }
    },{baseline,catalog,camera,version})
    for (const theme of ['day','night']) {
      const result = await page.evaluate(theme=>window.capture(theme),theme)
      if (errors.length) throw Error(errors.join('\n'))
      firstCamera ??= result.camera
      if (JSON.stringify(firstCamera)!==JSON.stringify(result.camera)) throw Error('Camera changed between views')
      const path = resolve(output,version+'-'+theme)
      await page.screenshot({path:path+'.jpg',type:'jpeg',quality:94})
      await writeFile(path+'.json',JSON.stringify({...result,models:[...models]},null,2))
      console.log(city.id,version,theme,result.peakTriangles,models.size)
    }
    await page.close()
  }
} finally {
  await browser?.close()
  service.close()
  service.closeAllConnections()
}
