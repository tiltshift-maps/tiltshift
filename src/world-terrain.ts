import {standaloneLot} from './lot';
import {terrarium} from './foundation-terrain';
import type {Map as Host} from 'maplibre-gl';
import {local,type Region} from './catalog';

export type WorldTerrain='us'|'global';
const source='bk-world-terrain';
const credit='Terrain <a href="https://github.com/tilezen/joerd/blob/master/docs/attribution.md">Mapzen · USGS and contributors</a>';

// Select by camera, allowing adjacent tiles across national borders.
export function hasTerrain(lng:number,lat:number,zoom:number,regions:Region[],scope:WorldTerrain){
  if(zoom<9)return false;
  const x=((lng+180)%360+360)%360-180;
  const mainland=x>=-125&&x<=-66.8&&lat>=24.3&&lat<=49.4;
  const alaska=(x<=-129.9||x>=172)&&lat>=51&&lat<=71.6;
  const hawaii=x>=-161&&x<=-154.7&&lat>=18.8&&lat<=22.4;
  if(scope==='us'&&!mainland&&!alaska&&!hawaii)return false;
  // Survey packs have a local vertical frame. Standalone lots use sea level.
  return !regions.some(r=>{
    if(standaloneLot(r))return false;
    const [a,b,c,d]=r.bounds,[u,v]=local(r,[x,lat]);
    return u>=a&&u<=c&&v>=b&&v<=d;
  });
}

export function bindTerrain(map:Host,regions:Region[],scope:WorldTerrain){
  const clamp=map.getCenterClampedToGround();
  // Recovery resizes the canvas and emits moveend before the style can accept sources.
  let restoring=false;
  const lost=()=>{restoring=true;};
  const loaded=()=>{restoring=false;sync();};
  function sync(){
    if(restoring)return;
    const terrain=map.getTerrain();
    if(terrain&&terrain.source!==source)return;
    const {lng,lat}=map.getCenter();
    const active=hasTerrain(lng,lat,map.getZoom(),regions,scope);
    if(active===!!terrain)return;
    if(active){
      if(!map.getSource(source))map.addSource(source,{
        type:'raster-dem',encoding:'terrarium',tileSize:256,maxzoom:15,
        tiles:[terrarium+'{z}/{x}/{y}.png'],
        attribution:credit
      });
      map.setCenterClampedToGround(true);
      map.setTerrain({source,exaggeration:1.25});
    }else{
      map.setTerrain(null);
      map.setCenterClampedToGround(clamp);
      map.removeSource(source);
    }
    map.triggerRepaint();
  }
  sync();
  map.on('moveend',sync);
  map.on('webglcontextlost',lost);
  map.on('style.load',loaded);
  map.once('remove',()=>{map.off('moveend',sync);map.off('style.load',loaded);map.off('webglcontextlost',lost);});
}
