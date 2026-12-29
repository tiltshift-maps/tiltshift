import type {CalculateTileZoomFunction,ExpressionSpecification as Expr,FilterSpecification,LayerSpecification,
  GeoJSONSource,Map as Host,RasterTileSource,SkySpecification,StyleSpecification,VectorSourceSpecification} from 'maplibre-gl';
import type {RetainedWall} from './camera/survey-walls';
import {surveyReplaces} from './survey-infill';
import {covered,inside} from './visibility';
import type {Batch} from './gl/scene';
import {ease,mix,toLocal} from './camera';
import {darkLabels,labelInk,labelDepthLimit} from './labels/type';
import {plotID} from './plots';
import {driveway,replaced,sharedCoverage,type Drive} from './access';
import {coverCredit,coverIndex,hasCover} from './cover';
import {coverageAt,hidesTile,local,rootURL,solidAt,survey,type Region} from './catalog';
import type {TiltshiftLayer} from './layer';
import type {CityManifest,LngLat,Theme} from './types';

/** An OpenMapTiles-compatible TileJSON URL or vector source, e.g. PMTiles.
 * The default service is external. Set false to use only bundled data. */
export type WorldSource=string|VectorSourceSpecification|false;
export const OPENFREEMAP='https://tiles.openfreemap.org/planet';
const earth='bk-earth',planet='bk-planet',relief='bk-relief',blocks='bk-blocks';
const nightRelief='bk-relief-night',reliefLimit=7.4;
const reliefURL=(tiles:string|undefined,theme:Theme)=>new URL(rootURL(tiles),document.baseURI).href+'earth/'+theme+'/{z}/{x}/{y}.webp';
const imageryCredit='<a href="https://science.nasa.gov/earth/earth-observatory/">NASA Earth Observatory</a> · '+
  '<a href="https://doi.org/10.25921/fd45-gt74">NOAA ETOPO</a>';
const tone=(day:string,night:string):Expr=>['case',['==',['global-state','bk-night'],true],night,day];

function lightScale<T extends string|number|Expr>(a:T,b:T,c:T,d:T,e:T):Expr {
  return ['interpolate',['linear'],['number',['global-state','bk-light']],0,a,.25,b,.5,c,.75,d,1,e];
}

// Use the same dusk tint as gl/shaders.ts on unshaded map surfaces.
// Evaluate the curve when the style is built. MapLibre interpolates
// these stops for each layer as the light changes.
function lit(day:string,night:string):Expr {
  const stop=(t:number)=>{
    const dusk=4*t*(1-t),weight=ease(t/.958);
    const rgb=[49,16,15].map((glow,i)=>{
      const channel=(hex:string)=>parseInt(hex.slice(1+i*2,3+i*2),16);
      return Math.min(255,Math.round(mix(channel(day),channel(night),weight)+glow*dusk));
    });
    return 'rgb('+rgb.join(',')+')';
  };
  return lightScale(day,stop(.25),stop(.5),stop(.75),night);
}
// Keep the globe palette through the Natural Earth zoom levels.
const land=lit('#f4f1ed','#20283c'),ocean=lit('#74c6ed','#102842');
const groundColor=lit('#f4f0e7','#324a77');
const shore=(day:string,night:string):Expr=>['interpolate',['linear'],['zoom'],7,ocean,10,lit(day,night)];
const water=shore('#58bcdf','#0c347a'),pond=shore('#55afab','#0f4262');
const park=lit('#b7d991','#206365'),leaf=lit('#8ec784','#1a595a');
const ink=tone(...labelInk.landmark),halo=tone(...labelInk.halo);
// The survey draws fine ink at a distance. At street level its night
// lighting resolves into pools of light on a blue-gray road surface.
const streetScale=(overview:Expr,close:Expr):Expr=>['interpolate',['linear'],['zoom'],13,overview,16,close];
const key:Expr=['coalesce',['get','name:en'],['get','name_en'],['get','name:latin'],['get','name'],''];
const kind=(name:string):FilterSpecification=>['==',['get','k'],name];
const types=(...names:string[]):Expr=>['in',['get','class'],['literal',names]];

/** OpenStreetMap colors range from a careful hex value to plain "yellow".
 * Group them into muted day and night pairs. Each group is a layer with one
 * color, so a theme change never has to rebuild the building tiles. */
export const paints:Record<string,[string,string]>={
  white:['#eeece8','#2a4070'],dark:['#94969d','#19294d'],
  brick:['#c08a75','#403650'],clay:['#dcae93','#473e57'],
  sand:['#c9bca5','#333b5a'],cream:['#e9dec4','#394466'],yellow:['#e8d198','#48495e'],
  green:['#acc2a7','#20485d'],blue:['#a2b8c8','#23477a']
};
export const plaster:[string,string]=['#d2d0ce','#21355e'];
/** The name of a group, or an empty string for gray, missing or unreadable
 * colors such as "yellow;white". They keep the usual plaster. */
export const paintOf:Expr=['case',['!',['has','colour']],'',
  ['let','c',['to-rgba',['to-color',['get','colour'],plaster[0]]],
  ['let','r',['at',0,['var','c']],'g',['at',1,['var','c']],'b',['at',2,['var','c']],
  ['let','hi',['max',['var','r'],['var','g'],['var','b']],'lo',['min',['var','r'],['var','g'],['var','b']],
  ['let','chroma',['-',['var','hi'],['var','lo']],
    // From red at 0 to yellow at 1 while red is the strongest channel.
    'warm',['/',['-',['var','g'],['var','b']],['max',1,['-',['var','hi'],['var','lo']]]],
    ['case',
      ['<',['var','chroma'],14],['case',['>=',['var','hi'],228],'white',['<',['var','hi'],115],'dark',''],
      ['>',['var','b'],['var','r']],['case',['>',['var','g'],['+',['var','b'],6]],'green','blue'],
      ['>',['var','g'],['+',['var','r'],6]],'green',
      ['<',['var','warm'],.42],['case',['<',['var','hi'],205],'brick','clay'],
      ['>=',['var','chroma'],105],['case',['<',['var','hi'],180],'brick','yellow'],
      ['>=',['var','hi'],222],'cream','sand']
  ]]]]] as unknown as Expr;
const textPaint={
  'text-color':ink,'text-halo-color':halo,'text-halo-width':1.6,'text-halo-blur':.4
};
const typeface=['Arial','Helvetica Neue','sans-serif'];
const bold=['Arial Bold','Arial','sans-serif'];
const space='bk-label-space',drives='bk-drives';
const driven=['service','minor','unclassified','living_street','residential','tertiary','secondary','primary','trunk'];

// Use the regional map’s dark day ink and pale night ink from orbit.
// Its place names take over from these labels as the user approaches.
const globeType={
  'text-color':tone('#25475a','#f5f8ff'),'text-halo-color':tone('#fafff1dc','#12244ae8'),
  'text-halo-width':1.12,'text-halo-blur':.55,
  'text-opacity':['interpolate',['linear'],['zoom'],4.94,1,5.38,0] as Expr
};

const sky:SkySpecification={
  'sky-color':lit('#b7dcf7','#070f24'),'sky-color-transition':{duration:0},
  'horizon-color':lit('#f5fbff','#223758'),'horizon-color-transition':{duration:0},
  'fog-color':lit('#deebf3','#182b49'),'fog-color-transition':{duration:0},
  'fog-ground-blend':.16,'horizon-fog-blend':.6,'sky-horizon-blend':.7,'atmosphere-blend':0
};

// The first view fetches only the selected theme. At dusk the night pass
// draws over the day pass. Compensate the lower alpha so a partly visible
// globe never exposes a flash of the vector background between the two.
function reliefLayer(theme:Theme,initial:Theme):LayerSpecification {
  const night=theme==='night',id=night?nightRelief:relief;
  const progress:Expr=['number',['global-state','bk-light']];
  const opacity=(amount:number):Expr=>night?['*',amount,progress]:
    ['/', ['*',amount,['-',1,progress]],['max',.00001,['-',1,['*',amount,progress]]]];
  return {id,type:'raster',source:id,maxzoom:reliefLimit,
    layout:{visibility:theme===initial?'visible':'none'},
    paint:{'raster-fade-duration':150,'raster-opacity-transition':{duration:0},
      // Lighten the ocean before detailed coastlines and land cover arrive.
      'raster-brightness-min':night?0:['interpolate',['linear'],['zoom'],3.25,0,5.6,.14],
      'raster-opacity':['interpolate',['linear'],['zoom'],4.6,opacity(1),5.25,opacity(.97),
        5.75,opacity(.86),6.25,opacity(.59),6.9,opacity(.18),7.35,0]}};
}

export function worldStyle(tiles?:string,theme:Theme='day'):StyleSpecification {
  const atlas=(mode:Theme)=>({type:'raster' as const,tileSize:512,maxzoom:4,
    tiles:[reliefURL(tiles,mode)],attribution:imageryCredit});
  return {version:8,name:'Tiltshift',projection:{type:'globe'},sky,
    light:{anchor:'map',position:[1.3,308,39],color:'#ffffff',intensity:.31},
    state:{'bk-night':{default:theme==='night'},'bk-light':{default:+(theme==='night')},
      'bk-streets':{default:true}},transition:{duration:380,delay:0},
    sources:{[relief]:atlas('day'),[nightRelief]:atlas('night'),
      [earth]:{type:'geojson',data:rootURL(tiles)+'earth.geojson',maxzoom:5,tolerance:.24,
      attribution:'<a href="https://www.naturalearthdata.com/">Natural Earth</a>'}},
    layers:themedLayers([
      {id:'bk-sea',type:'background',paint:{'background-color-transition':{duration:0},'background-color':['interpolate',['linear'],['zoom'],5.55,ocean,5.95,land,7,land,10,groundColor]}},
      // Above the globe transition the background already uses land.
      // Retire the last Earth tiles with the borders at city scales.
      {id:'bk-land',type:'fill',source:earth,maxzoom:6.5,filter:kind('land'),paint:{'fill-color':land,'fill-antialias':false}},
      {id:'bk-lakes',type:'fill',source:earth,maxzoom:5.9,filter:kind('lake'),paint:{'fill-color':ocean}},
      reliefLayer('day',theme),reliefLayer('night',theme),
      {id:'bk-rivers',type:'line',source:earth,filter:kind('river'),minzoom:3.5,maxzoom:5.8,
        paint:{'line-color':lit('#4286ae','#1f435a'),'line-opacity':['interpolate',['linear'],['zoom'],3.5,0,5.6,.57],
          'line-width':['interpolate',['linear'],['zoom'],3.5,.5,6,1.5]}},
      {id:'bk-borders',type:'line',source:earth,filter:kind('border'),maxzoom:6.5,
        paint:{'line-color':lit('#435668','#c3d6ed'),
          'line-width':.7,'line-opacity':['interpolate',['linear'],['zoom'],1.8,.26,3.8,.4,6,.52]}},
      {id:'bk-countries',type:'symbol',source:earth,filter:['all',['==',['get','k'],'country'],['step',['zoom'],false,1.73,['<=',['get','rank'],2],
          2.15,['<=',['get','rank'],3],2.95,['<=',['get','rank'],4],3.65,true]],maxzoom:5.4,
        layout:{'text-field':['upcase',['get','name']],'text-font':typeface,'text-letter-spacing':.11,
          'text-size':['interpolate',['linear'],['zoom'],.5,9,5,13.5],
          'symbol-sort-key':['get','rank'],'text-padding':13},paint:globeType},
      {id:'bk-cities',type:'symbol',source:earth,filter:kind('city'),minzoom:3.54,maxzoom:5.4,
        layout:{'text-field':['get','name'],'text-font':typeface,'text-size':12,
          'symbol-sort-key':['get','rank'],'text-padding':8},paint:globeType}
    ])};
}

const expressSize=10.7;

// In detailed surveys a ramp often runs beside both directions of the
// motorway. Painting three full-width roads buries medians and tree rows.
// Leave the distant route hierarchy and unclassified directions alone.
export function roadWidth(size:number,casing:boolean,divided=false):Expr {
  const major=size>=8;
  const width=size+(casing?(major?2.3:1.5):0);
  const detail=(k:number):Expr|number=>divided?
    ['case',['==',['get','ramp'],1],width*k*.40,
      ['in',['get','oneway'],['literal',[1,-1]]],width*k*.72,width*k]:width*k;
  return ['interpolate',['exponential',1.47],['zoom'],
    5,major?(casing?1.04:.72):.28,9,width*.115,12,width*.12,15,detail(.77),19,detail(7.48),22,detail(53)];
}

function planetLayers():LayerSpecification[] {
  // Water names can extend to the horizon. Other names stay near the viewer.
  const nearby=(filter:Expr):Expr=>['all',filter,['<=',['distance-from-camera'],labelDepthLimit]];
  const base=(layer:string)=>({source:planet,'source-layer':layer});
  // Bring the regional fills in as the globe fades out. Otherwise the
  // ocean changes color in one frame when vector water first appears.
  const arrive=(opacity:number|Expr):Expr=>['interpolate',['linear'],['zoom'],5,0,5.7,opacity];
  const rank:Expr=['coalesce',['get','rank'],19];
  // Keep animated colors uniform per layer. Changing a data-driven
  // color would rebuild the affected vector tiles on every frame.
  const green=types('park','cemetery','grass','garden','recreation_ground','pitch','stadium','golf_course');
  const lakes=types('lake','pond','reservoir');
  const cover=(name:string,day:string,night:string):LayerSpecification=>({
    id:'bk-'+name,type:'fill',...base('landcover'),minzoom:5,filter:types(name),
    paint:{'fill-color':lit(day,night),'fill-opacity':arrive(.94)}
  });
  const ground:LayerSpecification[]=[
    {id:'bk-district',type:'fill',...base('landuse'),minzoom:5,
      filter:['all',['!',green],['!',types('quarter','neighbourhood','suburb','city','town','village')]],
      paint:{'fill-color':lit('#e1dfdc','#2e426b'),'fill-opacity':arrive(['match',['get','class'],
        ['industrial','railway','military'],1,['hospital','university','school','college','kindergarten'],.45,.7])}},
    {id:'bk-fields',type:'fill',...base('landuse'),minzoom:5,filter:green,paint:{'fill-color':park,'fill-opacity':arrive(1)}},
    // Marine sanctuaries would tint the open ocean green during its fade.
    {id:'bk-parks',type:'fill',...base('park'),minzoom:5,filter:['!',types('marine')],
      paint:{'fill-color':park,'fill-opacity':['interpolate',['linear'],['zoom'],5,0,5.7,.28,10,.63,14,.42]}},
    {id:'bk-forest',type:'fill',...base('landcover'),minzoom:5,filter:types('wood'),
      paint:{'fill-color':['interpolate',['linear'],['zoom'],13,leaf,14.5,lit('#649366','#12494d')],'fill-opacity':arrive(.97)}},
    {id:'bk-meadow',type:'fill',...base('landcover'),minzoom:5,
      filter:['!',types('wood','ice','sand','farmland','wetland')],paint:{'fill-color':park,'fill-opacity':arrive(1)}},
    cover('ice','#ffffff','#557389'),cover('sand','#f2debc','#41405a'),
    cover('farmland','#dfe9cb','#233e46'),cover('wetland','#a4d8cc','#184654'),
    {id:'bk-river',type:'line',...base('waterway'),minzoom:7,
      paint:{'line-color':water,'line-width':['interpolate',['exponential',1.55],['zoom'],7,.9,13,2.4,18,17]}},
    {id:'bk-bank',type:'line',...base('water'),minzoom:7,
      filter:['!',lakes],paint:{'line-color':water,'line-opacity':.65,
        'line-width':['interpolate',['exponential',1.45],['zoom'],7,1,14,2.2,19,12]}},
    {id:'bk-water',type:'fill',...base('water'),minzoom:5,filter:['!',lakes],paint:{'fill-color':water,'fill-opacity':arrive(1)}},
    {id:'bk-ponds',type:'fill',...base('water'),minzoom:5,filter:lakes,paint:{'fill-color':pond,'fill-opacity':arrive(1)}},
    {id:'bk-state',type:'line',...base('boundary'),minzoom:5,
      filter:['all',['<=',['coalesce',['get','admin_level'],10],4],['!=',['get','maritime'],1]],
      paint:{'line-color':lit('#8b86a3','#9293ac'),'line-dasharray':[3,2],'line-width':1.1,'line-opacity':['interpolate',['linear'],['zoom'],5,0,5.7,.57]}},
    {id:'bk-runway',type:'line',...base('aeroway'),minzoom:10,filter:types('runway','taxiway'),
      paint:{'line-color':lit('#c2c1be','#667080'),'line-width':['interpolate',['exponential',2],['zoom'],10,1,17,33]}},
    {id:'bk-wharf',type:'fill',...base('transportation'),minzoom:11,filter:types('pier','bridge'),
      paint:{'fill-color':lit('#ddd7d4','#414861')}},
    {id:'bk-rail',type:'line',...base('transportation'),minzoom:11.8,
      filter:['all',types('rail','transit'),['!=',['get','brunnel'],'tunnel']],
      paint:{'line-color':lit('#9998a1','#747d99'),'line-width':1.2,'line-dasharray':[3,1.6]}}
  ];
  const edges:LayerSpecification[]=[],streets:LayerSpecification[]=[];
  function road(id:string,minzoom:number,classes:string[],size:number,color:Expr,small=false) {
    for(const casing of [true,false]){
      if(small&&casing)continue;
      const major=size>=8;
      const edge=major?lit('#d7d6d3','#504c63'):lit('#e3e0dd','#344975');
      (casing?edges:streets).push({id:'bk-'+id+(casing?'-case':''),type:'line',...base('transportation'),minzoom,
        filter:['all',['==',['geometry-type'],'LineString'],types(...classes)],
        layout:{'line-cap':'round','line-join':'round'},
        paint:{'line-color':casing?edge:color,
          'line-blur':casing&&major?lightScale(.4,.5,.9,1.6,2):0,'line-blur-transition':{duration:0},
          'line-opacity':['case',['==',['get','brunnel'],'tunnel'],.29,casing?.66:small?.88:1],
          'line-width':roadWidth(size,casing)}});
    }
  }
  road('path',13,['track','path','pedestrian','footway','cycleway'],1.6,lit('#f8f3e6','#576486'),true);
  road('lane',11,['service','minor','unclassified','living_street','residential'],4.9,streetScale(lit('#b8bdc1','#40547b'),lit('#a2acb4','#495575')));
  road('secondary',8.25,['secondary','tertiary'],6.7,streetScale(lit('#a1abb3','#85676a'),lit('#a2acb4','#525873')));
  road('primary',6.4,['primary'],8.2,streetScale(lit('#999fa9','#986e60'),lit('#9da7b0','#5e5b6d')));
  road('express',5,['motorway','trunk'],expressSize,streetScale(lit('#919ba6','#b67f60'),lit('#99a3ad','#685f6b')));
  const floor:Expr=['coalesce',['get','render_height'],7];
  const houses=(id:string,paint:string,[day,night]:[string,string]):LayerSpecification=>({
    id,type:'fill-extrusion',...base('building'),minzoom:12,
    filter:['all',['!=',['get','hide_3d'],true],['==',paintOf,paint]],
    // MapLibre adds ambient light to this material. Match the resulting
    // roof to the low-rise survey in both themes, independent of height.
    paint:{'fill-extrusion-color':lit(day,night),
      'fill-extrusion-opacity':['case',['global-state','bk-streets'],1,0],
      'fill-extrusion-opacity-transition':{duration:180},
      'fill-extrusion-height':floor,
      'fill-extrusion-base':['coalesce',['get','render_min_height'],0],
      'fill-extrusion-vertical-gradient':true}
  });
  const layers:LayerSpecification[]=[...ground,...edges,
    // Over the curb and under the street, so no edge crosses the mouth.
    {id:drives,type:'fill',source:drives,minzoom:13,paint:{'fill-color':lightScale<Expr>(
      ...[0,.25,.5,.75,1].map((t):Expr=>['interpolate',['linear'],['literal',t],
        0,['to-color',['get','day'],'#a2acb4'],1,['to-color',['get','night'],'#495575']]) as [Expr,Expr,Expr,Expr,Expr])}},
    ...streets,
    {id:'bk-ferry',type:'line',...base('transportation'),minzoom:10,filter:types('ferry'),
      paint:{'line-dasharray':[3,3],'line-width':1.65,'line-opacity':.76,'line-color':lit('#218bb9','#4c94cc')}},
    {id:'bk-shadow',type:'fill',...base('building'),minzoom:12,
      filter:['!=',['get','hide_3d'],true],
      paint:{'fill-color':lit('#838699','#14254a'),'fill-translate-anchor':'map',
        'fill-translate':['interpolate',['exponential',1.85],['zoom'],12,['literal',[.55,.8]],16,['literal',[2.6,3.4]],20,['literal',[21,25]]],
        'fill-opacity':['case',['global-state','bk-streets'],.36,0],
        'fill-opacity-transition':{duration:180}}},
    houses('bk-houses','',plaster),
    // Only z14 tiles carry colors.
    ...Object.entries(paints).map(([name,pair])=>({...houses('bk-houses-'+name,name,pair),minzoom:13})),
    {id:'bk-waters',type:'symbol',...base('water_name'),minzoom:6,
      layout:{'text-field':key,'text-font':typeface,'text-letter-spacing':.09,'text-size':12.3,
        'symbol-placement':'line','symbol-spacing':490,'text-padding':14},
      paint:{'text-color':tone('#197699','#64abcf'),'text-halo-color':tone('#58bcdf','#0c347a'),'text-halo-width':1}},
    // Only parks and subway stops from the POI feed. The city renderer owns model captions.
    {id:'bk-park-names',type:'symbol',...base('poi'),minzoom:14,
      filter:nearby(['all',['has','name'],types('park','national_park','nature_reserve')]),
      layout:{'text-field':key,'text-font':bold,'text-size':13,'text-max-width':12,
        'text-padding':22,'symbol-sort-key':rank},
      paint:{...textPaint,'text-color':tone(...labelInk.park),'text-halo-width':1.5}},
    {id:'bk-station-names',type:'symbol',...base('poi'),minzoom:16,
      filter:nearby(['all',['has','name'],['==',['get','subclass'],'subway']]),
      // The dot marks the station, as it does in the city renderer.
      layout:{'text-field':['format',key,{},'\n●',{'font-scale':.75}],'text-font':bold,'text-size':12.2,'text-max-width':11,
        'text-anchor':'bottom','text-padding':20,'symbol-sort-key':rank},
      paint:{...textPaint,'text-color':tone(...labelInk.transit),'text-halo-width':1.5}},
    {id:'bk-street-names',type:'symbol',...base('transportation_name'),minzoom:13,
      filter:nearby(['all',['has','name'],['step',['zoom'],types('motorway','trunk','primary','secondary'),
        15,types('motorway','trunk','primary','secondary','tertiary'),
        17,types('motorway','trunk','primary','secondary','tertiary','minor','residential','unclassified','living_street')]]),
      layout:{'text-field':['get','name'],'text-font':bold,
        'text-size':['interpolate',['linear'],['zoom'],12,10.8,14,11.6,16,13.1,18,15.5,20,17.1],
        'text-letter-spacing':.012,'text-keep-upright':true,'text-pitch-alignment':'viewport',
        'text-max-angle':22,'symbol-placement':'line',
        'symbol-sort-key':['match',['get','class'],['motorway','trunk'],0,['primary','secondary'],1,'tertiary',2,3],
        'symbol-spacing':['interpolate',['linear'],['zoom'],12,760,16,540,19,420],'text-padding':14},
      paint:{...textPaint,'text-color':tone(...labelInk.road),'text-halo-color':tone(...labelInk.roadHalo),'text-halo-width':1.25,
        'text-opacity':.96}},
    {id:'bk-towns',type:'symbol',...base('place'),minzoom:5.3,maxzoom:13,
      filter:nearby(['step',['zoom'],types('state','country'),7.45,types('state','town'),10,types('town','village','hamlet')]),
      layout:{'text-field':key,'text-font':typeface,'text-size':['match',['get','class'],'town',13.4,'state',14,12],
        'text-padding':19,'symbol-sort-key':rank},paint:{...textPaint,'text-color':tone('#4f5565','#c1cbe1')}},
    {id:'bk-places',type:'symbol',...base('place'),minzoom:5,maxzoom:13,
      filter:nearby(types('city')),layout:{'text-field':key,'text-font':bold,
        'text-size':['interpolate',['linear'],['zoom'],5,['case',['<=',rank,2],16,13],10,
          ['case',['<=',rank,2],23,16],13,['case',['<=',rank,2],25,17]],
        'text-letter-spacing':.01,'text-padding':15,'symbol-sort-key':rank},
      paint:{...textPaint,'text-halo-width':2,'text-opacity':['interpolate',['linear'],['zoom'],5,0,5.36,1]}},
    // Native placement runs from the top down. Reserve the local canvas
    // labels first, without drawing a second copy of them.
    {id:space,type:'symbol',source:space,layout:{
      'text-field':['get','text'],'text-font':bold,'text-size':['get','size'],'text-rotate':['get','angle'],
      'text-max-width':0,'text-padding':5,'text-allow-overlap':true
    },paint:{'text-opacity':0}}
  ];
  return themedLayers(layers);
}

function themedLayers(layers:LayerSpecification[]) {
  // These colors already have an animation. A second transition would
  // lag behind the 3D layer, even on an instant theme change.
  for(const entry of layers){
    if(entry.type==='fill'||entry.type==='line'||entry.type==='fill-extrusion')
      entry.paint={...entry.paint,[entry.type+'-color-transition']:{duration:0}};
    if(entry.type==='symbol')
      entry.paint={...entry.paint,'text-color-transition':{duration:0},'text-halo-color-transition':{duration:0}};
  }
  return layers;
}

const coverId='bk-land-cover';

const earlyZoom=11.5;
const blockZoom:CalculateTileZoomFunction=(zoom,along,height,center)=>{
  const distance=Math.hypot(along,height);
  const detail=zoom-1.5*Math.log2(Math.max(1,distance/center));
  if(zoom<12.5)return detail;
  // Below map zoom 12 (zoom < 13 on the half-size source), tighten the horizon
  // cap so distant z13 tiles stay bounded at steep pitches.
  const reach=zoom<13?Math.max(1.5*center,6/2**13):Math.max(1.8*center,8/2**13);
  if(distance>reach)return detail;
  return Math.max(13,detail);
};
// At steep pitch the apparent area of a ground tile falls as distance³.
// Keep the host's adaptive detail beyond the neighborhoods in focus.
const buildingZoom:CalculateTileZoomFunction=(zoom,along,height,center)=>{
  const distance=Math.hypot(along,height);
  const detail=zoom-1.5*Math.log2(Math.max(1,distance/center));
  // The zoom passed here includes the extra level of the half-size source.
  // Its companion street grid must stay below z13 to avoid duplicate roofs.
  if(zoom<12.5)return detail;
  // A z12 tile has streets but no roofs. Keep the first eight z13 tile
  // widths in Mercator units, extending to cover the center on big screens.
  if(distance>Math.max(1.8*center,8/2**13))return detail;
  // Don't flatten towers at the center when z14 heights are available.
  return Math.max(zoom>=14&&distance<=1.3*center?14:13,detail);
};
type Coordinates=number[][][];
interface Outline extends RetainedWall {
  original:Coordinates;
  west:number;south:number;east:number;north:number;
  hidden?:boolean;
  detail?:boolean;
}
// Source queries include the tile buffer. Give the wall builder the
// visible rectangle so it can cut each edge as the host stencil would.
// Unknown tile metadata leaves the normal world extrusion untouched.
interface SourceTile {z:number;x:number;y:number}
function clipOf(city:CityManifest,{z,x,y}:SourceTile):NonNullable<RetainedWall['clip']>{
  const n=2**z,lat=(v:number)=>Math.atan(Math.sinh(Math.PI*(1-2*v/n)))*180/Math.PI;
  const [west,south]=toLocal(city,[x/n*360-180,lat(y+1)]);
  const [east,north]=toLocal(city,[(x+1)/n*360-180,lat(y)]);
  return [west,south,east,north];
}

function crosses(p:Outline,f:Pick<Outline,'west'|'east'|'south'|'north'>){
  return p.east>f.west&&p.west<f.east&&p.north>f.south&&p.south<f.north;
}

function sameRings(a:Coordinates,b:Coordinates) {
  return a.length===b.length&&a.every((ring,i)=>ring.length===b[i].length&&
    ring.every(([x,y],j)=>x===b[i][j][0]&&y===b[i][j][1]));
}

function outlineOf(city:CityManifest,original:Coordinates,id:number,height=0,base=0,clip?:RetainedWall['clip']):Outline {
  let west=Infinity,south=Infinity,east=-Infinity,north=-Infinity;
  const rings=original.map(ring=>ring.map(point=>{
    const p=toLocal(city,point as LngLat);
    west=Math.min(west,p[0]);south=Math.min(south,p[1]);
    east=Math.max(east,p[0]);north=Math.max(north,p[1]);
    return p;
  }));
  return {id,base,clip,original,height,rings,west,south,east,north};
}

function span(batch:Batch) {
  const field=batch.field!;
  const west=field.x+(batch.offset?.[0]??0),south=field.y+(batch.offset?.[1]??0);
  return {west,south,east:west+field.width*field.step,north:south+field.height*field.step,
    height:batch.offset?.[2],cover:field.cover};
}

// Broad survey polygons can represent a podium and lose the tower that
// rises from part of it. Preserve tall world features only when no custom
// model or similar-height roof occupies the same footprint. These heights
// refer to local grade, so only apply this check to flat-frame surveys.
function coveredTower(p:Outline,batches:readonly Batch[]){
  if(p.height<80)return true;
  for(let i=0;i<8;i++)for(let j=0;j<8;j++){
    const x=p.west+(i+.5)*(p.east-p.west)/8,y=p.south+(j+.5)*(p.north-p.south)/8;
    if(!inRoof(p,x,y))continue;
    if(batches.some(b=>b.field&&covered(b.field,x,y,b.landmark?1:p.height/1.5-1,b.offset)))return true;
  }
  return false;
}

function inRoof(p:Outline,x:number,y:number){
  if(!inside(x,y,p.rings[0]))return false;
  for(let i=1;i<p.rings.length;i++)if(inside(x,y,p.rings[i]))return false;
  return true;
}

// Compare roof areas. The common factor of two cancels in the ratio.
function roofArea(p:Outline){
  let area=0;
  for(const ring of p.rings){
    let sum=0;
    for(let i=0,j=ring.length-1;i<ring.length;j=i++){
      sum+=ring[j][0]*ring[i][1]-ring[j][1]*ring[i][0];
    }
    area+=ring===p.rings[0]?Math.abs(sum):-Math.abs(sum);
  }
  return area;
}

// An adjacent tile may contain only an eave, just outside the mask. Apply
// the existing footprint threshold in both directions. The covered roof
// must repeat enough of this piece, and the extension beyond that roof
// must be too small to count as another replacement on its own.
function repeatedEdge(p:Outline,parts:Outline[]){
  const clip=p.clip;
  if(!clip||!p.rings.length)return false;
  for(const q of parts){
    if(!q.hidden||!q.clip||q.height!==p.height||q.base!==p.base||
       q.clip.every((v,i)=>v===clip[i])||!crosses(p,q))continue;
    if(p.id!==q.id&&clip[0]!==q.clip[2]&&clip[2]!==q.clip[0]&&
       clip[1]!==q.clip[3]&&clip[3]!==q.clip[1])continue;
    let count=0,shared=0;
    for(let i=0;i<8;i++)for(let j=0;j<8;j++){
      const x=p.west+(i+.5)*(p.east-p.west)/8,y=p.south+(j+.5)*(p.north-p.south)/8;
      if(!inRoof(p,x,y))continue;
      count++;
      if(inRoof(q,x,y))shared++;
    }
    // The lot splitter assigns separate IDs on opposite sides of a tile
    // boundary. Different IDs need stronger evidence than an ordinary eave.
    if(!count||shared/count<(p.id===q.id?replaced:.8))continue;
    const area=roofArea(p);
    if(area>0&&(1-shared/count)*area<replaced*roofArea(q))return true;
  }
  return false;
}

function atEdge(p:Outline){
  if(!p.clip)return false;
  const [w,s,e,n]=p.clip;
  return p.west<w||p.south<s||p.east>e||p.north>n;
}

/** A single upload can change dozens of visible fields in sequence.
 * Keep only the current world fragments and recheck roofs where a field
 * entered, left, moved, or yielded some of its coverage to finer tiles. */
export function surveyMatcher(paint?:(city:CityManifest,walls:readonly RetainedWall[])=>void){
  let painted:Outline[]=[],excluded:readonly number[]=[];
  let previous:CityManifest|undefined,hidden:number[]=[];
  let shapes=new Map<number,Outline[]>(),fields=new Map<Batch,ReturnType<typeof span>>();
  return (city:CityManifest,batches:readonly Batch[],changed:boolean,
          query:()=>ReturnType<Host['querySourceFeatures']>,lots:readonly number[]=[])=>{
    if(previous!==city){shapes.clear();painted=[];previous=city;changed=true;}
    const dirty:ReturnType<typeof span>[]=[];
    const current=new Map<Batch,ReturnType<typeof span>>();
    for(const batch of batches){
      if(!batch.field)continue;
      const next=span(batch),old=fields.get(batch);
      current.set(batch,next);
      if(!old)dirty.push(next);
      else if(old.west!==next.west||old.south!==next.south||old.height!==next.height||old.cover!==next.cover)
        dirty.push(old,next);
      fields.delete(batch);
    }
    for(const old of fields.values())dirty.push(old);
    fields=current;
    if(!changed&&!dirty.length&&(!paint||lots.length===excluded.length&&lots.every((id,i)=>excluded[i]===id)))return hidden;
    excluded=lots;
    if(changed){
      const next=new Map<number,Outline[]>(),clips=new Map<SourceTile,NonNullable<RetainedWall['clip']>>();
      for(const feature of query()){
        const {id,geometry:g,properties}=feature;
        const {tile}=feature as {tile?:SourceTile};
        if(typeof id!=='number')continue;
        const polygons=g.type==='Polygon'?[g.coordinates]:g.type==='MultiPolygon'?g.coordinates:[];
        const list=next.get(id)??[];
        const height=city.surveyContext&&!city.terrain?Number(properties?.render_height)||0:0;
        let clip:RetainedWall['clip'];
        if(paint&&tile&&height>0&&properties?.hide_3d!==true){
          clip=clips.get(tile);
          if(!clip)clips.set(tile,clip=clipOf(city,tile));
        }
        const base=clip?Number(properties?.render_min_height??0):0;
        for(const p of polygons){
          const old=shapes.get(id)?.[list.length];
          const same=old&&old.height===height&&old.base===base&&
            (old.clip===clip||clip?.every((v,i)=>v===old.clip?.[i]))&&sameRings(p,old.original);
          list.push(same?old:outlineOf(city,p,id,height,base,clip));
        }
        if(!polygons.length)list.push(outlineOf(city,[],id));
        next.set(id,list);
      }
      shapes=next;
    }
    hidden=[];
    const walls:Outline[]=[];
    const edges=new Map<number,Outline[]>(),pending:number[]=[];
    const omitted=new Set(paint?excluded:[]);
    const lotsInView=paint?excluded.flatMap(id=>shapes.get(id)??[]):[];
    // Keep the world ID for any distinct uncovered roof, including one
    // added when a neighboring tile enters the view.
    for(const [id,list] of shapes){
      const start=walls.length;
      let uncovered=false,matched=false,edge=false;
      for(const p of list){
        // A neighboring overzoom tile can include only the buffer around
        // a building. Its stencil never draws that fragment. A buffer or
        // a collapsed ring must neither veto a match nor authorize one.
        if(city.surveyContext&&p.rings.length){
          if(p.west===p.east||p.south===p.north)continue;
          if(p.clip){
            const [w,s,e,n]=p.clip;
            if(p.west>=e||p.east<=w||p.north<=s||p.south>=n)continue;
          }
        }
        if(p.hidden===undefined||dirty.some(f=>crosses(p,f))){
          p.hidden=surveyReplaces(p.rings,batches)&&coveredTower(p,batches);
          // Decoration never contributes a field to the coverage test.
          if(p.clip&&p.height>=30&&!p.hidden&&p.base>=0&&p.height-p.base>=3){
            p.detail=batches.some(b=>{
              const f=fields.get(b);
              return f&&crosses(p,f);
            });
          }else p.detail=false;
        }
        if(atEdge(p)){
          if(p.hidden){
            let group=edges.get(p.height);
            if(!group)edges.set(p.height,group=[]);
            group.push(p);
          }else edge=true;
        }
        if(p.hidden){matched=true;continue;}
        uncovered=true;
        if(!p.detail||omitted.has(id))continue;
        // A lot can replace a tower in one tile while a buffered sliver
        // still has its old ID in the next. Don't light up the seam.
        if(!lotsInView.some(q=>q.height===p.height&&crosses(p,q)))walls.push(p);
      }
      if(matched&&(!uncovered||list.every(p=>p.hidden!==false||repeatedEdge(p,list)))){
        // A repeated edge must not leave a strip of lit windows behind.
        walls.length=start;
        hidden.push(id);
      }else if(edge)pending.push(id);
    }
    // Only compare pieces that straddle a tile edge. A separate wing or
    // even one unmatched neighbor sharing the feature ID vetoes removal.
    if(edges.size&&pending.length){
      const repeated=new Set<number>();
      for(const id of pending){
        const parts=shapes.get(id)!;
        if(parts.every(p=>p.hidden===true||atEdge(p)&&repeatedEdge(p,edges.get(p.height)??[]))){
          repeated.add(id);
          hidden.push(id);
        }
      }
      if(repeated.size){
        let kept=0;
        for(const wall of walls)if(!repeated.has(wall.id))walls[kept++]=wall;
        walls.length=kept;
      }
    }
    if(paint&&(painted.length!==walls.length||walls.some((part,i)=>painted[i]!==part))){
      paint(city,walls);
      painted=walls;
    }
    return hidden;
  };
}

type HostRoof={id:number;rings:LngLat[][]};

/** One host feature can span several active lots. Evaluate the union in
 * one local frame so overlapping masks only contribute once. An unrelated
 * roof sharing the ID must still veto the filter. */
export function replacedRoofs(sites:readonly Region[],houses:HostRoof[]){
  if(!sites.length)return [];
  const point=(p:LngLat)=>local(sites[0],p);
  const footprints=sites.filter(r=>r.replace?.length).map(r=>r.replace!.map(ring=>ring.map(point)));
  if(!footprints.length)return [];
  const hits=new Set<number>(),keep=new Set<number>();
  for(const {id,rings} of houses){
    if(keep.has(id))continue;
    if(rings.length&&rings.every(ring=>sharedCoverage(ring.map(point),footprints)>=replaced))hits.add(id);
    else keep.add(id);
  }
  return [...hits].filter(id=>!keep.has(id));
}

/** Keep host buildings for legacy packs and views spanning the edge of a grid. */
export function ownsBuildings(map:Host,city?:CityManifest){
  if(!city?.buildingGrid||!city.surveyContext||map.getZoom()<12)return false;
  const [west,south,east,north]=city.bounds;
  const bounds=map.getBounds();
  const [x,y]=local(city,bounds.getSouthWest().toArray());
  const [u,v]=local(city,bounds.getNorthEast().toArray());
  return x>=west&&y>=south&&u<=east&&v<=north&&x<=u;
}

/** Only the stock style is managed. Nothing mutates a caller's style. */
export function bindWorld(map:Host,layer:TiltshiftLayer,source:WorldSource,labels=true,_tiles?:string,cover?:string) {
  const layers=planetLayers();
  const express=layers.filter(l=>l.id==='bk-express'||l.id==='bk-express-case');
  let divided=false;
  // Balance cool ambient light with the sun so upward-facing roofs stay
  // neutral. Hosts before 6.23 have one light for both, set in worldStyle.
  const [major,minor]=map.version.split('.').map(Number);
  if(major>6||major===6&&minor>=23)map.setLight({
    anchor:'map',position:[1.3,308,39],color:'#ffe6ad',intensity:.38,
    'ambient-color':'#d6e3ff','ambient-intensity':.74
  });
  let live=false,scheduled=false,started=false,earlyBlocks=false;
  let streets=false,openingTimer=0;
  let skipped:Region|undefined;
  let retireTimer=0,edgeTimer=0,deadline=0;
  const cityNames=['bk-street-names','bk-park-names','bk-station-names'];
  const roofs=layers.filter(l=>'source-layer' in l&&l['source-layer']==='building');
  let owned=false;
  let localNames=false;
  const show=(id:string,visible:boolean)=>{
    if(localNames&&cityNames.includes(id))visible=false;
    if(owned&&roofs.some(l=>l.id===id||l.id+'-blocks'===id))visible=false;
    if(map.getLayer(id))map.setLayoutProperty(id,'visibility',visible?'visible':'none');
  };
  // OpenFreeMap's first building footprints are in z13. At 12.5 we
  // can get them with the streets by rounding to the nearest tile zoom.
  // Keep z14's individual roofs on their normal street-level schedule.
  const detail=()=>{
    if(source!==OPENFREEMAP)return;
    const vectors=map.getSource(planet),zoom=map.getZoom();
    if(!vectors)return;
    vectors.roundZoom=zoom>=12.5&&zoom<13;
    vectors.calculateTileZoom=zoom>=12?buildingZoom:undefined;
    // At 11.5–12.5 only the buildings need a finer grid. Isolate the
    // half-size tiles so they can't change line widths or label spacing.
    const early=!owned&&live&&streets&&zoom>=earlyZoom&&zoom<12.5;
    if(earlyBlocks===early)return;
    earlyBlocks=early;
    if(early&&!map.getSource(blocks)){
      map.addSource(blocks,{type:'vector',url:source,minzoom:13,maxzoom:13});
      const grid=map.getSource(blocks)!;
      grid.tileSize=256;
      grid.calculateTileZoom=blockZoom;
      // This grid only has roofs, and the survey hides them. Test at z12,
      // where its edge is softest, so zooming can't uncover a skipped tile.
      // Above 60 degrees a tall roof can lean out past that edge.
      const known=grid.hasTile?.bind(grid);
      let region:Region|undefined,hidden=new Map<string,boolean>();
      grid.hasTile=tile=>{
        if(known&&!known(tile))return false;
        const above=layer.opaqueRegion;
        if(!above||map.getPitch()>60)return true;
        if(region!==above){region=above;hidden=new Map();}
        const {canonical}=tile,key=canonical.z+'/'+canonical.x+'/'+canonical.y;
        let under=hidden.get(key);
        if(under===undefined)hidden.set(key,under=hidesTile(above,canonical,12));
        if(under)skipped=above;
        return !under;
      };
    }
    for(const entry of layers){
      if((entry.type!=='fill'&&entry.type!=='fill-extrusion')||entry['source-layer']!=='building'||
        entry.id.startsWith('bk-houses-'))continue;
      const id=entry.id+'-blocks';
      if(early&&!map.getLayer(id)){
        const full=entry.type==='fill'?.36:1;
        const opacity:Expr=['interpolate',['linear'],['zoom'],
          earlyZoom,0,12,['case',['global-state','bk-streets'],full,0]];
        const paint=entry.type==='fill'?{'fill-opacity':opacity}:{'fill-extrusion-opacity':opacity};
        map.addLayer({...entry,id,source:blocks,minzoom:earlyZoom,paint:{...entry.paint,...paint}},entry.id);
      } else show(id,early);
    }
  };
  let request:AbortController|undefined;
  let retryAt=0;
  const startCover=()=>{
    if(!cover||request||map.getLayer(coverId)||performance.now()<retryAt)return;
    const {signal}=request=new AbortController();
    coverIndex(cover,signal).then(index=>{
      if(signal.aborted||!map.getLayer(layer.id))return;
      if(!map.getSource(coverId))map.addSource(coverId,{
        type:'raster',tiles:[cover+'{z}/{x}/{y}.png'],tileSize:index.tileSize,
        minzoom:index.minzoom,maxzoom:index.maxzoom,attribution:coverCredit(cover)
      });
      map.getSource<RasterTileSource>(coverId)!.hasTile=tile=>hasCover(index,tile.canonical);
      // National parks include deserts and bare rock. Their green boundary
      // fill stays underneath real cover, with water and roads on top.
      const before=['bk-river',layer.id+'-ink-start',layer.id].find(id=>map.getLayer(id));
      // Match WorldCover's tree green (#89c180) to the lit canopy
      // on each side. Nearby trees cast deeper shadows. At dusk the
      // ground warms and loses saturation before the night blue arrives.
      map.addLayer({id:coverId,type:'raster',source:coverId,minzoom:5,
        layout:{visibility:live?'visible':'none'},
        paint:{
          'raster-fade-duration':180,
          'raster-opacity':['interpolate',['linear'],['zoom'],5,0,
            6.5,['case',['global-state','bk-streets'],.78,0],10,['case',['global-state','bk-streets'],.92,0]],
          'raster-brightness-max':['interpolate',['linear'],['zoom'],
            13,lightScale(1,1,.86,.61,.4),14.5,lightScale(.89,.93,.79,.57,.38)],
          'raster-hue-rotate':lightScale(0,-20,-12,60,72),
          'raster-saturation':lightScale(0,-.26,-.52,-.36,.53),
          'raster-brightness-max-transition':{duration:0},
          'raster-hue-rotate-transition':{duration:0},
          'raster-saturation-transition':{duration:0}
        }},before);
    }).catch(error=>{
      retryAt=performance.now()+30000;
      if(!signal.aborted)console.warn('Land cover unavailable',error);
    }).finally(()=>{request=undefined;});
  };
  // The street grid just painted. Start roofs and vegetation together
  // on the next frame, independently of when either download finishes.
  const opening=()=>{
    if(!live||!map.getLayer(layer.id)||!map.isSourceLoaded(planet))return;
    clearTimeout(openingTimer);
    map.off('render',opening);
    streets=true;
    map.setGlobalStateProperty('bk-streets',true);
    detail();
    layer.setWorldGround('ready');
  };
  // A stalled source must not hide available survey data. A late street
  // grid still goes through the normal render order when it arrives.
  const startGround=()=>{
    streets=false;
    map.setGlobalStateProperty('bk-streets',false);
    layer.setWorldGround('loading');
    map.on('render',opening);
    openingTimer=window.setTimeout(()=>{
      if(map.getLayer(layer.id))layer.setWorldGround(undefined);
    },3000);
  };
  // Keep the host visible through the initial survey load. The first batch
  // can arrive on a stationary map without a camera or region change.
  const canOwn=()=>source===OPENFREEMAP&&!!layer.infillCity?.buildingGrid&&
    !!layer.infillBatches?.length&&ownsBuildings(map,layer.infillCity);
  const sync=(settled=false)=>{
    scheduled=false;
    if(edgeTimer){clearTimeout(edgeTimer);edgeTimer=0;}
    if(!map.getLayer(layer.id))return;
    const infill=!!source&&layer.surveyInfill;
    const next=canOwn();
    if(owned!==next){
      owned=next;
      match=undefined;
      tilesChanged=true;
      checkAfter=0;
      layer.setWorldInfill(false);
      for(const roof of roofs)show(roof.id,live);
      detail();
    }
    layer.setWorldInfill(infill&&!owned);
    // Only the stock vector source and explicit building surveys opt in.
    // Set both widths before adding the layers on a direct visit. Change
    // already-loaded layers only when crossing a survey boundary.
    const separate=infill&&source===OPENFREEMAP&&layer.infillCity?.surveyContext===true;
    if(separate!==divided){
      divided=separate;
      for(const entry of express)if(entry.type==='line'){
        const width=roadWidth(expressSize,entry.id==='bk-express-case',divided);
        entry.paint={...entry.paint,'line-width':width};
        if(map.getLayer(entry.id))map.setPaintProperty(entry.id,'line-width',width);
      }
    }
    const need=!!(source||cover)&&(!layer.covered||infill)&&map.getZoom()>=4.55;
    if(need&&retireTimer){clearTimeout(retireTimer);retireTimer=0;}
    if(!need)deadline=0;
    if(need===live){
      if(live)startCover();
      return;
    }
    // At steep pitches a few pixels along the horizon can pass in and
    // out of coverage in a single swipe. Keep the bundled map underneath.
    // Start vectors immediately if the opening reaches the inner viewport,
    // or after a short quiet period even if the finger is still down.
    // A long pan along the same border gets detail within one second.
    if(need&&!settled&&layer.city&&map.getZoom()>=11.7){
      const region=layer.catalog?.cities.find(r=>r.id===layer.city);
      // The wider blend reaches farther into the viewport than the
      // catalog cut itself. Delay only a fringe around the central 75%.
      if(region&&survey(map,[region],1/8)?.full){
        const now=performance.now();
        deadline||=now+1000;
        if(now<deadline){
          edgeTimer=window.setTimeout(()=>sync(true),Math.min(150,deadline-now));
          return;
        }
      }
    }
    deadline=0;
    // Keep the same style and decoded vectors on a brief reversal.
    // Once local ground covers the screen, a long swipe should no
    // longer keep the hidden world downloading in the background.
    if(!need){
      if(!retireTimer)retireTimer=window.setTimeout(()=>{
        retireTimer=0;
        if(!map.getLayer(layer.id)||(!layer.covered&&map.getZoom()>=4.55))return;
        if(layer.covered){
          // Coverage describes the survey footprint. It can become true
          // while the first local image is still on the wire.
          const {groundTiles,overview,pending}=layer.getStats();
          if(!groundTiles&&!overview){if(pending)queue();return;}
        }else if(map.isMoving()){queue();return;}
        live=false;
        if(source){
          clearTimeout(openingTimer);
          map.off('render',opening);
          layer.setWorldGround(undefined);
        }
        detail();
        for(const entry of layers)show(entry.id,false);
        show(coverId,false);
      },800);
      return;
    }
    live=need;
    if(source)startGround();
    if(need&&source&&!map.getSource(planet)){
      map.addSource(planet,typeof source==='string'?{type:'vector',url:source}:source!);
      map.addSource(space,{type:'geojson',data:{type:'FeatureCollection',features:[]}});
      map.addSource(drives,{type:'geojson',data:{type:'FeatureCollection',features:[]}});
      // Only the ground passes through the survey mask. Keep every
      // glyph above it and preserve the order of caller-owned layers.
      const start=layer.id+'-ink-start';
      const order=map.getLayersOrder(),above=order[order.indexOf(layer.id)+1];
      let before=map.getLayer(start)?start:layer.id;
      for(const entry of layers){
        if(entry.id==='bk-houses')before=layer.id;
        map.addLayer(entry,entry.type==='symbol'?above:before);
        if(owned&&roofs.includes(entry))show(entry.id,false);
        if(entry.type==='symbol')show(entry.id,labels);
      }
    } else {
      for(const entry of layers)show(entry.id,live&&(entry.type!=='symbol'||labels));
    }
    detail();
    if(map.getLayer(coverId))show(coverId,true);
    else startCover();
  };
  const queue=()=>{if(started&&!scheduled){scheduled=true;queueMicrotask(sync);}};
  const names=(event?:Event)=>{
    if(event)labels=(event as CustomEvent<boolean>).detail;
    for(const id of ['bk-countries','bk-cities'])show(id,labels);
    for(const entry of layers)if(entry.type==='symbol')show(entry.id,live&&labels);
  };
  // The ground anchors travel with the map. Only send a new layout
  // when names change, rotate or resize, never for each frame of a fade.
  let previous:TiltshiftLayer['captions']|undefined,signature='';
  // Fit the world around the lot on screen: join its driveway to a street
  // and leave out the buildings that its model replaces. Tiles below z14
  // are too coarse for either. While something is missing, look again now
  // and then rather than on every frame.
  interface Fit {drives:Drive[];hidden:number[];done?:boolean}
  const fits=new Map<Region,Fit>(),apart=new Set<Region>();
  let nextLook=0,soon:number|undefined;
  let active:Region[]=[],hostRoofs:number[]=[],refreshRoofs=false;
  const look=(region:Region,streets:()=>LngLat[][]):Fit=>{
    const found=(region.access??[]).map(a=>driveway(region,a,streets()));
    return {drives:found,hidden:region.replace?[plotID(region)]:[],done:found.every(d=>d.properties.joined)};
  };
  let match:ReturnType<typeof surveyMatcher>|undefined,tilesChanged=true,checkAfter=0;
  const changed=(event:{sourceId?:string;sourceDataType?:string;tile?:unknown})=>{
    if(event.sourceId===planet&&(event.tile||event.sourceDataType==='content')){
      tilesChanged=true;
      refreshRoofs=true;
    }
  };
  map.on('sourcedata',changed);
  const replacements=(near:boolean,lots:number[])=>{
    const city=layer.infillCity,batches=layer.infillBatches;
    if(!near||!city||!batches){
      if(match&&city&&source===OPENFREEMAP)layer.setWorldWalls(city,[]);
      match=undefined;
      return [];
    }
    match??=surveyMatcher(source===OPENFREEMAP?(c,walls)=>layer.setWorldWalls(c,walls):undefined);
    // Relayout also fires a per-tile source event for our own filters.
    // Collect the burst, always accepting the final state when loaded.
    const changed=tilesChanged&&(performance.now()>=checkAfter||map.isSourceLoaded(planet));
    if(changed){tilesChanged=false;checkAfter=performance.now()+180;}
    return match(city,batches,changed,()=>map.querySourceFeatures(planet,{sourceLayer:'building'}),lots);
  };
  let movingCity:CityManifest|undefined,filterAfter=0;
  const fit=(lots:readonly Region[])=>{
    const near=map.getZoom()>=14,sites=lots.filter(r=>r.access||r.replace),now=performance.now();
    // Changing the hidden IDs relays out every building layer. During a
    // continuous move, collect uploads for a few frames before the next
    // relayout. New cities, zoom crossings and the final frame run at once.
    const city=layer.infillCity;
    if(near&&!sites.length&&source===OPENFREEMAP&&city?.surveyContext&&layer.infillBatches&&map.isMoving()){
      if(movingCity===city&&now<filterAfter)return;
      movingCity=city;
    }else movingCity=undefined;
    // A shared podium is only replaced while its contributing sites are
    // present. Invalidate on departure as well as arrival, even when still.
    if(active.length!==sites.length||active.some(r=>!sites.includes(r))){
      active=sites;
      hostRoofs=[];
      nextLook=0;
      refreshRoofs=true;
    }
    // Its own id can hide a building before anybody looks at the tiles.
    for(const r of sites)if(!fits.has(r))fits.set(r,{drives:[],hidden:r.replace?[plotID(r)]:[]});
    const open=near?sites.filter(r=>!fits.get(r)!.done&&map.getBounds().contains(r.origin)):[];
    // A new lot gets its first look also when the map has come to rest.
    const refresh=near&&refreshRoofs&&sites.some(r=>r.replace?.length&&fits.get(r)?.done!==undefined);
    if(now<nextLook&&soon===undefined&&(refresh||open.some(r=>fits.get(r)!.done===undefined)))
      soon=window.setTimeout(()=>{soon=undefined;map.triggerRepaint();},nextLook-now);
    if((open.length||refresh)&&now>=nextLook&&map.isSourceLoaded(planet)){
      nextLook=performance.now()+500;
      let ways:LngLat[][]|undefined;
      const streets=()=>ways??=map.querySourceFeatures(planet,{sourceLayer:'transportation',
        filter:['all',types(...driven),['!',['in',['get','brunnel'],['literal',['tunnel','bridge']]]]]}).flatMap(({geometry:g})=>
        (g.type==='LineString'?[g.coordinates]:g.type==='MultiLineString'?g.coordinates:[]) as LngLat[][]);
      const buildings=()=>map.querySourceFeatures(planet,{sourceLayer:'building'}).flatMap(({id,geometry:g})=>
        typeof id!=='number'?[]:[{id,rings:(g.type==='Polygon'?[g.coordinates[0]]:
          g.type==='MultiPolygon'?g.coordinates.map(p=>p[0]):[]) as LngLat[][]}]);
      for(const r of open)fits.set(r,look(r,streets));
      const ready=sites.filter(r=>r.replace?.length&&fits.get(r)?.done!==undefined);
      if(ready.length)hostRoofs=replacedRoofs(ready,buildings());
      refreshRoofs=false;
    }
    // The new filter reaches the tiles in the next frame. Wait until they
    // have dropped the old building, then let its neighbors cover the lot.
    for(const r of apart)if(!near||!sites.includes(r))apart.delete(r);
    if(fresh)fresh=false;
    else if(near&&sites.some(r=>fits.has(r)&&!apart.has(r))&&map.isSourceLoaded(planet)
        &&hostRoofs.every(id=>without.includes(id)))
      for(const r of sites)if(fits.get(r)?.hidden.every(id=>without.includes(id)))apart.add(r);
    layer.setWorldDepth(r=>apart.has(r));
    const found=sites.flatMap(r=>fits.get(r)??[]);
    // New data draws a frame, and a frame leads back here.
    const paved=JSON.stringify(found.flatMap(f=>f.drives));
    if(paved!==drawn){
      drawn=paved;
      map.getSource<GeoJSONSource>(drives)?.setData({type:'FeatureCollection',features:found.flatMap(f=>f.drives)});
    }
    const omitted=found.flatMap(f=>f.hidden).concat(near?hostRoofs:[]);
    const hidden=[...new Set([...omitted,...replacements(near,omitted)])].sort((a,b)=>a-b);
    if(hidden.join()===without.join())return;
    if(movingCity)filterAfter=now+67;
    without=hidden;fresh=true;
    for(const entry of layers)if('source-layer' in entry&&entry['source-layer']==='building'){
      const own=entry.filter as FilterSpecification;
      map.setFilter(entry.id,hidden.length?['all',own,['!',['in',['id'],['literal',hidden]]]] as FilterSpecification:own);
    }
  };
  let without:number[]=[],drawn='[]',fresh=false;
  const reserve=()=>{
    // MapLibre asks for tiles when the camera or the data changes. The
    // city can also leave a still map. Then ask for the skipped roofs.
    if(skipped&&layer.opaqueRegion!==skipped){
      skipped=undefined;
      map.fire('data',{dataType:'source',sourceId:blocks});
    }
    if(!live||!source)return;
    // The horizon can need world tiles even when the city already labels
    // the foreground. Don't fill its intentional gaps with a second layout.
    const region=layer.city&&layer.catalog?.cities.find(r=>r.id===layer.city);
    const useCity=!!region&&coverageAt(region,...local(region,map.getCenter().toArray()))>=solidAt(map.getZoom(),region);
    if(owned!==canOwn())queue();
    if(!owned)fit(layer.regions);
    if(localNames!==useCity){
      localNames=useCity;
      for(const id of cityNames)show(id,labels);
    }
    const list=layer.captions;
    if(list===previous)return;
    previous=list;
    const visible=list.filter(p=>p.opacity>.15);
    const next=visible.map(p=>p.key+' '+Math.round(p.angle*9)+' '+Math.round(p.size)).join('/');
    if(next===signature)return;
    signature=next;
    map.getSource<GeoJSONSource>(space)?.setData({type:'FeatureCollection',features:visible.map(p=>({
      type:'Feature',geometry:{type:'Point',coordinates:map.unproject([p.x,p.y]).toArray()},
      properties:{text:p.text,size:p.size+1,angle:p.angle*180/Math.PI}
    }))});
  };
  map.on('render',reserve);
  let frame=0,waiting:(()=>void)|undefined;
  const stopLight=()=>{
    cancelAnimationFrame(frame);
    if(waiting)map.off('render',waiting);
    waiting=undefined;
  };
  const recolor=(event:Event)=>{
    if(!map.getLayer('bk-sea'))return;
    stopLight();
    const theme=layer.getTheme(),to=+(theme==='night'),from=Number(map.getGlobalState()['bk-light']);
    const target=to?nightRelief:relief,previous=to?relief:nightRelief;
    const duration=(event as CustomEvent<number>).detail;
    const globe=map.getZoom()<reliefLimit;
    const animate=duration>0&&(live||globe)&&from!==to;
    show(target,true);
    const begin=()=>{
      const start=performance.now();
      const step=()=>{
        const t=animate?Math.min(1,(performance.now()-start)/duration):1;
        const light=mix(from,to,ease(t));
        map.setGlobalStateProperty('bk-light',light);
        const dark=darkLabels(light);
        if(map.getGlobalState()['bk-night']!==dark)map.setGlobalStateProperty('bk-night',dark);
        if(t<1)frame=requestAnimationFrame(step);
        else show(previous,false);
      };
      step();
    };
    // Let the host select and decode the new tiles at zero opacity before
    // starting the clock. A reversal can reuse both already visible passes.
    if(animate&&globe&&(from===0||from===1)){
      waiting=()=>{
        if(map.getZoom()<reliefLimit&&!map.isSourceLoaded(target))return;
        stopLight();
        begin();
      };
      map.on('render',waiting);
      map.triggerRepaint();
    }else begin();
  };
  layer.addEventListener('region',queue);
  layer.addEventListener('coverage',queue);
  layer.addEventListener('labels',names);
  layer.addEventListener('theme',recolor);
  map.on('zoom',detail);
  map.on('move',queue);
  map.on('remove',()=>{
    map.off('sourcedata',changed);
    layer.removeEventListener('region',queue);
    request?.abort();
    clearTimeout(openingTimer);
    map.off('render',opening);
    clearTimeout(edgeTimer);
    clearTimeout(retireTimer);
    stopLight();
    map.off('move',queue);
    map.off('render',reserve);
    map.off('zoom',detail);
    layer.removeEventListener('coverage',queue);
    layer.removeEventListener('labels',names);
    layer.removeEventListener('theme',recolor);
  });
  if(!labels)names();
  return ()=>{started=true;sync();};
}
