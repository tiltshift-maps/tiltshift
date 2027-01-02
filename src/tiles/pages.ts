import type {CityManifest} from '../types';
import {PAGE, SIZES} from './grid';
import type {Cell} from './spatial';

/**
 * A download may finish in any order. Walk from the leaves toward the
 * nearest resident ancestor. A fallback fills only holes in its own subtree.
 * Never discard a ready sibling when another child enters the frustum.
 */
export function selectResidents(roots:Cell[],previous:Cell[],has:(key:string)=>boolean) {
  const active:Cell[]=[];
  const partial=new Set<Cell>();
  let missing=0;
  function select(cell:Cell):boolean {
    const start=active.length;
    if(!cell.children.length){
      if(has(cell.key)){
        active.push(cell);
        return true;
      }
      // Retain the last visible detail while zooming out. The old
      // selection can itself contain both a parent and a ready child.
      const r=cell.size*.5;
      for(const old of previous) {
        if(old.size>=cell.size || Math.abs(old.x-cell.x)>=r || Math.abs(old.y-cell.y)>=r || !has(old.key))continue;
        active.push(old);
        if(old.children.length)partial.add(old);
      }
      return false;
    }
    let covered=!cell.retainParent;
    for(const child of cell.children)if(!select(child))covered=false;
    if(covered)return true;
    if(!has(cell.key))return false;
    if(active.length!==start)partial.add(cell);
    active.push(cell);
    return true;
  }
  for(const root of roots)if(!select(root))missing++;
  return {active,partial,missing};
}

// A single byte per 512 metre square. 0 belongs to the always-resident
// overview. 1..4 identify the finest resident representation of the page.
export class PageTable {
  readonly width:number;
  private outline='';
  private masks:PageMask[]=[];
  constructor(readonly bounds:CityManifest['bounds']){
    this.width=(bounds[2]-bounds[0])/PAGE;
  }
  forCells(selected:Cell[]) {
    const outline=selected.map(c=>c.key).join(';');
    if(this.masks.length&&this.outline===outline)return this.masks;
    const [w,s,e,n]=this.bounds;
    const data=new Uint8Array(this.width*((n-s)/PAGE));
    for(const {x,y,size,level} of selected) {
      const r=size*.5;
      const a=(Math.max(w,x-r)-w)/PAGE,b=(Math.min(e,x+r)-w)/PAGE;
      for(let j=Math.max(s,y-r);j<Math.min(n,y+r);j+=PAGE) {
        const offset=(j-s)/PAGE*this.width;
        for(let p=offset+a;p<offset+b;p++)data[p]=Math.max(data[p],level+1);
      }
    }
    this.outline=outline;
    this.masks=Array.from({length:SIZES.length+1},(_,level)=>new PageMask(level,data,this));
    return this.masks;
  }
}

export class PageMask {
  constructor(readonly level:number,readonly data:Uint8Array<ArrayBuffer>,private table:PageTable){}
  replaced(x:number,y:number) {
    const [w,s,e,n]=this.table.bounds;
    if(x<w||y<s||x>=e||y>=n)return false;
    return this.data[Math.floor((x-w)/PAGE)+Math.floor((y-s)/PAGE)*this.table.width]>this.level;
  }
}
