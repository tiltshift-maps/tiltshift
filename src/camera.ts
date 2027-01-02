import {clipPlanes} from './gl/ranges';
import { groundAt } from './terrain';
import type { CityManifest, LngLat, Point, Shot, Vec3, View, MotionKey } from './types';

export const rad = Math.PI / 180;
export const clamp = (n: number, lo: number, hi: number) => Math.max(lo, Math.min(hi, n));
export const mix = (a: number, b: number, t: number) => a+(b-a)*t;
export const spin = (angle: number) => ((angle + 180) % 360 + 360) % 360 - 180;
export const ease = (t: number) => t*t*(3-2*t);
export const dot = (a: Vec3, b: Vec3) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
/** A host map can supply its own lens, padding and local mercator scale. */
export interface Framing {
  focal:number; offset:Point; scale:Point;
  /** Host elevation in metres at the zero of a standalone lot. */
  datum?:number;
}
const groundScale=(city:CityManifest)=>40075016.68558*Math.cos(city.origin[1]*rad)/512;
/** MapLibre's scale at this latitude, relative to the city's own frame. */
export function mercator(city:CityManifest,latitude:number):Point {
  const scale=40075016.68558*Math.cos(city.origin[1]*rad)/360;
  return [scale/city.scale[0],scale/Math.cos(latitude*rad)/city.scale[1]];
}
const shotFocal=(shot:Shot,height:number)=>.5*height/Math.tan((shot.fieldOfView??35)*rad*.5);

export function toLocal(city: CityManifest, ll: LngLat): Point {
  return [(ll[0]-city.origin[0])*city.scale[0], (ll[1]-city.origin[1])*city.scale[1]];
}

export function toGeo(city: CityManifest, p: Point): LngLat {
  return [city.origin[0]+p[0]/city.scale[0], city.origin[1]+p[1]/city.scale[1]];
}

/** Units stay in the local metric frame. Outside a path, hold its endpoint. */
export function displacement(keys:MotionKey[],seconds:number):Vec3 {
  let i=1;
  while(i<keys.length-1&&keys[i][0]<seconds)i++;
  const a=keys[i-1],b=keys[i];
  const t=clamp((seconds-a[0])/(b[0]-a[0]),0,1);
  return [mix(a[1],b[1],t),mix(a[2],b[2],t),mix(a[3],b[3],t)];
}

/** Keep the eye on the same side of a narrow street when a tall viewport
 * would otherwise force a landmark past the host's default zoom limit.
 * At the limit the eye is farther from the target. Reduce its pitch just
 * enough to hold its horizontal distance, leaving the bearing unchanged.
 * Hosts with a deliberately lower zoom limit keep their own framing. */
export function fitStreet(view:View,maxZoom=21.5):View {
  if(view.zoom<=maxZoom||maxZoom<21.5)return view;
  const pitch=Math.asin(Math.sin(view.pitch*rad)*2**(maxZoom-view.zoom))/rad;
  return {...view,pitch,zoom:maxZoom};
}

/** A standalone map can focus above the ground. First slide the target
 * down the optical axis, preserving the actual shot until we hit ground.
 * Only the distance still unaccounted for needs a different pitch. */
export function fitLandmark(city:CityManifest,view:View,focal:number):View {
  if(view.zoom<=21.5)return view;
  if(view.altitude<=0)return fitStreet(view);
  const p=view.pitch*rad,b=view.bearing*rad;
  const distance=focal*groundScale(city)/2**view.zoom;
  const extra=distance*(2**(view.zoom-21.5)-1);
  const travel=Math.min(extra,view.altitude/Math.cos(p));
  const forward=travel*Math.sin(p);
  const [x,y]=toLocal(city,view.center);
  const u=x+forward*Math.sin(b),v=y+forward*Math.cos(b);
  const altitude=Math.max(0,view.altitude-travel*Math.cos(p)+
    groundAt(city.relief,x,y)-groundAt(city.relief,u,v));
  const zoom=travel===extra?21.5:view.zoom-Math.log2(1+travel/distance);
  return fitStreet({...view,center:toGeo(city,[u,v]),altitude,zoom});
}

export function sanitized(city: CityManifest, v: View): View {
  const [x,y] = toLocal(city, v.center);
  if (![x,y,v.zoom,v.bearing,v.pitch,v.altitude].every(Number.isFinite))
    throw new RangeError('Camera values must be finite numbers.');
  const b = city.bounds;
  return {
    center: toGeo(city, [clamp(x,b[0]+5,b[2]-5), clamp(y,b[1]+5,b[3]-5)]),
    zoom: clamp(v.zoom, 10, 21.5), bearing: spin(v.bearing),
    pitch: clamp(v.pitch, 0, 70), altitude: clamp(v.altitude, 0, 650)
  };
}

export function interpolate(a: View, b: View, t: number, arc = 0): View {
  return {
    center: [mix(a.center[0], b.center[0], t), mix(a.center[1], b.center[1], t)],
    bearing: a.bearing + spin(b.bearing-a.bearing)*t,
    pitch: mix(a.pitch, b.pitch, t),
    zoom: mix(a.zoom, b.zoom, t)-arc*4*t*(1-t), altitude: mix(a.altitude,b.altitude,t)
  };
}

/** World axes are east, north, up. Screen dimensions here are CSS pixels. */
export class Camera {
  /** Sun angle for the shadow bounds of this view, in degrees. */
  sunAltitude?:number;
  readonly target: Vec3;
  readonly right: Vec3;
  readonly up: Vec3;
  readonly forward: Vec3;
  readonly eye: Vec3;
  readonly mpp: number;
  readonly focal: number;
  readonly distance: number;
  readonly near: number;
  readonly far: number;
  readonly groundBiasLimit: number;
  readonly haze:Point;
  readonly matrix: Float32Array;
  readonly planes: number[][];

  /** A shot supplies its own eye and lens. It never changes map gesture limits. */
  static fromShot(city:CityManifest,input:Shot,width:number,height:number){
    const shot:Shot={...input,eye:[...input.eye],target:[...input.target]};
    const {eye,target,fieldOfView=35,visibility}=shot;
    if(eye.length!==3 || target.length!==3 ||
        ![...eye,...target,fieldOfView,visibility??0].every(Number.isFinite) ||
        fieldOfView<4||fieldOfView>110 ||
        (visibility!==undefined&&(visibility<100||visibility>30000)) ||
        (shot.datum!==undefined&&!['city','ground'].includes(shot.datum)))
      throw RangeError('Invalid camera shot');
    const center:LngLat=[target[0],target[1]];
    const [x,y]=toLocal(city,center),[a,b]=toLocal(city,[eye[0],eye[1]]);
    const [w,s,e,n]=city.bounds;
    if(x<w||x>e||y<s||y>n)throw RangeError('Target is outside city coverage');
    const ground=groundAt(city.relief,x,y);
    const altitude=target[2]-(shot.datum==='city'?ground:0);
    const z=eye[2]+(shot.datum==='city'?0:groundAt(city.relief,a,b));
    const dx=x-a,dy=y-b,dz=z-ground-altitude;
    const length=Math.hypot(dx,dy,dz);
    if(length<.5||length>60000)throw RangeError('Invalid camera distance');
    // Keep the horizon and distant surfaces on the same sky curve, even
    // for callers that leave atmospheric range up to the lens.
    shot.visibility??=clamp(length*4.7+500,1450,30000);
    const pitch=Math.atan2(Math.hypot(dx,dy),dz)/rad;
    const bearing=Math.atan2(dx,dy)/rad;
    const zoom=Math.log2(groundScale(city)*shotFocal(shot,height)/length);
    return new Camera(city,{center,altitude,pitch,bearing,zoom},width,height,undefined,shot);
  }

  constructor(public city: CityManifest, public view: View, public width: number, public height: number,
    mirror?:Vec3|number,public shot?:Shot,public framing?:Framing) {
    const yaw = view.bearing * rad, p = view.pitch*rad;
    const s = Math.sin(yaw), c = Math.cos(yaw), u = Math.cos(p), v = Math.sin(p);
    this.right = [c,-s,0];
    this.up = [s*u,c*u,v];
    this.forward = [s*v,c*v,-u];
    this.mpp = groundScale(city)/2**view.zoom;
    this.focal = framing?.focal??(shot?shotFocal(shot,height):Math.max(1.58*height, .82*width));
    this.distance = this.focal*this.mpp;
    this.target = [...toLocal(city, view.center), view.altitude];
    this.target[2]+=groundAt(city.relief,this.target[0],this.target[1]);
    if(typeof mirror==='number'){
      this.target[2]=2*mirror-this.target[2];
      this.up[2]*=-1;
      this.forward[2]*=-1;
    } else if(mirror){
      const [nx,ny,d]=mirror;
      const flip=(v:Vec3,offset=0)=>{
        const k=2*(v[0]*nx+v[1]*ny+offset);
        v[0]-=k*nx;v[1]-=k*ny;
      };
      flip(this.target,d);flip(this.right);flip(this.up);flip(this.forward);
    }
    this.eye = this.target.map((n,i)=>n-this.forward[i]*this.distance) as Vec3;
    this.near = shot?clamp(this.distance*.002,.115,30):Math.max(.35,this.distance*clamp(this.mpp*.062,.018,.23));
    this.far = shot?.visibility?Math.max(this.distance*1.2,shot.visibility*1.18):this.distance*7.5+1800;
    // For perspective z = a*w + b, a clip-space shift q moves a surface
    // q/(abs(b)-q) times its distance along the view ray. Limit the extra
    // separation to 1/12 of a pixel's footprint there. Explicit shots keep
    // their original depth, including long lenses with very small near planes.
    this.groundBiasLimit=shot?0:2*this.near/(12*this.focal+1);
    this.haze=shot?.visibility?[Math.min(this.distance*.97,this.far*.15),this.far*.602]:
      [this.distance*1.06,this.distance*2.37+55];
    const sx = 2*this.focal/width, sy = 2*this.focal/height;
    const a = (this.far+this.near)/(this.far-this.near);
    const b = -2*this.far*this.near/(this.far-this.near);
    const matrix = this.matrix = new Float32Array(16);
    for (let i=0; i<4; i++) {
      matrix[i*4]   = (i===3 ? -dot(this.right,this.eye) : this.right[i])*sx;
      matrix[i*4+1] = (i===3 ? -dot(this.up,this.eye) : this.up[i])*sy;
      matrix[i*4+3] = i===3 ? -dot(this.forward,this.eye) : this.forward[i];
      matrix[i*4+2] = a*matrix[i*4+3]+(i===3 ? b : 0);
    }
    if(framing){
      // Apply the local derivative of Mercator around the current centre,
      // avoiding large globe-relative translations in the GPU's floats.
      for(let j=0;j<4;j++) {
        for(let i=0;i<2;i++) {
          const delta=matrix[i*4+j]*(framing.scale[i]-1);
          matrix[12+j]-=delta*this.target[i];
          matrix[i*4+j]+=delta;
        }
      }
      for(let i=0;i<16;i+=4){
        matrix[i]+=2*framing.offset[0]/width*matrix[i+3];
        matrix[i+1]-=2*framing.offset[1]/height*matrix[i+3];
      }
    }
    this.planes=clipPlanes(matrix);
  }

  intersects(x:number,y:number,half:number,top:number): boolean {
    for(let i=0;i<6;i++) {
      const p=this.planes[i];
      if(p[0]*x+p[1]*y+p[3]+half*(Math.abs(p[0])+Math.abs(p[1])) + Math.max(p[2]*top,0)<0) return false;
    }
    return true;
  }
  depth(x:number,y:number,z=0) {
    return this.forward[0]*(x-this.eye[0])+this.forward[1]*(y-this.eye[1])+this.forward[2]*(z-this.eye[2]);
  }
  project(x:number,y:number,z=0): Point {
    z+=groundAt(this.city.relief,x,y);
    if(this.framing){
      const a=this.matrix,w=a[3]*x+a[7]*y+a[11]*z+a[15];
      if(w<this.near)return[NaN,NaN];
      return [this.width*(1+(a[0]*x+a[4]*y+a[8]*z+a[12])/w)/2,
        this.height*(1-(a[1]*x+a[5]*y+a[9]*z+a[13])/w)/2];
    }
    const w = this.depth(x,y,z);
    if (w < this.near) return [NaN,NaN];
    const p: Vec3 = [x-this.eye[0], y-this.eye[1], z-this.eye[2]];
    return [this.width/2+dot(p,this.right)*this.focal/w, this.height/2-dot(p,this.up)*this.focal/w];
  }
  ground(p: Point, z = 0): Point {
    const x=(p[0]-this.width/2-(this.framing?.offset[0]??0))/this.focal;
    const y=(this.height/2-p[1]+(this.framing?.offset[1]??0))/this.focal;
    const dz=Math.min(-.008, this.forward[2]+y*this.up[2]);
    const dx=this.forward[0]+x*this.right[0]+y*this.up[0];
    const dy=this.forward[1]+x*this.right[1]+y*this.up[1];
    let h=groundAt(this.city.relief,this.target[0],this.target[1]),px=0,py=0;
    for(let i=0;i<9;i++){
      const t=(z+h-this.eye[2])/dz;
      px=this.eye[0]+t*dx;py=this.eye[1]+t*dy;
      if(this.framing) {
        px=this.target[0]+(px-this.target[0])/this.framing.scale[0];
        py=this.target[1]+(py-this.target[1])/this.framing.scale[1];
      }
      const next=groundAt(this.city.relief,px,py);
      if(Math.abs(next-h)<.0001)break;
      h=next;
    }
    return [px,py];
  }
}
