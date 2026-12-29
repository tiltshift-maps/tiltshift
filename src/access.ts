import type {Region} from './catalog';
import {inside} from './lot';
import type {LngLat,Point} from './types';

/** The centerline of a driveway or path on a small site, from the building
 * out to the edge of the lot, with its width in metres. */
export interface Access {path:LngLat[];width:number;color?:{day:string;night:string}}
export type Drive={type:'Feature';properties:{day?:string;night?:string;joined:boolean};geometry:{type:'Polygon';coordinates:LngLat[][]}};

const reach=45,curb=3,steps=16,samples=24;

/** Continue a site's driveway to the middle of the street in front of it.
 * It leaves along its own direction and turns gently toward the street.
 * The street is drawn on top, so the two join at any line width. With no
 * street ahead, the driveway ends where the site does. */
export function driveway(r:Region,{path,width,color}:Access,streets:LngLat[][]):Drive {
  const [ox,oy]=r.origin,[sx,sy]=r.scale;
  const metres=(p:LngLat):Point=>[(p[0]-ox)*sx,(p[1]-oy)*sy];
  const line=path.map(metres),[x,y]=line[line.length-1],from=line[line.length-2];
  const length=Math.hypot(x-from[0],y-from[1]),ux=(x-from[0])/length,uy=(y-from[1])/length;
  let best=Infinity,end:Point|undefined,nx=0,ny=0,there=false;
  const consider=(p:Point,dx:number,dy:number)=>{
    const u=p[0]-x,v=p[1]-y,ahead=u*ux+v*uy,aside=Math.abs(u*uy-v*ux),size=Math.hypot(dx,dy);
    // A lot can reach the street by itself. Never cross to the next one.
    if(size&&Math.hypot(u,v)<curb)there=true;
    // Drives turn a little to reach the street. They never double back.
    if(!size||ahead<1||Math.hypot(u,v)>reach||aside>ahead)return;
    const cost=ahead+2*aside;
    if(cost>=best)return;
    // Approach across the street, from the side of the house.
    const side=-dy*u+dx*v<0?-1:1;
    best=cost;end=p;nx=-dy/size*side;ny=dx/size*side;
  };
  for(const street of streets){
    let a=metres(street[0]);
    for(let i=1;i<street.length;i++){
      const b=metres(street[i]),dx=b[0]-a[0],dy=b[1]-a[1],count=Math.max(1,Math.min(400,Math.ceil(Math.hypot(dx,dy))));
      if(Math.min(a[0],b[0])<x+reach&&Math.max(a[0],b[0])>x-reach&&Math.min(a[1],b[1])<y+reach&&Math.max(a[1],b[1])>y-reach){
        for(let k=0;k<=count;k++)consider([a[0]+dx*k/count,a[1]+dy*k/count],dx,dy);
        // The point straight ahead, when the street crosses there.
        const cross=ux*dy-uy*dx,t=cross?((a[0]-x)*uy-(a[1]-y)*ux)/cross:-1;
        if(t>=0&&t<=1)consider([a[0]+dx*t,a[1]+dy*t],dx,dy);
      }
      a=b;
    }
  }
  const left:Point[]=[],right:Point[]=[];
  const edge=(px:number,py:number,dx:number,dy:number,w:number)=>{
    const h=w/2/Math.hypot(dx,dy);
    left.push([px-dy*h,py+dx*h]);right.push([px+dy*h,py-dx*h]);
  };
  line.slice(0,-1).forEach((p,i)=>edge(p[0],p[1],line[i+1][0]-p[0],line[i+1][1]-p[1],width));
  if(!end||there)edge(x,y,ux,uy,width);
  else {
    // Turn halfway from a straight line to a square meeting. A full turn
    // bulges sideways in the few metres before most streets.
    const gap=Math.hypot(end[0]-x,end[1]-y),pull=gap*.4;
    nx+=2*(end[0]-x)/gap;ny+=2*(end[1]-y)/gap;
    const size=Math.hypot(nx,ny);nx/=size;ny/=size;
    const bx=x+ux*pull,by=y+uy*pull,cx=end[0]-nx*pull,cy=end[1]-ny*pull;
    for(let i=0;i<=steps;i++){
      const t=i/steps,s=1-t;
      const at=(a:number,b:number,c:number,d:number)=>s*s*s*a+3*s*s*t*b+3*s*t*t*c+t*t*t*d;
      const slope=(a:number,b:number,c:number,d:number)=>s*s*(b-a)+2*s*t*(c-b)+t*t*(d-c);
      // Open up a little toward the street, like a dropped curb.
      edge(at(x,bx,cx,end[0]),at(y,by,cy,end[1]),slope(x,bx,cx,end[0]),slope(y,by,cy,end[1]),width+1.6*t*t*t);
    }
  }
  const ring=[...left,...right.reverse(),left[0]];
  return {type:'Feature',properties:{...color,joined:there||!!end},geometry:{type:'Polygon',
    coordinates:[ring.map(([u,v]):LngLat=>[ox+u/sx,oy+v/sy])]}};
}

/** The part of a building outline that lies under any of the footprints. */
export function share(outline:Point[],footprints:Point[][]):number {
  return sharedCoverage(outline,[footprints]);
}

/** Each site must qualify on its own before we sample the union. */
export function sharedCoverage(outline:Point[],sites:Point[][][]):number {
  const xs=outline.map(p=>p[0]),ys=outline.map(p=>p[1]);
  const w=Math.min(...xs),s=Math.min(...ys),dx=(Math.max(...xs)-w)/samples,dy=(Math.max(...ys)-s)/samples;
  const e=w+dx*samples,n=s+dy*samples;
  const near:Point[][]=[];
  for(const footprints of sites){
    if(!footprints.some(f=>f.some(([x,y])=>x>w-200&&x<e+200&&y>s-200&&y<n+200)))continue;
    // Only a footprint whose bounds meet the outline's can cover any of it.
    for(const f of footprints){
      const u=f.map(p=>p[0]),v=f.map(p=>p[1]);
      if(Math.min(...u)<=e&&Math.max(...u)>=w&&Math.min(...v)<=n&&Math.max(...v)>=s)near.push(f);
    }
  }
  if(!near.length)return 0;
  let all=0,under=0;
  for(let j=0;j<samples;j++)for(let i=0;i<samples;i++){
    const x=w+(i+.5)*dx,y=s+(j+.5)*dy;
    if(!inside(outline,x,y))continue;
    all++;
    if(near.some(f=>inside(f,x,y)))under++;
  }
  return all?under/all:0;
}
/** A model replaces a building when it covers this much of it. A neighbor
 * that only touches the model, or a whole terrace around it, stays. */
export const replaced=.3;
