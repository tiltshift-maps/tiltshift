import type {Region} from './catalog';
import type {Access} from './access';
import type {CityManifest,LngLat,Point,View} from './types';

/** A building on its own lot, away from any city pack. The compiler writes
 * this from the model's recipe. Points are metres east and north of origin. */
export interface Lot extends Pick<CityManifest,'id'|'name'|'origin'|'scale'|'attribution'> {
  place:{id:string;name:string}&View;
  /** Outline of the ground that comes with the model. */
  ground:Point[];
  /** Footprints that stand in for buildings on the world map. */
  replace:Point[][];
  driveway?:{path:Point[];width:number;color:string};
}

/** A city survey can hide the host roofs below several landmarks.
 * Only a standalone lot shares a single elevation and camera anchor. */
export function standaloneLot(region:Region|undefined):region is Region&{replace:LngLat[][]} {
  return !!region?.replace?.length&&region.surveyContext!==true;
}

const count=256;

export function inside(ring:Point[],x:number,y:number) {
  let hit=false;
  for(let i=0,j=ring.length-1;i<ring.length;j=i++){
    const [a,b]=ring[i],[c,d]=ring[j];
    if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)hit=!hit;
  }
  return hit;
}

// Flat paving as the renderer lights it, by day and by night.
function lit(hex:string,light:[number,number][]) {
  return 'rgb('+light.map(([scale,glow],i)=>
    Math.round(Math.min(255,parseInt(hex.slice(1+2*i,3+2*i),16)*scale+glow))).join(',')+')';
}

// Use the same cell centers and strict edge comparisons as inside(). Each
// crossing changes parity, including two coincident crossings at a corner.
function coverage(ring:Point[],cell:number,half:number) {
  const rows:string[]=[];
  for(let j=0;j<count;j++){
    const y=(j+.5)*cell-half,crossings:number[]=[];
    for(let i=0,k=ring.length-1;i<ring.length;k=i++){
      const [a,b]=ring[i],[c,d]=ring[k];
      if((b>y)!==(d>y))crossings.push((c-a)*(y-b)/(d-b)+a);
    }
    crossings.sort((a,b)=>a-b);
    const row=new Uint8Array(count);
    for(let i=0,k=0;k<crossings.length&&i<count;i++){
      const x=(i+.5)*cell-half;
      while(k<crossings.length&&x>=crossings[k])k++;
      if(k%2)row[i]=255;
    }
    rows.push(String.fromCharCode(...row));
  }
  return btoa(rows.join(''));
}

/** Turn a lot into a region for the catalog. `tiles` is where its files are. */
export function lotRegion({ground,replace,driveway,place,...lot}:Lot,tiles?:string):Region {
  const {origin,scale}=lot;
  const ring=ground.map(([x,y]):Point=>[x,y]);
  const cell=Math.max(1,Math.ceil(Math.max(...ring.flat().map(Math.abs))/120)),half=cell*count/2;
  // The catalog includes distant lots. Build a mask only when a view needs it.
  let mask:string|undefined;
  const geo=([x,y]:Point):LngLat=>[origin[0]+x/scale[0],origin[1]+y/scale[1]];
  const {id,name,...view}=place;
  const access:Access[]|undefined=driveway&&[{path:driveway.path.map(geo),width:driveway.width,color:{
    day:lit(driveway.color,[[1.07,0],[1.06,0],[1.08,0]]),night:lit(driveway.color,[[.43,4],[.5,6],[.7,15]])}}];
  return {...lot,tiles,home:view,bounds:[-half,-half,half,half],
    coverage:{width:count,height:count,
      get values(){return mask??=coverage(ring,cell,half);},
      set values(value:string){mask=value;}},
    access,replace:replace.map(ring=>ring.map(geo)),
    places:[{id,name,group:'building',order:99,frame:840,...view}]};
}
