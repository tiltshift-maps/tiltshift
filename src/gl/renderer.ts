import {leaves,side,levels} from './foliage';
import {clipTime} from '../gl/scene';
import { Camera, clamp, rad, displacement } from '../camera';
import {Ranges,clipPlanes} from './ranges';
import {DetailHistory} from './history';
import {compactView} from '../quality';
import { Mesh, STRIDE, UP } from '../mesh';
import type { Geometry, Label } from '../mesh';
import type * as Scene from './scene';
import type { PageMask } from '../tiles/pages';
import type { Quality, Vec3, MotionKey } from '../types';
import { objectMesh } from '../objects';
import { mirrorPlanes, reflection, type Reflection } from './reflection';
import { waterRegion } from './water';
import {lightMatrix,ShadowClock} from './light';
import { Bloom, bloomShader } from './bloom';
import { Instances } from './instances';
import { grove, type Grove } from './grove';
import { Cables,cableVertex,cableFragment } from './wires';
import { vertex, depth, fragment, fullScreen, post, lightVS, lightFS, skyFragment, specialized } from './shaders';

type GL = WebGL2RenderingContext;
export class Program {
  id: WebGLProgram;
  locations: Record<string,WebGLUniformLocation>={};
  private shaders:WebGLShader[]=[];
  /** Programs created together also compile together, provided nobody asks
   * for a result in between. The owner of a deferred one calls finish(). */
  constructor(private gl:GL,vs:string,fs:string,deferred=false) {
    this.id=gl.createProgram()!;
    for (const [type,source] of [[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]] as const) {
      const shader=gl.createShader(type)!;
      gl.shaderSource(shader,source);
      gl.compileShader(shader);
      gl.attachShader(this.id,shader);
      this.shaders.push(shader);
    }
    gl.linkProgram(this.id);
    if(!deferred)this.finish();
  }
  /** Report a failure and read the uniforms. This waits for the driver. */
  finish() {
    const {gl,shaders}=this;
    if(!shaders.length)return;
    if(!gl.getProgramParameter(this.id,gl.LINK_STATUS)){
      for(const shader of shaders)
        if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(shader)||'Shader failed');
      throw Error(gl.getProgramInfoLog(this.id) || 'Link failed');
    }
    const uniforms=gl.getProgramParameter(this.id,gl.ACTIVE_UNIFORMS);
    for(let i=0;i<uniforms;i++) {
      const name=gl.getActiveUniform(this.id,i)!.name;
      this.locations[name]=gl.getUniformLocation(this.id,name)!;
    }
    // Only a sound program gets here. A broken one throws every time.
    for(const shader of shaders.splice(0))gl.deleteShader(shader);
  }
  /** Whether finish() can return without waiting. */
  done(parallel:KHR_parallel_shader_compile|null) {
    return !this.shaders.length||!!parallel&&!!this.gl.getProgramParameter(this.id,parallel.COMPLETION_STATUS_KHR);
  }
  use() {this.finish();this.gl.useProgram(this.id);return this.locations;}
  destroy(){for(const s of this.shaders)this.gl.deleteShader(s);this.gl.deleteProgram(this.id);}
}


/** Most landmarks have no UVs or dimensions. If every bit of those lanes
 * is zero, keep one zero pair for the draw in front of the vertex data.
 * Keep the inputs intact for glass, stadium seating and other mapped faces. */
function plainVertices(mesh:Geometry) {
  // The shared tree, lamp and vehicle instances have no height field.
  if(mesh.compact||!mesh.field||mesh.field.spans||mesh.groundIndices)return;
  const src=new Uint32Array(mesh.vertices);
  for(let i=0;i<src.length;i+=8)if(src[i+5]|src[i+6]|src[i+7])return;
  const dst=new Uint32Array(2+src.length/8*5);
  for(let i=0,j=2;i<src.length;i+=8,j+=5){
    dst[j]=src[i];dst[j+1]=src[i+1];dst[j+2]=src[i+2];
    dst[j+3]=src[i+3];dst[j+4]=src[i+4];
  }
  return dst;
}

let serial=0;
export class Batch implements Scene.Batch {
  readonly id=++serial;
  readonly vao: WebGLVertexArrayObject;
  readonly vertexCount:number;
  colors?:WebGLBuffer;
  readonly count: number;
  readonly paneIndices: number;
  readonly bytes:number;
  readonly element:number;
  readonly width:number;
  readonly clusters?:Geometry['clusters'];
  readonly groundIndices?:number;
  cover?:PageMask;
  readonly groves:(Grove|undefined)[];
  readonly labels:Label[];
  readonly water:Geometry['water'];
  readonly field:Geometry['field'];
  readonly cables?:Cables;
  landmark?:string;
  motion?:MotionKey[];
  offset?:Vec3;
  private vbo:WebGLBuffer;
  private ibo:WebGLBuffer;
  constructor(private gl:GL,mesh:Geometry) {
    this.groundIndices=mesh.groundIndices;
    this.vertexCount=mesh.vertices.byteLength/(mesh.compact?16:STRIDE);
    this.vao=gl.createVertexArray()!;
    gl.bindVertexArray(this.vao);
    this.vbo=gl.createBuffer()!;
    gl.bindBuffer(gl.ARRAY_BUFFER,this.vbo);
    const plain=plainVertices(mesh);
    const vertices=plain??mesh.vertices;
    gl.bufferData(gl.ARRAY_BUFFER,vertices,gl.STATIC_DRAW);
    const stride=mesh.compact?16:plain?20:STRIDE;
    const attr=(i:number,size:number,type:number,normalize:boolean,offset:number)=>{
      gl.enableVertexAttribArray(i);
      // A non-instanced draw always uses instance zero. Keep these inputs
      // on the VAO, independent of generic values in a shared GL context.
      if(plain&&i>=3){
        gl.vertexAttribPointer(i,size,type,normalize,0,0);
        gl.vertexAttribDivisor(i,1);
      }else gl.vertexAttribPointer(i,size,type,normalize,stride,offset+(plain?8:0));
    };
    attr(0,3,gl.FLOAT,false,0);
    if (mesh.compact) attr(2,4,gl.UNSIGNED_BYTE,false,12);
    else {
      attr(1,4,gl.BYTE,true,12);
      attr(2,4,gl.UNSIGNED_BYTE,false,16);
      attr(3,2,gl.FLOAT,false,20);
      attr(4,2,gl.UNSIGNED_SHORT,false,28);
    }
    this.ibo=gl.createBuffer()!;
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,this.ibo);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,mesh.indices,gl.STATIC_DRAW);
    this.width=mesh.indices.BYTES_PER_ELEMENT;
    this.element=this.width===2?gl.UNSIGNED_SHORT:gl.UNSIGNED_INT;
    this.clusters=mesh.clusters;
    this.paneIndices=mesh.paneIndices??0;
    this.count=mesh.indices.length-this.paneIndices;
    this.bytes=mesh.indices.byteLength+vertices.byteLength+(mesh.clusters?.byteLength??0);
    this.labels=mesh.labels;
    this.water=mesh.water;
    this.bytes+=mesh.water?.byteLength??0;
    this.field=mesh.field;
    this.bytes+=(mesh.field?.values.byteLength??0)+(mesh.field?.owners?.byteLength??0)+(mesh.field?.spans?.byteLength??0);
    gl.bindVertexArray(null);
    if(mesh.wires){
      this.cables=new Cables(gl,mesh.wires);
      this.bytes+=mesh.wires.byteLength;
    }
    this.groves=mesh.instances.map((data,kind)=>data.length?grove(data,kind):undefined);
    for(const g of this.groves)if(g)this.bytes+=g.data.byteLength+g.boxes.byteLength;
  }
  tint(data?:Uint8Array<ArrayBuffer>){
    if(!data&&!this.colors)return;
    const {gl}=this;
    gl.bindVertexArray(this.vao);
    if(data){
      this.colors??=gl.createBuffer()!;
      gl.bindBuffer(gl.ARRAY_BUFFER,this.colors);
      gl.bufferData(gl.ARRAY_BUFFER,data,gl.DYNAMIC_DRAW);
      gl.enableVertexAttribArray(7);
      gl.vertexAttribPointer(7,4,gl.UNSIGNED_BYTE,true,4,0);
    }else{
      // Disabled attributes can still hold a reference to a deleted buffer.
      gl.disableVertexAttribArray(7);
      gl.bindBuffer(gl.ARRAY_BUFFER,this.vbo);
      gl.vertexAttribPointer(7,4,gl.UNSIGNED_BYTE,true,STRIDE,0);
      gl.deleteBuffer(this.colors!);this.colors=undefined;
    }
    gl.bindVertexArray(null);
  }
  destroy() {
    const gl=this.gl;
    if(this.colors)gl.deleteBuffer(this.colors);
    gl.deleteVertexArray(this.vao);
    gl.deleteBuffer(this.vbo);gl.deleteBuffer(this.ibo);
    this.cables?.destroy();
  }
}

export function texture(gl:GL, sizeX:number,sizeY:number, format:number, filter:number) {
  const id=gl.createTexture()!;
  gl.bindTexture(gl.TEXTURE_2D,id);
  gl.texStorage2D(gl.TEXTURE_2D,1,format,sizeX,sizeY);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,filter);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,filter);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  return id;
}

/** A colour-only target for handing the resolved image to a host. */
export class ImageTarget {
  readonly color:WebGLTexture;
  readonly draw:WebGLFramebuffer;
  constructor(private gl:GL,readonly w:number,readonly h:number) {
    this.color=texture(gl,w,h,gl.RGBA8,gl.LINEAR);
    this.draw=gl.createFramebuffer()!;
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.draw);
    gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.color,0);
    if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)
      throw Error('City framebuffer unavailable');
  }
  destroy(){this.gl.deleteTexture(this.color);this.gl.deleteFramebuffer(this.draw);}
}

export class Target {
  color:WebGLTexture;
  z:WebGLTexture;
  draw:WebGLFramebuffer;
  read:WebGLFramebuffer;
  lit:WebGLFramebuffer;
  buffers:WebGLRenderbuffer[]=[];
  valid:boolean;
  constructor(private gl:GL,public w:number,public h:number,msaa=true) {
    this.read=gl.createFramebuffer()!;
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.read);
    this.color=texture(gl,w,h,gl.RGBA8,gl.LINEAR);
    this.z=texture(gl,w,h,gl.DEPTH_COMPONENT24,gl.NEAREST);
    gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.color,0);
    gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,this.z,0);
    this.valid=gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE;
    this.lit=gl.createFramebuffer()!;
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.lit);
    gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.color,0);
    this.valid &&= gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE;
    const samples=!msaa||w*h>5000000?0:Math.min(4,gl.getParameter(gl.MAX_SAMPLES));
    this.draw=this.read;
    if (samples>1) {
      this.draw=gl.createFramebuffer()!;
      gl.bindFramebuffer(gl.FRAMEBUFFER,this.draw);
      for(const [attachment,format] of [[gl.COLOR_ATTACHMENT0,gl.RGBA8],[gl.DEPTH_ATTACHMENT,gl.DEPTH_COMPONENT24]]) {
        const buffer=gl.createRenderbuffer()!;
        gl.bindRenderbuffer(gl.RENDERBUFFER,buffer);
        gl.renderbufferStorageMultisample(gl.RENDERBUFFER,samples,format,w,h);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER,attachment,gl.RENDERBUFFER,buffer);
        this.buffers.push(buffer);
      }
      this.valid &&= gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE;
    }
  }
  resolve() {
    if (this.draw===this.read) return;
    const {gl,w,h}=this;
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER,this.draw);
    gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,this.read);
    gl.blitFramebuffer(0,0,w,h,0,0,w,h,gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT,gl.NEAREST);
    gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER,[gl.COLOR_ATTACHMENT0,gl.DEPTH_ATTACHMENT]);
  }
  destroy() {
    const gl=this.gl;
    gl.deleteTexture(this.color);gl.deleteTexture(this.z);
    if(this.read!==this.draw) gl.deleteFramebuffer(this.draw);
    gl.deleteFramebuffer(this.read);gl.deleteFramebuffer(this.lit);
    for (const b of this.buffers) gl.deleteRenderbuffer(b);
  }
}

interface Phase {program?:Program; timer?:ReturnType<typeof setTimeout>}
const paged=(b:Batch)=>!!b.cover||b.groundIndices!==undefined;

export interface Frame extends Scene.Frame {
  batches:Batch[];
  output?:ImageTarget;
}
export class Renderer implements Scene.Engine {
  gl:GL;
  private main:Program;
  private cast:Program;
  private phases:(Phase|undefined)[]=[];
  private parallel:KHR_parallel_shader_compile|null;
  /** Off for a renderer that is gone before faster shaders pay for themselves. */
  specialize=true;
  private post:Program;
  private lamps:Program;
  private wires?:Program;
  private sky?:Program;
  private bloomProgram:Program;
  private halos?:Bloom;
  private lightsVAO:WebGLVertexArrayObject;
  private objects:Batch[][];
  private instances:Instances;
  private ground:Batch;
  private target?:Target;
  private mirror?:Target;
  private foliage:WebGLTexture;
  private empty:WebGLTexture;
  private land?:WebGLTexture;
  private pages?:WebGLTexture;
  private lastCover?:Uint8Array<ArrayBuffer>;
  private shadow:WebGLFramebuffer;
  private shade:WebGLTexture;
  private rawDepth:WebGLSampler;
  private shadowSpan=256;
  private resolution:number;
  private shadowClock=new ShadowClock();
  private light=new Float32Array(16);
  private calls=0;
  private triangles=0;
  private sun:Vec3=[-.517,.403,.755];
  private ranges=new Ranges();
  private multi:WEBGL_multi_draw|null;
  private history:DetailHistory;
  private settled?:{
    camera:Camera;paintRevision?:number;ambientTime?:number;time:number;night:number;azimuth:number;altitude:number;
    near:WebGLTexture;far:WebGLTexture;pages?:Uint8Array;ids:number[];
  };
  get refining(){return this.history.active||this.shadowClock.late;}
  constructor(public canvas:HTMLCanvasElement,public quality:Quality,context?:GL,fade?:number) {
    const gl=context??canvas.getContext('webgl2',{alpha:false,antialias:false,depth:false,
      powerPreference:'high-performance',preserveDrawingBuffer:false});
    if (!gl) throw Error('Tiltshift requires WebGL 2.');
    this.gl=gl;
    this.multi=gl.getExtension('WEBGL_multi_draw');
    this.parallel=gl.getExtension('KHR_parallel_shader_compile');
    this.history=new DetailHistory(gl,clamp(fade??(quality==='high'?0:190),0,1000));
    this.empty=texture(gl,1,1,gl.RGBA8,gl.NEAREST);
    this.main=new Program(gl,vertex,fragment,true);
    this.cast=new Program(gl,vertex,depth,true);
    this.post=new Program(gl,fullScreen,post,true);
    this.bloomProgram=new Program(gl,fullScreen,bloomShader,true);
    this.lamps=new Program(gl,lightVS,lightFS,true);
    this.foliage=gl.createTexture()!;
    gl.bindTexture(gl.TEXTURE_2D,this.foliage);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,side,side,0,gl.RED,gl.UNSIGNED_BYTE,leaves());
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAX_LEVEL,levels-1);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
    this.lightsVAO=gl.createVertexArray()!;
    const m=new Mesh();
    for(const [x,y] of [[-200000,-200000],[200000,-200000],[200000,200000],[-200000,200000]])
      m.vertex(x,y,0,UP,0);
    m.quad(0);
    this.ground=new Batch(gl,m.finish());
    this.objects=[7,3,1,1,1].map((length,lod)=>Array.from({length},(_,i)=>new Batch(gl,objectMesh(i,lod))));
    this.instances=new Instances(gl,quality,this.objects,this.lightsVAO);
    this.resolution=Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE),quality==='high'?4096:quality==='low'?1024:2048);
    // One shadow texture serves both depth comparisons and blocker searches.
    this.rawDepth=gl.createSampler()!;
    for (const axis of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])
      gl.samplerParameteri(this.rawDepth,axis,gl.CLAMP_TO_EDGE);
    for (const filter of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])
      gl.samplerParameteri(this.rawDepth,filter,gl.NEAREST);
    gl.samplerParameteri(this.rawDepth,gl.TEXTURE_COMPARE_MODE,gl.NONE);
    this.shadow=gl.createFramebuffer()!;
    gl.bindFramebuffer(gl.FRAMEBUFFER,this.shadow);
    this.shade=texture(gl,this.resolution,this.resolution,gl.DEPTH_COMPONENT24,gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL);
    gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,this.shade,0);
    gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE);
    if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE) throw Error('Shadow buffer unavailable');
    gl.bindFramebuffer(gl.FRAMEBUFFER,null);
    gl.enable(gl.DEPTH_TEST);
    gl.depthFunc(gl.LEQUAL);
  }
  /** Resolved depth belongs to the last scene, even when labels update alone. */
  get sceneDepth(){return this.target?.valid?this.target.z:undefined;}
  /** Borrow only for the current frame. A moving pointer never invalidates
   * the city's cached shadow map. */
  get sceneLight(){return {sun:this.sun,matrix:this.light,shadow:this.shade};}
  upload(g:Geometry){return new Batch(this.gl,g);}
  private draw(items:Batch[], loc:Record<string,WebGLUniformLocation>, camera:Camera, shadow?:{pivot:Vec3;radius:number},mirror?:Reflection,
    programs?:{fast:Program;general?:Program}) {
    const gl=this.gl,skipGround=!!mirror?.water,aside=mirror&&mirrorPlanes(mirror);
    const planes=shadow?clipPlanes(this.light):aside??camera.planes;
    let culling=false;
    const cull=(on:boolean)=>{
      if(on===culling)return;
      culling=on;
      if(on){
        // Another layer in the host's context can leave either one reversed.
        gl.cullFace(gl.BACK);gl.frontFace(gl.CCW);
        gl.enable(gl.CULL_FACE);
      }else gl.disable(gl.CULL_FACE);
    };
    const fast=loc;
    if(programs?.general){
      const l=programs.general.use();
      gl.uniform1i(l.instanced,0);gl.uniform1i(l.pageLevel,-1);
      programs.fast.use();
    }
    gl.uniform1i(loc.instanced,0);
    gl.uniform1i(loc.pageLevel,-1);
    if (!shadow&&!skipGround) {
      gl.disable(gl.DEPTH_TEST);
      gl.bindVertexArray(this.ground.vao);
      gl.drawElements(gl.TRIANGLES,6,gl.UNSIGNED_INT,0);
      gl.enable(gl.DEPTH_TEST);
      this.calls++;
    }
    for(const batch of items) {
      if (!batch.count) continue;
      if(programs?.general) {
        // Only the general program can leave out replaced pages.
        const next=paged(batch)?programs.general:programs.fast;
        if((next===programs.fast)!==(loc===fast))loc=next.use();
      }
      if(batch.groundIndices!==undefined) {
        if(shadow||skipGround)continue;
        this.overview(batch,loc);
        continue;
      }
      const ranges=batch.clusters?this.ranges:undefined;
      if(ranges){
        ranges.select(batch.clusters!,planes,batch.width,this.multi?0:1800);
        if(!ranges.length)continue;
      }
      if(batch.colors&&!shadow)gl.uniform1i(loc.tinted,1);
      if(batch.cover)gl.uniform1i(loc.pageLevel,batch.cover.level);
      if(batch.offset)gl.uniform3fv(loc.offset,batch.offset);
      gl.bindVertexArray(batch.vao);
      if(ranges){
        this.calls+=ranges.draw(gl,this.multi,batch.element);
        this.triangles+=ranges.indices/3;
      }else {
        gl.drawElements(gl.TRIANGLES,batch.count,batch.element,0);
        this.calls++;this.triangles+=batch.count/3;
      }
      if(batch.colors&&!shadow)gl.uniform1i(loc.tinted,0);
      if(batch.cover)gl.uniform1i(loc.pageLevel,-1);
      if(batch.offset)gl.uniform3f(loc.offset,0,0,0);
    }
    if(loc!==fast)loc=programs!.fast.use();
    gl.uniform1i(loc.instanced,1);
    if(!shadow){
      gl.uniform3fv(loc.viewRight,camera.right);
      gl.uniform3fv(loc.viewUp,camera.up);
    }
    let treeDraw=false;
    for(const list of this.instances.collect(camera,items,shadow,aside)) {
      if(!list.count||list.kind===7)continue;
      const tree=list.kind<3;
      if(treeDraw!==tree){
        treeDraw=tree;
        gl.uniform1i(loc.treeDraw,+tree);
      }
      const obj=this.objects[list.lod][list.kind];
      // Broadleaf caps and palm fronds face the eye. Folded conifer
      // boughs need both sides, as do the cutaway trees in a mirror.
      cull(!shadow&&!mirror&&(list.kind===0||list.kind===2));
      list.bind(true);
      gl.drawElementsInstanced(gl.TRIANGLES,obj.count,gl.UNSIGNED_INT,0,list.count);
      this.calls++;this.triangles+=obj.count*list.count/3;
    }
    if(treeDraw)gl.uniform1i(loc.treeDraw,0);
    cull(false);
    if(!shadow&&items.some(item=>item.paneIndices)){
      gl.uniform1i(loc.instanced,0);
      gl.enable(gl.BLEND);
      // Keep the receiver flag of the opaque surface behind each pane.
      gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE);
      gl.depthMask(false);
      for(const batch of items)if(batch.paneIndices){
        if(batch.colors)gl.uniform1i(loc.tinted,1);
        if(batch.offset)gl.uniform3fv(loc.offset,batch.offset);
        gl.bindVertexArray(batch.vao);
        gl.drawElements(gl.TRIANGLES,batch.paneIndices,batch.element,batch.count*batch.width);
        if(batch.offset)gl.uniform3f(loc.offset,0,0,0);
        if(batch.colors)gl.uniform1i(loc.tinted,0);
        this.calls++;this.triangles+=batch.paneIndices/3;
      }
      gl.depthMask(true);
      gl.disable(gl.BLEND);
    }
    gl.bindVertexArray(null);
  }
  private drawWires(batches:Batch[],c:Camera,night:number,sky:Vec3,w:number,h:number){
    if(!batches.some(b=>b.cables))return;
    const gl=this.gl;
    this.wires??=new Program(gl,cableVertex,cableFragment);
    const l=this.wires.use();
    gl.uniformMatrix4fv(l.transform,false,c.matrix);
    gl.uniform1f(l.focal,c.focal*h/c.height);
    gl.uniform2f(l.size,w,h);
    gl.uniform1f(l.night,night);
    gl.uniform3fv(l.sky,sky);
    gl.uniform2f(l.fog,...c.haze);
    gl.enable(gl.BLEND);
    gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
    gl.depthMask(false);
    for(const batch of batches)if(batch.cables){
      batch.cables.draw();
      this.calls++;
      this.triangles+=batch.cables.count*2;
    }
    gl.bindVertexArray(null);
    gl.depthMask(true);
    gl.disable(gl.BLEND);
  }
  private lightPass(c:Camera, target:Target, opacity:number){
    const gl=this.gl, l=this.lamps.use();
    gl.bindFramebuffer(gl.FRAMEBUFFER,target.lit);
    gl.disable(gl.DEPTH_TEST);
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE,gl.ONE);
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,target.z);
    gl.uniform1i(l.zbuf,0);
    gl.uniform2f(l.pixel,1/target.w,1/target.h);
    gl.uniform2f(l.clip,c.near,c.far);
    gl.uniform1f(l.opacity,opacity);
    gl.uniform2f(l.scale,.5*c.width/c.focal,.5*c.height/c.focal);
    gl.uniform3fv(l.eye,c.eye);
    const [x,y,z]=[c.right,c.up,c.forward];
    gl.uniformMatrix3fv(l.camera,false,[x[0],y[0],z[0],x[1],y[1],z[1],x[2],y[2],z[2]]);
    for(const list of this.instances.lights) {
      if(!list.count)continue;
      gl.uniform1i(l.street,+(list.kind===4));
      list.bind(list.kind===7);
      gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,list.count);
      this.calls++;this.triangles+=list.count*2;
    }
    gl.bindVertexArray(null);
    gl.disable(gl.BLEND);
  }
  render(input:Scene.Frame) {
    const frame=input as Frame;
    const gl=this.gl,{camera:c,batches,night}=frame;
    const w=frame.output?.w??this.canvas.width,h=frame.output?.h??this.canvas.height;
    const output=frame.output?.draw??null;
    if(frame.landCover!==undefined){
      this.settled=undefined;
      if(this.land)gl.deleteTexture(this.land);
      this.land=undefined;
      const image=frame.landCover;
      if(image){
        this.land=texture(gl,image.width,image.height,gl.RGBA8,gl.LINEAR);
        gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,image);
      }
    }
    const quality=this.quality;
    // A tap changes the camera, never the lighting pipeline. Use the same
    // target for an entire gesture, including the first resting frame.
    this.triangles=this.calls=0;
    const azimuth=(frame.sun?.[0]??-52)*rad;
    const altitude=clamp(frame.sun?.[1]??51,9,89)*rad;
    // Keep colour, depth and lights resident while late detail blends in.
    // Don't resubmit the city for every step of the same transition.
    const cache=this.settled;
    if(cache?.camera===c&&cache.paintRevision===frame.paintRevision&&this.target?.w===w&&this.target.h===h&&
       cache.night===night&&cache.time===frame.time&&cache.ambientTime===frame.ambientTime&&cache.azimuth===azimuth&&cache.altitude===altitude&&
       cache.ids.length===batches.length&&batches.every((b,i)=>cache.ids[i]===b.id)&&
       cache.pages===batches.find(b=>b.cover)?.cover?.data) {
      this.present(frame,this.target,cache.near,cache.far);
      return {drawCalls:this.calls,triangles:0};
    }
    this.settled=undefined;
    let pose='';
    for(const batch of batches)if(batch.motion){
      batch.offset=displacement(batch.motion,clipTime(frame,batch,batch.motion));
      pose+=':'+batch.offset.join(',');
    }
    gl.enable(gl.DEPTH_TEST);
    this.sun=[Math.sin(azimuth)*Math.cos(altitude),Math.cos(azimuth)*Math.cos(altitude),Math.sin(altitude)];
    this.bindPages(batches,c);
    const useShadow=!frame.groundOnly&&c.mpp<5&&night<1;
    if(!useShadow)this.shadowClock.late=false;
    if(useShadow) {
      const width=Math.max(256,2**(Math.ceil(Math.log2(c.mpp*Math.max(c.width,c.height)*1.74)*2)/2));
      const grid=width/8;
      const pivot:Vec3=[Math.round(c.target[0]/grid)*grid,Math.round(c.target[1]/grid)*grid,Math.round(c.target[2]/grid)*grid];
      const place=[azimuth,altitude,width,...pivot,+(c.mpp>.55)].join(':')+pose;
      if (this.shadowClock.due(place,batches,c)) {
        this.light=lightMatrix(pivot,this.sun,width,this.resolution);this.shadowSpan=width;
        gl.viewport(0,0,this.resolution,this.resolution);
        gl.bindFramebuffer(gl.FRAMEBUFFER,this.shadow);
        const added=this.shadowClock.added;
        if(!added)gl.clear(gl.DEPTH_BUFFER_BIT);
        gl.enable(gl.POLYGON_OFFSET_FILL);
        gl.polygonOffset(1.65,2.2);
        const l=this.cast.use();
        gl.uniform4fv(l.bounds,c.city.bounds);
        gl.uniform1i(l.pages,4);
        gl.uniformMatrix4fv(l.transform,false,this.light);
        const k=width*.5;
        gl.uniform3f(l.viewRight,k*this.light[0],k*this.light[4],k*this.light[8]);
        gl.uniform3f(l.viewUp,k*this.light[1],k*this.light[5],k*this.light[9]);
        this.draw(added?added.map(i=>batches[i]):batches,l,c,{pivot,radius:width*.87});
        gl.disable(gl.POLYGON_OFFSET_FILL);
      }
    }
    if (!this.target||this.target.w!==w||this.target.h!==h) {
      this.target?.destroy();
      this.target=new Target(gl,w,h,quality!=='low');
      this.halos?.destroy();this.halos=undefined;
    }
    const post=this.target?.valid ? this.target : undefined;
    gl.viewport(0,0,w,h);
    gl.bindFramebuffer(gl.FRAMEBUFFER,post?.draw??output);
    // Blend the last strip of ground into the same sky as the clear.
    const t=clamp((this.sun[2]-.22)/.47,0,1);
    const low=(1.-t*t*(3.-2*t))*(1-night),dusk=night*(1-night)*4;
    const sky:Vec3=[.909-.828*night+.211*dusk+.11*low,
                    .947-.82*night+.088*dusk-.078*low,
                    .99-.754*night+.055*dusk-.187*low];
    gl.clearColor(...sky,1);
    gl.clear(gl.DEPTH_BUFFER_BIT|gl.COLOR_BUFFER_BIT);
    if(c.shot&&c.forward[2]+Math.abs(c.up[2])*.5*c.height/c.focal>-.02){
      this.sky??=new Program(gl,fullScreen,skyFragment);
      const s=this.sky.use();
      gl.uniform1f(s.night,night);
      gl.uniform3fv(s.sun,this.sun);
      gl.uniform3fv(s.horizon,sky);
      gl.uniform3fv(s.center,c.forward);
      gl.uniform3fv(s.east,c.right.map(n=>n*c.width/c.focal));
      gl.uniform3fv(s.north,c.up.map(n=>n*c.height/c.focal));
      gl.disable(gl.DEPTH_TEST);
      gl.drawArrays(gl.TRIANGLES,0,3);this.calls++;
      gl.enable(gl.DEPTH_TEST);
    }
    // On small screens use the sky and ripple model directly. The extra
    // reflected view otherwise compiles a second pipeline during a pan.
    const mirror=post&&!frame.groundOnly&&!compactView(quality,c.width,c.height)&&reflection(c,batches,quality==='high');
    const fast=post&&quality!=='high'&&!c.shot&&(night===0||night===1)?this.phase(night,!!mirror):undefined;
    const general=!fast||batches.some(b=>b.count&&paged(b))?this.main:undefined;
    const uniforms=(program:Program)=>{
      const l=program.use();
      gl.uniformMatrix4fv(l.transform,false,c.matrix);
      gl.uniform1f(l.groundBiasLimit,c.groundBiasLimit);
      gl.uniform1i(l.groundOnly,+!!frame.groundOnly);
      gl.uniformMatrix4fv(l.light,false,this.light);
      gl.uniform3fv(l.eye,c.eye);
      gl.uniform3fv(l.sun,this.sun);
      gl.uniform1f(l.night,night);
      gl.uniform1f(l.time,frame.time);
      gl.uniform4fv(l.waterRegion,waterRegion(c.city));
      gl.uniform4fv(l.bounds,c.city.bounds);
      gl.uniform1f(l.mpp,c.mpp);
      gl.uniform1f(l.cssFocal,c.focal);
      gl.uniform1f(l.detail,clamp(1.4-c.mpp*.94,0,1));
      gl.uniform3fv(l.horizon,sky);
      gl.uniform2f(l.haze,...c.haze);
      gl.uniform1f(l.farEnd,c.shot?.visibility?c.far:0);
      gl.uniform1f(l.texel,1/this.resolution);
      gl.uniform1i(l.shadows,+useShadow);
      gl.uniform1i(l.shade,0);
      gl.uniform1i(l.pages,4);
      gl.uniform1i(l.coverImage,5);
      gl.uniform1i(l.foliage,6);
      gl.uniform1i(l.hasCover,+!!this.land);
      gl.uniform1i(l.surveyPaving,+(c.city.surveyContext===true));
      gl.uniform1i(l.blockers,3);
      gl.uniform1f(l.span,this.shadowSpan);
      gl.uniform1i(l.soft,quality==='high'?2:post?1:0);
      gl.uniform1i(l.mirrorImage,2);
      gl.uniform1f(l.reflectance,0);
      return l;
    };
    const slow=general&&uniforms(general);
    const l=fast?uniforms(fast):slow!;
    gl.activeTexture(gl.TEXTURE6);gl.bindTexture(gl.TEXTURE_2D,this.foliage);
    gl.activeTexture(gl.TEXTURE5);gl.bindTexture(gl.TEXTURE_2D,this.land??this.empty);
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,this.shade);
    gl.activeTexture(gl.TEXTURE4);
    gl.bindTexture(gl.TEXTURE_2D,this.pages??this.empty);
    gl.activeTexture(gl.TEXTURE3);
    gl.bindTexture(gl.TEXTURE_2D,this.shade);
    gl.bindSampler(3,this.rawDepth);
    gl.activeTexture(gl.TEXTURE2);
    gl.bindTexture(gl.TEXTURE_2D,this.empty);
    if(mirror){
      const scale=Math.min(quality==='high'?.8:.5,2048/Math.max(w,h));
      const a=Math.max(1,Math.round(w*scale)),b=Math.max(1,Math.round(h*scale));
      if(!this.mirror||this.mirror.w!==a||this.mirror.h!==b){
        this.mirror?.destroy();this.mirror=new Target(gl,a,b,post.draw!==post.read);
      }
      const layer=this.mirror;
      gl.bindTexture(gl.TEXTURE_2D,this.empty);
      if(layer.valid){
        gl.bindFramebuffer(gl.FRAMEBUFFER,layer.draw);
        gl.viewport(0,0,a,b);
        if(mirror.water)gl.clearColor(0,0,0,0);
        gl.clear(gl.DEPTH_BUFFER_BIT|gl.COLOR_BUFFER_BIT);
        // The programs share a view. The fast one is left in use.
        const look=(set:(l:Record<string,WebGLUniformLocation>)=>void)=>{
          if(general&&fast)set(general.use());
          set((fast??this.main).use());
        };
        look(l=>{
          gl.uniformMatrix4fv(l.transform,false,mirror.camera.matrix);
          gl.uniform3fv(l.eye,mirror.camera.eye);
          gl.uniform3fv(l.plane,mirror.plane);
          gl.uniform1f(l.reflectance,-1);
          // The reflection occupies a fraction of the screen. Use the short
          // shadow filter and share the main view's resident geometry.
          gl.uniform1i(l.soft,0);
        });
        // A terrace projecting from the building itself can appear in its
        // own glass. The mirror plane clips the back half of the geometry.
        this.draw(batches,l,mirror.camera,undefined,mirror,fast&&{fast,general});
        if(mirror.water)this.drawWires(batches,mirror.camera,night,sky,a,b);
        layer.resolve();
        if(night>.015){
          this.lightPass(mirror.camera,layer,night);
          gl.enable(gl.DEPTH_TEST);
          gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,this.shade);
          gl.activeTexture(gl.TEXTURE2);
        }
        look(l=>{
          gl.uniform1i(l.soft,quality==='high'?2:1);
          gl.uniformMatrix4fv(l.transform,false,c.matrix);
          gl.uniform3fv(l.eye,c.eye);
          gl.uniform1f(l.reflectance,mirror.strength);
          gl.uniform2f(l.resolution,w,h);
        });
        gl.bindTexture(gl.TEXTURE_2D,layer.color);
      }
      gl.viewport(0,0,w,h);
      gl.bindFramebuffer(gl.FRAMEBUFFER,post.draw);
    }
    this.draw(batches,l,c,undefined,undefined,fast&&{fast,general});
    this.drawWires(batches,c,night,sky,w,h);
    if(post) {
      post.resolve();
      if(night>.015)this.lightPass(c,post,night);
      let near=this.empty,far=this.empty;
      if(night>.07){
        this.halos??=new Bloom(gl,w,h);
        [near,far]=this.halos.render(this.bloomProgram.use(),post.color);
        gl.viewport(0,0,w,h);
        this.calls+=5;
      }
      if(!frame.groundOnly&&!this.shadowClock.late)this.settled={camera:c,paintRevision:frame.paintRevision,ambientTime:frame.ambientTime,time:frame.time,night,azimuth,altitude,near,far,
        pages:batches.find(b=>b.cover)?.cover?.data,ids:batches.map(b=>b.id)};
      this.present(frame,post,near,far);
    }
    return {drawCalls:this.calls,triangles:this.triangles};
  }
  private present(frame:Frame,post:Target,near:WebGLTexture,far:WebGLTexture) {
    const {gl,quality}=this,{camera:c,night}=frame,{w,h}=post;
    const output=frame.output?.draw??null;
    gl.viewport(0,0,w,h);
    gl.bindVertexArray(null);
    gl.bindFramebuffer(gl.FRAMEBUFFER,output);
    gl.disable(gl.DEPTH_TEST);
    const o=this.post.use();
    gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,near);
    gl.uniform1i(o.halo,2);
    gl.activeTexture(gl.TEXTURE4);gl.bindTexture(gl.TEXTURE_2D,far);
    gl.uniform1i(o.aura,4);
    gl.uniform1i(o.keepSurface,+!!frame.output);
    this.history.bind(o,frame,w,h,this.empty);
    gl.uniform1i(o.taps,quality==='high'?24:quality==='low'?6:12);
    gl.uniform2f(o.clip,c.near,c.far);
    gl.uniform2f(o.pixel,1/w,1/h);
    gl.uniform1f(o.radius,clamp(c.mpp*24,2.1,27));
    gl.uniform1f(o.focal,c.focal*h/c.height);
    gl.uniform1f(o.night,night);
    gl.uniform1f(o.orbit,c.distance);
    gl.uniform1f(o.focus,c.distance*frame.focus);
    gl.uniform1f(o.aperture,frame.aperture*h/1080);
    gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,post.color);
    gl.uniform1i(o.image,0);
    gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,post.z);
    gl.uniform1i(o.zbuf,1);
    gl.drawArrays(gl.TRIANGLES,0,3);this.calls++;
    this.history.presented();
  }
  private bindPages(batches:Batch[],c:Camera) {
    const gl=this.gl;
    const [w,s,e,n]=c.city.bounds;
    const data=batches.find(b=>b.cover)?.cover?.data;
    gl.activeTexture(gl.TEXTURE4);
    gl.bindTexture(gl.TEXTURE_2D,this.pages??this.empty);
    if(data&&(!this.pages||data!==this.lastCover)){
      if(!this.pages){
        this.pages=gl.createTexture()!;
        gl.bindTexture(gl.TEXTURE_2D,this.pages);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
      } else gl.bindTexture(gl.TEXTURE_2D,this.pages);
      gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);
      gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,(e-w)/512,(n-s)/512,0,gl.RED,gl.UNSIGNED_BYTE,data);
      gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);
      this.lastCover=data;
    }
    // Creating the screen target can allocate a texture on the active unit.
    gl.activeTexture(gl.TEXTURE0);
  }
  private overview(batch:Batch,loc:Record<string,WebGLUniformLocation>) {
    const gl=this.gl;
    gl.uniform1i(loc.pageLevel,0);
    gl.bindVertexArray(batch.vao);
    const ground=batch.groundIndices!;
    gl.disable(gl.DEPTH_TEST);
    gl.drawElements(gl.TRIANGLES,ground,batch.element,0);
    gl.enable(gl.DEPTH_TEST);
    gl.drawElements(gl.TRIANGLES,batch.count-ground,batch.element,ground*batch.width);
    gl.uniform1i(loc.pageLevel,-1);
    this.calls+=2;this.triangles+=batch.count/3;
  }
  /** The faster program for full day or full night once it is ready. The first
   * request only starts a timer, so it never competes with the first view. */
  private phase(night:0|1,mirror:boolean) {
    const {gl,parallel}=this,slot=night+2*+mirror,entry=this.phases[slot];
    if(!entry){
      if(!this.specialize)return;
      const next:Phase=this.phases[slot]={};
      next.timer=setTimeout(()=>{
        next.program=new Program(gl,vertex,specialized(night,mirror),true);
        // Without a way to ask, the driver gets a while to finish.
        if(!parallel)next.timer=setTimeout(()=>this.adopt(next),1500);
      },1500);
      return;
    }
    if(entry.program?.done(parallel))this.adopt(entry);
    return entry.program?.done(null)?entry.program:undefined;
  }
  private adopt(entry:Phase) {
    // The general program can draw everything. A failure costs only speed.
    try{entry.program?.finish();}catch{entry.program?.destroy();entry.program=undefined;}
  }
  /** Fail here, before a frame depends on it. */
  check(){for(const p of [this.main,this.cast,this.post,this.bloomProgram,this.lamps])p.finish();}
  destroy(){
    const gl=this.gl;
    if(this.pages)gl.deleteTexture(this.pages);
    if(this.land)gl.deleteTexture(this.land);
    this.history.destroy();this.ground.destroy();this.instances.destroy();
    for (const set of this.objects) for(const batch of set) batch.destroy();
    for(const phase of this.phases){clearTimeout(phase?.timer);phase?.program?.destroy();}
    this.main.destroy();this.cast.destroy();this.post.destroy();this.target?.destroy();
    this.bloomProgram.destroy();this.halos?.destroy();
    this.wires?.destroy();
    this.sky?.destroy();
    this.lamps.destroy();gl.deleteVertexArray(this.lightsVAO);
    gl.deleteTexture(this.foliage);
    this.mirror?.destroy();gl.deleteTexture(this.empty);gl.deleteTexture(this.shade);gl.deleteSampler(this.rawDepth);gl.deleteFramebuffer(this.shadow);
  }
}
