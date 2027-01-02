import {Camera,sanitized,toGeo} from '../camera';
import {visibleCells,visitRequests,type Cell} from './spatial';

/** Leaf cells that a short drag in any direction would bring into view,
 * nearest first. */
export function around(c:Camera,budget:number[]):Cell[] {
  const found=new Map<string,Cell>(),here=new Set<string>();
  visitRequests(visibleCells(c,budget),cell=>here.add(cell.key));
  const turn=Math.hypot(c.right[0],c.right[1])||1,[rx,ry]=[c.right[0]/turn,c.right[1]/turn];
  const across=c.width*c.mpp*.7,along=c.height*c.mpp*.7;
  for(const [a,b] of [[0,1],[1,0],[-1,0],[0,-1]]){
    const target=toGeo(c.city,[c.target[0]+rx*across*a-ry*along*b,c.target[1]+ry*across*a+rx*along*b]);
    const next=new Camera(c.city,sanitized(c.city,{...c.view,center:target}),c.width,c.height,undefined,undefined,c.framing);
    visitRequests(visibleCells(next,budget),cell=>{if(!here.has(cell.key)&&!found.has(cell.key))found.set(cell.key,cell);});
  }
  const near=(q:Cell)=>Math.hypot(q.x-c.target[0],q.y-c.target[1])-q.size*.5;
  return [...found.values()].sort((a,b)=>near(a)-near(b));
}
