export type Backend='auto'|'webgl2'|'webgpu';

/** The WebGPU renderer is a file of its own. Everybody shares one request,
 * since WebKit can download a module twice. A failure can be tried again. */
let renderer:Promise<typeof import('./gpu')>|undefined;
export const loadGPU=()=>renderer??=import('./gpu').catch(error=>{renderer=undefined;throw error;});

/** In Safari 27.2 the map goes blank after zooming. The likely cause is a GPU
 * hang on repeated indirect draws, fixed in 27.3 (WebKit 185057290). An app's
 * own web view does not say its version, so it counts as older. */
const steady=()=>{
  if(!/^Apple/.test(navigator.vendor))return true;
  const [,major=0,minor=0]=/Version\/(\d+)\.(\d+)/.exec(navigator.userAgent)??[];
  return +major>27||+major===27&&+minor>=3;
};

/** Whether to ask the host for a GPU device. Phones and tablets stay on
 * WebGL 2, where WebGPU was no faster at night. Firefox has not been tested.
 * A map with a style or context attributes of its own may rely on WebGL. */
export const wantsGPU=(renderer:Backend='auto',plain=true)=>renderer==='webgpu'||renderer==='auto'&&plain&&
  !!navigator.gpu&&steady()&&!/Firefox\//.test(navigator.userAgent)&&matchMedia('(hover:hover) and (pointer:fine)').matches;

/** A driver that never answers must not keep the map closed. */
export async function patient(request:Promise<GPUDevice|null>|undefined,patience=3000):Promise<GPUDevice|null|undefined> {
  if(!request)return;
  let timer:ReturnType<typeof setTimeout>|undefined,late=false;
  request.then(device=>{if(late)device?.destroy();},()=>{});
  try{return await Promise.race([request,new Promise<null>(done=>{timer=setTimeout(()=>{late=true;done(null);},patience);})]);}
  finally{clearTimeout(timer);}
}
