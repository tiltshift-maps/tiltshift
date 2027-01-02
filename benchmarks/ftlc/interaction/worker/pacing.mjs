/** FTLC reactor with no filesystem or process environment. */
export async function pacing(){
  const bytes=await (await fetch(new URL('./pacing.wasm',import.meta.url))).arrayBuffer();
  const empty=(count,size)=>{
    const bytes=new DataView(api.memory.buffer);
    bytes.setUint32(count,0,true);
    bytes.setUint32(size,0,true);
    return 0;
  };
  const wasi={
    args_sizes_get:empty,environ_sizes_get:empty,fd_prestat_get:()=>8,fd_prestat_dir_name:()=>8,
    args_get:()=>0,environ_get:()=>0,proc_exit:()=>{throw Error('Pacing reactor exited')},
    random_get:(p,n)=>{crypto.getRandomValues(new Uint8Array(api.memory.buffer,p,n));return 0}
  };
  const {instance}=await WebAssembly.instantiate(bytes,{wasi_snapshot_preview1:wasi});
  const api=instance.exports;
  api._initialize?.();
  return api;
}

/** A fresh drag can consume a queued frame. Give the next packet one
 * refresh plus a small jitter allowance, then flush pending work directly
 * instead of waiting another refresh. Idle maps never get a synthetic frame. */
export function coalesce(map,gate){
  const schedule=map.triggerRepaint;
  let timer,waiting=false,dirty=false;
  function release(){
    clearTimeout(timer);
    waiting=false;
    const pending=dirty;
    dirty=false;
    return pending;
  }
  function flush(){
    if(release()&&!map._removed&&!map._frameRequest)map._render(performance.now());
  }
  map.triggerRepaint=function(){
    if(!waiting)return schedule.call(map);
    dirty=true;
  };
  return input=>{
    // A final move may still be queued when the pointer lifts. Finish it
    // before yielding to the browser clock, which can be a full tick away.
    if(input.type==='mouseup'||input.type==='touchend'){
      flush();
      return;
    }
    if(input.type==='touchcancel'||input.type==='blur'){
      if(release())schedule.call(map);
      return;
    }
    if(!((input.type==='mousemove'&&input.buttons)||input.type==='touchmove'))return;
    const now=performance.now();
    if(!gate.immediate(now,input.timeStamp,+(dirty||!!map._frameRequest)))return;
    map._frameRequest?.abort();
    map._frameRequest=null;
    release();
    waiting=true;
    timer=setTimeout(flush,18);
    map._render(now);
  };
}

// MapLibre still owns the gesture, projection, constraints and inertia.
// Only resample ordinary primary-button and single-finger pans.
export function motion(map,gate,dispatch,now=()=>performance.now()){
  let previous,pending,lastTick,split=false;
  const point=e=>e.touches?.[0]??e;
  function flush(){
    if(!pending)return;
    const packet=pending;
    pending=undefined;
    split=false;
    previous=packet;
    dispatch(packet);
  }
  function reset(){
    flush();
    previous=undefined;
  }
  function sample(){
    if(!pending)return;
    if(split||!previous)return flush();
    const weight=gate.fraction(pending.timeStamp-previous.timeStamp,now()-pending.timeStamp,span);
    if(weight===1)return flush();
    const a=point(previous),b=point(pending);
    const clientX=gate.interpolate(a.clientX,b.clientX,weight);
    const clientY=gate.interpolate(a.clientY,b.clientY,weight);
    const event={...pending};
    if(event.touches){
      for(const key of ['touches','targetTouches','changedTouches']){
        if(event[key])event[key]=event[key].map(p=>p.identifier===b.identifier?{...p,clientX,clientY}:p);
      }
    }else Object.assign(event,{clientX,clientY});
    split=true;
    dispatch(event);
    map.triggerRepaint();
  }
  let span=0;
  const render=map._render;
  map._render=function(timestamp){
    span=timestamp-lastTick;
    lastTick=timestamp;
    gate.tick(timestamp);
    // Apply camera input before MapLibre drains its render tasks and
    // prepares incoming tiles. No timer or independent draw loop.
    sample();
    return render.call(this,timestamp);
  };
  function input(e){
    const pan=e.type==='mousemove'&&e.buttons===1&&!e.ctrlKey&&!e.shiftKey&&!e.altKey&&!e.metaKey;
    const touch=e.type==='touchmove'&&e.touches?.length===1;
    if(!pan&&!touch){
      reset();
      return dispatch(e);
    }
    if(previous&&(previous.type!==e.type||point(previous).identifier!==point(e).identifier))reset();
    if(pending)flush();
    if(!previous){
      previous=e;
      return dispatch(e);
    }
    pending=e;
    map.triggerRepaint();
  }
  return {input,reset};
}
