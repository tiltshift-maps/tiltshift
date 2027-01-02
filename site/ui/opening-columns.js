// Private to the map's paired opening response. Catalogs, city manifests,
// model files and the opening scene on the home page keep their own formats.
// Repeated filenames are predictable. Nearby coordinates compress better as
// small integers than as the original decimal strings.
const format='positions-1'
const mm=n=>Math.round(1000*n)
const camera=(city,k,m)=>Math.round((city.origin[k]+m/city.scale[k])*1e8)

// Most four-point masks are centered rectangles. Predict their last two
// corners by symmetry, then transmit the residuals even for irregular lots.
function predict(ring,i,count,center,k){
  if(i===0)return center
  const prev=ring[i-1][k]
  if(count!==4||i<2)return prev
  return i===2?2*center-ring[0][k]:prev+ring[0][k]-ring[1][k]
}

// Called only by the publisher. Decode the serialized result and decline
// the optimization unless it reproduces the input byte for byte. This
// includes unknown fields, key order, higher precision and custom paths.
export function packOpening(pair){
  try {
    const {city}=pair,rows=city.landmarks
    const col=field=>rows.map(m=>m[field])
    const d=[],sets=new Map(),layers=[],extra=[]
    const data={format,ids:col('id'),names:col('name'),groups:col('group'),
      zoom:col('zoom'),alt:col('altitude'),pitch:col('pitch'),bearing:col('bearing'),
      rad:col('radius'),ht:col('height'),order:col('order'),frame:col('frame'),
      lod:col('detail'),layers,extra,d}
    for(let k=0;k<2;k++){
      for(const m of rows)d.push(mm(m.position[k]))
      for(const m of rows)d.push(Math.round(m.center[k]*1e8)-camera(city,k,m.position[k]))
    }
    for(const m of rows)d.push(mm(m.position[2]))
    for(const m of rows){
      const {id,name,group,center,zoom,altitude,pitch,bearing,position,radius,height,
        file,order,frame,masks,overview,detail,...rest}=m
      extra.push(Object.keys(rest).length?rest:null)
      d.push(masks.length)
      for(const mask of masks){
        const key=JSON.stringify(mask.layers)
        if(!sets.has(key)){
          sets.set(key,layers.length)
          layers.push(mask.layers)
        }
        const ring=mask.ring.map(p=>p.map(mm))
        d.push(sets.get(key),ring.length)
        for(let i=0;i<ring.length;i++)for(let k=0;k<2;k++)
          d.push(ring[i][k]-predict(ring,i,ring.length,mm(position[k]),k))
      }
    }
    const text=JSON.stringify({...pair,city:{...city,landmarks:data}})
    const check=JSON.parse(text)
    restoreOpening(check.city)
    const original=JSON.stringify(pair)
    if(text.length<original.length&&JSON.stringify(check)===original)return text
  }catch{
    // A different layout can still be served in its original form.
  }
}

// Each object here belongs to a single response. Ordinary pairs pass through.
// A damaged pair throws to the normal catalog and city request fallback.
export function restoreOpening(city){
  const data=city.landmarks
  if(Array.isArray(data))return
  const {ids,names,groups,zoom,alt,pitch,bearing,rad,ht,order,frame,lod,layers,extra,d}=data
  if(data.format!==format||!Array.isArray(ids)||!Array.isArray(layers)||!Array.isArray(d)||
    ![names,groups,zoom,alt,pitch,bearing,rad,ht,order,frame,lod,extra].every(a=>Array.isArray(a)&&a.length===ids.length))
    throw Error('Unsupported opening file')
  let cursor=0
  function next(min=-Infinity){
    const value=d[cursor++]
    if(!Number.isSafeInteger(value)||value<min)throw Error('Invalid opening coordinate')
    return value
  }
  const rows=ids.map((id,i)=>({
    id,name:names[i],group:groups[i],center:[],zoom:zoom[i],altitude:alt[i],pitch:pitch[i],
    bearing:bearing[i],position:[],radius:rad[i],height:ht[i],file:'landmarks/'+id+'.bkm',
    order:order[i],frame:frame[i],masks:[]
  }))
  for(let k=0;k<2;k++){
    for(const m of rows)m.position[k]=next()/1000
    for(const m of rows)m.center[k]=(next()+camera(city,k,m.position[k]))/1e8
  }
  for(const m of rows)m.position[2]=next()/1000
  for(const [i,m] of rows.entries()){
    const x=mm(m.position[0]),y=mm(m.position[1])
    for(let left=next(0);left>0;left--){
      const set=layers[next(0)],count=next(3),points=[]
      if(!Array.isArray(set))throw Error('Unknown mask layers')
      for(let j=0;j<count;j++)points.push([
        predict(points,j,count,x,0)+next(),predict(points,j,count,y,1)+next()
      ])
      const ring=points.map(([a,b])=>[a/1000,b/1000])
      m.masks.push({ring,layers:[...set]})
    }
    if(extra[i])for(const key of Object.keys(extra[i])){
      if(key==='__proto__'||key in m)throw Error('Unexpected model field')
      m[key]=extra[i][key]
    }
    if(lod[i]!=null){
      m.overview='landmarks/'+m.id+'-small.bkm'
      m.detail=lod[i]
    }
  }
  if(cursor!==d.length)throw Error('Surplus opening coordinates')
  city.landmarks=rows
}
