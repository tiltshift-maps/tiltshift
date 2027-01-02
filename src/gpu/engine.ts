import {levels,mipmaps,side} from '../gl/foliage';
import {clipTime} from '../gl/scene';
import {clamp,displacement,rad,type Camera} from '../camera';
import {FadeClock} from '../gl/history';
import {Ranges,clipPlanes} from '../gl/ranges';
import {mirrorPlanes,reflection,type Reflection} from '../gl/reflection';
import {waterRegion} from '../gl/water';
import {lightMatrix,ShadowClock} from '../gl/light';
import type {Batch,Engine,Frame,Output} from '../gl/scene';
import {Mesh,UP,type Geometry} from '../mesh';
import {compactView} from '../quality';
import type {Quality,Vec3} from '../types';
import {MeshBatch} from './batch';
import {Bloom} from './bloom';
import {Crowd,Crowds,type Shadow} from './crowd';
import {Uniforms,depthFormat,image,sceneFormat,shadowFormat,type HostFrame} from './device';
import {Programs,blocks,type Paint} from './programs';

/** Late detail joins small gaps between runs, to save calls. */
const JOIN=600;
const DRAW=16;

/** An image that the host composites and that the next frame can fade from. */
export class ImageTarget implements Output {
  readonly texture:GPUTexture;
  constructor(device:GPUDevice,readonly w:number,readonly h:number) {
    this.texture=image(device,w,h,sceneFormat);
  }
  destroy(){this.texture.destroy();}
}

export class Target {
  readonly color:GPUTexture;
  readonly depth:GPUTexture;
  private multisampled?:GPUTexture;
  private views:{color:GPUTextureView;depth:GPUTextureView;multisampled?:GPUTextureView};
  constructor(device:GPUDevice,readonly w:number,readonly h:number,readonly samples:number) {
    this.color=image(device,w,h,sceneFormat);
    this.depth=image(device,w,h,depthFormat,samples);
    if(samples>1)this.multisampled=image(device,w,h,sceneFormat,samples);
    this.views={color:this.color.createView(),depth:this.depth.createView(),multisampled:this.multisampled?.createView()};
  }
  begin(encoder:GPUCommandEncoder,label:string,clearValue:number[]) {
    const {color,depth,multisampled}=this.views;
    return encoder.beginRenderPass({label,colorAttachments:[{clearValue,loadOp:'clear',
      ...multisampled?{view:multisampled,resolveTarget:color,storeOp:'discard' as const}:{view:color,storeOp:'store' as const}}],
      depthStencilAttachment:{view:depth,depthClearValue:1,depthLoadOp:'clear',depthStoreOp:'store'}});
  }
  /** Add to the resolved image. */
  over(encoder:GPUCommandEncoder,label:string) {
    return encoder.beginRenderPass({label,colorAttachments:[{view:this.views.color,loadOp:'load',storeOp:'store'}]});
  }
  destroy(){this.color.destroy();this.depth.destroy();this.multisampled?.destroy();}
}

/** Everything one viewpoint needs. Its buffers are written once per frame. */
class Viewpoint {
  readonly surface:Uniforms;
  readonly lamps:Uniforms;
  readonly cables:Uniforms;
  readonly crowd:Crowd;
  constructor(device:GPUDevice,crowds:Crowds,quality:Quality,release:(b:GPUBuffer)=>void) {
    this.surface=new Uniforms(device,blocks.surface);
    this.lamps=new Uniforms(device,blocks.lamps);
    this.cables=new Uniforms(device,blocks.cables);
    this.crowd=new Crowd(crowds,quality,release);
  }
  destroy(){this.surface.destroy();this.lamps.destroy();this.cables.destroy();this.crowd.destroy();}
}

/** Shaders and shapes outlive a city. Compile them while its files load. */
export class Kit {
  readonly programs:Programs;
  readonly crowds:Crowds;
  readonly linear:GPUSampler;
  readonly foliage:GPUTexture;
  readonly ready:Promise<void>;
  constructor(readonly device:GPUDevice,quality:Quality,night=0) {
    this.programs=new Programs(device);
    this.crowds=new Crowds(device);
    this.linear=device.createSampler({magFilter:'linear',minFilter:'linear',mipmapFilter:'linear'});
    this.foliage=device.createTexture({size:[side,side],format:'r8unorm',mipLevelCount:levels,
      usage:GPUTextureUsage.TEXTURE_BINDING|GPUTextureUsage.COPY_DST});
    mipmaps().forEach((pixels,mipLevel)=>{
      const width=side>>mipLevel;
      device.queue.writeTexture({texture:this.foliage,mipLevel},pixels,{bytesPerRow:width},[width,width]);
    });
    this.ready=Promise.all([this.crowds.pipeline,this.programs.warm(quality==='low'?1:4,
      {phase:night?2:1,plain:true,softness:quality==='high'?2:1})]).then(()=>{});
  }
  destroy(){this.crowds.destroy();this.foliage.destroy();}
}

export class Renderer implements Engine {
  /** The frame being recorded. The layer replaces it before each render. */
  host!:HostFrame;
  private device:GPUDevice;
  private views:Record<'main'|'mirror'|'sun',Viewpoint>;
  private ground:MeshBatch;
  private target?:Target;
  private mirror?:Target;
  private empty:GPUTexture;
  private pages?:GPUTexture;
  private land?:GPUTexture;
  private lastCover?:Uint8Array;
  private shade:GPUTexture;
  private compare:GPUSampler;
  private present:Uniforms;
  private skyUniforms?:Uniforms;
  private bloom?:Bloom;
  private history:FadeClock;
  private source?:GPUTexture;
  private draws=new ArrayBuffer(DRAW*256);
  private written=new Uint32Array(0);
  private drawBuffer?:GPUBuffer;
  private groups=new Map<string,GPUBindGroup>();
  private ranges=new Ranges();
  private resolution:number;
  private light:Float32Array=new Float32Array(16);
  // A clock may identify insertions that leave every old caster intact.
  private shadowClock:ShadowClock&{readonly added?:readonly number[]}=new ShadowClock();
  private shadowSpan=256;
  private sun:Vec3=[-.517,.403,.755];
  private calls=0;
  private triangles=0;
  private settled?:{camera:Camera;paintRevision?:number;ambientTime?:number;time:number;night:number;azimuth:number;altitude:number;pages?:Uint8Array;ids:number[]};
  get refining(){return this.history.active||this.shadowClock.late;}
  get sceneDepth(){return this.target?.depth;}
  get sceneLight(){return {sun:this.sun,matrix:this.light,shadow:this.shade};}

  constructor(private kit:Kit,readonly quality:Quality,fade?:number) {
    const device=this.device=kit.device;
    this.history=new FadeClock(clamp(fade??(quality==='high'?0:190),0,1000));
    const release=(b:GPUBuffer)=>this.host.release(b);
    const viewpoint=()=>new Viewpoint(device,kit.crowds,quality,release);
    this.views={main:viewpoint(),mirror:viewpoint(),sun:viewpoint()};
    this.empty=device.createTexture({size:[1,1],format:sceneFormat,usage:GPUTextureUsage.TEXTURE_BINDING});
    this.resolution=Math.min(device.limits.maxTextureDimension2D,quality==='high'?4096:quality==='low'?1024:2048);
    this.shade=image(device,this.resolution,this.resolution,shadowFormat);
    this.compare=device.createSampler({compare:'less-equal',magFilter:'linear',minFilter:'linear'});
    this.present=new Uniforms(device,blocks.present);
    const m=new Mesh();
    for(const [x,y] of [[-200000,-200000],[200000,-200000],[200000,200000],[-200000,200000]])m.vertex(x,y,0,UP,0);
    m.quad(0);
    this.ground=new MeshBatch(device,kit.crowds,m.finish());
  }
  upload(mesh:Geometry):Batch{return new MeshBatch(this.device,this.kit.crowds,mesh);}

  /** Offsets and page levels of all batches, read by the vertex shader at
   * the index of the draw. Slot 0 is neutral. */
  private place(batches:MeshBatch[]) {
    const size=(batches.length+1)*DRAW;
    if(this.draws.byteLength<size)this.draws=new ArrayBuffer(size*2);
    if(!this.drawBuffer||this.drawBuffer.size<this.draws.byteLength){
      if(this.drawBuffer)this.host.release(this.drawBuffer);
      this.drawBuffer=this.device.createBuffer({size:this.draws.byteLength,usage:GPUBufferUsage.STORAGE|GPUBufferUsage.COPY_DST});
      this.written=new Uint32Array(0);this.groups.clear();
    }
    const f=new Float32Array(this.draws),i=new Int32Array(this.draws);
    f.fill(0,0,size/4);i[3]=-1;
    batches.forEach(({offset,cover},n)=>{
      const at=4*(n+1);
      if(offset)f.set(offset,at);
      i[at+3]=cover?.level??-1;
    });
    const words=new Uint32Array(this.draws,0,size/4);
    if(words.length===this.written.length&&words.every((v,k)=>v===this.written[k]))return;
    this.written=words.slice();
    this.device.queue.writeBuffer(this.drawBuffer,0,this.draws,0,size);
  }
  private bind(view:'main'|'mirror'|'sun',mirrored=false) {
    const key=view+mirrored;
    let group=this.groups.get(key);
    if(!group){
      const {device,kit}=this;
      // The shadow pass cannot read the map that it draws.
      const shade=view==='sun'?this.unshaded??=image(device,1,1,shadowFormat):this.shade;
      group=device.createBindGroup({layout:kit.programs.surfaceLayout,entries:[
        {binding:0,resource:{buffer:this.views[view].surface.buffer}},{binding:1,resource:{buffer:this.drawBuffer!}},
        {binding:2,resource:(this.pages??this.empty).createView()},{binding:3,resource:shade.createView()},
        {binding:4,resource:this.compare},
        {binding:5,resource:(mirrored?this.mirror!.color:this.empty).createView()},{binding:6,resource:kit.linear},
        {binding:7,resource:(this.land??this.empty).createView()},
        {binding:8,resource:kit.foliage.createView()}]});
      this.groups.set(key,group);
    }
    return group;
  }
  private unshaded?:GPUTexture;

  private meshes(pass:GPURenderPassEncoder,batches:MeshBatch[],planes:number[][],
    pipeline:(batch:MeshBatch)=>GPURenderPipeline) {
    batches.forEach((batch,n)=>{
      if(!batch.count||batch.groundIndices!==undefined)return;
      const {ranges}=this;
      if(batch.clusters){
        ranges.select(batch.clusters,planes,1,JOIN);
        if(!ranges.length)return;
      }
      this.bindMesh(pass,batch,pipeline(batch));
      if(batch.clusters){
        for(let i=0;i<ranges.length;i++)pass.drawIndexed(ranges.counts[i],1,ranges.offsets[i],0,n+1);
        this.calls+=ranges.length;this.triangles+=ranges.indices/3;
      }else{
        pass.drawIndexed(batch.count,1,0,0,n+1);
        this.calls++;this.triangles+=batch.count/3;
      }
    });
  }
  private bindMesh(pass:GPURenderPassEncoder,batch:MeshBatch,pipeline:GPURenderPipeline) {
    pass.setPipeline(pipeline);
    pass.setVertexBuffer(0,batch.vertices);
    if(batch.colors)pass.setVertexBuffer(1,batch.colors);
    pass.setIndexBuffer(batch.indices,batch.format);
  }
  private scene(pass:GPURenderPassEncoder,view:Viewpoint,group:GPUBindGroup,batches:MeshBatch[],c:Camera,
    look:Pick<Paint,'samples'|'clipped'|'phase'|'plain'|'softness'>,mirror?:Reflection) {
    const {programs}=this.kit;
    pass.setBindGroup(0,group);
    if(!mirror?.water){
      this.bindMesh(pass,this.ground,programs.paint({shape:'full',mode:'flat',...look}));
      pass.drawIndexed(6);this.calls++;
      batches.forEach((batch,n)=>{
        const ground=batch.groundIndices;
        if(ground===undefined||!batch.count)return;
        const {shape,holes}=batch,kind={shape,holes,paged:true,...look};
        this.bindMesh(pass,batch,programs.paint({...kind,mode:'flat'}));
        pass.drawIndexed(ground,1,0,0,n+1);
        pass.setPipeline(programs.paint(kind));
        pass.drawIndexed(batch.count-ground,1,ground,0,n+1);
        this.calls+=2;this.triangles+=batch.count/3;
      });
    }
    this.meshes(pass,batches,mirror?mirrorPlanes(mirror):c.planes,({shape,holes,cover})=>programs.paint({shape,holes,paged:!!cover,...look}));
    const branches=programs.paint({shape:'object',holes:true,...look});
    this.calls+=view.crowd.draw(pass,programs.paint({shape:'object',...look}),
      mirror?branches:programs.paint({shape:'object',holes:true,cull:'back',...look}),branches);
    batches.forEach((batch,n)=>{
      if(!batch.panes)return;
      this.bindMesh(pass,batch,programs.paint({shape:batch.shape,mode:'pane',...look}));
      pass.drawIndexed(batch.panes,1,batch.count,0,n+1);
      this.calls++;this.triangles+=batch.panes/3;
    });
  }
  private wires(pass:GPURenderPassEncoder,view:Viewpoint,batches:MeshBatch[],c:Camera,night:number,sky:Vec3,t:Target) {
    if(!batches.some(b=>b.wires))return;
    const pipeline=this.kit.programs.cable(t.samples);
    view.cables.set({transform:c.matrix,focal:c.focal*t.h/c.height,size:[t.w,t.h],night,sky,fog:c.haze});
    pass.setPipeline(pipeline);
    pass.setBindGroup(0,this.device.createBindGroup({layout:pipeline.getBindGroupLayout(0),
      entries:[{binding:0,resource:{buffer:view.cables.buffer}}]}));
    for(const {wires} of batches)if(wires){
      pass.setVertexBuffer(0,wires.corners);pass.setVertexBuffer(1,wires.spans);
      pass.draw(4,wires.count);
      this.calls++;this.triangles+=wires.count*2;
    }
  }
  private lights(encoder:GPUCommandEncoder,view:Viewpoint,c:Camera,t:Target,opacity:number) {
    const {programs}=this.kit,street=programs.lamp(t.samples,true);
    const [x,y,z]=[c.right,c.up,c.forward];
    view.lamps.set({pixel:[1/t.w,1/t.h],clip:[c.near,c.far],opacity,scale:[.5*c.width/c.focal,.5*c.height/c.focal],
      eye:c.eye,camera:[x[0],y[0],z[0],x[1],y[1],z[1],x[2],y[2],z[2]],height:t.h});
    const pass=t.over(encoder,'lights');
    pass.setBindGroup(0,this.device.createBindGroup({layout:street.getBindGroupLayout(0),
      entries:[{binding:0,resource:{buffer:view.lamps.buffer}},{binding:1,resource:t.depth.createView()}]}));
    this.calls+=view.crowd.drawLights(pass,street,programs.lamp(t.samples,false));
    pass.end();
  }

  render(frame:Frame) {
    const {camera:c,night}=frame,batches=frame.batches as MeshBatch[];
    const output=frame.output as ImageTarget,{w,h}=output,{encoder}=this.host,{quality}=this;
    if(frame.landCover!==undefined){
      this.settled=undefined;
      this.groups.clear();
      this.land?.destroy();
      this.land=undefined;
      const source=frame.landCover;
      if(source){
        const size=[source.width,source.height];
        this.land=this.device.createTexture({size,format:sceneFormat,
          usage:GPUTextureUsage.TEXTURE_BINDING|GPUTextureUsage.COPY_DST|GPUTextureUsage.RENDER_ATTACHMENT});
        this.device.queue.copyExternalImageToTexture({source},{texture:this.land,premultipliedAlpha:true},size);
      }
    }
    this.triangles=this.calls=0;
    const azimuth=(frame.sun?.[0]??-52)*rad,altitude=clamp(frame.sun?.[1]??51,9,89)*rad;
    const cover=batches.find(b=>b.cover)?.cover?.data;
    // Keep colour, depth and lights resident while late detail blends in.
    // Don't resubmit the city for every step of the same transition.
    const cache=this.settled;
    if(cache?.camera===c&&cache.paintRevision===frame.paintRevision&&this.target?.w===w&&this.target.h===h&&
      cache.night===night&&cache.time===frame.time&&cache.ambientTime===frame.ambientTime&&cache.azimuth===azimuth&&cache.altitude===altitude&&
      cache.ids.length===batches.length&&batches.every((b,i)=>cache.ids[i]===b.id)&&cache.pages===cover){
      this.show(encoder,frame,this.target,output);
      return {drawCalls:this.calls,triangles:0};
    }
    this.settled=undefined;
    let pose='';
    for(const batch of batches)if(batch.motion){
      batch.offset=displacement(batch.motion,clipTime(frame,batch,batch.motion));
      pose+=':'+batch.offset.join(',');
    }
    this.sun=[Math.sin(azimuth)*Math.cos(altitude),Math.cos(azimuth)*Math.cos(altitude),Math.sin(altitude)];
    this.residency(cover,c);
    this.place(batches);
    const {main,mirror:reflected,sun}=this.views,pages=this.pages??this.empty;
    const useShadow=!frame.groundOnly&&c.mpp<5&&night<1;
    if(!useShadow)this.shadowClock.late=false;
    if(useShadow)this.shadows(encoder,sun,batches,c,[azimuth,altitude].join(':'),pose);
    if(this.target?.w!==w||this.target.h!==h){
      this.target?.destroy();this.bloom?.destroy();this.bloom=undefined;
      this.target=new Target(this.device,w,h,quality==='low'||w*h>5000000?1:4);
    }
    const target=this.target!;
    // Blend the last strip of ground into the same sky as the clear.
    const t=clamp((this.sun[2]-.22)/.47,0,1);
    const low=(1.-t*t*(3.-2*t))*(1-night),dusk=night*(1-night)*4;
    const sky:Vec3=[.909-.828*night+.211*dusk+.11*low,
                    .947-.82*night+.088*dusk-.078*low,
                    .99-.754*night+.055*dusk-.187*low];
    // On small screens use the sky and ripple model directly.
    const mirror=!frame.groundOnly&&!compactView(quality,c.width,c.height)&&reflection(c,batches,quality==='high');
    const shared={light:this.light,sun:this.sun,night,groundBiasLimit:c.groundBiasLimit,groundOnly:!!frame.groundOnly,time:frame.time,
      waterRegion:waterRegion(c.city),bounds:c.city.bounds,mpp:c.mpp,cssFocal:c.focal,
      detail:clamp(1.4-c.mpp*.94,0,1),horizon:sky,haze:c.haze,farEnd:c.shot?.visibility?c.far:0,
      texel:1/this.resolution,shadows:useShadow,span:this.shadowSpan,hasCover:!!this.land,
      surveyPaving:c.city.surveyContext===true};
    const phase=night===0?1 as const:night===1&&!useShadow?2 as const:undefined;
    if(mirror){
      const scale=Math.min(quality==='high'?.8:.5,2048/Math.max(w,h));
      const a=Math.max(1,Math.round(w*scale)),b=Math.max(1,Math.round(h*scale));
      if(this.mirror?.w!==a||this.mirror.h!==b||this.mirror.samples!==target.samples){
        this.mirror?.destroy();this.mirror=new Target(this.device,a,b,target.samples);
        this.groups.delete('maintrue');
      }
      const layer=this.mirror!,lens=mirror.camera;
      reflected.surface.set({...shared,transform:lens.matrix,eye:lens.eye,viewRight:lens.right,viewUp:lens.up,plane:mirror.plane,reflectance:-1,soft:0,height:b});
      reflected.crowd.select(encoder,lens,batches,pages);
      const pass=layer.begin(encoder,'reflection',mirror.water?[0,0,0,0]:[...sky,1]);
      this.scene(pass,reflected,this.bind('mirror'),batches,lens,
        {samples:layer.samples,clipped:true,phase,softness:0},mirror);
      if(mirror.water)this.wires(pass,reflected,batches,lens,night,sky,layer);
      pass.end();
      if(night>.015)this.lights(encoder,reflected,lens,layer,night);
    }
    main.surface.set({...shared,transform:c.matrix,eye:c.eye,viewRight:c.right,viewUp:c.up,soft:quality==='high'?2:1,height:h,resolution:[w,h],
      plane:mirror?mirror.plane:[0,0,0],reflectance:mirror?mirror.strength:0});
    main.crowd.select(encoder,c,batches,pages);
    const pass=target.begin(encoder,'city',[...sky,1]);
    if(c.shot&&c.forward[2]+Math.abs(c.up[2])*.5*c.height/c.focal>-.02)this.sky(pass,c,night,sky,target);
    this.scene(pass,main,this.bind('main',!!mirror),batches,c,
      {samples:target.samples,phase,plain:!mirror&&!shared.farEnd,softness:quality==='high'?2:1});
    this.wires(pass,main,batches,c,night,sky,target);
    pass.end();
    if(night>.015)this.lights(encoder,main,c,target,night);
    if(night>.07){
      this.bloom??=new Bloom(this.kit,w,h);
      this.bloom.render(encoder,target.color);
      this.calls+=5;
    }
    if(!frame.groundOnly&&!this.shadowClock.late)this.settled={camera:c,paintRevision:frame.paintRevision,ambientTime:frame.ambientTime,time:frame.time,night,azimuth,altitude,pages:cover,ids:batches.map(b=>b.id)};
    this.show(encoder,frame,target,output);
    return {drawCalls:this.calls,triangles:this.triangles};
  }
  private shadows(encoder:GPUCommandEncoder,view:Viewpoint,batches:MeshBatch[],c:Camera,angle:string,pose:string) {
    const width=Math.max(256,2**(Math.ceil(Math.log2(c.mpp*Math.max(c.width,c.height)*1.74)*2)/2));
    const grid=width/8;
    const pivot:Vec3=[Math.round(c.target[0]/grid)*grid,Math.round(c.target[1]/grid)*grid,Math.round(c.target[2]/grid)*grid];
    if(!this.shadowClock.due([angle,width,...pivot,+(c.mpp>.55)].join(':')+pose,batches,c))return;
    const m=this.light=lightMatrix(pivot,this.sun,width,this.resolution),k=width*.5;
    this.shadowSpan=width;
    view.surface.set({transform:m,groundBiasLimit:0,bounds:c.city.bounds,viewRight:[k*m[0],k*m[4],k*m[8]],viewUp:[k*m[1],k*m[5],k*m[9]]});
    const shadow:Shadow={pivot,radius:width*.87};
    const added=this.shadowClock.added;
    if(added)batches=added.map(i=>batches[i]);
    view.crowd.select(encoder,c,batches,this.pages??this.empty,shadow);
    const pass=encoder.beginRenderPass({label:'shadow',colorAttachments:[],
      depthStencilAttachment:{view:this.shade.createView(),depthClearValue:1,depthLoadOp:added?'load':'clear',depthStoreOp:'store'}});
    const {programs}=this.kit;
    pass.setBindGroup(0,this.bind('sun'));
    this.meshes(pass,batches,clipPlanes(m),({shape,cover})=>programs.cast({shape,paged:!!cover}));
    const object=programs.cast({shape:'object'});
    this.calls+=view.crowd.draw(pass,object,object);
    pass.end();
  }
  private sky(pass:GPURenderPassEncoder,c:Camera,night:number,horizon:Vec3,t:Target) {
    const pipeline=this.kit.programs.sky(t.samples);
    const uniforms=this.skyUniforms??=new Uniforms(this.device,blocks.sky);
    uniforms.set({night,sun:this.sun,horizon,center:c.forward,east:c.right.map(n=>n*c.width/c.focal),
      north:c.up.map(n=>n*c.height/c.focal),height:t.h});
    pass.setPipeline(pipeline);
    pass.setBindGroup(0,this.device.createBindGroup({layout:pipeline.getBindGroupLayout(0),
      entries:[{binding:0,resource:{buffer:uniforms.buffer}}]}));
    pass.draw(3);this.calls++;
  }
  /** Contact shade, glow, lens blur and the fade from the last image. */
  private show(encoder:GPUCommandEncoder,frame:Frame,target:Target,output:ImageTarget) {
    const {camera:c,night}=frame,{w,h}=target,{quality,device}=this;
    const fade=this.history.advance(frame,w,h,!!this.source);
    this.present.set({keepSurface:true,taps:quality==='high'?24:quality==='low'?6:12,clip:[c.near,c.far],pixel:[1/w,1/h],
      radius:clamp(c.mpp*24,2.1,27),focal:c.focal*h/c.height,night,orbit:c.distance,focus:c.distance*frame.focus,
      aperture:frame.aperture*h/1080,retain:fade?.retain??0,priorClip:fade?.clip});
    const pipeline=this.kit.programs.present(target.samples);
    const prior=fade?.clip?this.source!:this.empty,glow=night>.07&&this.bloom;
    const pass=encoder.beginRenderPass({label:'present',colorAttachments:[
      {view:output.texture.createView(),loadOp:'clear',storeOp:'store'}]});
    pass.setPipeline(pipeline);
    pass.setBindGroup(0,device.createBindGroup({layout:pipeline.getBindGroupLayout(0),entries:[
      {binding:0,resource:{buffer:this.present.buffer}},{binding:1,resource:this.kit.linear},
      ...[target.color,target.depth,glow?glow.near:this.empty,glow?glow.far:this.empty,prior].map((texture,i)=>
        ({binding:i+2,resource:texture.createView()}))]}));
    pass.draw(3);this.calls++;
    pass.end();
    if(fade)this.source=output.texture;
  }
  private residency(data:Uint8Array<ArrayBuffer>|undefined,c:Camera) {
    if(!data||data===this.lastCover)return;
    const [w,s,e,n]=c.city.bounds,size=[(e-w)/512,(n-s)/512];
    if(this.pages?.width!==size[0]||this.pages.height!==size[1]){
      // The map can go straight from one city to another of a different size.
      this.pages?.destroy();
      this.pages=this.device.createTexture({size,format:'r8unorm',usage:GPUTextureUsage.TEXTURE_BINDING|GPUTextureUsage.COPY_DST});
      this.groups.clear();
    }
    this.device.queue.writeTexture({texture:this.pages},data,{bytesPerRow:size[0]},size);
    this.lastCover=data;
  }
  destroy() {
    for(const view of Object.values(this.views))view.destroy();
    for(const texture of [this.empty,this.pages,this.land,this.shade,this.unshaded])texture?.destroy();
    this.target?.destroy();this.mirror?.destroy();this.bloom?.destroy();this.ground.destroy();
    this.present.destroy();this.skyUniforms?.destroy();this.drawBuffer?.destroy();
  }
}
