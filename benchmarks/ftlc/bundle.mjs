import {build} from 'esbuild';
import {readFileSync, mkdirSync, writeFileSync} from 'node:fs';

const common = {bundle:true, minify:true, legalComments:'none', target:['safari17','chrome114','firefox117']};
const notice = readFileSync('../../node_modules/earcut/LICENSE','utf8');
const banner = {js:'/*! Earcut\n'+notice+'\n*/'};
const worker = await build({...common, entryPoints:['src/worker.ts'], write:false, format:'iife'});
const entry = name => ({contents:readFileSync(name,'utf8'), resolveDir:process.cwd(), sourcefile:name});
await build({...common, banner, stdin:entry('instant.mjs'), outdir:'site/instant', external:['maplibre-gl'],
  format:'esm', splitting:true, chunkNames:'[name]', entryNames:'instant',
  plugins:[{name:'gpu',setup:b=>b.onResolve({filter:/^\.{1,2}\/gpu$/},()=>({path:'../webgpu.js', external:true}))}],
  define:{__WORKER__:JSON.stringify(worker.outputFiles[0].text)}});
await build({...common, banner, stdin:entry('gpu.mjs'), outfile:'site/webgpu.js', format:'esm', external:['maplibre-gl']});
mkdirSync('site/maplibre-webgpu',{recursive:true});
const bytes = {};
for (const name of ['frame-opt','passes','upload','culling','encoder','draw','life','mesh','tiles','labels','city',...(process.env.FTLC_PAINT==='1'?['painting']:[])]) {
  bytes[name] = readFileSync('native/'+name+'.wasm').toString('base64');
}
writeFileSync('site/trial.js', '(()=>{const bytes='+JSON.stringify(bytes)+';\n'+readFileSync('bootstrap.js','utf8')+'\n})();');
