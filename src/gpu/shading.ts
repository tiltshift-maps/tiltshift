// Generated from src/gl by scripts/wgsl.mjs. Edit the GLSL and run it again.
export interface Shading {uniforms:Record<string,string>;code:string}

export const surface:Shading={uniforms:{"tinted":"bool","transform":"mat4x4f","groundBiasLimit":"f32","instanced":"bool","groundOnly":"bool","treeDraw":"bool","viewRight":"vec3f","viewUp":"vec3f","offset":"vec3f","eye":"vec3f","sun":"vec3f","night":"f32","detail":"f32","haze":"vec2f","farEnd":"f32","horizon":"vec3f","pageLevel":"i32","bounds":"vec4f","reflectance":"f32","plane":"vec3f","resolution":"vec2f","hasCover":"bool","surveyPaving":"bool","mpp":"f32","cssFocal":"f32","shadows":"bool","light":"mat4x4f","span":"f32","soft":"i32","texel":"f32","time":"f32","waterRegion":"vec4f"},code:`
var<private> tinted:bool;
var<private> transform:mat4x4f;
var<private> groundBiasLimit:f32;
var<private> instanced:bool;
var<private> groundOnly:bool;
var<private> treeDraw:bool;
var<private> viewRight:vec3f;
var<private> viewUp:vec3f;
var<private> offset:vec3f;
var<private> eye:vec3f;
var<private> sun:vec3f;
var<private> night:f32;
var<private> detail:f32;
var<private> haze:vec2f;
var<private> farEnd:f32;
var<private> horizon:vec3f;
var<private> pageLevel:i32;
var<private> bounds:vec4f;
var<private> reflectance:f32;
var<private> plane:vec3f;
var<private> resolution:vec2f;
var<private> hasCover:bool;
var<private> surveyPaving:bool;
var<private> mpp:f32;
var<private> cssFocal:f32;
var<private> shadows:bool;
var<private> light:mat4x4f;
var<private> span:f32;
var<private> soft:i32;
var<private> texel:f32;
var<private> time:f32;
var<private> waterRegion:vec4f;
var<private> position:vec3f;
var<private> normal:vec4f;
var<private> properties:vec4f;
var<private> uv:vec2f;
var<private> metric:vec2f;
var<private> instance:vec4f;
var<private> orientation:vec3f;
var<private> accent:vec4f;
var<private> highlight:vec4f;
var<private> P:vec3f;
var<private> N:vec3f;
var<private> UV:vec4f;
var<private> M:vec4f;
var<private> color:vec4f;
fn pigment(hue:f32,value:f32)->vec3f{
  var baseLeaf:vec3f=vec3f(.194,.587,.559) + min(hue,10.) * vec3f(.04,.014, - .036);
  if(hue == 11.){
    baseLeaf=vec3f(.95,.585,.491);
  }
  if(hue == 12.){
    baseLeaf=vec3f(.543,.289,.361);
  }
  if(hue == 13.){
    baseLeaf=vec3f(.933,.541,.612);
  }
  if(hue == 14.){
    baseLeaf=vec3f(.799,.837,.526);
  }
  if(hue == 15.){
    baseLeaf=vec3f(.634,.483,.829);
  }
  return baseLeaf + vec3f(1.,.79,.36) * ((value - 8.) * .021);
}
fn vertex_main(){
  highlight=select(vec4f(0.),accent,tinted && normal.w == 0.);
  P=position + offset;
  N=normal.xyz;
  M=properties;
  UV=vec4f(uv,metric / 16.);
  if(M.x >= 128.){
    M.x-=128.;
    UV=vec4f(0.);
    N=vec3f(0.,0.,1.);
    if(M.x >= 32. && M.x < 40.){
      M.x+=64.;
    }
  }
  if(groundOnly && M.x >= 32.){
    clipPosition=vec4f(2.,2.,2.,1.);
    return;
  }
  if(instanced){
    var rot:mat2x2f=mat2x2f(orientation.x,orientation.y, - orientation.y,orientation.x);
    var p:vec3f=position;
    if(treeDraw){
      var tree:u32=u32(abs(instance.w));
      var size:f32=(.12 + .04 * f32(tree & 31u)) * (1. + .095 * orientation.x);
      var lift:f32=.05 * (f32((tree >> 5u) & 15u) - 6.) + .054 * orientation.y;
      var taper:f32=.12 * (f32((tree >> 9u) & 15u) - 8.);
      var rise:f32=.059 * (f32((tree >> 13u) & 7u) - 4.);
      M.z=f32((tree >> 16u) & 15u);
      M.y=4. + f32((tree >> 20u) & 7u) + 1.69 * orientation.y;
      var proxy:bool=M.x == 50. && M.w >= 254.;
      var tuft:bool=tree >= 8388608u;
      if(M.x != 52.){
        {let v=pigment(M.z,M.y);M.y=v.x;M.z=v.y;M.w=v.z;}
      }
      if(proxy){
        var pine:bool=instance.w < 0.;
        if(pine){
          M.x=55.;
        }
        var radius:f32=(select(.46,.64,pine)) * size;
        var halfHeight:f32=(select(.34,.41,pine)) * (1. - lift);
        var height:f32=mix(radius,halfHeight,viewUp.z * viewUp.z);
        var middle:f32=1. - halfHeight + .2 * rise;
        P=vec3f(instance.xy,orientation.z + middle * instance.z + .14);
        P+=instance.z * (viewRight * p.x * radius + viewUp * p.y * height + cross(viewRight,viewUp) * p.z);
        N=(p.x * viewRight + p.y * viewUp) * .73 + vec3f(0.,0.,middle - .647) * 1.93;
        {let v=p.xy;UV.x=v.x;UV.y=v.y;}
        if(viewUp.z < 0.){
          UV.y= - p.y;
        }
        UV.z=middle + viewUp.z * p.y * height;
        UV.w= - .31 * instance.z;
        clipPosition=transform * vec4f(P,1.);
        return;
      }
      var scale:f32=size * (select(select(1.33,2.12,M.x == 51.),2.36,M.x == 55.));
      scale*=1. + taper * (p.z - .59);
      var edge:f32=dot(p.xy,p.xy);
      if(M.x == 52.){
        scale=mix(clamp(size * 1.27,.82,1.53),scale,smoothstep(.003,.028,edge) * smoothstep(.12,.31,p.z));
        lift*=smoothstep(.16,.47,p.z);
      }
      if(properties.w == 2.){
        var joint:f32=metric.x / 16384.;
        var branch:f32=metric.y / 16384. - 1.;
        var irregular:f32=max(0.,taper) * branch;
        var fall:f32=(select(1.016,1.083,tuft)) - .38 * rise - .476 * irregular;
        p.z=joint + lift * (1. - joint) + (p.z - joint) * fall;
        p.z+=rise * edge * 1.8;
        scale*=1. + .33 * irregular;
      }else {
        p.z+=lift * min(1. - p.z,2.4 * p.z) + rise * edge * 9.;
      }
      p.x*=scale;
      p.y*=scale * (.93 + .075 * orientation.y);
      var lean:f32=.034 * orientation.x + .004;
      p.x+=max(0.,p.z - .06) * lean;
      if(M.x != 52. && properties.w == 0.){
        var xy:vec2f=rot * p.xy;
        var toward:vec3f=cross(viewRight,viewUp);
        if(dot(toward,vec3f(transform[0].w,transform[1].w,transform[2].w)) > 0.){
          toward= - toward;
        }
        var width:f32=metric.x * (scale / 16384.);
        var height:f32=metric.y * ((1. - lift) / 16384.);
        if(M.x == 50. && rise <  - .2){
          height=min(.92 * p.z,height + 1.04 * max(0.,.684 - p.z));
          width*=.82;
        }else if(M.x == 50.){
          var flare:f32=.58 * taper + .23 * rise;
          if(position.z > .768){
            p.z+=height * .31 * flare;
            height*=1. - .31 * flare;
            width*=1. - .39 * flare;
          }else if(edge > .0){
            width*=1. + .15 * flare;
            height*=1. + .31 * flare;
          }
        }
        var sizeY:f32=mix(width,height,viewUp.z * viewUp.z);
        var face:vec2f=normal.xy;
        if(M.x == 50.){
          if(orientation.x + position.y < 0.){
            UV.x= - uv.x;
          }
          if(tuft){
            UV.x+=2.;
          }
        }
        var side:vec3f=viewRight * face.x + viewUp * face.y;
        var dome:vec3f=viewRight * (face.x * width) + viewUp * (face.y * sizeY) + toward * (normal.z * width * .42);
        P=vec3f(instance.xy,orientation.z + .14) + (vec3f(xy,p.z) + dome) * instance.z;
        N=side * .738 + vec3f(xy,p.z - .647) * 2.07;
        UV.z=p.z + dome.z;
        if(viewUp.z < 0.){
          UV.y= - uv.y;
        }
        UV.w=.265 * instance.z;
        clipPosition=transform * vec4f(P,1.);
        return;
      }
      if(properties.w == 2.){
        P=vec3f(instance.xy,orientation.z + .14) + vec3f(rot * p.xy,p.z) * instance.z;
        N=vec3f(rot * normal.xy,normal.z);
        if(transform[3].w == 1.){
          {let v=rot * p.xy * (.14 * instance.z * abs(uv.x));P.x-=v.x;P.y-=v.y;}
        }
        UV.z=p.z;
        UV.w=.134 * instance.z;
        clipPosition=transform * vec4f(P,1.);
        return;
      }
      if(properties.w == 1.){
        var root:f32=metric.y / 16384.;
        root+=lift * (1. - root);
        var stem:vec3f=vec3f(rot * vec2f(lean * (root - .06),0.),root);
        var axis:vec3f=vec3f(rot * p.xy,p.z) - stem;
        var side:vec3f=normalize(cross(axis,cross(viewRight,viewUp)) + vec3f(.00001));
        var blade:vec2f=select(uv,vec2f(uv.x - uv.y,uv.x + uv.y) * .5,transform[3].w == 1.);
        if(M.x == 51. && transform[3].w != 1.){
          blade.x=.65 * uv.x + (select(.35, - .35,side.z < 0.));
          UV.x=select(blade.x, - blade.x,side.z < 0.);
        }
        var width:f32=metric.x / 16384.;
        var q:vec3f=stem + axis * (.5 + .54 * blade.y) + side * (width * scale * blade.x);
        P=vec3f(instance.xy,orientation.z + .14) + q * instance.z;
        N=side * blade.x * .74 + axis * 2.72 + vec3f(0.,0.,.738);
        UV.z=q.z;
        UV.w=.147 * instance.z;
        clipPosition=transform * vec4f(P,1.);
        return;
      }
      N.z*=scale;
    }else {
      M.y=modulo(instance.w,256.);
      M.z=floor(instance.w / 256.);
    }
    {let v=instance.xy + (rot * p.xy) * instance.z;P.x=v.x;P.y=v.y;}
    P.z=p.z * instance.z + 0.14 + orientation.z;
    {let v=rot * normal.xy;N.x=v.x;N.y=v.y;}
    UV.y=p.z;
  }
  clipPosition=transform * vec4f(P,1.);
  if(M.x < .5){
    var w:f32=clipPosition.w;
    var requested:f32=mix(.0000017,.000045,smoothstep(400.,2400.,w)) * w;
    clipPosition.z+=max(.0000017 * w,min(requested,groundBiasLimit));
  }
  if(M.x == 1. || M.x == 2. || M.x == 13. || M.x == 31. || M.x == 68.){
    M.x= - M.x;
  }
}
fn replaced()->bool{
  if(pageLevel < 0){
    return false;
  }
  var cell:vec2f=floor(P.xy / 512.);
  if(pageLevel > 0 && M.z > 0. && ((M.x >= 32. && M.x < 48.) || M.x >= 96.)){
    var local:vec2f=vec2f(modulo(M.w,16.),floor(M.w / 16.));
    cell=local + 16. * round((cell - local) / 16.);
  }
  var uv:vec2f=((cell + .5) * 512. - bounds.xy) / (bounds.zw - bounds.xy);
  return sample_pages(uv).r * 255. > f32(pageLevel) + .5;
}
fn skyColor(ray:vec3f,horizon:vec3f,sun:vec3f,night:f32)->vec3f{
  var a:f32=clamp(ray.z,0.,1.);
  var dusk:f32=4. * night * (1. - night);
  var sunward:f32=max(0.,dot(ray,sun));
  var top:vec3f=mix(vec3f(.331,.683,.961),vec3f(.033,.053,.139),night);
  top+=dusk * vec3f(.187, - .017, - .003);
  var altitude:f32=1. - exp( - a * (2.77 + dusk * 1.695));
  var c:vec3f=mix(horizon,top,altitude);
  c+=vec3f(.097,.04,.008) * dusk * exp( - 55. * (a - .067) * (a - .067));
  c+=vec3f(1.,.692,.381) * (.131 * pow(sunward,7.) + .45 * pow(sunward,137.)) * (1. - night);
  return c;
}
const honey:vec3f=vec3f(1.,.736,.378);
fn saturate(v:f32)->f32{
  return clamp(v,0.,1.);
}
fn hash(q:vec2f)->f32{
  var p:vec3f=fract(vec3f(q.xyx) * vec3f(.1031,.1030,.0973));
  p+=dot(p,p.yzx + 33.33);
  return fract((p.x + p.y) * p.z);
}
fn noise2(p:vec2f)->f32{
  var i:vec2f=floor(p);
  var f:vec2f=fract(p);
  f=f * f * (3. - 2. * f);
  return mix(mix(hash(i),hash(i + vec2f(1,0)),f.x),mix(hash(i + vec2f(0,1)),hash(i + 1.),f.x),f.y);
}
fn box2(uv:vec2f,ext:vec2f,aa:vec2f)->f32{
  var d:vec2f=smoothstep(ext - aa,ext + aa,abs(uv));
  return (1. - d.x) * (1. - d.y);
}
fn coverage(normal:vec3f,lit:f32,water:bool)->f32{
  var s:vec3f=(light * vec4f(P,1.)).xyz * .5 + .5;
  var edge:f32=max(abs(s.x - .5),abs(s.y - .5));
  if(edge >= .5 || s.z > 1. || s.z < 0.){
    return 0.;
  }
  var fade:f32=1. - smoothstep(.408,.499,edge);
  var depth:f32=max(span,1200.) / .775;
  var bias:f32=texel * (.147 + .64 * (1. - lit)) * span / depth;
  s.z-=bias;
  if(soft == 0 || water){
    var t:vec2f=vec2f(texel * .82,texel * .39);
    var u:vec2f=vec2f( - t.y,t.x);
    var c:f32=sample_shade(vec3f(s.xy + t,s.z)) + sample_shade(vec3f(s.xy - t,s.z)) + sample_shade(vec3f(s.xy + u,s.z)) + sample_shade(vec3f(s.xy - u,s.z));
    return (1. - c * .25) * fade;
  }
  var slope:vec2f=(light * vec4f(normal,0.)).xy * (span * .5) * span / depth / max(.115,lit);
  var penumbra:f32=0.;var blocked:f32=0.;
  var offset:vec2f=vec2f(.92387953,.38268343);
  for(var i:i32=0;i < 5;i++){
    var pt:vec2f=select(offset * min(.0023,max(.34 / span,texel * 1.85)),vec2f(0.),i == 0);
    var d:f32=s.z + dot(slope,pt) - sample_blockers(s.xy + pt).r;
    penumbra+=max(0.,d);
    blocked+=step(.000001,d);
    offset=vec2f(offset.y, - offset.x);
  }
  var gap:f32=penumbra * depth / max(blocked,1.);
  var spread:f32=clamp((.12 + gap * .060) / span,texel * .995,texel * (select(6.5,15.,soft > 1)));
  var lightSum:f32=0.;
  var samples:i32=select(8,16,soft > 1);
  offset=vec2f(.667614,.744507);
  for(var i:i32=0;i < 16;i++){
    if(i == samples){
      break;
    }
    offset=mat2x2f( - .737369,.67549, - .67549, - .737369) * offset;
    var delta:vec2f=offset * spread * sqrt((f32(i) + .42) / f32(samples));
    lightSum+=sample_shade(vec3f(s.xy + delta,s.z + dot(slope,delta)));
  }
  return (1. - lightSum / f32(samples)) * fade;
}
fn crest(p:vec2f,right:vec2f,footprint:f32)->f32{
  var cell:vec2f=vec2f(p.x + .43 * floor(p.y),p.y);
  var seed:f32=hash(floor(cell));
  var delta:vec2f=fract(cell) - .5 - .434 * (fract(seed * vec2f(73.65,41.36)) - .5);
  var f:vec2f=vec2f(dot(delta,right),dot(delta,vec2f( - right.y,right.x)));
  var pulse:f32=.5 + .5 * sin(time * .97 + seed * 42.);
  var x:f32=f.x / (.073 + .154 * pulse);
  var drift:f32=f.y + .047 * (pulse - .5);
  var d:f32=drift + (.081 * fract(seed * 8.) - .056) * x * x + .008 * x;
  var aa:f32=max(.002,.058 * footprint);
  var fade:f32=smoothstep(.36,.85,seed) * (.17 + .83 * pulse);
  var line:f32=1. - smoothstep( - aa,aa,abs(d) - .019 * (1. - x * x));
  var light:f32=fade * max(0.,1. - x * x * x * x);
  var echo:f32=1. - smoothstep( - aa,aa,abs(d + .055 - .011 * x) - .011 + .054 * (x + .42) * (x + .42));
  var spark:vec2f=abs(vec2f(f.x - .023,.48 * drift));
  var star:f32=1. - smoothstep(.029 - aa,.056 + aa,spark.x + spark.y + 112. * spark.x * spark.y);
  return (line + .68 * echo * step(.68,seed) + star * step(.951,seed)) * light;
}
fn waterColor(k:i32,v:vec3f,dx:vec2f,footprint:f32,river:bool)->vec3f{
  var p:vec2f=mat2x2f(.857,.515, - .515,.857) * P.xy;
  var bed:f32=noise2(p * vec2f(.00593,.01142));
  var swell:f32=noise2(p * vec2f(.045,.089) + vec2f(.042,.096) * time + bed * 2.5);
  var bend:f32=(swell - .5) * 2.;
  var fine:f32=1. - smoothstep(.246,.696,footprint);
  var inland:f32=select(smoothstep(.35,3.,P.z),0.,k == 1);
  var mud:f32=saturate((P.x - waterRegion.x) * waterRegion.z) * (1. - inland);
  var reach:f32=1. - smoothstep(.72,2.67,footprint);
  var shallows:f32=mix(.46,smoothstep(.17,.87,bed + .034 * bend),.31 + .69 * reach);
  var deep:vec3f=mix(vec3f(.094,.44,.692),vec3f(.045,.493,.631),inland);
  var pale:vec3f=mix(vec3f(.162,.641,.779),vec3f(.14,.75,.657),inland);
  var silt:vec3f=mix(vec3f(.506,.364,.222),vec3f(.678,.503,.315),shallows);
  var body:vec3f=mix(mix(deep,pale,shallows),silt,mud);
  if(k == 13){
    body=vec3f(.151,.732,.823);
  }
  if(k == 68){
    body=M.yzw / 255.;
    if(waterRegion.w > 0.){
      var basin:vec2f=(P.xy - waterRegion.xy) * waterRegion.w;
      basin.y=(basin.y - .18 * basin.x) * 2.19;
      var depth:f32=dot(basin,basin) + bend * .08;
      var clear:vec3f=mix(vec3f(.023,.289,.702),vec3f(.121,.825,.778),smoothstep(.015,1.13,depth));
      body=mix(clear,body,smoothstep(2.4,6.4,depth));
    }
  }
  var shadow:f32=0.;
  if(shadows){
    shadow=coverage(vec3f(0.,0.,1.),sun.z,true) * (1. - smoothstep(3.4,5.,mpp)) * (1. - smoothstep(.8,1.,night));
  }
  var grazing:f32=1. - abs(v.z);
  var c:vec3f=mix(body,body * vec3f(.21,.272,.448) + vec3f(.01,.017,.077),night);
  c=mix(c,horizon,.031 + .55 * grazing * grazing);
  c+=vec3f(.022,.029,.03) * bend * (1. - .64 * night) * reach;
  c*=1. - shadow * vec3f(.38,.296,.217);
  if(reflectance > 0. && river){
    var pool:f32=select(0.,1.,k == 68 || k == 13);
    var ripple:f32=fine * sin(p.y * 1.21 + .85 * sin(p.x * .53 + time * .37) + 2.4 * bend - time);
    var warp:vec2f=(vec2f(.26,.51) * bend + vec2f(.112,.49) * ripple) * (.008 + .012 * fine) * (1. - .46 * pool);
    var image_:vec4f=sample_mirrorImage(fragCoord.xy / resolution + warp);
    var weight:f32=reflectance * (.251 + .351 * grazing + .207 * night) * (1. - .28 * pool);
    var level:f32=1. - smoothstep(1.,4.,abs(P.z - plane.z));
    c+=level * weight * (image_.rgb * vec3f(.77,.942,1.) - image_.a * c);
  }
  var right:vec2f=normalize(dx + vec2f(.000001,0.));
  var shine:f32=0.;
  if(fine > 0.){
    shine=crest(P.xy / 10.,right,footprint) * fine;
  }
  if(fine < 1. && reach > 0.){
    shine+=crest(P.xy / 31.,right,footprint * .323) * reach * .84 * (1. - fine);
  }
  c+=vec3f(.798,.789,.711) * shine * (1. - .754 * night) * (1. - .69 * shadow);
  return c;
}
fn stone(k:i32,tint:f32)->vec3f{
  var base:vec3f;
  if(k == 1){
    base=vec3f(.98,.87,.705);
  }else if(k == 2){
    base=vec3f(.82,.548,.403);
  }else if(k == 3){
    base=vec3f(.569,.759,.854);
  }else if(k == 4){
    base=vec3f(.655,.823,.846);
  }else if(k == 5){
    base=vec3f(.754,.78,.78);
  }else if(k == 6){
    base=vec3f(.707,.405,.312);
  }else if(k == 7){
    base=vec3f(.962,.791,.66);
  }else {
    base=vec3f(.921,.875,.807);
  }
  return mix(base,vec3f(.96,.943,.925),.365 + .108 * (1. - detail)) * (.941 + .093 * tint);
}
fn rooms(grid:vec2f,seed:f32,office:bool,resolution:f32,window:f32,density:f32,ordinary:bool)->vec3f{
  var id:vec2f=floor(grid);
  var r:f32=hash(id + vec2f(seed,4.));
  var floorId:f32=hash(vec2f(id.y,seed));
  var room:vec2f=vec2f(floor((id.x + floorId * 2.) * (select(.53,.18,office))),id.y);
  var open:f32=hash(room + vec2f(seed,31.));
  var scheme:f32=hash(room + vec2f(47.,seed));
  var lit:f32=smoothstep(.69,.96,open + floorId * (select(.102,.22,office)) + r * .048);
  var cool:f32=select(.094,.43,office);
  var warm:vec3f=mix(vec3f(1.,.55,.22),vec3f(1.,.888,.592),scheme);
  var rgb:vec3f=mix(warm,vec3f(.543,.821,1.),1. - smoothstep(cool - .08,cool + .05,scheme));
  var strip:f32=1. - smoothstep(.1,.42,abs(fract(grid.y) - .731));
  var close:vec3f=rgb * lit * window * (.565 + .216 * r + .19 * strip);
  var far:vec3f=(select(vec3f(.18,.136,.083),vec3f(.212,.189,.164),office)) * density * (.78 + .44 * fract(seed * .109));
  if(ordinary){
    close*=step(.72,hash(room + vec2f(seed + 79.,103.)));
    far*=.28;
  }
  return mix(far,close,resolution);
}
fn roof(family:i32,tint:f32,n:vec3f)->vec3f{
  var stonework:vec3f=mix(stone(family,tint),vec3f(.843,.848,.841),.71);
  if(family == 7 || family == 6){
    stonework=mix(stonework,vec3f(.56,.611,.648),.32);
  }
  if(n.z < .965){
    stonework*=vec3f(.86,.878,.903);
  }
  return stonework;
}
fn closeFacade(family:i32,glass:bool,var_:f32,n:vec3f,v:vec3f,widths:vec2f,base:ptr<function,vec3f>,emissive:ptr<function,vec3f>,ambient:ptr<function,f32>){
  var historic:bool=family == 1 || family == 2 || family == 6;
  var ratio:f32=select(select(select(select(2.65,2.35,family == 1),3.3,family == 7),4.8,family == 5),1.95,glass);
  var cols:f32=max(1.,round(UV.z / ratio));
  var grid:vec2f=vec2f(UV.x / max(.05,UV.z) * cols,UV.y / max(1.,UV.w));
  var cell:vec2f=fract(grid) - .5;
  var delta:vec2f=widths * vec2f(cols / max(.05,UV.z),1. / max(1.,UV.w)) * .56;
  var aa:vec2f=clamp(delta,vec2f(.002),vec2f(.25));
  var fine:f32=1. - smoothstep(.14,.58,max(delta.x,delta.y));
  var shop:bool=UV.y < UV.w && M.z > 2.5 && family != 5 && family != 7;
  var opening:vec2f=select(select(select(vec2f(.227,.282),vec2f(.262,.315),family == 1),vec2f(.365,.33),shop),vec2f(.476,.407),glass);
  var window:f32=box2(cell,opening,aa);
  var bay:f32=select(0.,1.,(UV.z > 1.7 && UV.y > .37 && UV.y < UV.w * M.z + .1));
  var room:f32=hash(floor(grid) + vec2f(M.y,4.));
  var density:f32=4. * opening.x * opening.y;
  var mask:f32=mix(density,window,fine) * bay;
  var falloff:f32=1. - smoothstep(.2,5.,UV.y);
  (*ambient)=1. - .166 * falloff;
  (*base)=stone(family,var_);
  var ray:vec3f=reflect( - v,n);
  var a:f32=dot(ray.xy,vec2f(.64,.73));
  var sky:f32=smoothstep( - .78,.216,ray.z + .2 * a + P.z * .002);
  var shine:f32=.5 + .5 * sin(ray.z * 9. - a * 2. + P.z * .018);
  var tint:vec3f=select(mix(vec3f(.307,.412,.471),vec3f(.589,.68,.741),.36 * sky + .55 * var_),mix(vec3f(.351,.55,.682),vec3f(.767,.89,.95),.54 * sky + .15 * shine + .17 * var_),glass);
  var recess:f32=box2(cell + vec2f( - .009,.009),opening + .032,aa) * bay;
  var shade:f32=box2(cell + vec2f(.013,.037),opening - .015,aa);
  var sill:f32=1. - smoothstep(.012,.03 + aa.y,abs(cell.y + opening.y + .036));
  var mullion:f32=1. - smoothstep(.011,.021 + aa.x,abs(cell.x));
  var divider:f32=1. - smoothstep(.014,.025 + aa.y,abs(cell.y - .089));
  var frame:f32=(mullion * (select(.37,.18,glass)) + divider * (select(.45,.04,glass))) * fine;
  var edge:f32=1. - smoothstep(.015,.035 + aa.y,abs(cell.y + .45));
  if(historic){
    (*base)*=1. - .067 * edge * detail;
  }
  if( ! glass){
    (*base)*=1. - .094 * recess * fine;
  }
  if(shop &&  ! glass){
    (*base)*=.91;
  }
  tint*=1. - .089 * (1. - shade) * fine + .065 * room;
  var strength:f32=select(.49,.70,glass);
  (*base)=mix((*base),tint,mask * strength * (.73 + .27 * fine) * (1. - frame));
  var ledge:f32=1. - smoothstep(.015,.035 + aa.y,abs(cell.y - opening.y - .034));
  (*base)+=sill * bay * fine * (select(.074,.022,glass));
  (*base)*=1. - (select(.047,.02,glass)) * ledge * bay * fine;
  (*emissive)=rooms(grid,M.y,glass,fine,window,density,true) * bay * (select(.65,.57,glass)) * (1. - frame);
  if(shop){
    (*emissive)+=honey * .136 * mask;
  }
}
fn facade(family:i32,compact:bool,n:vec3f,v:vec3f,metres:f32,widths:vec3f,uvWidths:vec2f,base:ptr<function,vec3f>,emissive:ptr<function,vec3f>,glaze:ptr<function,f32>,ambient:ptr<function,f32>){
  var var_:f32=M.y / 255.;
  (*ambient)=1.;
  (*emissive)=vec3f(0.);
  (*glaze)=0.;
  if(compact && n.z > .5){
    (*base)=roof(family,var_,n);
    return;
  }
  var office:bool=family == 3 || family == 4;
  if(office){
    (*glaze)=.25;
  }
  var blend:f32=select(smoothstep(.32,.91,metres),1.,compact);
  if(blend < 1.){
    closeFacade(family,office,var_,n,v,uvWidths,&(*base),&(*emissive),&(*ambient));
    if(blend == 0.){
      return;
    }
  }else {
    (*base)=vec3f(0.);
  }
  var east:bool=abs(n.x) > abs(n.y);
  var spacing:vec2f=select(vec2f(.268,.28),vec2f(.243,.241),office);
  var block:vec2f=vec2f(select(P.x,P.y,east),P.z) * spacing + fract(M.y * vec2f(.432,.271));
  var delta:vec2f=vec2f(select(widths.x,widths.y,east),widths.z) * spacing;
  var fine:f32=1. - smoothstep(.36,1.,max(delta.x,delta.y));
  var extent:vec2f=select(vec2f(.283,.275),vec2f(.439,.323),office);
  var coverage:f32=4. * extent.x * extent.y;
  var pane:f32=box2(fract(block) - .5,extent,clamp(delta * .5,vec2f(.018),vec2f(.42)));
  var glass:f32=mix(coverage,pane,fine);
  var tint:vec3f=select(mix(vec3f(.331,.417,.51),vec3f(.645,.715,.793),var_),mix(vec3f(.39,.566,.69),vec3f(.692,.818,.89),.67 * var_ + .33 * smoothstep(0.,134.,P.z)),office);
  var shell:vec3f=mix(stone(family,var_),tint,glass * (select(.48,.69,office)));
  (*base)=mix((*base),shell,blend);
  (*ambient)=mix((*ambient),.976,blend);
  if(night > .23){
    var scatter:vec3f=rooms(block,M.y,office,fine,pane,coverage,true);
    if(office){
      var groupSize:vec2f=vec2f(7.,4.);
      var group:vec2f=floor(block / groupSize);
      var occupancy:f32=hash(group + vec2f(M.y,83.));
      var visible:f32=1. - smoothstep(.12,.65,max(delta.x / groupSize.x,delta.y / groupSize.y));
      scatter*=mix(1.,.38 + 1.24 * occupancy,visible);
    }
    (*emissive)=mix((*emissive),scatter * (select(1.09,.91,office)),blend);
  }
}
fn ground(k:i32)->vec3f{
  if(k == 3){
    return vec3f(.70,.827,.561);
  }
  if(k == 4){
    return vec3f(.535,.757,.50);
  }
  if(k == 5){
    return vec3f(.646,.814,.505);
  }
  if(k == 6){
    return vec3f(1.,.887,.656);
  }
  if(k == 7){
    return vec3f(.928,.874,.799);
  }
  if(k == 8){
    return vec3f(.678,.631,.578);
  }
  if(k == 9){
    return vec3f(.795,.801,.795);
  }
  if(k == 10){
    return vec3f(.50,.747,.57);
  }
  if(k == 11){
    return vec3f(.926,.706,.477);
  }
  if(k == 12){
    return vec3f(.818,.483,.37);
  }
  if(k == 16){
    return vec3f(.75,.701,.427);
  }
  if(k == 17){
    return vec3f(.36,.684,.698);
  }
  if(k == 18){
    return vec3f(.48,.747,.53);
  }
  if(k == 20){
    return vec3f(.965,.903,.773);
  }
  if(k == 22){
    return vec3f(.97,.957,.918);
  }
  if(k == 25){
    return vec3f(.967,.963,.917);
  }
  if(k == 26){
    return vec3f(.958,.927,.873);
  }
  if(k == 27){
    return vec3f(.90,.864,.82);
  }
  if(k == 28){
    return vec3f(.68,.81,.49);
  }
  if(k == 29){
    var d:f32=P.x * .27 + P.y * .36;
    var a:f32=min(.25,fwidth(d) * .63);
    var line:f32=1. - smoothstep(.09 - a,.09 + a,abs(fract(d) - .5));
    return mix(vec3f(.62,.66,.68),vec3f(.958,.93,.87),detail * line);
  }
  return vec3f(.922,.912,.871);
}
fn treeShadow(radius:f32)->f32{
  var s:vec3f=(light * vec4f(P,1.)).xyz * .5 + .5;
  var edge:f32=max(abs(s.x - .5),abs(s.y - .5));
  if(edge >= .5 || s.z > 1. || s.z < 0.){
    return 0.;
  }
  var depth:f32=max(span,1200.) / .775;
  var d:f32=(s.z - sample_blockers(s.xy).r) * depth - texel * .38 * span;
  return (1. - smoothstep(.408,.499,edge)) * (.34 * smoothstep(.52 * radius,1.65 * radius,d) + .57 * smoothstep(2.18 * radius,4.1 * radius,d));
}
fn treeColor(k:i32,v:vec3f)->vec3f{
  var n:vec3f;var base:vec3f;
  var lit:f32;var ambient:f32;
  if(k == 52){
    n=normalize(N + vec3f(.00001));
    lit=smoothstep( - .28,.91,dot(n,sun));
    var wood:f32=.947 + .047 * min(1.,M.z * .14) + .018 * (M.y - 8.) + .29 * UV.x;
    base=vec3f(.561,.405,.295) * wood;
    base*=.96 + .115 * smoothstep(.052,.19,UV.x);
    base+=vec3f(.066,.039,.017) * (1. - smoothstep(.0,.106,abs(UV.x - .33)));
    ambient=.703 + .3 * smoothstep(0.,.087,UV.y);
  }else {
    var q:vec2f=UV.xy;
    var light:f32=.535;
    var r:f32=dot(q,q);
    if(UV.w > 0. || k == 55){
      var st:vec2f=.25 + .25 * vec2f(q.x, - q.y);
      if(k != 50){
        st.y+=.5;
      }
      if(k == 51){
        st.x+=.5;
      }
      if(UV.w < 0.){
        st=vec2f(.5625,.741) + vec2f(.05, - .094) * q;
      }
      if(q.x > 1.){
        q.x-=2.;
      }
      light=sample_foliage(st).r;
      r=1.27 - light;
    }
    if(r > 1.){
      discard;
    }
    var puff:f32=sqrt(max(0.,1. - dot(q,q)));
    n=normalize(N + puff * v + vec3f(.00001));
    var tip:f32=smoothstep(.29,1.,UV.z);
    lit=smoothstep( - .376,.96,dot(n,sun));
    var tint:f32=light - .548;
    base=M.yzw + vec3f(1.,.52,.064) * (.247 * (tip - .47) + .169 * (puff - .55) + .465 * tint);
    base+=vec3f(.131,.096,.06) * smoothstep(.61,.975,dot(n,sun));
    ambient=.779 + .141 * tip + .101 * puff + .693 * tint;
    if(k == 55){
      var fresh:f32=.5 - .5 * UV.y;
      ambient+=.36 * fresh - .154 + .36 * tint;
      base+=vec3f(.183,.093, - .074) * fresh;
    }
  }
  var shadow:f32=0.;
  if(shadows){
    shadow=treeShadow(select(abs(UV.w),.085,k == 52)) * (1. - smoothstep(3.4,5.,mpp)) * (1. - smoothstep(.8,1.,night));
  }
  var ao:f32=ambient * (1. - shadow * .059);
  var lowSun:f32=1. - smoothstep(.22,.69,sun.z);
  var sky:vec3f=mix(vec3f(.598,.604,.68),vec3f(.757,.809,.907),n.z * .5 + .5);
  sky*=1. - vec3f(.195,.18,.149) * lowSun;
  var direct:vec3f=mix(vec3f(.414,.339,.219),vec3f(.775,.445,.115),lowSun);
  var day:vec3f=base * (sky + direct * lit * (1. - shadow)) * ao + vec3f(.012,.015,.018);
  if(k == 52){
    day+=base * (vec3f(.258,.164,.067) * lit + .121 * smoothstep(.61,.98,dot(n,v)));
  }
  var shadeColor:vec3f=select(vec3f(.135,.39,.526),vec3f(.176,.255,.398),k == 52);
  var dark:vec3f=(base * shadeColor + vec3f(.015,.027,.071)) * (.772 + lit * .325 + max(0.,n.z) * .109) * ao;
  return mix(day,dark,smoothstep(.0,.958,night)) + night * (1. - night) * 4. * (vec3f(.246,.081,.009) * lit * (1. - shadow) + vec3f(.01,.0,.05));
}
fn surfaceColor(v_in:vec3f)->vec4f{
  var v=v_in;
  var dx:vec3f=dpdx(P);var dy:vec3f=(-dpdy(P));
  var uvWidths:vec2f=fwidth(UV.xy);
  var metres:f32=1. / (cssFocal * fragCoord.w);
  if(replaced()){
    discard;
  }
  var side:f32=dot(vec3f(P.xy,1.),plane);
  var k:i32=i32(abs(M.x) + .5);
  var pane:bool=k == 111;
  var silvered:bool=k == 112;
  if(pane || silvered){
    k=66;
  }
  var deck:bool=k == 110;
  if(deck){
    k=64;
  }
  var river:bool=dot(plane.xy,plane.xy) < .1;
  var water:bool=M.x < 0.;
  if(reflectance < 0.){
    if(river){
      if(water || P.z <= plane.z + .15 || (k < 32 && k != 15 && k != 19)){
        discard;
      }
    }else if(side < .024){
      discard;
    }
  }
  if(water){
    var footprint:f32=sqrt(max(dot(dx.xy,dx.xy),dot(dy.xy,dy.xy)));
    return vec4f(waterColor(k,v,dx.xy,footprint,river),select(254. / 255.,1.,soft == 0));
  }
  if(treeDraw){
    return vec4f(treeColor(k,v),1.);
  }
  var var_:f32=M.y / 255.;
  var n:vec3f=normalize(N + vec3f(.00001));
  if(k >= 96){
    n=normalize(cross(dx,dy));
  }
  if(k >= 64 && k != 69 && dot(v,n) < 0.){
    n= - n;
  }
  var cosine:f32=dot(n,sun);
  var lit:f32=max(0.,cosine);
  var base:vec3f=vec3f(1.);
  var emissive:vec3f=vec3f(0.);
  var glaze:f32=0.;var ambient:f32=1.;
  var nightMix:f32=night;
  var road:bool=k == 14 || k == 15 || k == 19;
  if(k >= 96 || (k >= 32 && k < 40)){
    facade(select(k - 32,k - 96,k >= 96),k >= 96,n,v,metres,abs(dx) + abs(dy),uvWidths,&base,&emissive,&glaze,&ambient);
  }else if(road){
    base=vec3f(.613,.655,.68);
    var boulevard:f32=select(.41,1. - smoothstep(1.,4.,M.y),k == 19);
    var distant:f32=smoothstep(.24,3.3,mpp);
    var streetlights:f32=.086 + .399 * distant;
    var pools:f32=1.;
    if(k == 19 && UV.z > .25){
      var u:f32=UV.x / UV.z;
      var d:f32=abs(u - .5);
      var pool:f32=.5 + .5 * cos(UV.y * .233 + step(.5,u) * 2.);
      pools=mix(.24 + (.36 + .46 * pool) * smoothstep(.0,.4,d),1.,distant);
      if((i32(M.w) & 2) == 0){
        base*=1. - .061 * smoothstep(.454,.51,d) * detail;
      }
      if(M.w < 1.5 && M.y < 2.5){
        base*=.96;
      }
    }
    emissive=vec3f(1.,.557,.188) * streetlights * (.527 + .637 * boulevard) * pools;
    if(k == 19 && UV.z > .25 && detail > .06 && M.z > 1.5){
      var w:f32=UV.z;
      var nlanes:f32=clamp(M.z,2.,6.);
      var x:f32=UV.x / max(.1,w) * nlanes;
      var dist:f32=abs(x - round(x)) * w / nlanes;
      var aa:f32=max(.014,fwidth(UV.x) * .64);
      var dashed:f32=1. - smoothstep(.18,.24,abs(fract(UV.y / 5.2) - .5));
      var center:f32=select(0.,1.,abs(x - nlanes * .5) < .15 && M.w < 4.);
      var paint:f32=(1. - smoothstep(.06 - aa,.07 + aa,dist)) * max(center,dashed) * step(.28,x) * step(x,nlanes - .28);
      base=mix(base,mix(vec3f(.985),vec3f(1.,.836,.502),center),.88 * paint * detail);
    }
  }else if(k == 21){
    base=mix(vec3f(.368,.74,.612),vec3f(.903,.987,.904),smoothstep(.38,.45,abs(UV.x / UV.z - .5)));
  }else if(k == 23){
    var s:f32=abs(fract(UV.y / .74) - .5);
    base=mix(vec3f(.665,.64,.605),vec3f(.492,.522,.555),step(.24,s));
  }else if(k == 24){
    var aa:f32=min(.26,fwidth(UV.y));
    var u:f32=abs(fract(UV.y) - .5);
    var stripe:f32=mix(.14,1. - smoothstep(.245 - aa,.27 + aa,u),detail);
    if(stripe < .34){
      discard;
    }
    base=vec3f(.977,.966,.917);
  }else if(k == 26 || k == 27){
    var slab:vec2f=UV.xy / 1.49;
    var aa:vec2f=clamp(fwidth(slab) * .58,vec2f(.002),vec2f(.39));
    var fade:f32=1. - smoothstep(.071,.28,max(aa.x,aa.y));
    var inset:f32=box2(fract(slab) - .5,vec2f(.491),aa);
    var tint:f32=hash(floor(slab));
    base=ground(k) * (.988 + (.033 * tint - .016 - .123 * (1. - inset)) * fade);
  }else if(k == 30){
    base=vec3f(.817,.781,.727);
  }else if(k < 32){
    base=ground(k);
    if(k == 0 && hasCover){
      var local:vec2f=(P.xy - bounds.xy) / (bounds.zw - bounds.xy);
      var edge:vec2f=min(local,1. - local);
      if(min(edge.x,edge.y) >= 0.){
        var cover:vec4f=sample_coverImage(vec2f(local.x,1. - local.y));
        base=base * (1. - cover.a) + cover.rgb;
        var variation:f32=noise2(P.xy * .031) - .48;
        base+=cover.a * vec3f(.072,.052,.031) * variation * (1. - smoothstep(7.,22.,mpp));
      }
    }
    if(k == 3 || k == 5){
      var meadow:f32=noise2(P.xy * .031) - .48;
      base+=vec3f(.137,.079,.043) * meadow * (.24 + .76 * smoothstep(.47,4.,mpp)) * (1. - smoothstep(7.,22.,mpp));
    }
  }else if(k < 48){
    base=roof(k - 40,var_,n);
  }else if(k < 64){
    base=select(vec3f(.337,.374,.391),vec3f(.788,.485,.26),k == 54);
    if(k == 56){
      base=vec3f(1.,.952,.8);
      emissive=vec3f(1.3,1.08,.68);
    }
    if(k == 57){
      base=vec3f(.991,.647,.155);
    }
    if(k == 60){
      base=vec3f(.968,.249,.103);emissive=base;
    }
    if(k == 61){
      base=vec3f(1.,.73,.23);
      emissive=base * .88;
    }
  }else {
    base=M.yzw / 255.;
    if(k == 89){
      var aa:vec2f=clamp(.52 * fwidth(UV.xy),vec2f(.004),vec2f(.42));
      var fade:f32=1. - smoothstep(.15,.55,max(aa.x,aa.y));
      var local:vec2f=vec2f(fract(UV.x),UV.y) - .5;
      var upright:bool=abs(n.z) < .59;
      var q:vec2f=local;
      q.y+=select(.045 - .05 * q.x * q.x, - .045 + .159 * q.x * q.x,upright);
      var size:vec2f=select(vec2f(.462,.416),vec2f(.461,.39),upright);
      var chair:f32=box2(q,size,aa);
      var bevel:f32=box2(q - vec2f(0.,.026),size - vec2f(.044,.087),aa);
      var gloss:f32=1. - smoothstep(.015,.044 + aa.y,abs(q.y - (select(.328,.285,upright))));
      var tint:f32=hash(vec2f(floor(UV.x),floor(P.z * 2.)));
      var shade:vec3f=base * (.55 + .59 * chair - .154 * bevel + (.098 * tint - .043) + .185 * q.y);
      base=mix(base * .928,shade + .144 * gloss * chair,fade);
      glaze=.078;
      emissive=base * .113;
    }
    if(k == 90 || k == 91){
      var fine:f32=1. - smoothstep(.06,.35,mpp);
      var fiber:f32=noise2(P.xy * 8.34) - .5;
      var broad:f32=noise2(P.xy * .61) - .5;
      base*=1. + .086 * broad + fine * .144 * fiber;
      emissive=base * (select(.438,.527,k == 90));
    }
    if(k == 92){
      var axis:vec3f=normalize(vec3f( - n.y,n.x,.00001));
      var grid:vec2f=vec2f(dot(P,axis),P.z) / .202;
      var aa:vec2f=clamp(.49 * fwidth(grid),vec2f(.014),vec2f(.428));
      var fine:f32=1. - smoothstep(.08,.38,max(aa.x,aa.y));
      var led:f32=box2(fract(grid) - .5,vec2f(.352),aa);
      base*=1. - .58 * fine * (1. - led);
      emissive=base * .84;
    }
    if(k == 79){
      var dims:vec2f=UV.zw;
      var units:f32=clamp(round(dims.x / max(dims.y,.1)),1.,6.);
      var fan:vec2f=vec2f(fract(UV.x * units) - .5,UV.y - .5) * vec2f(dims.x / units,dims.y);
      var r:f32=length(fan) / min(dims.x / units,dims.y);
      var aa:f32=clamp(fwidth(r) * .54,.01,.2);
      var disk:f32=1. - smoothstep(.368 - aa,.387 + aa,r);
      var hub:f32=1. - smoothstep(.102 - aa,.113 + aa,r);
      var grille:f32=.065 * cos(r * 59.) * (1. - smoothstep(.03,.09,aa));
      base=mix(vec3f(.737,.75,.77),vec3f(.422,.476,.51) + grille + .19 * hub,disk);
    }
    if(k == 94){
      emissive=base * vec3f(.283,.19,.091) * (.6 + .4 * abs(n.z - 1.));
      k=81;
    }
    if(k >= 80 && k <= 83){
      var along:vec3f=select(normalize(vec3f( - n.y,n.x,0)),vec3f(1,0,0),abs(n.z) > .996);
      var up:vec3f=normalize(cross(n,along));
      var panel:vec2f=vec2f(dot(P,along),dot(P,up));
      var pitch:vec2f=select(select(vec2f(.347,.219),vec2f(1.23,.546),k == 81),vec2f(.224,.084),k == 80);
      if(k == 82){
        var u:f32=panel.x / .458;
        var aa:f32=min(.3,fwidth(u) * .57);
        var f:f32=fract(u);
        var rib:f32=1. - smoothstep(.017,.021 + aa,abs(f - .47));
        var highlight:f32=1. - smoothstep(.012,.017 + aa,abs(f - .514));
        var shade:f32=(.16 * highlight - .268 * rib + .057 * (f - .5)) * (1. - smoothstep(.077,.276,aa));
        base*=1. + shade;
        glaze=.175;
      }else if(k == 80 || k == 83 || abs(n.z) < .87){
        var grid:vec2f=panel / pitch;
        var delta:vec2f=fwidth(grid);
        var aa:vec2f=clamp(delta * .53,vec2f(.002),vec2f(.316));
        var fine:f32=1. - smoothstep(.23,1.,max(delta.x,delta.y));
        grid.x+=fract(.5 * floor(grid.y));
        var shade:f32=hash(floor(grid));
        var size:vec2f=select(select(vec2f(.488,.467),vec2f(.494,.488),k == 81),vec2f(.476,.451),k == 80);
        var inner:f32=box2(fract(grid) - .5,size,aa);
        var joint:f32=1. - smoothstep(.008,.019 + aa.y,abs(fract(grid.y) - .068));
        var mortar:vec3f=select(base * (select(.626,.761,k == 81)),vec3f(.958,.856,.774),k == 80);
        base*=1. + (shade - .51) * fine * (select(select(.087,.044,k == 81),.114,k == 80));
        base=mix(base,mortar,(1. - inner) * fine * (select(.93,.52,k == 80)));
        base*=1. + (select(.045,.114,k == 83)) * joint * fine;
      }
    }
    if(k == 95 && abs(n.z) > .86){
      var st:vec2f=P.xy / vec2f(.292,.167);
      var width:vec2f=fwidth(st);
      st.x+=.45 * modulo(floor(st.y),2.) + .35 * hash(vec2f(floor(st.y),0.));
      var uv:vec2f=fract(st) - .5;
      var t:f32=hash(floor(st));
      var edge:f32=length(max(abs(uv) - vec2f(.411,.354),vec2f(0.)));
      var aa:f32=max(.01,.525 * max(width.x,width.y));
      var face:f32=1. - smoothstep(.082 - aa,.091 + aa,edge);
      var fade:f32=1. - smoothstep(.175,.746,aa);
      base*=1. + ((t - .51) * .27 + (face - .877) * .415 + .066 * uv.y) * fade + .074 * (noise2(P.xy * .716) - .5);
      base.r+=.038 * (t - .51) * fade;
      glaze=.133;
    }
    if(k == 93 && abs(n.z) > .86){
      var grid:vec2f=mat2x2f(.87882,.47715, - .47715,.87882) * P.xy / .158;
      var g:vec2f=floor(grid);var f:vec2f=fract(grid);
      var width:vec2f=fwidth(grid);
      var tag:f32=modulo(g.x + g.y,4.);
      var horizontal:bool=tag < 2.;
      var second:vec2f=(select(vec2f(0.,1.),vec2f(1.,0.),horizontal)) * modulo(tag,2.);
      var uv:vec2f=f + second;
      var size:vec2f=select(vec2f(.5,1.),vec2f(1.,.5),horizontal);
      var solid:f32=box2(uv - size,size - .025,clamp(width * .5,vec2f(.006),vec2f(.39)));
      var fade:f32=1. - smoothstep(.41,1.53,max(width.x,width.y));
      var d:f32=hash(g - second);
      base*=1. + (.19 * (d - .49) + .061 * (solid - .86) - (select( - .034,.034,horizontal))) * fade;
      base=mix(base,vec3f(.98,.861,.694),(1. - solid) * fade * .36);
      base*=.989 + .034 * noise2(P.xy * .265);
    }
    if(k == 84){
      var beads:f32=.5 + .5 * cos(P.z * 8.92 + P.x * 3.7 + time * 11.8);
      base=mix(base,vec3f(.984,1.,1.),.345 + .51 * beads);
      glaze=.244;
      emissive=base * vec3f(.314,.562,.721) * (.55 + .504 * beads);
    }
    if(k == 85){
      var ray:vec3f=reflect( - v,n);
      var sky:f32=smoothstep( - .71,.715,ray.z);
      var sweep:f32=smoothstep(.49,.995,dot(ray,normalize(vec3f( - .59,.128,.796))));
      base=mix(base * vec3f(.753,.524,.238),base,sky);
      base+=vec3f(.291,.237,.109) * sweep;
      emissive=base * vec3f(.774,.685,.492) * (.711 + .223 * sweep);
      glaze=.371;
    }
    if(k == 86){
      glaze=.123;
    }
    if(k == 87){
      var back:f32=.103 * max(0.,dot( - sun,n));
      var tip:f32=.5 + .5 * n.z;
      var veins:f32=noise2(P.xy * 3.0 + P.z * .574) - .48;
      base*=.958 + .117 * tip + .123 * veins * detail;
      base+=vec3f(.043,.024, - .013) * tip + vec3f(.88,.79,.34) * back;
      ambient=.85 + .16 * tip;
    }
    if(k == 65){
      emissive=base * 1.16;
    }
    if(k == 66){
      glaze=.318;
      base*=.978 + .116 * max(n.z,0.);
    }
    if(k == 67){
      emissive=vec3f(1.06,.735,.365) * .82;
    }
    if(k == 69){
      emissive=base * .54;
      ambient=1.07;
    }
    if(k == 70){
      glaze=.42;
      emissive=base * .27;
    }
    if(k == 71){
      emissive=base * (.283 + .195 * lit);
      glaze=.16;
    }
    if(k == 72){
      glaze=.26;
      emissive=vec3f(.99,.681,.36) * .56;
    }
    if(k == 73 || k == 88){
      var tangent:vec3f=normalize(vec3f(n.y, - n.x,.000001));
      var x:f32=dot(P,tangent);
      var grid:vec2f=select(vec2f(x / 2.08,P.z / 4.07),UV.xy / vec2f(1.81,3.79),k == 88);
      var aa:vec2f=fwidth(grid);
      var near:f32=1. - smoothstep(.31,.91,max(aa.x,aa.y));
      var panel:f32=box2(fract(grid) - .5,vec2f(.469,.39),max(vec2f(.01),aa * .53));
      var band:f32=hash(vec2f(floor(grid.y),13.));
      var shade:f32=hash(floor(grid * vec2f(.41,1.)));
      var shine:f32=.5 + .5 * sin(7. * dot(reflect( - v,n),vec3f(.6, - .52,1.)) + .013 * P.z);
      var sky:f32=smoothstep(5.,339.,P.z);
      base=mix(base,vec3f(.81,.941,.98),.07 + .21 * sky + .14 * shine * shine);
      base*=.853 + .11 * sky + .056 * band + near * (.06 * shade + .088 * (1. - panel));
      glaze=.27 + .11 * shine;
      emissive=rooms(grid,197.,true,near,panel,.89,false) * (.659 + .23 * shine);
    }
    if(k == 78 && abs(n.z) < .22){
      var u:f32=dot(P,normalize(vec3f(n.y, - n.x,.001)));
      var g:vec2f=vec2f(u / 3.29,P.z / 3.92);
      var delta:vec2f=fwidth(g);
      var visible:f32=1. - smoothstep(.29,.98,max(delta.x,delta.y));
      var cell:vec2f=fract(g) - .5;
      var opening:f32=box2(cell,vec2f(.283,.31),clamp(delta * .47,vec2f(.013),vec2f(.32)));
      var shade:f32=hash(floor(g) + vec2f(4.,6.));
      base=mix(base,vec3f(.32,.44,.52) + .08 * shade,mix(.35,opening,visible) * .83);
      var strip:f32=smoothstep(.37,.51,abs(cell.x));
      base*=1. + .037 * visible * strip;
      emissive=vec3f(1.,.73,.47) * mix(.061,opening * smoothstep(.67,.79,shade) * .515,visible);
      glaze=.1;
    }
    if(k == 77){
      emissive=base * .61;
      base=vec3f(.942,.95,.975);
      glaze=.16;
    }
    if(k == 76){
      var ray:vec3f=reflect( - v,n);
      var slope:f32=dot(ray.xy,vec2f(.39,.34));
      var sky:f32=smoothstep( - .65,.1,ray.z + .24 * slope + .0022 * P.z);
      var cloud:f32=sin(7.1 * ray.z + 3. * slope) * .5 + .5;
      base=mix(base * .65,vec3f(.76,.935,.996),.18 + sky * .53 + cloud * .12);
      var stripe:f32=smoothstep(.956,.993,cos(ray.x * 5. + ray.y * 4. + ray.z * 6.));
      base+=stripe * vec3f(.026,.047,.058);
      glaze=.396;
      var g:vec2f=vec2f(dot(P,vec3f(n.y, - n.x,0.)) / 1.52,P.z / 4.);
      var f:vec2f=clamp(fwidth(g) * .51,vec2f(.01),vec2f(.43));
      var coverage:f32=box2(fract(g) - .5,vec2f(.471,.434),f);
      var v:f32=hash(floor(g * vec2f(.45,1.)));
      var face:f32=1. - smoothstep(.14,.43,max(f.x,f.y));
      base*=.855 + .145 * mix(.75,coverage,face) + v * .022 * face;
      emissive=mix(vec3f(.47,.792,.94),vec3f(1.,.76,.44),step(.882,v)) * (mix(.056,coverage * smoothstep(.705,.863,v) * .45,face) + .017);
    }
    if(k == 74){
      var d:f32=dot(P,normalize(vec3f(n.y, - n.x,.001)));
      var froth:f32=sin(d * 9.2 + time * .7) * .6 + sin(d * 17. + P.z * 2.2 + time * 3.) * .29;
      base*=1. + detail * froth * .16;
      emissive=base * .55;
      glaze=.16;
    }
    if(k == 75){
      var u:f32=dot(P,normalize(vec3f(n.y, - n.x,.0001)));
      var grid:vec2f=vec2f(u / 1.54,P.z / .94);
      var a:f32=hash(floor(grid));
      var seam:f32=1. - box2(fract(grid) - .5,vec2f(.48),clamp(fwidth(grid) * .53,vec2f(.01),vec2f(.41)));
      base*=1. + (.09 * a - .05) * detail - .112 * detail * seam;
      emissive=base * vec3f(.74,.478,.20) * (.82 + .26 * a - .44 * seam) * detail;
      glaze=.07;
    }
  }
  var shadow:f32=0.;
  if(shadows && lit > 0.){
    shadow=coverage(n,lit,false) * (1. - smoothstep(3.4,5.,mpp)) * (1. - smoothstep(.8,1.,night));
  }
  var ao:f32=ambient * (1. - shadow * .059);
  var dusk:f32=night * (1. - night) * 4.;
  var lowSun:f32=1. - smoothstep(.22,.69,sun.z);
  var sky:vec3f=mix(vec3f(.598,.604,.68),vec3f(.757,.809,.907),n.z * .5 + .5);
  sky*=1. - vec3f(.195,.18,.149) * lowSun;
  var direct:vec3f=mix(vec3f(.414,.339,.219),vec3f(.775,.445,.115),lowSun);
  var day:vec3f=base * (sky + direct * lit * (1. - shadow)) * ao;
  if(k < 32 || k >= 96 || (k >= 32 && k < 48)){
    day*=.956;
  }
  var reflected:vec3f=reflect( - v,n);
  var spec:f32=pow(max(0.,dot(reflected,sun)),32.) * .67 + .235 * pow(max(0.,1. - abs(dot(v,n))),2.) + .29 * saturate(reflected.z * .5 + .5);
  day+=mix(vec3f(.766,.908,1.),vec3f(1.,.71,.443),lowSun) * spec * glaze;
  var shadeColor:vec3f=vec3f(.176,.255,.398);
  if(k >= 64 && k < 96){
    shadeColor=vec3f(.391,.442,.59);
  }
  if(k == 3 || k == 4 || k == 5 || k == 87){
    shadeColor=vec3f(.135,.381,.502);
  }
  if(road || k == 20 || k == 22 || k == 24 || k == 25 || k == 26){
    shadeColor=vec3f(.28,.328,.433);
  }
  var dark:vec3f=(base * shadeColor + vec3f(.012,.022,.064)) * (.772 + lit * .325 + max(0.,n.z) * .109) * ao;
  if((k >= 96 || (k >= 32 && k < 40)) && abs(n.z) < .5){
    dark=.92 * (dark + base * lit * vec3f(.014,.020,.031));
  }
  dark+=glaze * spec * vec3f(.23,.411,.717);
  if(road){
    dark*=1. - .29 * smoothstep(.31,2.93,mpp);
  }
  var c:vec3f=mix(day,dark,smoothstep(.0,.958,nightMix));
  c+=emissive * smoothstep(.23,.964,night);
  if(silvered){
    var ray:vec3f=reflect( - v,n);
    var skyLight:vec3f=skyColor(ray,horizon,sun,night);
    var facing:f32=abs(dot(n,v));
    c=mix(c,skyLight * vec3f(.77,.89,1.),(.18 + .36 * (1. - facing)) * (.36 + .64 * smoothstep( - .45,.22,ray.z)));
  }
  if((k == 76 || silvered) && reflectance > .0 &&  ! river && abs(side) < .10){
    var image:vec3f=sample_mirrorImage(fragCoord.xy / resolution).rgb;
    c=mix(c,image * vec3f(.85,.925,1.),reflectance * (.49 - .12 * night));
  }
  c+=dusk * (vec3f(.246,.081,.009) * lit * (1. - shadow) + vec3f(.01,.0,.05));
  if(highlight.a > 0. && k >= 32){
    var luma:f32=dot(c,vec3f(.2126,.7152,.0722));
    var edgeLight:f32=pow(1. - min(1.,abs(dot(v,n))),3.);
    var coat:vec3f=highlight.rgb * (.53 + .52 * luma + .22 * lit * (1. - shadow) + .11 * night);
    coat+=c * .12 + vec3f(.12 * edgeLight) + emissive * night * .24;
    c=mix(c,coat,highlight.a);
  }
  var receiver:bool=(k < 32 || deck || k == 93 || k == 95) && n.z > .52;
  var alpha:f32=select(1.,0.,receiver && reflectance >= 0.);
  if(surveyPaving && k >= 32 && alpha == 0.){
    alpha=1. / 255.;
  }
  if(pane){
    alpha=.133 + .355 * pow(max(0.,1. - abs(dot(n,v))),2.7);
  }
  return vec4f(c,alpha);
}
fn fragment_main(){
  var v:vec3f=normalize(eye - P);
  var surface:vec4f=surfaceColor(v);
  var range:f32=distance(eye,P);
  var mist:f32=smoothstep(haze.x,haze.y,range) * (.712 - .118 * night);
  mist=mix(mist,1.,smoothstep(haze.y * 1.13,haze.y * 2.71 + 388.,range));
  if(farEnd > 0.){
    mist=smoothstep(haze.x,farEnd,range) * (.893 - .095 * night);
    mist=mix(mist,1.,smoothstep(.82 * farEnd,farEnd,range));
  }
  var edge:vec2f=min(P.xy - bounds.xy,bounds.zw - P.xy);
  var dissolve:f32=1. - smoothstep(0.,min(1200.,max(84.,mpp * 68.)),min(edge.x,edge.y));
  var fog:vec3f=select(horizon,skyColor( - v,horizon,sun,night),farEnd > 0.);
  color=vec4f(mix(surface.rgb,fog,max(mist * .5,dissolve)),surface.a);
}`};

export const sky:Shading={uniforms:{"center":"vec3f","east":"vec3f","north":"vec3f","horizon":"vec3f","sun":"vec3f","night":"f32"},code:`
var<private> center:vec3f;
var<private> east:vec3f;
var<private> north:vec3f;
var<private> horizon:vec3f;
var<private> sun:vec3f;
var<private> night:f32;
var<private> st:vec2f;
var<private> color:vec4f;
fn skyColor(ray:vec3f,horizon:vec3f,sun:vec3f,night:f32)->vec3f{
  var a:f32=clamp(ray.z,0.,1.);
  var dusk:f32=4. * night * (1. - night);
  var sunward:f32=max(0.,dot(ray,sun));
  var top:vec3f=mix(vec3f(.331,.683,.961),vec3f(.033,.053,.139),night);
  top+=dusk * vec3f(.187, - .017, - .003);
  var altitude:f32=1. - exp( - a * (2.77 + dusk * 1.695));
  var c:vec3f=mix(horizon,top,altitude);
  c+=vec3f(.097,.04,.008) * dusk * exp( - 55. * (a - .067) * (a - .067));
  c+=vec3f(1.,.692,.381) * (.131 * pow(sunward,7.) + .45 * pow(sunward,137.)) * (1. - night);
  return c;
}
fn fragment_main(){
  var ray:vec3f=normalize(center + (st.x - .5) * east + (st.y - .5) * north);
  var d:f32=fract(52.982 * fract(dot(fragCoord.xy,vec2f(.06711056,.00583715)))) - .5;
  color=vec4f(skyColor(ray,horizon,sun,night) + d / 255.,1.);
}`};

export const present:Shading={uniforms:{"clip":"vec2f","pixel":"vec2f","focal":"f32","night":"f32","radius":"f32","orbit":"f32","focus":"f32","aperture":"f32","taps":"i32","keepSurface":"bool","priorClip":"mat4x4f","retain":"f32"},code:`
var<private> clip:vec2f;
var<private> pixel:vec2f;
var<private> focal:f32;
var<private> night:f32;
var<private> radius:f32;
var<private> orbit:f32;
var<private> focus:f32;
var<private> aperture:f32;
var<private> taps:i32;
var<private> keepSurface:bool;
var<private> priorClip:mat4x4f;
var<private> retain:f32;
var<private> st:vec2f;
var<private> color:vec4f;
fn refine(fresh:vec3f,z:f32)->vec3f{
  if(retain <= 0.){
    return fresh;
  }
  var p:vec4f=priorClip * vec4f((st - .5) * z,z,1.);
  if(p.w <= 0.){
    return fresh;
  }
  var uv:vec2f=p.xy * (.5 / p.w) + .5;
  var rim:vec2f=min(uv,1. - uv) / pixel;
  var shift:vec2f=(uv - st) / pixel;
  var motion:f32=dot(shift,shift);
  var weight:f32=retain * smoothstep(.5,6.,min(rim.x,rim.y)) * (1. - smoothstep(144.,6400.,motion));
  if(weight <= 0.){
    return fresh;
  }
  var old:vec3f=sample_priorImage(uv).rgb;
  return mix(fresh,old,weight);
}
fn at(p:vec2f)->f32{
  var d:f32=sample_zbuf(p).r;
  return clip.x * clip.y / (clip.y - d * (clip.y - clip.x));
}
fn tangent(axis:vec2f,z:f32,ray:vec3f)->vec3f{
  var a:f32=at(st - pixel * axis);var b:f32=at(st + pixel * axis);
  return select(vec3f(axis * b / focal,0.) + ray * (b - z),vec3f(axis * a / focal,0.) + ray * (z - a),abs(a - z) < abs(b - z));
}
fn land(uv:vec2f,z:f32,reach:f32)->f32{
  var a:f32=sample_image(uv).a;
  if(a > .99){
    return 0.;
  }
  return (1. - a) * (1. - smoothstep(reach,reach * 1.63,abs(at(uv) - z)));
}
fn bank(u:vec2f,v:vec2f,z:f32,reach:f32)->f32{
  var sum:f32=land(st + u,z,reach) + land(st - u,z,reach) + land(st + v,z,reach) + land(st - v,z,reach);
  return min(1.,sum * .63);
}
fn shore(c_in:vec3f,z:f32)->vec3f{
  var c=c_in;
  var scale:f32=clamp(2.65 * focal / z,1.38,22.);
  var reach:vec2f=pixel * scale * vec2f(1.,.76);
  var dz:f32=scale * z / focal;
  var outer:f32=bank(vec2f(reach.x,0.),vec2f(0.,reach.y),z,1.4 + 1.97 * dz);
  var rim:f32=bank(vec2f(pixel.x,0.) * 1.72,vec2f(0.,pixel.y) * 1.61,z,1.67 + 3.3 * z / focal);
  if(rim + outer == 0.){
    return c;
  }
  var middle:f32=bank(reach * .44,reach * vec2f( - .44,.44),z,1.4 + 1.04 * dz);
  var light:vec3f=mix(vec3f(.343,.945,.833),vec3f(1.,.845,.552),smoothstep( - .078,.082,c.r - c.g));
  light=mix(light,vec3f(.104,.408,.506),night);
  c=mix(c,light,.157 * outer + .245 * middle);
  return mix(c,mix(vec3f(.821,1.,.949),light,night),.575 * rim);
}
fn shadeSurface(raw_in:vec3f,z:f32,blur:f32,water:bool)->vec3f{
  var raw=raw_in;
  if(water && blur <= .55){
    return mix(shore(raw,z),raw,smoothstep(.08,.55,blur));
  }
  var ray:vec3f=vec3f((st - .5) / pixel / focal,1.);
  var n:vec3f=normalize(cross(tangent(vec2f(0,1),z,ray),tangent(vec2f(1,0),z,ray)));
  var r:f32=clamp(radius * focal / z,4.,64.);
  var world:f32=r * z / focal;
  var off:vec2f=vec2f(.924,.383);
  var occlusion:f32=0.;
  var bokeh:vec3f=raw;
  var weight:f32=1.;
  for(var i:i32=0;i < 24;i++){
    if(i >= taps){
      break;
    }
    off=mat2x2f( - .73737,.67549, - .67549, - .73737) * off;
    var f:f32=(f32(i) + .5) / f32(taps);
    var shift:vec2f=off * (1.3 + r * f * f);
    var sampleZ:f32=at(st + shift * pixel);
    var delta:vec3f=vec3f(shift * sampleZ / focal,0.) + ray * (sampleZ - z);
    var d:f32=max(length(delta),.0001);
    var hemisphere:f32=max(0.,dot(n,delta) / d - .087);
    occlusion+=hemisphere * (1. - smoothstep(.18,1.63,d / world));
    if(blur > .55){
      var b:vec2f=st + off * pixel * (blur * sqrt(f));
      var w:f32=smoothstep(.72,.98,at(b) / z);
      var c:vec3f=sample_image(b).rgb;
      w*=1. + 1.8 * smoothstep(.62,.975,max(c.r,c.g));
      bokeh+=c * w;
      weight+=w;
    }
  }
  raw=mix(raw,bokeh / weight,smoothstep(.55,1.9,blur));
  if(water){
    return raw;
  }
  var ao:f32=min(.43,1.37 * occlusion / f32(taps)) * (1. - smoothstep(orbit * 1.42 + 41.,orbit * 3.71 + 115.,z));
  raw*=1. - ao * vec3f(1.,.916,.724) * (1. - night * .34);
  return raw;
}
fn fragment_main(){
  var texelColor:vec4f=sample_image(st);
  var raw:vec3f=texelColor.rgb;
  var z:f32=at(st);
  var blur:f32=clamp(abs(1. - focus / z) * aperture,0.,46.);
  var water:bool=abs(texelColor.a - 254. / 255.) < .00195;
  raw=shadeSurface(raw,z,blur,water);
  if(night > .07){
    var bloom:vec3f=sample_halo(st).rgb * .239 + sample_aura(st).rgb * .471;
    var lum:f32=max(raw.r,max(raw.g,raw.b));
    raw+=bloom * smoothstep(.07,.89,night) * (1. - smoothstep(.32,.957,lum) * .915) * (1. - raw * .5);
  }
  var vignette:f32=dot(st - .5,st - .5);
  raw*=1.017 - .115 * vignette;
  color=vec4f(refine(raw,z),select(1.,texelColor.a,keepSurface));
}`};

export const lamps:Shading={uniforms:{"street":"bool","camera":"mat3x3f","eye":"vec3f","scale":"vec2f","clip":"vec2f","pixel":"vec2f","opacity":"f32"},code:`
var<private> street:bool;
var<private> camera:mat3x3f;
var<private> eye:vec3f;
var<private> scale:vec2f;
var<private> clip:vec2f;
var<private> pixel:vec2f;
var<private> opacity:f32;
var<private> origin:vec4f;
var<private> data:vec3f;
var<private> centre:vec3f;
var<private> lamp:vec4f;
var<private> color:vec4f;
fn vertex_main(){
  var source:vec3f=origin.xyz;
  lamp=vec4f(data,origin.w);
  if(street){
    source.z+=data.z + .14;
    lamp=vec4f(1.,.669,.306,origin.z * 1.97);
  }
  centre=camera * (source - eye);
  var axis:vec2f=vec2f(f32((vertexIndex & 1) * 2 - 1),f32((vertexIndex & 2) - 1));
  var radius:f32=abs(lamp.w);
  var z:f32=max(.1,centre.z);
  var size:vec2f=radius * (1. + abs(centre.xy) / z) / max(.1,z - radius);
  var corner:vec2f=(centre.xy / z + axis * size) / scale;
  clipPosition=select(vec4f(corner,0.,1.),vec4f(3.,3.,0.,1.),centre.z + radius < .1);
}
fn fragment_main(){
  var uv:vec2f=fragCoord.xy * pixel;
  var d:f32=sample_zbuf(uv).r;
  var depth:f32=clip.x * clip.y / (clip.y - d * (clip.y - clip.x));
  var ray:vec3f=vec3f((2. * uv - 1.) * scale,1.);
  var delta:vec3f=depth * ray - centre;
  var x:f32=max(0.,1. - dot(delta,delta) / (lamp.w * lamp.w));
  var falloff:f32=x * x * x * .235;
  var normal:vec3f=cross(dpdx(delta),(-dpdy(delta)));
  var facing:f32=abs(dot(normal,camera[2])) / max(length(normal),.000001);
  var nearBase:f32=1. - smoothstep(.5,1.5,dot(delta,camera[2]));
  falloff*=mix(1.,.05,smoothstep(.65,.92,facing) * nearBase);
  if(lamp.w > 0. && depth > centre.z - lamp.w * .07){
    var offset:vec2f=(ray.xy * centre.z - centre.xy) / lamp.w;
    var r:f32=dot(offset,offset);
    falloff+=.48 / (1. + r * 438.) + .55 / (1. + r * 5850.);
  }
  color=vec4f(lamp.rgb * falloff * opacity,0.);
}`};

export const bloom:Shading={uniforms:{"stepBy":"vec2f","extract":"bool"},code:`
var<private> stepBy:vec2f;
var<private> extract:bool;
var<private> st:vec2f;
var<private> color:vec4f;
fn bright(p:vec2f)->vec3f{
  var c:vec3f=sample_image(p).rgb;
  var light:f32=max(c.r,max(c.g * .887,c.b * .704));
  return c * smoothstep(.357,.90,light) * (.867 + light * .48);
}
fn fragment_main(){
  var c:vec3f;
  if(extract){
    var t:vec2f=stepBy;var u:vec2f=t * vec2f(1., - 1.);
    c=.25 * (bright(st + t) + bright(st + u) + bright(st - u) + bright(st - t));
  }else {
    var a:vec2f=stepBy * 1.384615;var b:vec2f=stepBy * 3.230769;
    c=sample_image(st).rgb * .227027;
    c+=(sample_image(st + a).rgb + sample_image(st - a).rgb) * .316216;
    c+=(sample_image(st + b).rgb + sample_image(st - b).rgb) * .070270;
  }
  color=vec4f(c,1.);
}`};

export const cables:Shading={uniforms:{"transform":"mat4x4f","focal":"f32","size":"vec2f","night":"f32","sky":"vec3f","fog":"vec2f"},code:`
var<private> transform:mat4x4f;
var<private> focal:f32;
var<private> size:vec2f;
var<private> night:f32;
var<private> sky:vec3f;
var<private> fog:vec2f;
var<private> corner:vec2f;
var<private> start:vec3f;
var<private> finish:vec3f;
var<private> radius:f32;
var<private> paint:vec4f;
var<private> arc:vec2f;
var<private> tint:vec4f;
var<private> color:vec4f;
fn vertex_main(){
  var a:vec4f=transform * vec4f(start,1.);
  var b:vec4f=transform * vec4f(finish,1.);
  tint=paint;
  arc=vec2f(0.);
  var p:f32=a.w + a.z;var q:f32=b.w + b.z;
  if(p < 0. && q < 0.){
    clipPosition=vec4f(2.,2.,2.,1.);
    return;
  }
  if(p < 0.){
    a=mix(a,b,p / (p - q));
  }else if(q < 0.){
    b=mix(b,a,q / (q - p));
  }
  var d:vec2f=(b.xy / b.w - a.xy / a.w) * size;
  var normal:vec2f=vec2f( - d.y,d.x) / max(length(d),.001);
  var pos:vec4f=mix(a,b,corner.y);
  var r:f32=radius * focal;
  arc=vec2f((r + 1.21 * pos.w) * corner.x,r);
  {let v=normal * (arc.x * 2.) / size;pos.x+=v.x;pos.y+=v.y;}
  clipPosition=pos;
}
fn fragment_main(){
  var line:vec2f=arc * fragCoord.w;
  var rad:f32=line.y;
  var distance:f32=abs(line.x);
  var cover:f32=clamp(min(2. * rad,.5 + rad - distance),0.,1.);
  var shade:f32=clamp(line.x / max(.5,rad), - 1.,1.);
  var highlight:f32=smoothstep( - .4,.7,shade);
  var day:vec3f=tint.rgb * (.79 + .265 * highlight);
  var dark:vec3f=tint.rgb * mix(vec3f(.24,.32,.47),vec3f(1.14,1.11,1.1),tint.a);
  var t:f32=smoothstep(fog.x,fog.y,1. / fragCoord.w);
  color=vec4f(mix(mix(day,dark,night),sky,.81 * t),cover * (1. - t * .76));
}`};

export const pointer:Shading={uniforms:{"camera":"mat4x4f","crop":"vec4f","base":"vec3f","sun":"vec3f","heading":"mat2x2f","tilt":"vec3f","bead":"f32","scale":"vec2f","night":"f32","footprint":"f32","baseDepth":"f32","direction":"bool","eye":"vec3f","light":"mat4x4f","side":"f32","local":"bool","shadow":"bool"},code:`
var<private> camera:mat4x4f;
var<private> crop:vec4f;
var<private> base:vec3f;
var<private> sun:vec3f;
var<private> heading:mat2x2f;
var<private> tilt:vec3f;
var<private> bead:f32;
var<private> scale:vec2f;
var<private> night:f32;
var<private> footprint:f32;
var<private> baseDepth:f32;
var<private> direction:bool;
var<private> eye:vec3f;
var<private> light:mat4x4f;
var<private> side:f32;
var<private> local:bool;
var<private> shadow:bool;
var<private> position:vec3f;
var<private> normal:vec3f;
var<private> material:f32;
var<private> disk:vec3f;
var<private> plane:vec2f;
var<private> world:vec3f;
var<private> n:vec3f;
var<private> finish:f32;
var<private> forward:f32;
var<private> color:vec4f;
fn lean(p:vec3f)->vec3f{
  var q:f32=dot(p.xy,tilt.xy);var s:f32=sin(tilt.z);var c:f32=cos(tilt.z);
  return vec3f(p.xy + tilt.xy * ((c - 1.) * q - s * p.z),q * s + p.z * c);
}
fn vertex_main(){
  var p:vec3f=vec3f(heading * (position.xy * vec2f(1.,scale.y)),position.z);
  n=vec3f(heading * (normal.xy / vec2f(1.,scale.y)),normal.z);
  var roundNormal:vec3f=vec3f(disk.xy * sqrt(max(0.,1. - normal.z * normal.z)),normal.z);
  var ball:vec3f=vec3f(heading * (disk.xy * disk.z * .5),position.z);
  if(material < 0.){
    {let v=vec2f(3.08);ball.x*=v.x;ball.y*=v.y;}
    {let v=sun.xy * (1. - night) * .13 / max(sun.z,.36);p.x-=v.x;p.y-=v.y;}
  }else {
    ball=lean(ball);
    ball.z+=.475 * sin(tilt.z);
    n=mix(n,lean(vec3f(heading * roundNormal.xy,roundNormal.z)),bead);
  }
  plane=disk.xy * disk.z * 1.54;
  world=base + mix(p,ball,bead) * scale.x;
  finish=material;
  forward=mix(position.y,dot(heading * disk.xy,tilt.xy) * disk.z * .5,bead);
  if(material >= 3.){
    plane=disk.xy;
    forward=disk.z;
  }
  var clip:vec4f=camera * vec4f(world,1.);
  clipPosition=vec4f((clip.xy - crop.xy * clip.w) / crop.zw,clip.zw);
}
fn direct()->f32{
  if( ! shadow){
    return 1.;
  }
  var uv:vec3f=(light * vec4f(world,1.)).xyz * .5 + .5;
  var edge:f32=min(min(uv.x,uv.y),min(1. - uv.x,1. - uv.y));
  if(edge <= 0.){
    return 1.;
  }
  var dx:vec2f=vec2f(.87,.37) / vec2f(size_shade());var dy:vec2f=vec2f( - dx.y,dx.x);
  uv.z-=.00012;
  var lit:f32=.25 * (sample_shade(uv + vec3f(dx,0.)) + sample_shade(uv - vec3f(dx,0.)) + sample_shade(uv + vec3f(dy,0.)) + sample_shade(uv - vec3f(dy,0.)));
  return mix(1.,lit,smoothstep(0.,.08,edge));
}
fn fragment_main(){
  if(local && finish < 0.){
    var st:vec2f=.5 + .5 * crop.xy + (fragCoord.xy / side - .5) * crop.zw * footprint;
    if(mix(baseDepth,fragCoord.z,footprint) > sample_depth(st).r + .000035){
      discard;
    }
  }
  var key:f32=mix(direct(),1.,bead) * (1. - night);
  if(finish < 0.){
    var a:f32=smoothstep(0.,1., - finish - 1.) * (.32 + .18 * key);
    var contact:vec4f=vec4f(vec3f(.015,.052,.17) * a,a);
    var r:f32=length(plane);
    var glow:f32=.23 * (1. - smoothstep(.33,.88,r));
    var cone:f32=select(0.,smoothstep(.76,.92,plane.y / max(.001,r)) * (1. - smoothstep(.54,1.97,r)),direction);
    var alpha:f32=glow + .54 * cone;
    var tint:vec3f=mix(vec3f(.04,.41,1.),vec3f(.06,.67,1.),cone);
    color=mix(contact,vec4f(tint * alpha,alpha),bead);
    return;
  }
  var N:vec3f=normalize(n);var V:vec3f=normalize(eye - world);
  if(finish >= 3.){
    if(dot(N,V) < 0.){
      N= - N;
    }
    var paint:vec3f=vec3f(plane,forward);
    var lightness:f32=.62 + .24 * N.z + .31 * key * max(0.,dot(N,sun)) + .06 * night;
    var shine:f32=pow(max(0.,dot(N,normalize(V + sun))),22.);
    var edge:f32=pow(1. - max(0.,dot(N,V)),3.);
    var lit:vec3f=paint * lightness + vec3f(.78,.9,1.) * (.09 * edge + .32 * shine * key);
    color=vec4f(select(lit,paint,finish > 3.5),1.);
    return;
  }
  var sky:f32=.5 + .5 * N.z;
  var fresnel:f32=pow(1. - max(0.,dot(N,V)),3.);
  var diffuse:f32=max(0.,dot(N,sun));
  var gloss:f32=pow(max(0.,dot(N,normalize(sun + V))),32.);
  var sheen:vec3f=normalize(mix(sun,vec3f(0.,0.,1.),.47));
  var skyLight:f32=smoothstep(.79,1.,dot(N,sheen));
  var pearl:vec3f=mix(vec3f(.28,.55,.89),vec3f(1.),smoothstep( - .53,.63,N.z));
  pearl=mix(pearl,pearl * vec3f(.8,.96,1.),night);
  var low:vec3f=mix(vec3f(.022,.29,.97),vec3f(.023,.47,1.),night);
  var high:vec3f=mix(vec3f(.044,.635,1.),vec3f(.19,.86,1.),night);
  var face:vec3f=mix(low,high,smoothstep( - .4,.45,forward));
  var tint:vec3f=mix(vec3f(.026,.12,.35),pearl,smoothstep(.1,.77,finish));
  tint=mix(tint,face,smoothstep(1.2,1.75,finish));
  var rgb:vec3f=tint * (.65 + .22 * sky + .21 * diffuse * key + .12 * night);
  rgb+=vec3f(.65,.9,1.) * (.14 * fresnel + gloss * (.10 + .26 * key) + .18 * skyLight);
  color=vec4f(rgb,1.);
}`};

export const combine:Shading={uniforms:{"drape":"bool","hasDepth":"bool","lots":"i32","clip":"vec2f","band":"vec2f","host":"vec2f","tile":"vec2f","vertical":"vec3f","span":"vec2f","shift":"vec2f","limits":"vec4f","origin":"vec3f","right":"vec3f","up":"vec3f","forward":"vec3f","opacity":"f32","ground":"f32"},code:`
var<private> drape:bool;
var<private> hasDepth:bool;
var<private> lots:i32;
var<private> clip:vec2f;
var<private> band:vec2f;
var<private> host:vec2f;
var<private> tile:vec2f;
var<private> vertical:vec3f;
var<private> span:vec2f;
var<private> shift:vec2f;
var<private> limits:vec4f;
var<private> origin:vec3f;
var<private> right:vec3f;
var<private> up:vec3f;
var<private> forward:vec3f;
var<private> opacity:f32;
var<private> ground:f32;
var<private> st:vec2f;
var<private> color:vec4f;
fn weight(xy:vec2f)->f32{
  var uv:vec2f=(xy - limits.xy) / (limits.zw - limits.xy);
  var mask:f32=sample_coverage(clamp(uv,vec2f(0.),vec2f(1.))).r;
  var edge:vec2f=min(uv,1. - uv) * vec2f(size_coverage());
  return smoothstep(band.x,band.y,mask) * smoothstep(0.,1.,min(edge.x,edge.y));
}
fn lawn(box:vec4f,corner:vec2f,xy:vec2f)->f32{
  var uv:vec2f=(xy - box.xy) / (box.zw - box.xy);
  var grid:vec2f=tile * vec2f(size_coverage());
  var edge:vec2f=min(uv,1. - uv) * grid;
  if(min(edge.x,edge.y) <= 0.){
    return 0.;
  }
  var mask:f32=sample_coverage(corner + clamp(uv,.5 / grid,1. - .5 / grid) * tile).r;
  return smoothstep(band.x,band.y,mask) * smoothstep(0.,1.,min(edge.x,edge.y));
}
fn fragment_main(){
  var p:vec2f=(st - .5) * span - shift;
  var ray:vec3f=forward + p.x * right + p.y * up;
  var range:f32=origin.z / min(ray.z, - .001);
  var alpha:f32=select(weight(origin.xy + range * ray.xy),0.,lots > 0);
  var scene:vec4f=sample_image(st);
  var paved:bool=ground < 1. && lots == 0 && abs(scene.a - 1. / 255.) < .00195;
  if(paved){
    scene.a=0.;
  }
  var z:f32=range;
  var paint:bool=drape && scene.a < 1. && abs(scene.a - 254. / 255.) > .00195;
  if(hasDepth && (paint || alpha < 1. || ground < 1. || host.x > 0.)){
    var d:f32=sample_zbuf(st).r;
    z=clip.x * clip.y / (clip.y - d * (clip.y - clip.x));
    if(lots == 0 && alpha < 1. && d < 1.){
      alpha=max(alpha,weight(origin.xy + z * ray.xy));
    }
  }
  var level:f32=0.;var among:f32=0.;
  if(lots > 0){
    var solid:bool=hasDepth && z < clip.y * .999;
    var best:f32= - 1e9;var plane:f32=range;
    for(var i:i32=0;i < lots;i++){
      var row:f32=(f32(i) + .5) / 32.;
      var box:vec4f=sample_sites(vec2f(.25,row));
      var info:vec4f=sample_sites(vec2f(.75,row));
      var reach:f32=(origin.z + info.z) / min(ray.z, - .001);
      var cover:f32=lawn(box,info.xy,origin.xy + reach * ray.xy);
      var spot:vec2f=origin.xy + (select(reach,z,solid)) * ray.xy;
      var own:f32=select(cover,lawn(box,info.xy,spot),solid);
      alpha=max(alpha,max(cover,own));
      var rank:f32=own * 1e4 - distance(spot,(box.xy + box.zw) * .5);
      if(rank > best){
        best=rank;
        level=info.z;
        among=info.w;
        plane=reach;
      }
    }
    range=plane;
    if( ! solid){
      z=range;
    }
    if(solid && abs(scene.a - 254. / 255.) > .00195){
      alpha=max(alpha,scene.a * smoothstep(.16,.34,z * ray.z - origin.z - level));
    }
  }else {
    alpha=max(alpha,1. - smoothstep(.105,.204, - ray.z));
    if(ground < 1.){
      var object:f32=select(0.,(select(scene.a,1.,paved)),hasDepth && z < clip.y * .999 && abs(scene.a - 254. / 255.) > .00195);
      alpha*=mix(object,1.,ground);
    }
  }
  alpha*=opacity;
  if(paint){
    var dz:f32=origin.z - z * ray.z;
    var flatClip:vec3f=vec3f(st * 2. - 1.,1.) * z + vertical * dz;
    var sampleAt:vec2f=.5 + .5 * flatClip.xy / flatClip.z;
    var edge:vec2f=min(sampleAt,1. - sampleAt);
    if(min(edge.x,edge.y) > 0. && flatClip.z > 0.){
      var nativeLine:vec4f=sample_ink(sampleAt) * (1. - scene.a);
      scene.rgb=scene.rgb * (1. - nativeLine.a) + nativeLine.rgb;
    }
  }
  fragDepth=select(0.,clamp(host.x - host.y / max(min(z,range) - .25,.01),0.,1.),(among > .5 || (lots == 0 && host.x > 0.)));
  color=vec4f(scene.rgb * alpha,alpha);
}`};

export const ripple:Shading={uniforms:{"motion":"vec4f"},code:`
var<private> motion:vec4f;
var<private> st:vec2f;
var<private> color:vec4f;
fn fragment_main(){
  var scene:vec4f=sample_image(st);
  var rgb:vec3f=scene.rgb;
  if(abs(scene.a - 254. / 255.) < .00195){
    var t:f32=motion.x;
    var fade:f32=smoothstep(0.,.48,t);
    var p:vec2f=(st - .5) / motion.yz;
    var a:f32=sin(dot(p,vec2f(.25,.58)) - .97 * t);
    var b:f32=sin(dot(p,vec2f( - .15,1.32)) - 1.63 * t + .81 * a);
    var c:f32=sin(dot(p,vec2f(.57, - .62)) + .63 * t + .66 * b);
    var offset:vec2f=vec2f(.34 * a + .17 * b,.125 * b + .117 * c);
    var other:vec4f=sample_image(st + offset * motion.yz * fade);
    var valid:f32=1. - smoothstep(.0003,.0015,abs(other.a - 254. / 255.));
    var line:f32=sin(1.83 * p.y + .51 * c + .74 * a - 1.68 * t);
    var gleam:f32=smoothstep(.946,1.,line) * smoothstep(1.3,1.96,c + b);
    rgb=mix(rgb,other.rgb,valid);
    rgb+=(vec3f(.012,.016,.016) * (.65 * a + b) + vec3f(.35,.37,.35) * gleam) * (1. - .8 * motion.w) * fade * valid;
  }
  color=vec4f(rgb,1.);
}`};

export const orbit:Shading={uniforms:{"size":"vec2f","shift":"vec2f","radius":"f32","tilt":"f32","lens":"f32","night":"f32","visibility":"f32"},code:`
var<private> size:vec2f;
var<private> shift:vec2f;
var<private> radius:f32;
var<private> tilt:f32;
var<private> lens:f32;
var<private> night:f32;
var<private> visibility:f32;
var<private> st:vec2f;
var<private> color:vec4f;
fn seed(p:vec2f)->f32{
  var s:vec3f=fract(vec3f(p.xyx) * vec3f(.151,.128,.244));
  s+=dot(s,s.yzx + 33.53);
  return fract((s.x + s.y) * s.z);
}
fn fragment_main(){
  var p:vec2f=(st - .5) * size - shift;
  var ray:vec3f=normalize(vec3f(p, - lens));
  var center:vec3f=vec3f(0., - sin(tilt), - cos(tilt)) * radius - vec3f(0.,0.,lens);
  var d:f32=length(cross(ray,center)) / radius;
  var light:f32=mix(.34,.44,night);
  var haze:vec3f=mix(vec3f(.78,.933,.982),vec3f(.30,.60,.92),night);
  var dusk:f32=4. * night * (1. - night);
  haze=mix(haze,vec3f(1.,.662,.456),.74 * dusk);
  if(d > 1.){
    var glow:f32=exp( - (d - 1.) * 34.);
    var wide:f32=exp( - (d - 1.) * 6.);
    var sky:vec3f=mix(vec3f(.82,.923,.974),vec3f(.58,.805,.946),st.y);
    var cell:vec2f=p / 12.;
    var sparkle:f32=smoothstep(.87,1.,seed(floor(cell)));
    var shine:f32=1. - smoothstep(.004,.07,length(fract(cell) - .21 - .58 * seed(floor(cell) + 27.)));
    var stars:vec3f=vec3f(.054,.10,.214) + vec3f(.029,.054,.085) * st.y + vec3f(.68,.73,.88) * shine * sparkle;
    var outside:vec3f=mix(sky,stars,night);
    outside+=dusk * mix(vec3f(.31,.068, - .047),vec3f(.047, - .058,.045),st.y);
    outside=mix(outside,haze,.15 * wide + .57 * glow);
    color=vec4f(outside,1.) * visibility;
  }else {
    var at:vec3f=ray * (dot(ray,center) - radius * sqrt(max(0.,1. - d * d))) - center;
    var n:vec3f=normalize(at);
    var sun:f32=dot(n,normalize(vec3f( - .62,.52,.53)));
    var rim:f32=1. - max(0.,dot(n, - ray));
    var shade:f32=pow(clamp((.69 - sun) * .81,0.,1.),1.48);
    var dark:f32=light * (.85 * shade + .31 * rim);
    var sheen:f32=(.115 - .098 * night) * smoothstep(.36,1.,sun);
    var air:f32=pow(rim,2.3) * (.68 - .15 * night);
    var pigment:vec3f=mix(vec3f(.119,.302,.521),vec3f(.03,.06,.16),night) * dark;
    pigment=mix(pigment,vec3f(1.,.981,.86),sheen);
    pigment+=dusk * vec3f(.137,.026, - .013) * (.68 + .32 * sun);
    pigment=mix(pigment,haze,air);
    var a:f32=1. - (1. - dark) * (1. - sheen) * (1. - air);
    color=vec4f(pigment,a) * visibility;
  }
}`};
