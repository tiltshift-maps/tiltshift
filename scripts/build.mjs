import {build} from 'esbuild';
import {driveGround} from './drive-ground.mjs';
import {cp,mkdir,readFile,rm,writeFile} from 'node:fs/promises';
import {gzipSync} from 'node:zlib';
import {windows} from './height-parts.mjs';
import {prepareDelivery} from './delivery.mjs';
import {mapNotices} from './notices.mjs';
import {checkInstalled} from './installed.mjs';
import {checkCities,worldCities} from '../site/ui/world-cities.js';

await checkInstalled();
checkCities(worldCities,JSON.parse(await readFile('tiles/catalog.json','utf8').catch(()=>'{"cities":[]}')).cities.map(c=>c.id));

const common={bundle:true,minify:true,legalComments:'none',target:['safari17','chrome114','firefox117']};
const reviewOnly=process.argv.includes('--model-review');
const out=reviewOnly?'.cache/model-review-site':'dist';
if(reviewOnly)await rm(out,{recursive:true,force:true});
await mkdir(out,{recursive:true});
const worker=await build({...common,entryPoints:['src/worker.ts'],write:false,format:'iife'});
const code=worker.outputFiles[0].text;
const notice=(await readFile('node_modules/earcut/LICENSE','utf8')).trim();
const banner={js:'/*! Earcut\n'+notice+'\n*/'};
await writeFile(out+'/worker.js',banner.js+'\n'+code);
// The worker fetches this after the first tiles. Zipped like the tiles, since
// many hosts don't compress WebAssembly.
for(const name of ['mesh','models'])
  await writeFile(out+'/'+name+'.bin',gzipSync(await readFile('wasm/'+name+'.wasm'),{level:9}));
// The WebGPU renderer is a file of its own. Only a map that uses it loads it.
const gpu={name:'gpu',setup:b=>b.onResolve({filter:/^\.{1,2}\/gpu$/},()=>({path:'./webgpu.js',external:true}))};
for(const [entry,file] of [['index','tiltshift'],['map','map'],['gpu/index','webgpu']])
  await build({...common,entryPoints:['src/'+entry+'.ts'],outfile:out+'/'+file+'.js',external:['maplibre-gl'],format:'esm',plugins:[gpu],
  define:{__WORKER__:JSON.stringify(code)},banner});
// A draggable city first and MapLibre later. The three parts share one
// renderer, so the second download holds only what the preview lacked.
await build({...common,entryPoints:['src/instant.ts'],outdir:out+'/instant',external:['maplibre-gl'],format:'esm',splitting:true,
  chunkNames:'[name]',plugins:[{name:'gpu',setup:b=>b.onResolve({filter:/^\.{1,2}\/gpu$/},()=>({path:'../webgpu.js',external:true}))}],
  define:{__WORKER__:JSON.stringify(code)},banner});
for(const file of ['mesh.bin','models.bin'])await cp(out+'/'+file,out+'/instant/'+file);
// The model cameras use the SDK above. Gallery checks can read the
// freshly generated license records directly from the working tree.
if(reviewOnly){
  await cp('site/render.html',out+'/render.html');
  await writeFile(out+'/maplibre-license.txt',await mapNotices());
  for(const ext of ['.mjs','-worker.mjs','-shared.mjs','.css']){
    const name='maplibre-gl'+ext;
    await cp('node_modules/maplibre-gl/dist/'+name,out+'/'+name);
  }
  await cp('vendor/maplibre-webgpu/bundle',out+'/maplibre-webgpu',{recursive:true});
  process.exit(0);
}
await cp('site','dist',{recursive:true});
// The landing page is the front page. The map is at /map.
// Its styles travel with it, so the first words need no second request.
const home=await readFile('site/home/index.html','utf8'),look=await readFile('site/home/home.css','utf8');
const link='<link rel="stylesheet" href="/home/home.css">';
if(!home.includes(link)||/<\/style/i.test(look))throw Error('Invalid landing page');
await writeFile('dist/index.html',home.replace(link,()=>'<style>'+look+'</style>'));
// The small route entry must work without a map library or a worker.
await build({...common,entryPoints:['src/route.ts'],outfile:'dist/route.js',format:'esm'});
// Only the demo includes the Fifth Avenue sample geography.
await writeFile('dist/drive-route.js',`export {RouteCamera,routeProjector} from './route.js';
export const ground=${JSON.stringify(await driveGround())};`);
// Deliver the first map in the HTML response. Both 3D imports stay lazy.
// esbuild escapes script-closing tags, including ones in survey labels.
const replay=await build({...common,entryPoints:['dist/replay.js'],write:false,format:'esm',
  external:['@tiltshift-maps/sdk','maplibre-gl'],supported:{'inline-script':true}});
const html=await readFile('site/navigation.html','utf8');
const tag='<script type="module" src="./replay.js"></script>';
if(!html.includes(tag))throw Error('Missing navigation entry');
await writeFile('dist/navigation.html',html.replace(tag,
  ()=>'<script type="module">'+replay.outputFiles[0].text+'</script>'));
for(const ext of ['.mjs','-worker.mjs','-shared.mjs','.css']){
  const file='maplibre-gl'+ext;
  await cp('node_modules/maplibre-gl/dist/'+file,'dist/'+file);
}
await writeFile('dist/maplibre-license.txt',await mapNotices());
// The downloadable examples carry their own code and notices. A file://
// document needs an absolute URL for the same tile release as this build.
const pin=JSON.parse(await readFile('tiles.json','utf8'));
const license=(await Promise.all(['LICENSE','NOTICE.md'].map(file=>readFile(file,'utf8')))).join('\n');
// Fill the code samples before fragment navigation. Inserting a long URL
// after layout would move the selected topic on narrow screens.
const release={tiles:new URL('p/'+pin.id+'/',pin.url).href};
await writeFile('dist/home/sdk/release.js','export const release='+JSON.stringify(release)+';\n');
await writeFile('dist/home/sdk/license.txt',license);
await cp('vendor/maplibre-webgpu/bundle','dist/maplibre-webgpu',{recursive:true});
await cp('vendor/maplibre-webgpu/README.md','dist/maplibre-webgpu/README.md');
// The WebGPU build bundles the same packages under the same license texts.
await writeFile('dist/maplibre-webgpu/LICENSE.txt',await mapNotices('vendor/maplibre-webgpu/LICENSE.txt'));
const explorer=await build({...common,entryPoints:['site/explore.js'],format:'iife',write:false,
  // A trial land cover server, such as a local hosting/cover.
  define:{__TERRAIN__:JSON.stringify(await windows()),__COVER__:JSON.stringify(process.env.TILTSHIFT_COVER||true)},external:['./instant/*','maplibre-gl'],supported:{'inline-script':true}});
const css=await readFile('site/explore.css','utf8');
const page=await readFile('site/map.html','utf8');
const sheet='<link rel="stylesheet" href="/explore.css">';
const open='<script type="module" src="explore.js"></script>';
if(!page.includes(sheet)||!page.includes(open)||/<\/style/i.test(css))throw Error('Invalid explorer entry');
await writeFile('dist/map.html',page.replace(sheet,()=>'<style>'+css+'</style>')
  .replace(open,()=>'<script>'+explorer.outputFiles[0].text+'</script>'));
// Each page picks its MapLibre build before the modules load. Inline, so
// that a slow link does not wait for one more file.
const host=await build({...common,entryPoints:['site/ui/host.js'],write:false,supported:{'inline-script':true}});
for(const name of ['map','navigation','speed','world']){
  const file='dist/'+name+'.html',html=await readFile(file,'utf8');
  const tag=/<script src="\.\/ui\/host\.js"( data-preload)?><\/script>/;
  if(!tag.test(html))throw Error('Missing host choice in '+name);
  await writeFile(file,html.replace(tag,(_,preload='')=>'<script'+preload+'>'+host.outputFiles[0].text+'</script>'));
}
await prepareDelivery();
const bytes=await readFile('dist/tiltshift.js');
console.log(`Tiltshift ${bytes.length} B · ${gzipSync(bytes).length} B gzip (TypeScript decoder included)`);
