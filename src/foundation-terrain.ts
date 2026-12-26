import {standaloneLot} from './lot';
import type {Region} from './catalog';
import type {LngLat,Point} from './types';

export const terrarium='https://s3.amazonaws.com/elevation-tiles-prod/terrarium/';
const scale=256, resolution=15, shoulder=5, margin=25;
type Tile={z:number;x:number;y:number};
type Footing={region:Region;rings:Point[][];bounds:[number,number,number,number]};
const key=({z,x,y}:Tile)=>z+'/'+x+'/'+y;
const wrap=(x:number,n:number)=>(x%n+n)%n;
const longitude=(u:number)=>360*u-180;
const latitude=(v:number)=>Math.atan(Math.sinh(Math.PI*(1-2*v)))*180/Math.PI;
const east=(x:number)=>(x+180)/360;
const south=(y:number)=>.5-Math.asinh(Math.tan(y*Math.PI/180))/(2*Math.PI);
const deltaLng=(x:number,origin:number)=>wrap(x-origin+180,360)-180;

function footing(region:Region):Footing|undefined {
  if(region.terrain||!standaloneLot(region))return;
  const [lng,lat]=region.origin,[sx,sy]=region.scale;
  const rings=region.replace.filter(r=>r.length>=3).map(r=>r.map(([x,y]):Point=>[deltaLng(x,lng)*sx,(y-lat)*sy]));
  if(!rings.length)return;
  let west=Infinity,southern=Infinity,eastern=-Infinity,north=-Infinity;
  for(const ring of rings)for(const [x,y] of ring){
    west=Math.min(west,x);eastern=Math.max(eastern,x);southern=Math.min(southern,y);north=Math.max(north,y);
  }
  return {region,rings,bounds:[lng+(west-margin)/sx,lat+(southern-margin)/sy,lng+(eastern+margin)/sx,lat+(north+margin)/sy]};
}

/** Level the foundation and feather into the original hillside over twenty metres. */
export function foundationWeight(rings:Point[][],x:number,y:number){
  let nearest=Infinity;
  for(const ring of rings){
    let inside=false;
    for(let i=0,j=ring.length-1;i<ring.length;j=i++){
      const [a,b]=ring[j],[c,d]=ring[i],dx=c-a,dy=d-b;
      if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)inside=!inside;
      const t=Math.max(0,Math.min(1,((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy||1)));
      nearest=Math.min(nearest,(x-a-t*dx)**2+(y-b-t*dy)**2);
    }
    if(inside)return 1;
  }
  const t=Math.min(1,Math.max(0,(Math.sqrt(nearest)-shoulder)/(margin-shoulder)));
  return 1-t*t*(3-2*t);
}

export function foundationIndex(cities:()=>readonly Region[]){
  let indexed:readonly Region[]|undefined,length=-1;
  const tiles=new Map<string,Footing[]>();
  return (tile:Tile)=>{
    if(tile.z<14||tile.z>resolution)return [];
    const regions=cities();
    if(regions!==indexed||regions.length!==length){
      indexed=regions;length=regions.length;tiles.clear();
      for(const region of regions){
        const f=footing(region);if(!f)continue;
        const [w,s,e,n]=f.bounds;
        for(const z of [14,15]){
          const count=2**z;
          for(let y=Math.max(0,Math.floor(south(n)*count));y<=Math.min(count-1,Math.floor(south(s)*count));y++)
            for(let x=Math.floor(east(w)*count);x<=Math.floor(east(e)*count);x++){
              const id=key({z,x:wrap(x,count),y});
              if(!tiles.has(id))tiles.set(id,[]);
              tiles.get(id)!.push(f);
            }
        }
      }
    }
    return tiles.get(key(tile))??[];
  };
}

async function pixels(data:ArrayBuffer){
  const image=await createImageBitmap(new Blob([data],{type:'image/png'}),{colorSpaceConversion:'none',premultiplyAlpha:'none'});
  const canvas=document.createElement('canvas');canvas.width=canvas.height=scale;
  const ctx=canvas.getContext('2d',{willReadFrequently:true})!;
  try{
    if(image.width!==scale||image.height!==scale)throw Error('Unexpected terrain tile dimensions');
    ctx.drawImage(image,0,0);
  }finally{image.close();}
  return {canvas,ctx,image:ctx.getImageData(0,0,scale,scale)};
}
const height=(bytes:Uint8ClampedArray,i:number)=>bytes[i]*256+bytes[i+1]+bytes[i+2]/256-32768;

async function sourceHeight([lng,lat]:LngLat,read:(tile:Tile)=>Promise<ImageData>){
  const width=scale*2**resolution,x=east(lng)*width-.5,y=south(lat)*width-.5;
  const col=Math.floor(x),row=Math.floor(y);
  const sample=async(dx:number,dy:number)=>{
    const u=wrap(col+dx,width),v=Math.min(width-1,Math.max(0,row+dy));
    const tile=await read({z:resolution,x:Math.floor(u/scale),y:Math.floor(v/scale)});
    return height(tile.data,4*((v%scale)*scale+u%scale));
  };
  const [a,b,c,d]=await Promise.all([sample(0,0),sample(1,0),sample(0,1),sample(1,1)]);
  const t=x-col,h0=a+(b-a)*t,h1=c+(d-c)*t;return h0+(h1-h0)*(y-row);
}

export function foundationTerrain(cities:()=>readonly Region[]){
  const lookup=foundationIndex(cities),anchors=new WeakMap<Region,number>();
  function tile(url:string){
    if(!url.startsWith(terrarium))return;
    const m=/^(14|15)\/(\d+)\/(\d+)\.png$/.exec(url.slice(terrarium.length));
    if(!m)return;
    const t={z:+m[1],x:+m[2],y:+m[3]};
    if(lookup(t).length)return t;
  }
  async function level(t:Tile,raw:ArrayBuffer,signal:AbortSignal){
    const {canvas,ctx,image}=await pixels(raw),near=lookup(t);
    const originals=new Map<string,Promise<ImageData>>([[key(t),Promise.resolve(image)]]);
    const read=(at:Tile)=>{
      const id=key(at);
      if(!originals.has(id))originals.set(id,(async()=>{
        const response=await fetch(terrarium+id+'.png',{signal});
        if(!response.ok)throw Error('Elevation tile returned '+response.status);
        return (await pixels(await response.arrayBuffer())).image;
      })());
      return originals.get(id)!;
    };
    const elevations=await Promise.all(near.map(async({region})=>{
      const saved=anchors.get(region);if(saved!==undefined)return saved;
      const h=await sourceHeight(region.origin,read);anchors.set(region,h);return h;
    }));
    const total=new Float64Array(scale*scale),weights=new Float32Array(total.length),maxWeight=new Float32Array(total.length);
    const count=2**t.z;
    for(let k=0;k<near.length;k++){
      const {region,rings,bounds:[w,s,e,n]}=near[k],[lng,lat]=region.origin,[sx,sy]=region.scale;
      const tileX=t.x+count*Math.round((east(lng)*count-t.x)/count);
      const left=Math.max(0,Math.floor((east(w)*count-tileX)*scale)),right=Math.min(scale-1,Math.ceil((east(e)*count-tileX)*scale));
      const top=Math.max(0,Math.floor((south(n)*count-t.y)*scale)),bottom=Math.min(scale-1,Math.ceil((south(s)*count-t.y)*scale));
      for(let j=top;j<=bottom;j++){
        const y=(latitude((t.y+(j+.5)/scale)/count)-lat)*sy;
        for(let i=left;i<=right;i++){
          const x=deltaLng(longitude((tileX+(i+.5)/scale)/count),lng)*sx;
          const weight=foundationWeight(rings,x,y),at=j*scale+i;
          total[at]+=weight*elevations[k];weights[at]+=weight;maxWeight[at]=Math.max(maxWeight[at],weight);
        }
      }
    }
    let changed=false;
    for(let at=0;at<total.length;at++){
      if(!weights[at])continue;
      const i=4*at,old=height(image.data,i),value=old+maxWeight[at]*(total[at]/weights[at]-old);
      const rgb=Math.round((32768+value)*256);
      if(rgb===Math.round((32768+old)*256))continue;
      image.data[i]=rgb>>>16;image.data[i+1]=(rgb>>>8)&255;image.data[i+2]=rgb&255;changed=true;
    }
    if(!changed)return raw;
    ctx.putImageData(image,0,0);
    const blob=await new Promise<Blob>((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject(Error('Terrain encoding failed')),'image/png'));
    return blob.arrayBuffer();
  }
  return {tile,level};
}
