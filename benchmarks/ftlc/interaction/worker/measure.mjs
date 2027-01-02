// All clocks use milliseconds relative to the page's time origin, including worker events.
export function measure(map,origin) {
  const shift=performance.timeOrigin-origin;
  const now=()=>performance.now()+shift;
  let sample, input, frame, uploads=0;
  const layer=map.tiltshift, draw=map._render, upload=layer.renderer.upload;
  const counts=()=>({draws:map.painter.context.basemap?.stats.draws,uploads,stats:layer.getStats(),
    vector:map._vectorUploads?.stats?.vector,center:map.getCenter().toArray(),zoom:map.getZoom(),backend:layer.backend});
  layer.renderer.upload=function(...args){uploads++;return upload.apply(this,args)};
  map.on('drag',e=>{if(sample){sample.drags++;input=e.originalEvent.timeStamp+shift}});
  map.on('moveend',()=>sample?.stops.push(now()));
  map._render=function(...args){
    if(!sample)return draw.apply(this,args);
    const start=now();
    try{return draw.apply(this,args)}
    finally{
      const end=now();
      sample.poses.push([...map.getCenter().toArray(),map.getZoom(),map.getBearing?.(),map.getPitch?.()]);
      sample.cpu.push([start,end-start]);
      if(input!=null){sample.input.push([input,end-input]);input=null}
    }
  };
  return {
    start(){
      sample={before:counts(),start:now(),drags:0,input:[],cpu:[],poses:[],frames:[],stops:[]};
      frame=requestAnimationFrame(function tick(t){
        sample.frames.push([now(),t+shift]);
        frame=requestAnimationFrame(tick);
      });
    },
    finish(){
      cancelAnimationFrame(frame);
      const result={...sample,after:counts()};
      sample=undefined;
      return result;
    }
  };
}
