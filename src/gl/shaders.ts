import { historyShader } from './history';
import { facades } from './facades';
import { shoreShader, waterMark, waterShader } from './water';

// Reserve the first nonzero byte for model paving on a building-only survey.
// It still receives native lines, but stays visible over the host ground.
export const pavingMark='1./255.';

// WebGL 2. Surfaces, walls, small objects and independently contributed models
// share one vertex layout, one light rig and a predictable number of passes.
export const vertex = `#version 300 es
precision highp float;
layout(location=0) in vec3 position;
layout(location=1) in vec4 normal;
layout(location=2) in vec4 properties;
layout(location=3) in vec2 uv;
layout(location=4) in vec2 metric;
layout(location=5) in vec4 instance;
layout(location=6) in vec3 orientation;
layout(location=7) in vec4 accent;
uniform bool tinted;
flat out vec4 highlight;
uniform mat4 transform;
uniform float groundBiasLimit;
uniform bool instanced;
uniform bool groundOnly;
uniform bool treeDraw;
uniform vec3 viewRight;
uniform vec3 viewUp;
uniform vec3 offset;
out vec3 P;
out vec3 N;
out vec4 UV;
flat out vec4 M;
// Two programs share the seams of the city.
invariant gl_Position;
vec3 pigment(float hue,float value){
  vec3 baseLeaf=vec3(.194,.587,.559)+min(hue,10.)*vec3(.04,.014,-.036);
  if(hue==11.)baseLeaf=vec3(.95,.585,.491);
  if(hue==12.)baseLeaf=vec3(.543,.289,.361);
  if(hue==13.)baseLeaf=vec3(.933,.541,.612);
  if(hue==14.)baseLeaf=vec3(.799,.837,.526);
  if(hue==15.)baseLeaf=vec3(.634,.483,.829);
  return baseLeaf+vec3(1.,.79,.36)*((value-8.)*.021);
}
void main(){
  highlight=tinted&&normal.w==0.?accent:vec4(0.);
  P=position+offset; N=normal.xyz; M=properties; UV=vec4(uv,metric/16.);
  if(M.x>=128.) {
    M.x-=128.; UV=vec4(0.);
    N=vec3(0.,0.,1.);
    if(M.x>=32. && M.x<40.)M.x+=64.;
  }
  // The tile and the overview use 0–31 for land, water and streets.
  // Clip the rest at the vertex stage, including the low-rise roof groups.
  if(groundOnly && M.x>=32.) {
    gl_Position=vec4(2.,2.,2.,1.);
    return;
  }
  if(instanced){
    mat2 rot=mat2(orientation.x,orientation.y,-orientation.y,orientation.x);
    vec3 p=position;
    if(treeDraw){
      // All levels, the sun and the mirror see the same packed crown.
      uint tree=uint(abs(instance.w));
      float size=(.12+.04*float(tree&31u))*(1.+.095*orientation.x);
      float lift=.05*(float((tree>>5u)&15u)-6.)+.054*orientation.y;
      float taper=.12*(float((tree>>9u)&15u)-8.);
      float rise=.059*(float((tree>>13u)&7u)-4.);
      M.z=float((tree>>16u)&15u);
      M.y=4.+float((tree>>20u)&7u)+1.69*orientation.y;
      // The two proxy meshes use 254 (shadow) and 255 (distant).
      // UV.w holds the depth scale. Its sign flags the distant mesh.
      bool proxy=M.x==50.&&M.w>=254.;
      bool tuft=tree>=8388608u;
      if(M.x!=52.)M.yzw=pigment(M.z,M.y);
      if(proxy){
        // Project a crown of revolution on the light or camera plane.
        // A column viewed from above must still have a round footprint.
        // The distant conifer borrows the same two triangles, with a
        // miniature tiered silhouette in place of the round disc.
        bool pine=instance.w<0.;
        if(pine)M.x=55.;
        float radius=(pine?.64:.46)*size;
        float halfHeight=(pine?.41:.34)*(1.-lift);
        float height=mix(radius,halfHeight,viewUp.z*viewUp.z);
        float middle=1.-halfHeight+.2*rise;
        P=vec3(instance.xy,orientation.z+middle*instance.z+.14);
        P+=instance.z*(viewRight*p.x*radius+viewUp*p.y*height+cross(viewRight,viewUp)*p.z);
        N=(p.x*viewRight+p.y*viewUp)*.73+vec3(0.,0.,middle-.647)*1.93;
        UV.xy=p.xy;
        if(viewUp.z<0.)UV.y=-p.y;
        UV.z=middle+viewUp.z*p.y*height;
        UV.w=-.31*instance.z;
        gl_Position=transform*vec4(P,1.);
        return;
      }
      float scale=size*(M.x==55.?2.36:M.x==51.?2.12:1.33);
      scale*=1.+taper*(p.z-.59);
      float edge=dot(p.xy,p.xy);
      if(M.x==52.){
        // The low fork stays rooted even when a high vase-shaped crown
        // pulls the ends of the branches up.
        scale=mix(clamp(size*1.27,.82,1.53),scale,smoothstep(.003,.028,edge)*smoothstep(.12,.31,p.z));
        lift*=smoothstep(.16,.47,p.z);
      }
      if(properties.w==2.){
        // Joints stay anchored. Spruces carry a heavy skirt, while
        // the open pines splay their tips and lose the lower tiers.
        float joint=metric.x/16384.;
        float branch=metric.y/16384.-1.;
        float irregular=max(0.,taper)*branch;
        float fall=(tuft?1.083:1.016)-.38*rise-.476*irregular;
        p.z=joint+lift*(1.-joint)+(p.z-joint)*fall;
        p.z+=rise*edge*1.8;
        scale*=1.+.33*irregular;
      }else p.z+=lift*min(1.-p.z,2.4*p.z)+rise*edge*9.;
      p.x*=scale;
      p.y*=scale*(.93+.075*orientation.y);
      float lean=.034*orientation.x+.004;
      p.x+=max(0.,p.z-.06)*lean;
      if(M.x!=52.&&properties.w==0.){
        vec2 xy=rot*p.xy;
        vec3 toward=cross(viewRight,viewUp);
        if(dot(toward,vec3(transform[0].w,transform[1].w,transform[2].w))>0.)toward=-toward;
        float width=metric.x*(scale/16384.);
        float height=metric.y*((1.-lift)/16384.);
        if(M.x==50.&&rise<-.2){
          // Trailing willow boughs end above the ground.
          height=min(.92*p.z,height+1.04*max(0.,.684-p.z));
          width*=.82;
        }else if(M.x==50.){
          // Shift volume between the central leader of a pear and the
          // outer branches of a vase-shaped elm, keeping the same tip.
          float flare=.58*taper+.23*rise;
          if(position.z>.768){
            p.z+=height*.31*flare;
            height*=1.-.31*flare;
            width*=1.-.39*flare;
          }else if(edge>.0){
            width*=1.+.15*flare;
            height*=1.+.31*flare;
          }
        }
        float sizeY=mix(width,height,viewUp.z*viewUp.z);
        vec2 face=normal.xy;
        if(M.x==50.){
          if(orientation.x+position.y<0.)UV.x=-uv.x;
          if(tuft)UV.x+=2.;
        }
        vec3 side=viewRight*face.x+viewUp*face.y;
        vec3 dome=viewRight*(face.x*width)+viewUp*(face.y*sizeY)+toward*(normal.z*width*.42);
        P=vec3(instance.xy,orientation.z+.14)+(vec3(xy,p.z)+dome)*instance.z;
        N=side*.738+vec3(xy,p.z-.647)*2.07;
        UV.z=p.z+dome.z;
        if(viewUp.z<0.)UV.y=-uv.y;
        UV.w=.265*instance.z;
        gl_Position=transform*vec4(P,1.);
        return;
      }
      if(properties.w==2.){
        P=vec3(instance.xy,orientation.z+.14)+vec3(rot*p.xy,p.z)*instance.z;
        N=vec3(rot*normal.xy,normal.z);
        // A depth-only shadow has no needle cutouts. Contract the
        // unpainted corners towards the spine in the light projection.
        if(transform[3].w==1.)P.xy-=rot*p.xy*(.14*instance.z*abs(uv.x));
        UV.z=p.z;
        UV.w=.134*instance.z;
        gl_Position=transform*vec4(P,1.);
        return;
      }
      if(properties.w==1.){
        // Face each leaf to the camera along its own radial axis.
        float root=metric.y/16384.;
        root+=lift*(1.-root);
        vec3 stem=vec3(rot*vec2(lean*(root-.06),0.),root);
        vec3 axis=vec3(rot*p.xy,p.z)-stem;
        vec3 side=normalize(cross(axis,cross(viewRight,viewUp))+vec3(.00001));
        vec2 blade=transform[3].w==1.?vec2(uv.x-uv.y,uv.x+uv.y)*.5:uv;
        // Crop the empty side of the palm card before rasterization.
        // Its unused atlas space holds the distant pine silhouette.
        if(M.x==51.&&transform[3].w!=1.){
          blade.x=.65*uv.x+(side.z<0.?-.35:.35);
          UV.x=side.z<0.?-blade.x:blade.x;
        }
        float width=metric.x/16384.;
        vec3 q=stem+axis*(.5+.54*blade.y)+side*(width*scale*blade.x);
        P=vec3(instance.xy,orientation.z+.14)+q*instance.z;
        N=side*blade.x*.74+axis*2.72+vec3(0.,0.,.738);
        UV.z=q.z;
        UV.w=.147*instance.z;
        gl_Position=transform*vec4(P,1.);
        return;
      }
      N.z*=scale;
    }else{
      M.y=mod(instance.w,256.);
      M.z=floor(instance.w/256.);
    }
    P.xy=instance.xy+(rot*p.xy)*instance.z;
    P.z=p.z*instance.z+0.14+orientation.z;
    N.xy=rot*normal.xy;
    UV.y=p.z;
  }
  gl_Position=transform*vec4(P,1.);
  // Thin, distant terrain triangles can win against water or paving due
  // to raster depth interpolation. Cap the offset before depth-based AO.
  if(M.x<.5){
    float w=gl_Position.w;
    float requested=mix(.0000017,.000045,smoothstep(400.,2400.,w))*w;
    gl_Position.z+=max(.0000017*w,min(requested,groundBiasLimit));
  }
  // Mark water in the sign of the flat material ID. This keeps five
  // comparisons out of every fragment, including those over land.
  if(M.x==1.||M.x==2.||M.x==13.||M.x==31.||M.x==68.)M.x=-M.x;
}`;

// Match the owner of a complete building, not the page under each
// fragment. A tower may straddle a page boundary. Terrain and street
// polygons, in contrast, are continuous through their neighbours.
const residency=`
uniform int pageLevel;
uniform highp sampler2D pages;
uniform vec4 bounds;
bool replaced() {
  if(pageLevel<0)return false;
  vec2 cell=floor(P.xy/512.);
  if(pageLevel>0 && M.z>0. && ((M.x>=32.&&M.x<48.) || M.x>=96.)){
    vec2 local=vec2(mod(M.w,16.),floor(M.w/16.));
    cell=local+16.*round((cell-local)/16.);
  }
  vec2 uv=((cell+.5)*512.-bounds.xy)/(bounds.zw-bounds.xy);
  return texture(pages,uv).r*255.>float(pageLevel)+.5;
}
`;

export const depth = `#version 300 es
precision highp float;
in vec3 P;
flat in vec4 M;
${residency}
void main(){if(replaced())discard;}`;

// One continuous gradient for the opening above the skyline and for
// distant silhouettes, in world space so it follows a moving lens.
const atmosphere=`
vec3 skyColor(vec3 ray,vec3 horizon,vec3 sun,float night){
  float a=clamp(ray.z,0.,1.);
  float dusk=4.*night*(1.-night);
  float sunward=max(0.,dot(ray,sun));
  vec3 top=mix(vec3(.331,.683,.961),vec3(.033,.053,.139),night);
  top+=dusk*vec3(.187,-.017,-.003);
  float altitude=1.-exp(-a*(2.77+dusk*1.695));
  vec3 c=mix(horizon,top,altitude);
  c+=vec3(.097,.04,.008)*dusk*exp(-55.*(a-.067)*(a-.067));
  c+=vec3(1.,.692,.381)*(.131*pow(sunward,7.)+.45*pow(sunward,137.))*(1.-night);
  return c;
}`;

export const skyFragment=`#version 300 es
precision highp float;
in vec2 st;
out vec4 color;
uniform vec3 center,east,north,horizon,sun;
uniform float night;
${atmosphere}
void main(){
  vec3 ray=normalize(center+(st.x-.5)*east+(st.y-.5)*north);
  float d=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5;
  color=vec4(skyColor(ray,horizon,sun,night)+d/255.,1.);
}`;

export const fragment = `#version 300 es
precision highp float;
precision highp sampler2DShadow;
in vec3 P;
in vec3 N;
in vec4 UV;
flat in vec4 M;
flat in vec4 highlight;
out vec4 color;
uniform vec3 eye;
uniform vec3 sun;
uniform float night;
uniform float detail;
uniform vec2 haze;
uniform float farEnd;
uniform vec3 horizon;
${residency}
uniform bool treeDraw;
uniform vec3 viewRight;
uniform vec3 viewUp;
uniform float reflectance;
uniform vec3 plane;
uniform vec2 resolution;
uniform highp sampler2D mirrorImage;
uniform highp sampler2D coverImage;
uniform highp sampler2D foliage;
uniform bool hasCover;
uniform bool surveyPaving;
uniform float mpp;
uniform float cssFocal;
uniform bool shadows;
uniform mat4 light;
uniform sampler2DShadow shade;
uniform highp sampler2D blockers;
uniform float span;
uniform int soft;
uniform float texel;
uniform float time;
${atmosphere}
const vec3 honey=vec3(1.,.736,.378);
float saturate(float v){return clamp(v,0.,1.);}
float hash(vec2 q) {
  vec3 p=fract(vec3(q.xyx)*vec3(.1031,.1030,.0973));
  p+=dot(p,p.yzx+33.33);
  return fract((p.x+p.y)*p.z);
}
float noise2(vec2 p) {
  vec2 i=floor(p);
  vec2 f=fract(p);
  f=f*f*(3.-2.*f);
  return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),
             mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);
}
float box2(vec2 uv,vec2 ext,vec2 aa) {
  vec2 d=smoothstep(ext-aa,ext+aa,abs(uv));
  return (1.-d.x)*(1.-d.y);
}
float coverage(vec3 normal,float lit,bool water){
  vec3 s=(light*vec4(P,1.)).xyz*.5+.5;
  float edge=max(abs(s.x-.5),abs(s.y-.5));
  if(edge>=.5 || s.z>1. || s.z<0.) return 0.;
  float fade=1.-smoothstep(.408,.499,edge);
  float depth=max(span,1200.)/.775;
  float bias=texel*(.147+.64*(1.-lit))*span/depth;
  s.z-=bias;
  if(soft==0 || water){
    vec2 t=vec2(texel*.82,texel*.39);
    vec2 u=vec2(-t.y,t.x);
    float c=texture(shade,vec3(s.xy+t,s.z))+texture(shade,vec3(s.xy-t,s.z))
      +texture(shade,vec3(s.xy+u,s.z))+texture(shade,vec3(s.xy-u,s.z));
    return (1.-c*.25)*fade;
  }
  // Search for a nearby caster. A high roof softens a shadow much more
  // than a foot touching the ground. Correct for each receiver's slope.
  vec2 slope=(light*vec4(normal,0.)).xy*(span*.5)*span/depth/max(.115,lit);
  float penumbra=0.,blocked=0.;
  vec2 offset=vec2(.92387953,.38268343);
  for(int i=0;i<5;i++){
    vec2 pt=i==0?vec2(0.):offset*min(.0023,max(.34/span,texel*1.85));
    float d=s.z+dot(slope,pt)-texture(blockers,s.xy+pt).r;
    penumbra+=max(0.,d);
    blocked+=step(.000001,d);
    offset=vec2(offset.y,-offset.x);
  }
  float gap=penumbra*depth/max(blocked,1.);
  // Keep the contact edge tight, even during a fast zoom.
  float spread=clamp((.12+gap*.060)/span,texel*.995,texel*(soft>1?15.:6.5));
  float lightSum=0.;
  int samples=soft>1?16:8;
  offset=vec2(.667614,.744507);
  for(int i=0;i<16;i++) {
    if(i==samples) break;
    offset=mat2(-.737369,.67549,-.67549,-.737369)*offset;
    vec2 delta=offset*spread*sqrt((float(i)+.42)/float(samples));
    lightSum+=texture(shade,vec3(s.xy+delta,s.z+dot(slope,delta)));
  }
  return (1.-lightSum/float(samples))*fade;
}
${waterShader}
${facades}
vec3 ground(int k){
  if(k==3) return vec3(.70,.827,.561);
  if(k==4) return vec3(.535,.757,.50);
  if(k==5) return vec3(.646,.814,.505);
  if(k==6) return vec3(1.,.887,.656);
  if(k==7) return vec3(.928,.874,.799);
  if(k==8) return vec3(.678,.631,.578);
  if(k==9) return vec3(.795,.801,.795);
  if(k==10) return vec3(.50,.747,.57);
  if(k==11) return vec3(.926,.706,.477);
  if(k==12) return vec3(.818,.483,.37);
  if(k==16) return vec3(.75,.701,.427);
  if(k==17) return vec3(.36,.684,.698);
  if(k==18) return vec3(.48,.747,.53);
  if(k==20) return vec3(.965,.903,.773);
  if(k==22) return vec3(.97,.957,.918);
  if(k==25) return vec3(.967,.963,.917);
  if(k==26) return vec3(.958,.927,.873);
  if(k==27) return vec3(.90,.864,.82);
  if(k==28) return vec3(.68,.81,.49);
  if(k==29){
    float d=P.x*.27+P.y*.36;
    float a=min(.25,fwidth(d)*.63);
    float line=1.-smoothstep(.09-a,.09+a,abs(fract(d)-.5));
    return mix(vec3(.62,.66,.68),vec3(.958,.93,.87),detail*line);
  }
  return vec3(.922,.912,.871);
}
// The light sees a different side of the cap. A single depth lookup
// measures the thickness of foliage between this surface and the sun.
float treeShadow(float radius){
  vec3 s=(light*vec4(P,1.)).xyz*.5+.5;
  float edge=max(abs(s.x-.5),abs(s.y-.5));
  if(edge>=.5||s.z>1.||s.z<0.)return 0.;
  float depth=max(span,1200.)/.775;
  float d=(s.z-texture(blockers,s.xy).r)*depth-texel*.38*span;
  return (1.-smoothstep(.408,.499,edge))*(.34*smoothstep(.52*radius,1.65*radius,d)
    +.57*smoothstep(2.18*radius,4.1*radius,d));
}
vec3 treeColor(int k,vec3 v){
  vec3 n,base;
  float lit,ambient;
  if(k==52){
    n=normalize(N+vec3(.00001));
    lit=smoothstep(-.28,.91,dot(n,sun));
    float wood=.947+.047*min(1.,M.z*.14)+.018*(M.y-8.)+.29*UV.x;
    base=vec3(.561,.405,.295)*wood;
    base*=.96+.115*smoothstep(.052,.19,UV.x);
    base+=vec3(.066,.039,.017)*(1.-smoothstep(.0,.106,abs(UV.x-.33)));
    ambient=.703+.3*smoothstep(0.,.087,UV.y);
  }else{
    vec2 q=UV.xy;
    float light=.535;
    float r=dot(q,q);
    if(UV.w>0.||k==55){
      vec2 st=.25+.25*vec2(q.x,-q.y);
      if(k!=50)st.y+=.5;
      if(k==51)st.x+=.5;
      // Sample inside the 16 x 32 pine so tips survive minification.
      if(UV.w<0.)st=vec2(.5625,.741)+vec2(.05,-.094)*q;
      if(q.x>1.)q.x-=2.;
      light=texture(foliage,st).r;
      r=1.27-light;
    }
    if(r>1.)discard;
    float puff=sqrt(max(0.,1.-dot(q,q)));
    n=normalize(N+puff*v+vec3(.00001));
    float tip=smoothstep(.29,1.,UV.z);
    lit=smoothstep(-.376,.96,dot(n,sun));
    float tint=light-.548;
    base=M.yzw+vec3(1.,.52,.064)*(.247*(tip-.47)+.169*(puff-.55)+.465*tint);
    base+=vec3(.131,.096,.06)*smoothstep(.61,.975,dot(n,sun));
    ambient=.779+.141*tip+.101*puff+.693*tint;
    if(k==55){
      float fresh=.5-.5*UV.y;
      ambient+=.36*fresh-.154+.36*tint;
      base+=vec3(.183,.093,-.074)*fresh;
    }
  }
  float shadow=0.;
  if(shadows)shadow=treeShadow(k==52?.085:abs(UV.w))*(1.-smoothstep(3.4,5.,mpp))*(1.-smoothstep(.8,1.,night));
  float ao=ambient*(1.-shadow*.059);
  float lowSun=1.-smoothstep(.22,.69,sun.z);
  vec3 sky=mix(vec3(.598,.604,.68),vec3(.757,.809,.907),n.z*.5+.5);
  sky*=1.-vec3(.195,.18,.149)*lowSun;
  vec3 direct=mix(vec3(.414,.339,.219),vec3(.775,.445,.115),lowSun);
  vec3 day=base*(sky+direct*lit*(1.-shadow))*ao+vec3(.012,.015,.018);
  if(k==52)day+=base*(vec3(.258,.164,.067)*lit+.121*smoothstep(.61,.98,dot(n,v)));
  vec3 shadeColor=k==52?vec3(.176,.255,.398):vec3(.135,.39,.526);
  vec3 dark=(base*shadeColor+vec3(.015,.027,.071))*(.772+lit*.325+max(0.,n.z)*.109)*ao;
  return mix(day,dark,smoothstep(.0,.958,night))+
    night*(1.-night)*4.*(vec3(.246,.081,.009)*lit*(1.-shadow)+vec3(.01,.0,.05));
}
vec4 surfaceColor(vec3 v) {
  // Form derivatives in uniform control flow, before any discard.
  vec3 dx=dFdx(P),dy=dFdy(P);
  vec2 uvWidths=fwidth(UV.xy);
  float metres=1./(cssFocal*gl_FragCoord.w);
  if(replaced())discard;
  float side=dot(vec3(P.xy,1.),plane);
  int k=int(abs(M.x)+.5);
  bool pane=k==111;
  bool silvered=k==112;
  if(pane||silvered)k=66;
  bool deck=k==110;
  if(deck)k=64;
  bool river=dot(plane.xy,plane.xy)<.1;
  bool water=M.x<0.;
  if(reflectance<0.) {
    if(river) {
      if(water || P.z<=plane.z+.15 || (k<32 && k!=15 && k!=19)) discard;
    } else if(side<.024) discard;
  }
  if(water){
    // Metres per physical pixel can vary considerably across a tilted lake.
    float footprint=sqrt(max(dot(dx.xy,dx.xy),dot(dy.xy,dy.xy)));
    return vec4(waterColor(k,v,dx.xy,footprint,river),soft==0?1.:${waterMark});
  }
  if(treeDraw)return vec4(treeColor(k,v),1.);
  float var=M.y/255.;
  vec3 n=normalize(N+vec3(.00001));
  if(k>=96)n=normalize(cross(dx,dy));
  if (k>=64 && k!=69 && dot(v,n)<0.) n=-n;
  float cosine=dot(n,sun);
  float lit=max(0.,cosine);
  vec3 base=vec3(1.);
  vec3 emissive=vec3(0.);
  float glaze=0., ambient=1.;
  float nightMix=night;
  bool road=k==14 || k==15 || k==19;
  if(k>=96 || (k>=32 && k<40)) {
    facade(k>=96?k-96:k-32,k>=96,n,v,metres,abs(dx)+abs(dy),uvWidths,base,emissive,glaze,ambient);
  } else if(road) {
    base=vec3(.613,.655,.68);
    float boulevard=k==19?1.-smoothstep(1.,4.,M.y):.41;
    float distant=smoothstep(.24,3.3,mpp);
    float streetlights=.086+.399*distant;
    float pools=1.;
    if(k==19 && UV.z>.25) {
      // Broad continuous avenues from the air. Resolve individual pools
      // of light and the paint on each lane as the camera comes down.
      float u=UV.x/UV.z;
      float d=abs(u-.5);
      float pool=.5+.5*cos(UV.y*.233+step(.5,u)*2.);
      pools=mix(.24+(.36+.46*pool)*smoothstep(.0,.4,d),1.,distant);
      // A centreline clipped into a surveyed roadbed carries only paint.
      if((int(M.w)&2)==0)base*=1.-.061*smoothstep(.454,.51,d)*detail;
      if(M.w<1.5 && M.y<2.5) base*=.96;
    }
    emissive=vec3(1.,.557,.188)*streetlights*(.527+.637*boulevard)*pools;
    if(k==19 && UV.z>.25 && detail>.06 && M.z>1.5) {
      float w=UV.z;
      float nlanes=clamp(M.z,2.,6.);
      float x=UV.x/max(.1,w)*nlanes;
      float dist=abs(x-round(x))*w/nlanes;
      float aa=max(.014,fwidth(UV.x)*.64);
      float dashed=1.-smoothstep(.18,.24,abs(fract(UV.y/5.2)-.5));
      float center=abs(x-nlanes*.5)<.15 && M.w<4. ? 1. : 0.;
      float paint=(1.-smoothstep(.06-aa,.07+aa,dist))*max(center,dashed)*step(.28,x)*step(x,nlanes-.28);
      base=mix(base,mix(vec3(.985),vec3(1.,.836,.502),center),.88*paint*detail);
    }
  } else if(k==21) {
    base=mix(vec3(.368,.74,.612),vec3(.903,.987,.904),smoothstep(.38,.45,abs(UV.x/UV.z-.5)));
  } else if(k==23) {
    float s=abs(fract(UV.y/.74)-.5);
    base=mix(vec3(.665,.64,.605),vec3(.492,.522,.555),step(.24,s));
  } else if(k==24) {
    float aa=min(.26,fwidth(UV.y));
    float u=abs(fract(UV.y)-.5);
    float stripe=mix(.14,1.-smoothstep(.245-aa,.27+aa,u),detail);
    if(stripe<.34) discard;
    base=vec3(.977,.966,.917);
  } else if(k==26 || k==27) {
    vec2 slab=UV.xy/1.49;
    vec2 aa=clamp(fwidth(slab)*.58,vec2(.002),vec2(.39));
    float fade=1.-smoothstep(.071,.28,max(aa.x,aa.y));
    float inset=box2(fract(slab)-.5,vec2(.491),aa);
    float tint=hash(floor(slab));
    base=ground(k)*(.988+(.033*tint-.016-.123*(1.-inset))*fade);
  } else if(k==30) {
    base=vec3(.817,.781,.727);
  } else if(k<32) {
    base=ground(k);
    // Only fill unsurveyed ground. Surveyed parks, pavement, water and
    // buildings already have their own materials. The PNG is north-up.
    if(k==0 && hasCover){
      vec2 local=(P.xy-bounds.xy)/(bounds.zw-bounds.xy);
      vec2 edge=min(local,1.-local);
      if(min(edge.x,edge.y)>=0.){
        vec4 cover=texture(coverImage,vec2(local.x,1.-local.y));
        base=base*(1.-cover.a)+cover.rgb;
        float variation=noise2(P.xy*.031)-.48;
        base+=cover.a*vec3(.072,.052,.031)*variation*(1.-smoothstep(7.,22.,mpp));
      }
    }
    if(k==3 || k==5){
      float meadow=noise2(P.xy*.031)-.48;
      base+=vec3(.137,.079,.043)*meadow*(.24+.76*smoothstep(.47,4.,mpp))*(1.-smoothstep(7.,22.,mpp));
    }
  } else if(k<48) {
    base=roof(k-40,var,n);
  } else if(k<64) {
    base=k==54?vec3(.788,.485,.26):vec3(.337,.374,.391);
    if(k==56){base=vec3(1.,.952,.8);emissive=vec3(1.3,1.08,.68);}
    if(k==57) base=vec3(.991,.647,.155);
    if(k==60) emissive=base=vec3(.968,.249,.103);
    if(k==61) {base=vec3(1.,.73,.23);emissive=base*.88;}
  } else {
    base=M.yzw/255.;
    if(k==89){
      // A moulded seat and a narrow metal frame, at constant metric pitch.
      // Average the pattern when the chairs become subpixel.
      vec2 aa=clamp(.52*fwidth(UV.xy),vec2(.004),vec2(.42));
      float fade=1.-smoothstep(.15,.55,max(aa.x,aa.y));
      vec2 local=vec2(fract(UV.x),UV.y)-.5;
      bool upright=abs(n.z)<.59;
      vec2 q=local;
      q.y+=upright?-.045+.159*q.x*q.x:.045-.05*q.x*q.x;
      vec2 size=upright?vec2(.461,.39):vec2(.462,.416);
      float chair=box2(q,size,aa);
      float bevel=box2(q-vec2(0.,.026),size-vec2(.044,.087),aa);
      float gloss=1.-smoothstep(.015,.044+aa.y,abs(q.y-(upright?.285:.328)));
      float tint=hash(vec2(floor(UV.x),floor(P.z*2.)));
      vec3 shade=base*(.55+.59*chair-.154*bevel+(.098*tint-.043)+.185*q.y);
      base=mix(base*.928,shade+.144*gloss*chair,fade);
      glaze=.078;
      emissive=base*.113;
    }
    if(k==90||k==91){
      float fine=1.-smoothstep(.06,.35,mpp);
      float fiber=noise2(P.xy*8.34)-.5;
      float broad=noise2(P.xy*.61)-.5;
      base*=1.+.086*broad+fine*.144*fiber;
      emissive=base*(k==90?.527:.438);
    }
    if(k==92){
      vec3 axis=normalize(vec3(-n.y,n.x,.00001));
      vec2 grid=vec2(dot(P,axis),P.z)/.202;
      vec2 aa=clamp(.49*fwidth(grid),vec2(.014),vec2(.428));
      float fine=1.-smoothstep(.08,.38,max(aa.x,aa.y));
      float led=box2(fract(grid)-.5,vec2(.352),aa);
      base*=1.-.58*fine*(1.-led);
      emissive=base*.84;
    }
    if(k==79){
      vec2 dims=UV.zw;
      float units=clamp(round(dims.x/max(dims.y,.1)),1.,6.);
      vec2 fan=vec2(fract(UV.x*units)-.5,UV.y-.5)*vec2(dims.x/units,dims.y);
      float r=length(fan)/min(dims.x/units,dims.y);
      float aa=clamp(fwidth(r)*.54,.01,.2);
      float disk=1.-smoothstep(.368-aa,.387+aa,r);
      float hub=1.-smoothstep(.102-aa,.113+aa,r);
      float grille=.065*cos(r*59.)*(1.-smoothstep(.03,.09,aa));
      base=mix(vec3(.737,.75,.77),vec3(.422,.476,.51)+grille+.19*hub,disk);
    }
    if(k==94){
      emissive=base*vec3(.283,.19,.091)*(.6+.4*abs(n.z-1.));
      k=81;
    }
    if(k>=80 && k<=83) {
      // Project courses in metres. No atlas or unwrapping, even on sloped
      // roofs. Filter a pattern away as its spacing approaches one pixel.
      vec3 along=abs(n.z)>.996?vec3(1,0,0):normalize(vec3(-n.y,n.x,0));
      vec3 up=normalize(cross(n,along));
      vec2 panel=vec2(dot(P,along),dot(P,up));
      vec2 pitch=k==80?vec2(.224,.084):k==81?vec2(1.23,.546):vec2(.347,.219);
      if(k==82){
        float u=panel.x/.458;
        float aa=min(.3,fwidth(u)*.57);
        float f=fract(u);
        float rib=1.-smoothstep(.017,.021+aa,abs(f-.47));
        float highlight=1.-smoothstep(.012,.017+aa,abs(f-.514));
        float shade=(.16*highlight-.268*rib+.057*(f-.5))*(1.-smoothstep(.077,.276,aa));
        base*=1.+shade;
        glaze=.175;
      } else if(k==80 || k==83 || abs(n.z)<.87){
        vec2 grid=panel/pitch;
        vec2 delta=fwidth(grid);
        vec2 aa=clamp(delta*.53,vec2(.002),vec2(.316));
        float fine=1.-smoothstep(.23,1.,max(delta.x,delta.y));
        grid.x+=fract(.5*floor(grid.y));
        float shade=hash(floor(grid));
        vec2 size=k==80?vec2(.476,.451):k==81?vec2(.494,.488):vec2(.488,.467);
        float inner=box2(fract(grid)-.5,size,aa);
        float joint=1.-smoothstep(.008,.019+aa.y,abs(fract(grid.y)-.068));
        vec3 mortar=k==80?vec3(.958,.856,.774):base*(k==81?.761:.626);
        base*=1.+(shade-.51)*fine*(k==80?.114:k==81?.044:.087);
        base=mix(base,mortar,(1.-inner)*fine*(k==80?.52:.93));
        base*=1.+(k==83?.114:.045)*joint*fine;
      }
    }
    if(k==95 && abs(n.z)>.86) {
      // Granite setts. Slight changes of course length and hue break up
      // repetition. Average out the recessed joints at grazing angles.
      vec2 st=P.xy/vec2(.292,.167);
      vec2 width=fwidth(st);
      st.x+=.45*mod(floor(st.y),2.)+.35*hash(vec2(floor(st.y),0.));
      vec2 uv=fract(st)-.5;
      float t=hash(floor(st));
      float edge=length(max(abs(uv)-vec2(.411,.354),vec2(0.)));
      float aa=max(.01,.525*max(width.x,width.y));
      float face=1.-smoothstep(.082-aa,.091+aa,edge);
      float fade=1.-smoothstep(.175,.746,aa);
      base*=1.+((t-.51)*.27+(face-.877)*.415+.066*uv.y)*fade+.074*(noise2(P.xy*.716)-.5);
      base.r+=.038*(t-.51)*fade;
      glaze=.133;
    }
    if(k==93 && abs(n.z)>.86){
      // Herringbone plaza. Diagonal pairs share a brick, including its
      // tint. Filter the mortar away before the pattern aliases.
      vec2 grid=mat2(.87882,.47715,-.47715,.87882)*P.xy/.158;
      vec2 g=floor(grid),f=fract(grid);
      vec2 width=fwidth(grid);
      float tag=mod(g.x+g.y,4.);
      bool horizontal=tag<2.;
      vec2 second=(horizontal?vec2(1.,0.):vec2(0.,1.))*mod(tag,2.);
      vec2 uv=f+second;
      vec2 size=horizontal?vec2(1.,.5):vec2(.5,1.);
      float solid=box2(uv-size,size-.025,clamp(width*.5,vec2(.006),vec2(.39)));
      float fade=1.-smoothstep(.41,1.53,max(width.x,width.y));
      float d=hash(g-second);
      base*=1.+(.19*(d-.49)+.061*(solid-.86)-(horizontal?.034:-.034))*fade;
      base=mix(base,vec3(.98,.861,.694),(1.-solid)*fade*.36);
      base*=.989+.034*noise2(P.xy*.265);
    }
    if(k==84) {
      float beads=.5+.5*cos(P.z*8.92+P.x*3.7+time*11.8);
      base=mix(base,vec3(.984,1.,1.),.345+.51*beads);
      glaze=.244;
      emissive=base*vec3(.314,.562,.721)*(.55+.504*beads);
    }
    if(k==85) {
      vec3 ray=reflect(-v,n);
      float sky=smoothstep(-.71,.715,ray.z);
      float sweep=smoothstep(.49,.995,dot(ray,normalize(vec3(-.59,.128,.796))));
      base=mix(base*vec3(.753,.524,.238),base,sky);
      base+=vec3(.291,.237,.109)*sweep;
      emissive=base*vec3(.774,.685,.492)*(.711+.223*sweep);
      glaze=.371;
    }
    if(k==86)glaze=.123;
    if(k==87){
      // Soft light comes through the tips of overhanging foliage.
      float back=.103*max(0.,dot(-sun,n));
      float tip=.5+.5*n.z;
      float veins=noise2(P.xy*3.0+P.z*.574)-.48;
      base*=.958+.117*tip+.123*veins*detail;
      base+=vec3(.043,.024,-.013)*tip+vec3(.88,.79,.34)*back;
      ambient=.85+.16*tip;
    }
    if(k==65) emissive=base*1.16;
    if(k==66) {glaze=.318;base*=.978+.116*max(n.z,0.);}
    if(k==67) emissive=vec3(1.06,.735,.365)*.82;
    if(k==69) {emissive=base*.54;ambient=1.07;}
    if(k==70) {glaze=.42;emissive=base*.27;}
    if(k==71) {emissive=base*(.283+.195*lit);glaze=.16;}
    if(k==72) {glaze=.26;emissive=vec3(.99,.681,.36)*.56;}
    if(k==73||k==88) {
      // Seamless storeys and mullions, even across a sloped two-triangle face.
      vec3 tangent=normalize(vec3(n.y,-n.x,.000001));
      float x=dot(P,tangent);
      vec2 grid=k==88?UV.xy/vec2(1.81,3.79):vec2(x/2.08,P.z/4.07);
      vec2 aa=fwidth(grid);
      float near=1.-smoothstep(.31,.91,max(aa.x,aa.y));
      float panel=box2(fract(grid)-.5,vec2(.469,.39),max(vec2(.01),aa*.53));
      float band=hash(vec2(floor(grid.y),13.));
      float shade=hash(floor(grid*vec2(.41,1.)));
      float shine=.5+.5*sin(7.*dot(reflect(-v,n),vec3(.6,-.52,1.))+.013*P.z);
      float sky=smoothstep(5.,339.,P.z);
      base=mix(base,vec3(.81,.941,.98),.07+.21*sky+.14*shine*shine);
      base*=.853+.11*sky+.056*band+near*(.06*shade+.088*(1.-panel));
      glaze=.27+.11*shine;
      emissive=rooms(grid,197.,true,near,panel,.89,false)*(.659+.23*shine);
    }
    if(k==78 && abs(n.z)<.22) {
      // At a distance the massing is all we stream. Recreate the rhythm
      // of recessed limestone bays without geometry for every opening.
      float u=dot(P,normalize(vec3(n.y,-n.x,.001)));
      vec2 g=vec2(u/3.29,P.z/3.92);
      vec2 delta=fwidth(g);
      float visible=1.-smoothstep(.29,.98,max(delta.x,delta.y));
      vec2 cell=fract(g)-.5;
      float opening=box2(cell,vec2(.283,.31),clamp(delta*.47,vec2(.013),vec2(.32)));
      float shade=hash(floor(g)+vec2(4.,6.));
      base=mix(base,vec3(.32,.44,.52)+.08*shade,mix(.35,opening,visible)*.83);
      float strip=smoothstep(.37,.51,abs(cell.x));
      base*=1.+.037*visible*strip;
      emissive=vec3(1.,.73,.47)*mix(.061,opening*smoothstep(.67,.79,shade)*.515,visible);
      glaze=.1;
    }
    if(k==77){emissive=base*.61;base=vec3(.942,.95,.975);glaze=.16;}
    if(k==76){
      // A stylised reflection, anchored to the viewing direction rather than
      // a photograph. The horizon moves in the glass as the map rotates.
      vec3 ray=reflect(-v,n);
      float slope=dot(ray.xy,vec2(.39,.34));
      float sky=smoothstep(-.65,.1,ray.z+.24*slope+.0022*P.z);
      float cloud=sin(7.1*ray.z+3.*slope)*.5+.5;
      base=mix(base*.65,vec3(.76,.935,.996),.18+sky*.53+cloud*.12);
      float stripe=smoothstep(.956,.993,cos(ray.x*5.+ray.y*4.+ray.z*6.));
      base+=stripe*vec3(.026,.047,.058);
      glaze=.396;
      vec2 g=vec2(dot(P,vec3(n.y,-n.x,0.))/1.52,P.z/4.);
      vec2 f=clamp(fwidth(g)*.51,vec2(.01),vec2(.43));
      float coverage=box2(fract(g)-.5,vec2(.471,.434),f);
      float v=hash(floor(g*vec2(.45,1.)));
      float face=1.-smoothstep(.14,.43,max(f.x,f.y));
      base*=.855+.145*mix(.75,coverage,face)+v*.022*face;
      emissive=mix(vec3(.47,.792,.94),vec3(1.,.76,.44),step(.882,v))*
               (mix(.056,coverage*smoothstep(.705,.863,v)*.45,face)+.017);
    }
    if(k==74){
      float d=dot(P,normalize(vec3(n.y,-n.x,.001)));
      float froth=sin(d*9.2+time*.7)*.6+sin(d*17.+P.z*2.2+time*3.)*.29;
      base*=1.+detail*froth*.16;
      emissive=base*.55;glaze=.16;
    }
    if(k==75){
      float u=dot(P,normalize(vec3(n.y,-n.x,.0001)));
      vec2 grid=vec2(u/1.54,P.z/.94);
      float a=hash(floor(grid));
      float seam=1.-box2(fract(grid)-.5,vec2(.48),clamp(fwidth(grid)*.53,vec2(.01),vec2(.41)));
      base*=1.+(.09*a-.05)*detail-.112*detail*seam;
      emissive=base*vec3(.74,.478,.20)*(.82+.26*a-.44*seam)*detail;
      glaze=.07;
    }
  }
  float shadow=0.;
  if(shadows && lit>0.) shadow=coverage(n,lit,false)*(1.-smoothstep(3.4,5.,mpp))*(1.-smoothstep(.8,1.,night));
  float ao=ambient*(1.-shadow*.059);
  float dusk=night*(1.-night)*4.;
  float lowSun=1.-smoothstep(.22,.69,sun.z);
  vec3 sky=mix(vec3(.598,.604,.68),vec3(.757,.809,.907),n.z*.5+.5);
  sky*=1.-vec3(.195,.18,.149)*lowSun;
  vec3 direct=mix(vec3(.414,.339,.219),vec3(.775,.445,.115),lowSun);
  vec3 day=base*(sky+direct*lit*(1.-shadow))*ao;
  if(k<32 || k>=96 || (k>=32 && k<48))day*=.956;
  vec3 reflected=reflect(-v,n);
  float spec=pow(max(0.,dot(reflected,sun)),32.)*.67+.235*pow(max(0.,1.-abs(dot(v,n))),2.)+.29*saturate(reflected.z*.5+.5);
  day+=mix(vec3(.766,.908,1.),vec3(1.,.71,.443),lowSun)*spec*glaze;
  vec3 shadeColor=vec3(.176,.255,.398);
  if (k>=64 && k<96) shadeColor=vec3(.391,.442,.59);
  if (k==3||k==4||k==5||k==87) shadeColor=vec3(.135,.381,.502);
  if (road || k==20 || k==22 || k==24 || k==25 || k==26) shadeColor=vec3(.28,.328,.433);
  vec3 dark=(base*shadeColor+vec3(.012,.022,.064))*(.772+lit*.325+max(0.,n.z)*.109)*ao;
  if((k>=96 || (k>=32 && k<40)) && abs(n.z)<.5)
    dark=.92*(dark+base*lit*vec3(.014,.020,.031));
  dark+=glaze*spec*vec3(.23,.411,.717);
  if(road)dark*=1.-.29*smoothstep(.31,2.93,mpp);
  vec3 c=mix(day,dark,smoothstep(.0,.958,nightMix));
  c+=emissive*smoothstep(.23,.964,night);
  if(silvered){
    // A continuous unlit curtain. Mounted mullions and spandrels belong to
    // the mesh, so there are no synthetic storeys across a double-height room.
    vec3 ray=reflect(-v,n);
    vec3 skyLight=skyColor(ray,horizon,sun,night);
    float facing=abs(dot(n,v));
    c=mix(c,skyLight*vec3(.77,.89,1.),(.18+.36*(1.-facing))*
          (.36+.64*smoothstep(-.45,.22,ray.z)));
  }
  if((k==76||silvered) && reflectance>.0 && !river && abs(side)<.10){
    vec3 image=texture(mirrorImage,gl_FragCoord.xy/resolution).rgb;
    c=mix(c,image*vec3(.85,.925,1.),reflectance*(.49-.12*night));
  }
  c+=dusk*(vec3(.246,.081,.009)*lit*(1.-shadow)+vec3(.01,.0,.05));
  // Recolor the material before fog and antialiasing. Keep the light
  // across a facade, the windows at night and a fine rim at grazing angles.
  if(highlight.a>0.&&k>=32){
    float luma=dot(c,vec3(.2126,.7152,.0722));
    float edgeLight=pow(1.-min(1.,abs(dot(v,n))),3.);
    vec3 coat=highlight.rgb*(.53+.52*luma+.22*lit*(1.-shadow)+.11*night);
    coat+=c*.12+vec3(.12*edgeLight)+emissive*night*.24;
    c=mix(c,coat,highlight.a);
  }
  // The opacity channel is free in the opaque scene. Carry the visible
  // surface through multisample resolve so a host's native lines can land
  // on paths and elevated roads without painting the walls in front.
  bool receiver=(k<32||deck||k==93||k==95)&&n.z>.52;
  float alpha=receiver&&reflectance>=0.?0.:1.;
  if(surveyPaving&&k>=32&&alpha==0.)alpha=${pavingMark};
  if(pane)alpha=.133+.355*pow(max(0.,1.-abs(dot(n,v))),2.7);
  return vec4(c,alpha);
}
void main(){
  vec3 v=normalize(eye-P);
  vec4 surface=surfaceColor(v);
  float range=distance(eye,P);
  float mist=smoothstep(haze.x,haze.y,range)*(.712-.118*night);
  mist=mix(mist,1.,smoothstep(haze.y*1.13,haze.y*2.71+388.,range));
  if(farEnd>0.){
    mist=smoothstep(haze.x,farEnd,range)*(.893-.095*night);
    mist=mix(mist,1.,smoothstep(.82*farEnd,farEnd,range));
  }
  vec2 edge=min(P.xy-bounds.xy,bounds.zw-P.xy);
  float dissolve=1.-smoothstep(0.,min(1200.,max(84.,mpp*68.)),min(edge.x,edge.y));
  vec3 fog=farEnd>0.?skyColor(-v,horizon,sun,night):horizon;
  color=vec4(mix(surface.rgb,fog,max(mist*.5,dissolve)),surface.a);
}`;

/** The same city for full day or full night, without distant sky or replaced
 * pages, and without a mirror unless the view has one. Constants free the GPU from work that cannot matter, and
 * without that discard a phone can reject hidden surfaces early. */
export function specialized(night:0|1,mirror=false) {
  let code=fragment;
  for(const [from,to] of [
    ['uniform float night;',`const float night=${night}.;`],
    ...mirror?[]:[['uniform int soft;','const int soft=1;'],['uniform float reflectance;','const float reflectance=0.;']],
    ['uniform float farEnd;','const float farEnd=0.;'],
    ['if(replaced())discard;',''],
    ...night?[['uniform bool shadows;','const bool shadows=false;']]:[]
  ]) {
    if(code.split(from).length!==2)throw Error('Cannot specialize '+from);
    code=code.replace(from,to);
  }
  return code;
}

export const fullScreen = `#version 300 es
out vec2 st;
void main(){
  st=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
  gl_Position=vec4(st*2.-1.,0.,1.);
}`;

export const post = `#version 300 es
precision highp float;
precision highp sampler2D;
in vec2 st;
out vec4 color;
uniform sampler2D image;
uniform sampler2D zbuf;
uniform vec2 clip;
uniform vec2 pixel;
uniform float focal;
uniform float night;
uniform float radius;
uniform float orbit;
uniform float focus;
uniform float aperture;
uniform sampler2D halo;
uniform sampler2D aura;
uniform int taps;
uniform bool keepSurface;
${historyShader}
float at(vec2 p) {
  float d=texture(zbuf,p).r;
  return clip.x*clip.y / (clip.y-d*(clip.y-clip.x));
}
// Reconstruct a view-space normal from the closer pair of neighbours.
// A receding avenue should receive shadow from its buildings, never from
// its own sloping image in the depth buffer.
vec3 tangent(vec2 axis,float z,vec3 ray) {
  float a=at(st-pixel*axis),b=at(st+pixel*axis);
  return abs(a-z)<abs(b-z)? vec3(axis*a/focal,0.)+ray*(z-a) :
                            vec3(axis*b/focal,0.)+ray*(b-z);
}
${shoreShader}
vec3 shadeSurface(vec3 raw,float z,float blur,bool water){
  // Fade the bank into the unblurred colour before bokeh takes over.
  if(water&&blur<=.55)return mix(shore(raw,z),raw,smoothstep(.08,.55,blur));
  vec3 ray=vec3((st-.5)/pixel/focal,1.);
  vec3 n=normalize(cross(tangent(vec2(0,1),z,ray),tangent(vec2(1,0),z,ray)));
  float r=clamp(radius*focal/z,4.,64.);
  float world=r*z/focal;
  vec2 off=vec2(.924,.383);
  float occlusion=0.;
  vec3 bokeh=raw;
  float weight=1.;
  for(int i=0;i<24;i++) {
    if(i>=taps)break;
    off=mat2(-.73737,.67549,-.67549,-.73737)*off;
    float f=(float(i)+.5)/float(taps);
    vec2 shift=off*(1.3+r*f*f);
    float sampleZ=at(st+shift*pixel);
    vec3 delta=vec3(shift*sampleZ/focal,0.)+ray*(sampleZ-z);
    float d=max(length(delta),.0001);
    float hemisphere=max(0.,dot(n,delta)/d-.087);
    occlusion+=hemisphere*(1.-smoothstep(.18,1.63,d/world));
    if(blur>.55){
      vec2 b=st+off*pixel*(blur*sqrt(f));
      float w=smoothstep(.72,.98,at(b)/z);
      vec3 c=texture(image,b).rgb;
      w*=1.+1.8*smoothstep(.62,.975,max(c.r,c.g));
      bokeh+=c*w; weight+=w;
    }
  }
  raw=mix(raw,bokeh/weight,smoothstep(.55,1.9,blur));
  // Water uses the shoreline for contact. Applying ambient occlusion
  // only outside the focal plane would draw a line across a flat lake.
  if(water)return raw;
  float ao=min(.43,1.37*occlusion/float(taps))*(1.-smoothstep(orbit*1.42+41.,orbit*3.71+115.,z));
  raw*=1.-ao*vec3(1.,.916,.724)*(1.-night*.34);
  return raw;
}
void main(){
  vec4 texelColor=texture(image,st);
  vec3 raw=texelColor.rgb;
  float z=at(st);
  float blur=clamp(abs(1.-focus/z)*aperture,0.,46.);
  bool water=abs(texelColor.a-${waterMark})<.00195;
  raw=shadeSurface(raw,z,blur,water);
  if(night>.07) {
    vec3 bloom=texture(halo,st).rgb*.239+texture(aura,st).rgb*.471;
    float lum=max(raw.r,max(raw.g,raw.b));
    raw+=bloom*smoothstep(.07,.89,night)*(1.-smoothstep(.32,.957,lum)*.915)*(1.-raw*.5);
  }
  float vignette=dot(st-.5,st-.5);
  raw*=1.017-.115*vignette;
  color=vec4(refine(raw,z),keepSurface?texelColor.a:1.);
}`;

// Each light covers only its projected screen rectangle. Reconstructing the
// visible surface from resolved depth also lets beams reach nearby walls.
export const lightVS = `#version 300 es
precision highp float;
layout(location=5) in vec4 origin;
layout(location=6) in vec3 data;
uniform bool street;
uniform mat3 camera;
uniform vec3 eye;
uniform vec2 scale;
flat out vec3 centre;
flat out vec4 lamp;
void main(){
  vec3 source=origin.xyz;
  lamp=vec4(data,origin.w);
  if(street){
    source.z+=data.z+.14;
    lamp=vec4(1.,.669,.306,origin.z*1.97);
  }
  centre=camera*(source-eye);
  vec2 axis=vec2(float((gl_VertexID&1)*2-1),float((gl_VertexID&2)-1));
  float radius=abs(lamp.w);
  float z=max(.1,centre.z);
  vec2 size=radius*(1.+abs(centre.xy)/z)/max(.1,z-radius);
  vec2 corner=(centre.xy/z+axis*size)/scale;
  gl_Position=centre.z+radius<.1 ? vec4(3.,3.,0.,1.) : vec4(corner,0.,1.);
}`;
export const lightFS = `#version 300 es
precision highp float;
precision highp sampler2D;
flat in vec3 centre;
flat in vec4 lamp;
out vec4 color;
uniform sampler2D zbuf;
uniform vec2 clip;
uniform vec2 pixel;
uniform vec2 scale;
uniform float opacity;
uniform mat3 camera;
void main() {
  vec2 uv=gl_FragCoord.xy*pixel;
  float d=texture(zbuf,uv).r;
  float depth=clip.x*clip.y/(clip.y-d*(clip.y-clip.x));
  vec3 ray=vec3((2.*uv-1.)*scale,1.);
  vec3 delta=depth*ray-centre;
  float x=max(0.,1.-dot(delta,delta)/(lamp.w*lamp.w));
  float falloff=x*x*x*.235;
  // Dim the pool on upward-facing surfaces near the lamp base.
  // Lamp cores and vertical surfaces keep their existing intensity.
  vec3 normal=cross(dFdx(delta),dFdy(delta));
  float facing=abs(dot(normal,camera[2]))/max(length(normal),.000001);
  float nearBase=1.-smoothstep(.5,1.5,dot(delta,camera[2]));
  falloff*=mix(1.,.05,smoothstep(.65,.92,facing)*nearBase);
  if(lamp.w>0. && depth>centre.z-lamp.w*.07) {
    vec2 offset=(ray.xy*centre.z-centre.xy)/lamp.w;
    float r=dot(offset,offset);
    falloff+=.48/(1.+r*438.) + .55/(1.+r*5850.);
  }
  color=vec4(lamp.rgb*falloff*opacity,0.);
}`;
