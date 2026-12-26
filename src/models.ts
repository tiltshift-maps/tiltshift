import {PROBE} from './wasm';

// Host side of wasm/models/src/lib.rs, which reads packed landmarks.
interface Exports {
  memory:WebAssembly.Memory;
  reserve(bytes:number):number;
  restore(at:number,bytes:number):number;
}
/** Memory never shrinks, so replace an instance which a large model has grown. */
const LIMIT=16*1024*1024;

export class Unpacker {
  private exports?:Exports;
  private constructor(private readonly module:WebAssembly.Module) {}

  /** Undefined without WebAssembly or SIMD, or if the page's CSP forbids it.
   * Then nothing is downloaded. */
  static async load(code:()=>Promise<BufferSource>):Promise<Unpacker|undefined> {
    try {
      await WebAssembly.compile(PROBE);
      const unpacker=new Unpacker(await WebAssembly.compile(await code()));
      unpacker.open();
      return unpacker;
    } catch {return;}
  }
  private open() {
    const wasm=new WebAssembly.Instance(this.module).exports as unknown as Exports;
    if(!wasm.restore)throw Error('Incompatible model decoder');
    return this.exports=wasm;
  }
  /** The original unzipped file. Undefined if it is damaged. */
  unpack(data:ArrayBuffer):ArrayBuffer|undefined {
    try {
      const wasm=this.exports??this.open();
      const at=wasm.reserve(data.byteLength)>>>0;
      new Uint8Array(wasm.memory.buffer,at).set(new Uint8Array(data));
      const out=wasm.restore(at,data.byteLength)>>>0,{buffer}=wasm.memory;
      if(buffer.byteLength>LIMIT)this.exports=undefined;
      if(!out)return;
      const [start,length]=new Uint32Array(buffer,out,2);
      return buffer.slice(start,start+length);
    } catch {
      // Memory may be in any state after a trap. The next file starts afresh.
      this.exports=undefined;
      return;
    }
  }
}
