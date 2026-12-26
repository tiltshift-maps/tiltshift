import type {Batch} from './gl/scene';
import type {Point} from './types';
import {covered} from './visibility';
import {replaced} from './access';

type Grid={xs:number[];ys:number[];rows:number[];count:number};
// The world matcher reuses a projected ring array only while its coordinates
// are unchanged. Releasing that outline must also release its sample grid.
const grids=new WeakMap<Point[][],Grid>();

// A crossing toggles every sample to its left. As in visibility.inside,
// the strict comparisons decide which side owns an edge or a vertex.
function rowMask(ring:Point[],xs:number[],y:number) {
  let bits=0;
  for(let i=0,j=ring.length-1;i<ring.length;j=i++){
    const a=ring[i],b=ring[j];
    if((a[1]>y)===(b[1]>y))continue;
    const edge=(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0];
    let k=0;
    while(k<8&&xs[k]<edge)k++;
    bits^=(1<<k)-1;
  }
  return bits;
}

/** Only the interior of the polygon is stable across tile uploads.
 * Build the same 8×8 sample grid once and keep holes empty. */
function samples(rings:Point[][],west:number,south:number,east:number,north:number):Grid {
  const xs=[],ys=[],rows=[];
  for(let i=0;i<8;i++){
    xs.push(west+(i+.5)*(east-west)/8);
    ys.push(south+(i+.5)*(north-south)/8);
  }
  let count=0;
  for(const y of ys){
    let mask=rowMask(rings[0],xs,y);
    for(let i=1;mask&&i<rings.length;i++)mask&=~rowMask(rings[i],xs,y);
    rows.push(mask);
    for(let bits=mask;bits;bits&=bits-1)count++;
  }
  return {xs,ys,rows,count};
}

/** Match the actual drawn roofs, including landmarks without a replacement mask. */
export function surveyReplaces(rings:Point[][],batches:readonly Batch[]){
  const outline=rings[0];
  if(!outline?.length)return false;
  let west=Infinity,south=Infinity,east=-Infinity,north=-Infinity;
  for(const p of outline){
    west=Math.min(west,p[0]);south=Math.min(south,p[1]);
    east=Math.max(east,p[0]);north=Math.max(north,p[1]);
  }
  const candidates=batches.filter(({field,offset})=>{
    if(!field)return false;
    const x=field.x+(offset?.[0]??0),y=field.y+(offset?.[1]??0);
    return x<east&&y<north&&x+field.width*field.step>west&&y+field.height*field.step>south;
  });
  if(!candidates.length)return false;
  let grid=grids.get(rings);
  if(!grid){
    grid=samples(rings,west,south,east,north);
    grids.set(rings,grid);
  }
  const {xs,ys,rows,count}=grid;
  let matches=0;
  for(let j=0;j<8;j++){
    for(let bits=rows[j];bits;bits&=bits-1){
      const i=31-Math.clz32(bits&-bits);
      for(const b of candidates)if(covered(b.field!,xs[i],ys[j],1,b.offset)){
        if(++matches/count>=replaced)return true;
        break;
      }
    }
  }
  return false;
}
