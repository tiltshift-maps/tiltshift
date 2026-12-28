// One reactor per active renderer. No host handles cross the WASM boundary.
export async function createMatcher(bytes){
  let fields=[],owner;
  const empty=(a,b)=>{
    const m=new DataView(api.memory.buffer);
    m.setUint32(a,0,true);m.setUint32(b,0,true);
    return 0;
  };
  const {instance}=await WebAssembly.instantiate(bytes,{
    host:{masked:(i,x,y)=>+fields[i].field.cover.replaced(x,y)},
    wasi_snapshot_preview1:{
      args_sizes_get:empty,environ_sizes_get:empty,args_get:()=>0,environ_get:()=>0,
      fd_prestat_get:()=>8,fd_prestat_dir_name:()=>8,
      proc_exit:()=>{throw Error('matcher exited')},
      random_get:(p,n)=>{crypto.getRandomValues(new Uint8Array(api.memory.buffer,p,n));return 0}
    }
  });
  const api=instance.exports;
  api._initialize();
  const a=new Float64Array(api.memory.buffer,Number(api.buffer()),Number(api.size()));
  const heights=new Uint16Array(a.buffer,a.byteOffset,a.length*4);
  let parts=[],cursor=0;
  return function match(shapes,batches,dirty,lots,survey,threshold){
    // Map identity changes when the source query changes. Reuse the packed
    // rings and previous classifications while survey uploads trickle in.
    if(owner!==shapes){
      owner=null;
      parts=[];
      for(const list of shapes.values())for(const p of list)parts.push(p);
      cursor=17*parts.length;
      if(cursor>a.length)return;
      let k=0;
      for(const p of parts){
        a[k++]=p.west;a[k++]=p.south;a[k++]=p.east;a[k++]=p.north;
        a[k++]=p.id;a[k++]=p.height;a[k++]=p.base;a[k++]=+!!p.clip;
        if(p.clip)a.set(p.clip,k);
        k+=4;
        a[k++]=cursor;a[k++]=p.rings.length;
        a[k++]=p.hidden===undefined?-1:+p.hidden;a[k++]=+!!p.detail;k++;
        for(const ring of p.rings){
          if(cursor+1+ring.length*2>a.length)return;
          a[cursor++]=ring.length;
          for(const point of ring){a[cursor++]=point[0];a[cursor++]=point[1];}
        }
      }
      owner=shapes;
    }
    fields=batches.filter(b=>b.field);
    let values=cursor+fields.length*15,k=cursor;
    for(const batch of fields){
      const g=batch.field,dx=batch.offset?.[0]??0,dy=batch.offset?.[1]??0;
      if(values+Math.ceil(g.values.length/4)>a.length||g.values.length!==g.width*g.height){
        owner=null;return;
      }
      a[k++]=g.x+dx;a[k++]=g.y+dy;a[k++]=g.x+dx+g.width*g.step;a[k++]=g.y+dy+g.height*g.step;
      a[k++]=g.x;a[k++]=g.y;a[k++]=g.step;a[k++]=g.width;a[k++]=g.height;
      a[k++]=dx;a[k++]=dy;a[k++]=batch.offset?.[2]??0;a[k++]=+!!batch.landmark;
      a[k++]=values;a[k++]=+!!g.cover;
      heights.set(g.values,values*4);
      values+=Math.ceil(g.values.length/4);
    }
    k=values;
    if(k+dirty.length*4+(lots.length?parts.length:0)>a.length){owner=null;return;}
    for(const d of dirty){a[k++]=d.west;a[k++]=d.south;a[k++]=d.east;a[k++]=d.north;}
    const start=k;
    if(lots.length){
      const omitted=new Set(lots);
      for(let i=0;i<parts.length;i++)if(omitted.has(parts[i].id))a[k++]=i;
    }
    api.match(parts.length,cursor,fields.length,values,dirty.length,start,k-start,+survey,threshold);
    fields=[];
    const hidden=[],walls=[];
    for(let i=0;i<parts.length;i++){
      const p=parts[i],j=i*17;
      if(a[j+14]>=0){p.hidden=!!a[j+14];p.detail=!!a[j+15];}
      if(a[j+16]===1)hidden.push(p.id);
      if(a[j+16]===2)walls.push(p);
    }
    return {hidden,walls};
  };
}
