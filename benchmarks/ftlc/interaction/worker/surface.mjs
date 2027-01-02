// Fixed to the map's own viewport. Controls and the actual DOM stay on the host.
export function surface(canvas, size, labels) {
  const doc=new EventTarget();
  const style=()=>({setProperty(k,v){this[k]=v},removeProperty(k){delete this[k]}});
  class Box extends EventTarget {
    nodeType=1; ownerDocument=doc; style=style(); children=[]; clientLeft=0; clientTop=0;
    classList={add(){},remove(){},toggle(){},contains(){return false}};
    constructor(name){super();this.tagName=name.toUpperCase()}
    get clientWidth(){return size.width}
    get clientHeight(){return size.height}
    get offsetWidth(){return size.width}
    get offsetHeight(){return size.height}
    getBoundingClientRect(){return new DOMRect(0,0,size.width,size.height)}
    appendChild(x){x.parentNode=this;this.children.push(x);return x}
    removeChild(x){this.children=this.children.filter(y=>x!==y)}
    insertBefore(x){return this.appendChild(x)}
    contains(x){return x===this||this.children.some(c=>c===x||c.contains?.(x))}
    setAttribute(k,v){this[k]=v}
    getAttribute(k){return this[k]}
    querySelector(){return null}
    querySelectorAll(){return []}
    remove(){this.parentNode?.removeChild(this)}
    focus(){}
    blur(){}
  }
  const root=new Box('div');
  const decorate=c=>Object.assign(Object.defineProperties(c,{clientWidth:{get:()=>size.width},clientHeight:{get:()=>size.height},offsetWidth:{get:()=>size.width},offsetHeight:{get:()=>size.height}}),{after(){},clientLeft:0,clientTop:0},{style:style(),ownerDocument:doc,classList:root.classList,
    setAttribute:Box.prototype.setAttribute,remove:Box.prototype.remove,focus(){},blur(){},
    getBoundingClientRect:()=>root.getBoundingClientRect()});
  self.labelSurface=decorate(labels);
  let claimed=false;
  function create(tag) {
    if(tag==='canvas'){
      const c=decorate(new OffscreenCanvas(300,150));
      const get=c.getContext.bind(c);
      c.getContext=(kind,options)=>{
        if(!claimed&&['webgpu','webgl2'].includes(kind)&&c.className?.includes('maplibregl-canvas')){
          claimed=true; canvas.width=c.width;canvas.height=c.height;
          Object.defineProperties(c,Object.fromEntries(['width','height'].map(key=>[key,{get:()=>canvas[key],set:v=>{canvas[key]=v}}])));
          c.getContext=canvas.getContext.bind(canvas);
          return c.getContext(kind,options);
        }
        return get(kind,options);
      };
      return c;
    }
    if(tag==='a')return new URL(location.href);
    return new Box(tag);
  }
  Object.assign(doc,{defaultView:self,baseURI:new URL('../map',import.meta.url).href,location,
    createElement:create,createElementNS:(_,tag)=>create(tag),getElementById:()=>root,
    body:new Box('body'),documentElement:new Box('html'),head:new Box('head'),
    querySelector:()=>null,querySelectorAll:()=>[],visibilityState:'visible'});
  class Input extends Event {
    constructor(type,props){super(type,{cancelable:true});for(const [key,value] of Object.entries(props))Object.defineProperty(this,key,{value})}
  }
  Object.assign(self,{window:self,document:doc,HTMLElement:Box,Element:Box,HTMLCanvasElement:OffscreenCanvas,
    HTMLImageElement:class {},HTMLVideoElement:class {},Image:class {},MouseEvent:Input,KeyboardEvent:Input,
    TouchEvent:Input,WheelEvent:Input,PointerEvent:Input,devicePixelRatio:size.dpr,
    getComputedStyle:x=>x.style,matchMedia:q=>Object.assign(new EventTarget(),{matches:q.includes('pointer:fine')&&size.fine}),
    ResizeObserver:class {observe(){} unobserve(){} disconnect(){}},
    requestIdleCallback:fn=>setTimeout(()=>fn({timeRemaining:()=>4}),1),cancelIdleCallback:clearTimeout});
  return {root,claimed:()=>claimed,dispatch(map,{type,...props}){
    const area=map.getCanvasContainer();
    for(const key of ['touches','targetTouches','changedTouches'])for(const touch of props[key]||[])touch.target=area;
    if(type==='blur')return self.dispatchEvent(new Event('blur'));
    if(type==='mousemove')doc.dispatchEvent(new Input(type,props));
    area.dispatchEvent(new Input(type,props));
    if(type==='mouseup')doc.dispatchEvent(new Input(type,props));
  }};
}
