import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {server} from '../../scripts/serve.mjs';

export async function preview(original=false) {
  const host = server();
  if (!original) {
    const root = process.env.FTLC_INTERACTION === '1' ? '.cache/ftlc-interaction/' : '.cache/ftlc-preview/';
    const files = new Map();
    for (const name of ['trial.js','webgpu.js','instant/instant.js','instant/chunk.js','instant/map.js',
      'maplibre-webgpu/maplibre-gl.mjs','maplibre-webgpu/engine.mjs',
      'maplibre-webgpu/maplibre-gl-shared.mjs','maplibre-webgpu/maplibre-gl-worker.mjs']) {
      files.set('/'+name,readFileSync(root+name));
    }
    const worker=process.env.FTLC_WORKER==='1';
    if(worker){
      const directory='benchmarks/ftlc/interaction/worker/';
      for(const name of ['host','renderer','surface','measure','pacing']){
        files.set('/worker/'+name+'.mjs',readFileSync(directory+name+'.mjs'));
      }
      files.set('/worker/pacing.wasm',readFileSync(root+'worker/pacing.wasm'));
      if(process.env.FTLC_MATCHER==='1'){
        files.set('/worker/matcher/matcher.mjs',readFileSync(directory+'matcher/matcher.mjs'));
        files.set('/worker/matcher/match.wasm',readFileSync(root+'worker/match.wasm'));
      }
      const sdk=files.get('/instant/map.js').toString();
      const overlay='overlay=document.createElement("canvas")';
      if(!sdk.includes(overlay)||!sdk.includes('"maplibre-gl"'))throw Error('Unexpected SDK worker bindings');
      files.set('/instant/map.js',sdk.replace(overlay,'overlay=globalThis.labelSurface??document.createElement("canvas")')
        .replaceAll('"maplibre-gl"','"../maplibre-webgpu/maplibre-gl.mjs"'));
    }
    let page = readFileSync('dist/map.html','utf8');
    if (worker || process.env.FTLC_SETTLE === '1') {
      page = await (await import('./interaction/explorer.mjs')).withSettling(page);
    }
    const html = page.replace('<script>', '<script src="/trial.js"></script><script>');
    const [app] = host.listeners('request');
    host.removeAllListeners('request');
    host.on('request',(req,res)=>{
      const path = new URL(req.url,'http://localhost').pathname;
      const map = path==='/map'||path==='/map.html';
      if (!map&&!files.has(path)) return app.call(host,req,res);
      res.writeHead(200,{'content-type':map?'text/html; charset=utf-8':path.endsWith('.wasm')?'application/wasm':'text/javascript; charset=utf-8','cache-control':'no-store'});
      res.end(map?html:files.get(path));
    });
  }
  await new Promise((resolve,reject)=>host.once('error',reject).listen(0,'127.0.0.1',resolve));
  return {
    url:'http://127.0.0.1:'+host.address().port+'/map?theme=night&view=-73.9855,40.758,17,45,25,0',
    close(){host.close();host.closeAllConnections();}
  };
}
if (process.argv[1]===fileURLToPath(import.meta.url)) console.log((await preview()).url);
