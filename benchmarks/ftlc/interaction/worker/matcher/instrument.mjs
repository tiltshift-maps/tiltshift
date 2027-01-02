// Apply only to the benchmark copy of world.ts, before bundling.
import {readFileSync,writeFileSync} from 'node:fs';
const path=process.argv[2];
let s=readFileSync(path,'utf8');
function replace(from,to){
  if(!s.includes(from))throw Error('world.ts changed: '+from);
  s=s.replace(from,to);
}
replace('    if(previous!==city){shapes.clear()',`    const hooks=(globalThis as any).__roofTrial;
    const begin=performance.now();
    if(previous!==city){shapes.clear()`);
replace('    hidden=[];\n    const walls:Outline[]=[];',`    const ready=performance.now();
    const native=hooks?.match?.(shapes,batches,dirty,paint?excluded:[],!!city.surveyContext,replaced);
    hidden=native?.hidden??[];
    const walls:Outline[]=native?.walls??[];
    if(!native){`);
replace('    if(paint&&(painted.length',`    }
    hooks?.compare?.(hidden,walls);
    hooks?.record?.(begin,ready,performance.now(),!!native,hidden.length,walls.length);
    if(paint&&(painted.length`);
writeFileSync(path,s);
