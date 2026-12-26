import type {Geometry,Label} from './mesh';
import type {Relief} from './terrain';
import type {Mask,Vec3} from './types';

// Host side of wasm/src/lib.rs. One call builds a whole file, and each final
// buffer is copied out of linear memory once, ready to transfer.
interface Exports {
  memory:WebAssembly.Memory;
  output_words():number;
  setup(bytes:number):number;
  start(at:number):void;
  reserve(bytes:number):number;
  decode(at:number,maskWords:number,bytes:number):number;
  unpack(at:number,bytes:number):number;
  overview(at:number,bytes:number):number;
  model(at:number,bytes:number):number;
}
/** The bits which lib.rs reads. A new layer has to be added on both sides. */
const layers:Record<Mask['layers'][number],number>={building:1,tree:2,furniture:4,cut:8,road:16,shell:32,overpass:64,outline:128,rail:256,water:512,pier:1024};
/** Memory never shrinks, so replace an instance which a large tile has grown. */
const LIMIT=32*1024*1024;
/** After this many traps in a row, leave some files to TypeScript. */
const TRAPS=3,REST=50;
/** The smallest module with a SIMD instruction. */
export const PROBE=new Uint8Array([0,97,115,109,1,0,0,0,1,5,1,96,0,1,123,3,2,1,0,10,10,1,8,0,65,0,253,15,253,98,11]);

function trig() {
  const out:number[]=[];
  const add=(n:number,angle:(i:number)=>number)=>{
    for(let i=0;i<n;i++)out.push(Math.cos(angle(i)),Math.sin(angle(i)));
  };
  // The same expressions as in decode.ts and fixtures.ts, to the last bit.
  add(256,i=>i*Math.PI/128);
  add(256,i=>i*2.399963);
  add(14,i=>(i+.5)*Math.PI*2/14);
  add(15,i=>i*Math.PI*2/14);
  add(15,i=>i*Math.PI/7);
  add(256,i=>i*Math.PI/255);
  return out;
}

export class Kernel {
  private exports?:Exports;
  private traps=0;
  private rest=0;
  private usable=true;
  private terrain?:Relief;
  private ways=new Uint32Array();
  private readonly text=new TextDecoder();
  /** Largest size of linear memory so far. */
  peak=0;
  constructor(private readonly module:WebAssembly.Module) {}

  /** Undefined without WebAssembly or SIMD, or if the page's CSP forbids it.
   * A download only starts once the browser is known to accept it. */
  static async load(code:BufferSource|(()=>Promise<BufferSource>)):Promise<Kernel|undefined> {
    try {
      if(typeof code==='function'){
        await WebAssembly.compile(PROBE);
        code=await code();
      }
      const kernel=new Kernel(await WebAssembly.compile(code));
      kernel.open();
      return kernel;
    } catch {return;}
  }

  city(terrain:Relief|undefined,ways:Iterable<number>) {
    this.terrain=terrain;
    this.traps=this.rest=0;
    this.usable=true;
    this.ways=Uint32Array.from([...ways].filter(w=>w===w>>>0)).sort();
    try {
      if(this.exports)this.upload(this.exports);
    } catch {
      // A grid the module can't hold stays with TypeScript.
      this.usable=false;
      this.exports=undefined;
    }
  }
  private open() {
    const instance=new WebAssembly.Instance(this.module);
    const wasm=instance.exports as unknown as Exports;
    // A cached, older decoder cannot supply the survey selection table.
    // Fall back to TypeScript rather than interpreting memory past its output.
    if(wasm.output_words?.()!==48)throw Error('Incompatible tile decoder');
    this.upload(wasm);
    return this.exports=wasm;
  }
  private upload(wasm:Exports) {
    const t=this.terrain,cells=t?t.width*t.height:0,detail=t?.detail;
    const patches=[...detail?.offsets??[]],side=((detail?.scale??0)+1)**2;
    if(patches.length>65535)throw Error('Too many terrain patches');
    const angles=trig(),head=8+angles.length;
    const at=wasm.setup(8*head+4*this.ways.length+2*(cells*(detail?2:1)+patches.length*side))>>>0;
    const buffer=wasm.memory.buffer;
    new Float64Array(buffer,at,head).set([t?.x??0,t?.y??0,t?.step??0,t?.width??0,t?.height??0,
      detail?.scale??0,this.ways.length,patches.length*side,...angles]);
    let p=at+8*head;
    new Uint32Array(buffer,p,this.ways.length).set(this.ways);
    p+=4*this.ways.length;
    if(t)new Int16Array(buffer,p,cells).set(t.values);
    p+=2*cells;
    if(detail){
      const index=new Uint16Array(buffer,p,cells).fill(0);
      p+=2*cells;
      for(const [i,[cell,values]] of patches.entries()){
        index[cell]=i+1;
        new Int16Array(buffer,p,side).set(values);
        p+=2*side;
      }
    }
    wasm.start(at);
  }

  // Undefined if a file is malformed or this can't be used. Then decode.ts
  // builds the mesh, or says what is wrong.
  tile(data:ArrayBuffer,masks:Mask[]=[]) {
    // A newer city may name a layer which only decode.ts can judge.
    if(masks.some(m=>m.layers.some(layer=>!Object.hasOwn(layers,layer))))return;
    const shapes=masks.flatMap(({ring,layers:on})=>[
      on.reduce((bits,layer)=>bits|layers[layer],0),ring.length,...ring.flatMap(([x,y])=>[x,y])]);
    return this.run(shapes,data,(wasm,at)=>wasm.decode(at,shapes.length,data.byteLength));
  }
  /** Expand a packed survey tile before removing its synthetic background. */
  unpack(data:ArrayBuffer):ArrayBuffer|undefined {
    if(!this.usable)return;
    try {
      const wasm=this.exports??this.open();
      const at=wasm.reserve(data.byteLength)>>>0;
      new Uint8Array(wasm.memory.buffer,at,data.byteLength).set(new Uint8Array(data));
      const out=wasm.unpack(at,data.byteLength)>>>0;
      if(!out)return;
      const [start,length]=new Uint32Array(wasm.memory.buffer,out,2);
      return wasm.memory.buffer.slice(start,start+length);
    } catch {
      this.exports=undefined;
      return;
    }
  }
  overview(data:ArrayBuffer) {
    const mesh=this.run([],data,(wasm,at)=>wasm.overview(at,data.byteLength));
    if(mesh)mesh.groundIndices??=0;
    return mesh;
  }
  model(data:ArrayBuffer,position:Vec3) {
    return this.run(position,data,(wasm,at)=>wasm.model(at,data.byteLength));
  }
  /** Place the numbers and then the file in memory, call, and copy the mesh. */
  private run(head:number[],data:ArrayBuffer,call:(wasm:Exports,at:number)=>number):Geometry|undefined {
    if(!this.usable||this.rest-->0)return;
    this.rest=0;
    try {
      const wasm=this.exports??this.open();
      const at=wasm.reserve(8*head.length+data.byteLength)>>>0;
      new Float64Array(wasm.memory.buffer,at,head.length).set(head);
      new Uint8Array(wasm.memory.buffer,at+8*head.length).set(new Uint8Array(data));
      const out=call(wasm,at)>>>0;
      const mesh=out?this.read(wasm.memory.buffer,out):undefined;
      const size=wasm.memory.buffer.byteLength;
      this.peak=Math.max(this.peak,size);
      if(size>LIMIT)this.exports=undefined;
      this.traps=0;
      return mesh;
    } catch {
      // Memory may be in any state after a trap. The next file starts afresh.
      if(++this.traps>=TRAPS)this.rest=REST;
      this.exports=undefined;
      return;
    }
  }
  private read(buffer:ArrayBuffer,out:number):Geometry {
    const f=new Float64Array(buffer,out,4),u=new Uint32Array(buffer,out,48);
    const floats=(i:number,width:number)=>new Float32Array(buffer.slice(u[i],u[i]+4*width*u[i+1]));
    const compact=!!u[40];
    const indices=buffer.slice(u[13],u[13]+u[14]*u[15]);
    const labels:Label[]=[];
    for(let i=0;i<u[21];i++){
      const at=u[20]+64*i,v=new Float64Array(buffer,at,5),w=new Uint32Array(buffer,at+40,5);
      labels.push({x:v[0],y:v[1],role:w[0],angle:v[2],rank:w[1],
        text:this.text.decode(new Uint8Array(buffer,w[2],w[3])),run:w[4]?[v[3],v[4]]:undefined});
    }
    const mesh:Geometry={
      vertices:buffer.slice(u[11],u[11]+16*u[12]),
      indices:u[15]===2?new Uint16Array(indices):new Uint32Array(indices),
      water:u[19]?floats(18,5):undefined,
      compact,paneIndices:u[39],
      field:u[10]?{x:f[0],y:f[1],width:u[8],height:u[9],step:f[2],top:f[3],
        values:new Uint16Array(buffer.slice(u[10],u[10]+2*u[8]*u[9]))}:undefined,
      instances:Array.from({length:u[37]?8:7},(_,i)=>floats(22+2*i,7)),labels,buildings:u[38],
    };
    if(mesh.field&&u[45]&&u[47]){
      mesh.field.owners=new Uint16Array(buffer.slice(u[44],u[44]+2*u[45]));
      mesh.field.spans=floats(46,6);
    }
    if(u[17])mesh.clusters=floats(16,8);
    if(u[41])mesh.groundIndices=u[41];
    if(u[43])mesh.wires=floats(42,1);
    return mesh;
  }
}
