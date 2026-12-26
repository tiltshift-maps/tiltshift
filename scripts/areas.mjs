// Ownership is deliberately tied to files. Two contributors may touch the
// same public API only after agreeing which branch carries that change.
export const slug=/^[a-z0-9]+(?:-[a-z0-9]+)*$/
const areas=[
  ['loading','Selection, caching and mobile budgets',/^(src\/(stream|quality)\.ts|src\/tiles\/|tests\/(pages|clusters|retention|sweep|mobile)\.|site\/speed\.)/],
  ['render','Drawing, lighting, shaders and detail transitions',/^(src\/(gl\/(?!surface\.|composite\.|orbit\.)|objects\.ts)|tests\/(optics|lighting|continuity|history|refinement)\.)/],
  ['labels','Type, placement and collisions',/^(src\/labels[./]|tests\/labels[./])/],
  ['world','Worldwide style, coverage and blending',/^(src\/((world|signs|catalog)\.ts|gl\/(orbit|composite)\.ts)|site\/world\.html|compiler\/world\.py)/],
  ['navigation','Markers, routes and the drive',/^(src\/(anchors|gl\/surface)\.ts|site\/(navigation\.|replay\.)|tests\/(overlay|drive)\.)/],
  ['codec','Binary format, geometry decoder and worker',/^(src\/(decode|mesh|fixtures|wire|worker|terrain|wasm|models)\.ts|wasm\/|scripts\/wasm\.mjs$|compiler\/(wire|tile|optimize)\.py|tests\/(terrain|wire|tiles|transport|test_wire)\.)/],
  ['host','SDK surface, camera, gestures and picking',/^(src\/((index|layer|map|types|camera|gestures|pick|visibility)\.ts|camera\/)|tests\/(selection|motion)\.)/],
  ['models','Object compiler, primitives, importers and skill',/^(compiler\/(art|landmarks|object_cli|surfaces|architecture|sculpt|bridges|details|lettering|streetscape|groundplan|skyline|lofts|transit|massing|model-requirements|gltf)\.|scripts\/model\.|\.agents\/skills\/tiltshift-model\/|docs\/objects\.md|tests\/test_(art|surfaces)\.)/],
  ['data','Survey compiler and sources',/^(compiler\/(?!world\.py)|tests\/test_|docs\/(data|sources)\.md)/],
  ['web','Explorer and controls',/^(site\/(map\.html|explore[./]|mark\.svg|portraits\.|detail\.html|ui\/)|tests\/views\.)/],
  ['website','Landing page and its stills',/^site\/home\//],
  ['ios','Swift package and Apple platform demos',/^(ios\/|Package\.swift$|Sources\/|Tests\/)/],
  ['story','Interactive article, demonstration and film',/^(site\/story\/|media\/|film\/|scripts\/film\/)/],
  ['integration','Worktrees, build, distribution and shared tests',/^(scripts\/|package(-lock)?\.json$|tsconfig\.json|tests\/|\.github\/|\.agents\/|hosting\/|docs\/|[A-Z][A-Z._-]+$|\.git)/]
]
export function describe(key){
  const [type,city,id,...extra]=key.split('/')
  if(extra.length||!slug.test(type))throw Error('Invalid area '+key)
  if(type==='object'&&city&&id&&slug.test(city)&&slug.test(id))return 'One object at cities/'+city+'/landmarks/'+id
  if(type==='city'&&city&&id===undefined&&slug.test(city))return 'City setup at cities/'+city
  if(city===undefined){
    const match=areas.find(a=>a[0]===type)
    if(match)return match[1]
  }
  throw Error('Unknown area '+key+'. Run npm run work -- list')
}
export function listAreas(){
  return [...areas.map(([key,title])=>[key,title]),['city/CITY','One city definition'],['object/CITY/ID','One object and its source record']]
}
export function owner(path){
  if(path.startsWith('tiles/'))return 'generated'
  const parts=path.split('/')
  if(parts[0]==='cities'&&parts.length>=3&&slug.test(parts[1])){
    if(parts[2]==='landmarks'&&parts.length>=5&&slug.test(parts[3]))return 'object/'+parts[1]+'/'+parts[3]
    return 'city/'+parts[1]
  }
  // New tests and notes can be grouped by area without editing this list.
  if(['tests','docs'].includes(parts[0])&&parts.length>=3&&areas.some(a=>a[0]===parts[1]))return parts[1]
  return areas.find(a=>a[2].test(path))?.[0]??'integration'
}
export function branchArea(branch){
  const parts=branch.split('/')
  if(parts.shift()!=='ts'||parts.length<2||!slug.test(parts.pop()))throw Error('Expected a ts/AREA/TASK branch')
  const key=parts.join('/')
  describe(key)
  return key
}
export function violations(key,files){
  describe(key)
  return [...new Set(files)].filter(file=>owner(file)!==key).map(file=>owner(file)+' owns '+file)
}
