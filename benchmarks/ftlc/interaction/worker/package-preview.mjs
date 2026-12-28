import {readFileSync,writeFileSync,mkdirSync,mkdtempSync,readdirSync,renameSync} from 'node:fs';
import {dirname} from 'node:path';
import {withSettling} from '../explorer.mjs';

const root='benchmarks/ftlc/interaction/worker';
const trial='.cache/ftlc-interaction';
const pin=JSON.parse(readFileSync('tiles.json'));
const base=new URL('p/'+pin.id+'/',pin.url).href;
const stage='.cache/auth';
mkdirSync(stage,{recursive:true});
const output=mkdtempSync(stage+'/assets-');
function put(name,content){
  const file=output+'/'+name;
  mkdirSync(dirname(file),{recursive:true});
  writeFileSync(file,content);
}
function asset(dir,name,destination=name){
  const data=readFileSync(dir+'/'+name);
  if(!/\.(m?js|html)$/.test(name))return put(destination,data);
  let source=data.toString();
  if(destination==='map.html')source=page;
  if(destination==='ftlc/instant/map.js'){
    const overlay='overlay=document.createElement("canvas")';
    if(!source.includes(overlay)||!source.includes('"maplibre-gl"'))throw Error('Unexpected SDK worker bindings');
    source=source.replace(overlay,'overlay=globalThis.labelSurface??document.createElement("canvas")')
      .replaceAll('"maplibre-gl"','"../maplibre-webgpu/maplibre-gl.mjs"');
  }
  if(destination==='ftlc/worker/host.mjs')source=source.replace("'../maplibre-webgpu/maplibre-gl.mjs'","'maplibre-gl'");
  put(destination,source.replace(/(["'`])\/tiles\//g,(_,quote)=>quote+base));
}
process.env.FTLC_WORKER='1';
const page=(await withSettling(readFileSync('dist/map.html','utf8'))).replace('./worker/host.mjs','./ftlc/worker/host.mjs');
if(!page.includes('./ftlc/worker/host.mjs'))throw Error('Worker entry missing');
for(const name of readdirSync('dist',{recursive:true})){
  if(/^(home|types)\/|^index.html$/.test(name)||!/[.](m?js|css|html|txt|json|webmanifest|png|svg|ico|bin|bkh|wasm)$/.test(name))continue;
  asset('dist',name);
}
for(const name of ['trial.js','webgpu.js','instant/instant.js','instant/chunk.js','instant/map.js',
  'maplibre-webgpu/maplibre-gl.mjs','maplibre-webgpu/engine.mjs','maplibre-webgpu/maplibre-gl-shared.mjs',
  'maplibre-webgpu/maplibre-gl-worker.mjs','worker/pacing.wasm'])asset(trial,name,'ftlc/'+name);
for(const name of ['instant/mesh.bin','instant/models.bin','mesh.bin','models.bin'])asset('dist',name,'ftlc/'+name);
for(const name of ['host','renderer','surface','measure','pacing'])asset(root,name+'.mjs','ftlc/worker/'+name+'.mjs');
put('index.html',readFileSync(root+'/compare.html'));
put('_headers','/*\n  X-Robots-Tag: noindex, nofollow\n  Cache-Control: no-store\n');
writeFileSync(stage+'/preview-worker.mjs',readFileSync(root+'/preview-worker.mjs'));
const config={main:'preview-worker.mjs',name:'tiltshift-motion-review-462',compatibility_date:'2026-01-01',workers_dev:true,preview_urls:false,
  assets:{directory:'./'+output.split('/').pop(),not_found_handling:'none'}};
writeFileSync(stage+'/next.json',JSON.stringify(config,null,2));
renameSync(stage+'/next.json',stage+'/wrangler.jsonc');
console.log(output,base);
