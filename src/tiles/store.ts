/** A published release holds only the files that changed. Its city.json says
 * which earlier release has each of the others. */
export interface Store {
  /** City folders relative to the one with this manifest. The first is the
   * default for every file that `files` leaves out. */
  folders:string[];
  files?:Record<string,number>;
  /** Folders with smaller copies of the tiles, in the order of `folders`.
   * Only a WebAssembly decoder that knows the format can read those. */
  packed?:Packed;
  /** The same for landmark models. They need a decoder of their own. */
  models?:Packed;
}
interface Packed {format:number;folders:string[]}
/** The ones that wasm/ reads. The same numbers are in scripts/pack.mjs. */
const FORMAT=1,MODELS=1;

/** The address of a file that city.json leads to. A folder without a store,
 * such as a local `tiles` directory, has all of its files in one place. */
export function tileURL({store}:{store?:Store},root:string,file:string):string {
  if(!store)return root+file;
  const folder=store.folders[store.files?.[file]??0];
  if(folder===undefined)throw Error('Invalid tile release');
  return resolve(folder+file,root);
}
/** The smaller copy of a tile, if this release has one. */
export const packedURL=({store}:{store?:Store},root:string,file:string)=>smaller(store,store?.packed,FORMAT,root,file);
/** The smaller copy of a landmark model. */
export const modelURL=({store}:{store?:Store},root:string,file:string)=>smaller(store,store?.models,MODELS,root,file);
function smaller(store:Store|undefined,copies:Packed|undefined,format:number,root:string,file:string) {
  const folder=copies?.format===format?copies.folders[store!.files?.[file]??0]:undefined;
  return folder?resolve(folder+file,root):undefined;
}
const resolve=(path:string,root:string)=>new URL(path,new URL(root,globalThis.document?.baseURI)).href;
