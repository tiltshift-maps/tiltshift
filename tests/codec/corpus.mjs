// Landmark files for train-models on standard output, from the paths in the
// arguments. With `-` they come from standard input, one per line.
import {readFileSync} from 'node:fs'
import {gunzipSync} from 'node:zlib'
let list=process.argv.slice(2)
if(list[0]==='-')list=readFileSync(0,'utf8').split('\n').filter(Boolean)
const out=[],part=b=>{const n=Buffer.alloc(4);n.writeUInt32LE(b.length);out.push(n,b)}
for(const path of list){part(Buffer.from(path));part(gunzipSync(readFileSync(path)))}
process.stdout.write(Buffer.concat(out))
