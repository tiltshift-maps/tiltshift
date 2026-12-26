// Run after npm run build. Test the actual packed distribution, with no
// registry access and no resolution back to the working copy of Tiltshift.
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {cp,mkdir,mkdtemp,readFile,rm,symlink,writeFile} from 'node:fs/promises'
import {resolve} from 'node:path'
import {build} from 'esbuild'
import {server} from '../../scripts/serve.mjs'
import {examples,initial,snippet} from '../../site/home/sdk/examples.js'
import {session,watch} from '../engine.mjs'

await mkdir('.cache',{recursive:true})
const dir=await mkdtemp(resolve('.cache/sdk-app-'))
const app=dir+'/app',site=server({site:dir})
const read=file=>readFile(file,'utf8')
const programs=Object.keys(examples)
try{
  const pack=execFileSync('npm',['pack','--ignore-scripts','--silent','--pack-destination',dir],{encoding:'utf8'}).trim()
  await writeFile(dir+'/package.json','{"private":true,"type":"module"}')
  execFileSync('npm',['install','--offline','--legacy-peer-deps','--ignore-scripts','--no-package-lock','--no-fund','--no-audit','./'+pack],{cwd:dir})
  await symlink(resolve('node_modules/maplibre-gl'),dir+'/node_modules/maplibre-gl','junction')
  await cp('tests/host/consumer.ts',dir+'/types.ts')
  execFileSync(process.execPath,[resolve('node_modules/typescript/bin/tsc'),'--ignoreConfig','--target','es2022',
    '--module','preserve','--noEmit','--strict','types.ts'],{cwd:dir,stdio:'inherit'})

  // Check the plain HTML instructions verbatim, including the import map.
  const guide=await read('docs/host/web-sdk.md')
  const html=guide.split('```html\n').find(block=>block.startsWith('<!doctype html>')).split('```')[0]
  await writeFile(dir+'/index.html',html)
  const {release:{tiles}}=await import('../../dist/home/sdk/release.js')

  // Add Tiltshift to a map that already owns its style, using the guide.
  const attached=guide.split('```js\n').find(block=>block.includes('new TiltshiftLayer(')).split('```')[0]
  const existing=[
    "import { Map } from 'maplibre-gl'",
    "import 'maplibre-gl/dist/maplibre-gl.css'",
    "const map = new Map({ container: 'map', attributionControl: false, style: {version: 8, sources: {}, layers: []} })",
    attached,
    'window.city=city'
  ].join('\n')
  // Use the same full JS as the landing page. Bundle from the npm package.
  await mkdir(app)
  const ids=[...programs,'existing','plane']
  for(const id of ids){
    const js=id==='existing'?existing:id==='plane'?snippet('model',{...initial(),model:'plane'},'day',tiles,'js'):
      snippet(id,initial(),'day',tiles,'js')
    await writeFile(dir+'/'+id+'.js',js+'\nwindow.app=map\n')
    await writeFile(app+'/'+id+'.html','<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="./'+id+
      '.css"><div id="map" style="height:480px"></div><script type="module" src="./'+id+'.js"></script>')
  }
  const {metafile}=await build({absWorkingDir:dir,entryPoints:ids.map(id=>id+'.js'),bundle:true,splitting:true,
    minify:true,metafile:true,target:'es2022',platform:'browser',format:'esm',outdir:app})
  assert.ok(metafile.inputs['node_modules/@tiltshift-maps/sdk/dist/map.js'])
  for(const name of ['maplibre-gl-worker.mjs','maplibre-gl-shared.mjs'])
    await cp(dir+'/node_modules/maplibre-gl/dist/'+name,app+'/'+name)
  for(const name of ['mesh.bin','models.bin'])
    await cp(dir+'/node_modules/@tiltshift-maps/sdk/dist/'+name,app+'/'+name)

  await new Promise(done=>site.listen(0,'127.0.0.1',done))
  const root='http://127.0.0.1:'+site.address().port
  await session(async(browser,origin,family)=>{
    const page=await browser.newPage({viewport:{width:980,height:510},reducedMotion:'reduce'})
    const errors=watch(page)
    await page.route(tiles+'**',async route=>{
      const path=route.request().url().slice(tiles.length)
      const response=await page.request.get(origin+'/tiles/'+path)
      await route.fulfill({response,headers:{...response.headers(),'access-control-allow-origin':'*'}})
    })
    await page.goto(root+'/')
    await page.getByRole('group',{name:'Flatiron Building'}).waitFor()
    assert.equal(await page.locator('.maplibregl-ctrl-attrib a',{hasText:'Map data credits'}).count(),1)
    assert.deepEqual(errors,[])
    for(const id of ids){
      await page.goto(root+'/app/'+id+'.html')
      await page.waitForFunction(()=>window.app)
      const stats=await page.evaluate(async()=>{
        const result=await (window.city??app.tiltshift).whenIdle()
        if(!app.loaded())await app.once('idle')
        return result
      })
      assert.ok(stats.activeTiles>0&&!stats.errors,id)
      assert.equal(await page.locator('.maplibregl-ctrl-attrib a',{hasText:'Map data credits'}).count(),1,id)
      if(id==='existing'){
        await page.evaluate(()=>{city.popover('flatiron')})
        await page.getByRole('group',{name:'Flatiron Building'}).waitFor()
        await page.evaluate(()=>{app.removeLayer(city.id)})
        assert.equal(await page.locator('.tiltshift-popover').count(),0)
      }
      assert.deepEqual(errors,[],id)
    }
    console.log(family,pack,'types, HTML, existing host, custom mesh and',programs.length,'bundled examples passed')
  })
}finally{
  site.close();site.closeAllConnections()
  await rm(dir,{recursive:true,force:true})
}
