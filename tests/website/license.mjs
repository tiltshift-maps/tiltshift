// Build the license gallery's data and page from the audit.
// Run audit.py and portraits.mjs first, then node tests/website/license.mjs.
// A new building or dataset needs no edit here unless its terms are new.
import {access,mkdir,readFile,stat,writeFile} from 'node:fs/promises';
import {buildingNumbers} from './nyc.mjs';

const audit=JSON.parse(await readFile('tests/website/audit.json','utf8'));
const {models,cities,live}=audit,out='site/home/license/';
for(const m of models)if(!m.rebuilt||!m.onDisk||!m.recipeMatches||m.otherInputs.length||m.license!=='MIT')throw Error('Audit failed for '+m.id);
if(!live||Object.keys(live.buildings).length!==live.cited)throw Error('Building records are missing. Run the audit with --live');
for(const [key,grant] of Object.entries(live.grants)){
  const [city,id]=key.split('/'),d=cities[city][id];
  const valid=d.terms==='PDDL-1.0'?/^(odc-pddl|PDDL)$/.test(grant):grant===(d.terms==='CC-BY-4.0'?d.terms:'official');
  if(!valid)throw Error('Unexpected live grant '+key+' '+grant);
}

const regions=JSON.parse(await readFile('tiles/catalog.json','utf8')).cities;
const place={...Object.fromEntries(regions.map(c=>[c.id,c.name])),'new-york':'New York',boston:'Boston','san-francisco':'San Francisco',austin:'Austin','washington-dc':'Washington, DC'};
// Plain summaries of each publisher's own terms, read on their sites.
const terms={
  'CC-BY-4.0':['CC BY 4.0','Keep the attribution and indicate changes'],
  'Austin-Open-Data':['Austin Open Data','Credit the City of Austin and the source department'],
  'NYC-Open-Data':['NYC Open Data','No restrictions on use'],
  'PDDL-1.0':['Public Domain Dedication','Commercial use allowed'],
  'US-Public-Domain':['U.S. public domain','Free to use'],
  'MassGIS-Open':['MassGIS open data','Commercial use allowed'],
  'NOAA-9842':['NOAA survey record','Credit Ayres Associates and SEWRPC. For illustration only.'],
  'NOAA-9306':['NOAA public survey','No access limits'],
  'NOAA-4921':['NOAA public survey','No access limits']
};
const publishers={'data.cityofnewyork.us':'City of New York','data.boston.gov':'City of Boston','www.bostonplans.org':'City of Boston','data.sf.gov':'City of San Francisco',
  'www.census.gov':'U.S. Census Bureau','www.mass.gov':'MassGIS','noaa-nos-coastal-lidar-pds.s3.amazonaws.com':'NOAA'};
const kinds=[[/^atx-surfaces$/,'Paths, pools, courts and paved surfaces'],[/^atx-addresses$/,'Site identification'],
  [/footprint|bos-3d$|buildings$/,'Building shapes and heights'],[/-model$/,'Roof shapes'],[/pluto/,'Building age and size'],[/tree/,'Trees'],[/landcover/,'Lawns and tree cover'],
  [/sidewalk|curb|plaza/,'Sidewalks and plazas'],[/roadbed|centerline|-row$|median/,'Streets'],[/cooling|tanks/,'Rooftop details'],[/dem$/,'Terrain'],[/lidar|hudson/,'Roof, bridge and ground heights'],
  [/tiger/,'Roads, rail and water'],[/water|shore|pier|pool|-land$|boro/,'Water, shoreline and city limits'],[/park|play|field|green|trail/,'Parks and paths'],[/bike/,'Bike routes'],
  [/seat|furniture/,'Street furniture'],[/lamp|signal/,'Street lights and signals'],[/rail|station/,'Rail lines and stations']];
const titles={'nyc-footprints':'Building Footprints','bos-furniture':'Park Features','bos-trees':'City Trees','bos-land':'City Boundary','bos-centerline':'Street Segments',
  'usgs-lidar':'3D Elevation Program lidar','usgs-dem':'3D Elevation Program terrain',hudson:'3D Elevation Program lidar, New Jersey',tiger:'TIGER/Line® 2025','nyc-lidar':'New York City lidar, 2017','hudson-2014':'New Jersey lidar, 2014',
  'nyc-tanks':'Drinking Water Tank Inspections','sf-fields':'Recreation Areas','sf-trail':'Park Paths'};
const title=(key,d)=>titles[key]||(d.terms==='Austin-Open-Data'?d.name.split(' · ').at(-1):d.name).replace(/^NYC Planimetric Database: /,'').replace(/ \(.*?\)$/,'').replace(/^U\.S\. Census Bureau /,'');
const datasets=Object.entries(cities).flatMap(([city,all])=>Object.entries(all).map(([key,d])=>{
  const kind=kinds.find(k=>k[0].test(key)),host=new URL(d.url).hostname;
  if(d.terms==='CC-BY-4.0'){
    if(live.grants[city+'/'+key]!==d.terms||!d.credit)throw Error('Missing live attribution for '+key);
    return {key,city,name:d.name,by:d.credit.split(' — ')[0],use:d.use,credit:d.credit,
      license:terms[d.terms][0],allows:terms[d.terms][1],url:d.url,terms:d.termsUrl};
  }
  if(!terms[d.terms]||!kind)throw Error('Describe dataset '+key);
  const by=d.terms==='Austin-Open-Data'?d.name.split(' · ')[0]:publishers[host]||'U.S. Geological Survey';
  return {key,city,name:title(key,d),by,use:kind[1],...(d.credit?{credit:d.credit}:{}),license:terms[d.terms][0],allows:terms[d.terms][1],url:d.url,terms:d.termsUrl};
}));

// Names people could mistake for another building, with extra search words.
const clearer={'met-life-tower':['Met Life Clock Tower','Metropolitan Life Insurance Company Tower Madison Square']};

const from={'nyc-footprints':'Position, outline and height','nyc-model':'Roof shape','bos-3d':'Position, outline and height','usgs-lidar':'Ground measurements'};
const manifests=new Map();
const buildings=[];
async function writeRecord(path,data){
  const previous=await readFile(path,'utf8').catch(e=>{if(e.code!=='ENOENT')throw e});
  if(data!==previous)await writeFile(path,data);
}
for(const m of models){
  const [city,id]=m.id.split('/');
  if(!manifests.has(city)){
    const {landmarks}=JSON.parse(await readFile(`tiles/${city}/city.json`,'utf8'));
    manifests.set(city,new Map(landmarks.map(m=>[m.id,m])));
  }
  const manifest=manifests.get(city).get(id);
  for(const theme of ['day','night'])await access(`${out}portraits/${city}/${id}-${theme}.webp`);
  const data=m.sources.filter(s=>s.kind==='data'),first=buildingNumbers(data[0].record)[0];
  const file=manifest.file,built=!/memorial/.test(id)&&data[0].dataset==='nyc-footprints'?live.buildings[first]?.construction_year:undefined;
  if(data.some(s=>s.terms==='CC-BY-4.0')&&!m.bundle)throw Error('Missing download credits for '+m.id);
  const [name,also]=clearer[id]||[m.name];
  buildings.push({id,city,name,order:manifest.order,find:[place[city],also,manifest.group,first,...data.map(s=>title(s.dataset,cities[city][s.dataset]))].filter(Boolean).join(' ')});
  await mkdir(out+'records/'+city,{recursive:true});
  await writeRecord(`${out}records/${city}/${id}.json`,JSON.stringify({
    name,city,...(m.bundle?{bundle:m.bundle,description:m.description}:{}),height:Math.round(manifest.height),built:built&&Number(built),bytes:(await stat(`tiles/${city}/${file}`)).size,
    file:`/tiles/${city}/${file}`,sha256:m.files[file],recipe:'https://github.com/tiltshift-maps/tiltshift/blob/main/'+m.recipe,checked:m.audited||audit.date,
    data:data.map(s=>{
      const bins=s.dataset==='nyc-footprints'?buildingNumbers(s.record):[];
      const d=datasets.find(x=>x.key===s.dataset&&x.city===city);
      return {name:d.name,by:d.by,url:d.url,use:d.credit?s.use:from[s.dataset]||d.use,...(d.credit?{credit:d.credit}:{}),license:d.license,allows:d.allows,terms:d.terms,
        records:bins.map(b=>['Building '+b,'https://data.cityofnewyork.us/resource/5zhs-2jue.json?bin='+b])};
    }),
    reading:m.sources.filter(s=>s.kind==='reference').map(s=>[new URL(s.url).hostname.replace(/^(www|en|s-media)\./,''),s.url])
  })+'\n');
}
buildings.sort((a,b)=>a.order-b.order||a.name.localeCompare(b.name));
await writeFile(out+'buildings.json',JSON.stringify(buildings.map(({order,...b})=>b))+'\n');
datasets.unshift(
  {key:'blue-marble',city:'world',name:'Blue Marble Next Generation, 2004',by:'NASA Earth Observatory',
    use:'Globe surface colors from January and July',url:'https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-map/',
    license:'NASA usage guidelines',terms:'https://science.nasa.gov/earth/faq/',
    allows:'Credit NASA Earth Observatory. Do not imply endorsement.'},
  {key:'black-marble',city:'world',name:'Black Marble 2016',by:'NASA Earth Observatory',
    use:'Globe night lights from Suomi NPP VIIRS',url:'https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/',
    license:'NASA usage guidelines',terms:'https://science.nasa.gov/earth/faq/',
    allows:'Credit NASA Earth Observatory. Do not imply endorsement.'},
  {key:'etopo',city:'world',name:'ETOPO 2022 Global Relief Model',by:'NOAA National Centers for Environmental Information',
    use:'Globe terrain shading and ocean depth',url:'https://doi.org/10.25921/fd45-gt74',
    license:'CC0 1.0',terms:'https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ngdc.mgg.dem%3Aetopo_2022/html',
    allows:'NOAA requests a citation with the date accessed.'},
  {key:'natural-earth',city:'world',name:'Natural Earth',by:'Natural Earth',
    use:'Globe shorelines, lakes, ice shelves, borders and names',url:'https://www.naturalearthdata.com/',
    license:'Public domain',terms:'https://www.naturalearthdata.com/about/terms-of-use/',
    allows:'No attribution required.'},
  {key:'worldcover',city:'us',name:'ESA WorldCover 10 m 2021 v200',by:'ESA WorldCover consortium',
    use:'US land color from Copernicus Sentinel data',url:'https://doi.org/10.5281/zenodo.7254221',
    license:'CC BY 4.0',terms:'https://creativecommons.org/licenses/by/4.0/',
    allows:'Keep the ESA and Copernicus credit, link the license and note changes.'},
  {key:'state-boundaries',city:'us',name:'TIGER/Line® state boundaries, 2025',by:'U.S. Census Bureau',
    use:'US land cover extent',url:'https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html',
    license:'Public domain',terms:'https://www2.census.gov/geo/pdfs/maps-data/data/tiger/tgrshp2025/TGRSHP2025_TechDoc.pdf',
    allows:'Credit the U.S. Census Bureau as the source.'});
await writeFile(out+'datasets.json',JSON.stringify(datasets)+'\n');

const home=await readFile('site/home/index.html','utf8');
const header=home.slice(home.indexOf('<a class="skip"'),home.indexOf('<main')).replaceAll('href="#','href="/#').replace('href="/#content"','href="#content"').replace('href="/home/license/"','href="/home/license/" aria-current="page"');
const footer=home.slice(home.indexOf('<footer>'),home.indexOf('</footer>')+9);
const mit=(await readFile('LICENSE','utf8')).trim().replace(/&/g,'&amp;').replace(/</g,'&lt;');
const software=[
  ['Tiltshift code and tools','MIT','Keep the MIT notice','https://github.com/tiltshift-maps/tiltshift/blob/main/LICENSE'],
  ['Original Tiltshift model work','MIT','Keep the MIT notice and any data credits','https://github.com/tiltshift-maps/tiltshift/blob/main/LICENSE'],
  ['Earcut, shape drawing','ISC','Included in the Tiltshift file','https://github.com/mapbox/earcut/blob/main/LICENSE'],
  ['MapLibre GL JS, for world maps','BSD 3-Clause','Keep its notice','/maplibre-license.txt'],
  ['Geist, website font','SIL Open Font License','Keep its license. Don’t sell the font on its own','/home/font/OFL.txt'],
  ['NASA Earth Observatory, globe imagery','NASA usage guidelines','Keep the <a href="#globe">source credit</a>. Do not imply endorsement','https://science.nasa.gov/earth/faq/'],
  ['NOAA ETOPO, globe relief','CC0 1.0','Include the requested <a href="#globe">dataset citation</a>','https://doi.org/10.25921/fd45-gt74'],
  ['Natural Earth, borders and shorelines','Public domain','Nothing','https://www.naturalearthdata.com/about/terms-of-use/'],
  ['ESA WorldCover, US land color','CC BY 4.0','Keep the <a href="#land-cover">credit and license</a> and note changes','https://creativecommons.org/licenses/by/4.0/'],
  ['Monterrey parks and landscape · © OpenStreetMap contributors via OpenFreeMap and OpenMapTiles','ODbL 1.0','Credit the sources and share adaptations under ODbL. <a href="https://github.com/tiltshift-maps/tiltshift/issues/new?title=Monterrey%20landscape%20data%20request">Request a free copy</a>','https://opendatacommons.org/licenses/odbl/1-0/'],
  ['OpenStreetMap, optional live world layer','ODbL','Show the OpenStreetMap credit','https://www.openstreetmap.org/copyright']
];
await writeFile(out+'index.html',`<!doctype html>
<html lang="en">
<!-- Written by tests/website/license.mjs -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>3D building models and licenses · Tiltshift</title>
<meta name="description" content="Browse free, MIT-licensed 3D models of landmarks in New York, Boston, San Francisco, Austin and Washington, DC. See the sources and terms of each one.">
<link rel="canonical" href="https://tiltshiftmaps.com/home/license/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tiltshift">
<meta property="og:url" content="https://tiltshiftmaps.com/home/license/">
<meta property="og:title" content="3D building models and licenses">
<meta property="og:description" content="Browse free, MIT-licensed 3D models of landmarks in New York, Boston, San Francisco, Austin and Washington, DC. See the sources and terms of each one.">
<meta property="og:image" content="https://tiltshiftmaps.com/home/share/still.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The Statue of Liberty on its island, with trees and blue water.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f4f1ed">
<link rel="icon" href="/favicon.ico?v=3" sizes="16x16 32x32 48x48">
<script>
  let saved
  try{saved=localStorage.getItem('bk-theme')}catch{}
  const wanted=new URLSearchParams(location.search).get('theme')||saved
  if(wanted?wanted==='night':matchMedia('(prefers-color-scheme:dark)').matches)document.documentElement.classList.add('night')
</script>
<link rel="preload" href="/home/font/geist.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/home/license/buildings.json" as="fetch" crossorigin>
<link rel="stylesheet" href="/home/home.css">
<link rel="stylesheet" href="/home/license/license.css">
<body>
${header}<main id="content">
<section class="top">
  <h1>Building models and licenses</h1>
  <p class="lead">The MIT license covers Tiltshift’s original work, including commercial use. Open a model to see its data sources, credits and terms.</p>
</section>

<section class="desk" id="desk">
  <div class="tools">
    <label class="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg><span class="sr">Search</span><input id="search" type="search" placeholder="Search buildings" autocomplete="off" spellcheck="false"></label>
    <div class="views" role="group" aria-label="View">
      <button type="button" data-view="buildings" aria-pressed="true">Buildings</button>
      <button type="button" data-view="data" aria-pressed="false">Map data</button>
      <button type="button" data-view="software" aria-pressed="false">Software</button>
    </div>
  </div>
  <div class="line"><div class="cities" id="cities" role="group" aria-label="City"></div><p id="count" aria-live="polite"></p></div>
  <div id="buildings" class="grid"></div>
  <div id="data" hidden><table><thead><tr><th>Dataset</th><th>Published by</th><th>Used for</th><th>License</th></tr></thead><tbody></tbody></table></div>
  <div id="software" hidden>
    <table><thead><tr><th>Component</th><th>License</th><th>Commercial use</th><th>What you need to do</th></tr></thead><tbody>
    ${software.map(([a,b,c,u])=>`<tr><th scope="row">${a}</th><td data-label="License"><a href="${u}">${b}</a></td><td data-label="Commercial use">Yes</td><td data-label="To do">${c}</td></tr>`).join('\n    ')}
    </tbody></table>
  </div>
  <div class="none" id="none" hidden><p></p><button type="button" class="button quiet" id="clear">Clear search</button></div>
  <div id="more"></div>
</section>

<section class="answers" aria-labelledby="answers-title">
  <h2 id="answers-title">Using Tiltshift at work</h2>
  <dl>
    <div><dt>Can I use it in a paid product?</dt><dd>Yes. The MIT license permits commercial use of Tiltshift’s work. Each dataset keeps its own terms.</dd></div>
    <div><dt>Can I change the buildings?</dt><dd>You can edit and redistribute Tiltshift’s work under the MIT license. Check any separate rights in the building design, artwork or trademarks for your intended use.</dd></div>
    <div><dt>What do I need to include?</dt><dd>Keep the MIT notice with copies of Tiltshift, and leave the map’s data credits visible. For Washington, DC, keep the survey credits included in the download and note any changes.</dd></div>
    <div id="land-cover"><dt>Can I share the US land color tiles?</dt><dd>Yes, including in paid products. Keep the <a class="text" href="https://tiles.tiltshiftmaps.com/cover/us-2021-v200/20261223-2/credits.txt">source credit</a>, link <a class="text" href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> and indicate changes. We clipped <a class="text" href="https://doi.org/10.5281/zenodo.7254221">ESA WorldCover 2021</a> to US Census boundaries, reprojected, resampled and recolored it, made developed areas, water and missing data transparent, and created web tiles.<br><br>© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium</dd></div>
    <div id="globe"><dt>How do I credit the globe?</dt><dd>Credit NASA Earth Observatory for Blue Marble (Reto Stöckli, 2004) and Black Marble (Joshua Stevens using Suomi NPP VIIRS data from Miguel Román, 2016). Tiltshift blends and recolors the imagery, softens the lights and shades the terrain and oceans. Boundaries and shores come from Natural Earth. No endorsement is implied.<br><br>NOAA National Centers for Environmental Information. 2022. <a class="text" href="https://doi.org/10.25921/fd45-gt74">ETOPO 2022 15 Arc-Second Global Relief Model</a>. NOAA National Centers for Environmental Information. Accessed 23 December 2026. We used the 60 arc-second surface grid.</dd></div>
    <div><dt>Where does the map data come from?</dt><dd>City, state and federal agencies, Natural Earth and the ESA WorldCover consortium. Each dataset keeps its own terms, linked under <button type="button" class="text" data-go="data">Map data</button>.</dd></div>
    <div><dt>How do you use photos?</dt><dd>Photos help us check facts such as floor counts, materials and colors. We build simplified geometry without tracing photos or using them as textures. The Washington, DC models were made with AI assistance. Each model lists its sources.</dd></div>
    <div><dt>What about building names and logos?</dt><dd>Some are trademarks of their owners. The MIT license doesn’t cover trademarks, so check with the owner before featuring one in advertising or on merchandise.</dd></div>
  </dl>
  <details class="mit"><summary>Read the MIT License</summary><pre>${mit}</pre></details>
  <p class="fine">This page explains Tiltshift’s licenses. It does not provide legal advice.</p>
</section>
</main>
<dialog id="sheet" aria-labelledby="sheet-name"><div id="record"></div></dialog>
${footer}
<div id="said" class="sr" aria-live="polite"></div>
<script type="module" src="/home/license/license.js"></script>
</body>
</html>
`);
console.log('License gallery',buildings.length,'buildings',datasets.length,'datasets');
