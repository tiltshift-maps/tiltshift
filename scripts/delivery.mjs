import {hash} from 'node:crypto';
import {glob,mkdir,readFile,rename,stat,writeFile} from 'node:fs/promises';
import {availableParallelism} from 'node:os';
import {join,resolve} from 'node:path';
import {promisify} from 'node:util';
import {brotliCompress,brotliDecompress,constants} from 'node:zlib';

const compress=promisify(brotliCompress),decompress=promisify(brotliDecompress);
const minimum=4096,maximum=2*1024*1024;
const fits=n=>n>=minimum&&n<=maximum;
const cache=resolve('.cache/http');
const filename=bytes=>hash('sha256',bytes)+'.br';
const variant=bytes=>join(cache,filename(bytes));
const active=new Map();

// zlib runs on the libuv pool. Distinct files can compress concurrently.
async function processFiles(files,work){
  const paths=[];
  for await(const file of files)paths.push(file);
  const next=paths.values();
  const width=Math.max(4,availableParallelism());
  await Promise.all(Array.from({length:width},async()=>{for(const path of next)await work(path)}));
}

// Only text on the way to a map. The binary city packs and decoder already
// have their own compression. Never put a second copy in the npm package.
export async function prepareDelivery(){
  await mkdir(cache,{recursive:true});
  await processFiles(glob(['dist/**/*.{js,mjs,css,html}','tiles/catalog.json','tiles/*/city.json','tiles/earth.geojson']),async file=>{
    if(!fits((await stat(file)).size))return;
    await smaller(await readFile(file));
  });
}
/** The strongest Brotli, which takes a while, so keep each result. */
async function smaller(source){
  const name=variant(source);
  if(!active.has(name))active.set(name,encode(source,name).finally(()=>active.delete(name)));
  return active.get(name);
}
async function encode(source,name){
  const known=await readFile(name).catch(()=>undefined);
  if(known)return known;
  // A PR can contribute entries to the shared seed. Use one only after
  // decoding it back to the exact source bytes. Each job saves just what
  // it actually used, so the cache does not accumulate old revisions.
  let data;
  if(process.env.DELIVERY_SEED){
    const seed=await readFile(join(process.env.DELIVERY_SEED,filename(source))).catch(()=>undefined);
    if(seed&&seed.length<=maximum+4096){
      const decoded=await decompress(seed,{maxOutputLength:source.length}).catch(()=>undefined);
      if(decoded?.equals(source))data=seed;
    }
  }
  data??=await compress(source,{params:{[constants.BROTLI_PARAM_MODE]:constants.BROTLI_MODE_TEXT}});
  const tmp=name+'.'+process.pid;
  await writeFile(tmp,data);
  await rename(tmp,name);
  return data;
}
/** Put a compressed copy beside every file that hosting/worker.js serves. */
export async function pack(out){
  await mkdir(cache,{recursive:true});
  let count=0;
  // These two directories are read before opening shared model URLs.
  // Leave the normal size cap and all other JSON files alone.
  const directories=['ui/lots.json','ui/surveys.json'];
  await processFiles(glob(['**/*.{js,mjs,css}','start/*.json',...directories],{cwd:out}),async file=>{
    const path=join(out,file);
    const size=(await stat(path)).size;
    if(!(directories.includes(file)?size>=minimum&&size<=4*1024*1024:fits(size)))return;
    await writeFile(path+'.br',await smaller(await readFile(path)));
    count++;
  });
  return count;
}

// Use the exact contents. A file edited after the build or an overlay in
// an object preview must never pick up an older copy of a city manifest.
export async function brotli(file,size){
  if(!fits(size))return;
  return readFile(variant(await readFile(file))).catch(()=>undefined);
}

export function encodings(header=''){
  const values=new Map();
  for(const item of header.toLowerCase().split(',')){
    const [name,weight]=item.trim().split(/\s*;\s*q\s*=\s*/);
    const value=Number(weight??1);
    values.set(name,value>=0&&value<=1?value:0);
  }
  const score=name=>values.get(name)??values.get('*')??0;
  const gzip=score('gzip'),br=score('br');
  return {br:br>0&&br>=gzip,gzip:gzip>0};
}
