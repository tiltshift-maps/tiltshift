#include <math.h>
#include <stdint.h>
namespace {
constexpr int limit=16384, keyLimit=65536;
constexpr double rad=3.14159265358979323846/180.;
struct V {double x,y,z;};
struct Frame {
    double w,h,width,height,quality,compact,ground,night;
    double time,ambient,az,alt,revision,camera,city,pages;
    double mpp,focal,distance,nearClip,farClip,focus,aperture,resolution;
    double zoom,bearing,pitch,shot,lots,ready,duration,now;
    double land,visibility,scaleX,scaleY,offsetX,offsetY,hasAmbient,hasRevision;
    V eye,forward,right,up,target;
    double matrix[16];
};
static_assert(sizeof(Frame)==71*sizeof(double));
struct Result {
    V sun,sky;
    double shadow,samples,phase,detail,mirrorW,mirrorH,soft,taps,radius,focal,focus,aperture;
    double retention,save,reproject,active,late,reuse,shadowWidth,added;
    V pivot;
    double shadowMatrix[16],priorClip[16];
    double calls;
};
static_assert(sizeof(Result)==62*sizeof(double));
struct Item {double id,level,x,y,z,keys,ambient,fixed;};
struct Key {double t,x,y,z;};
struct Slot {float x,y,z;int32_t page;};
struct History {Frame f; int ids[limit],size; bool valid;};
Frame f;
Result out;
History cached,prior,shadow;
Item items[limit];
Key keys[keyLimit];
Slot slots[limit+1],oldSlots[limit+1];
int oldSize=-1;
int inserted[limit];
double progress=1,shadowStamp=-1e12,shadowCamera;
int oldPoseSize;
V oldPivot,oldSun,oldOffsets[limit];
double oldWidth;
bool oldFixed;
enum Step {Land=1,Upload,Shadow,Target,Mirror,Reflection,ReflectionLights,Main,Sky,Surface,Wires,End,Light,Bloom,Present};
int ops[24],length;
void emit(Step op){ops[length++]=op;}
double clamp(double x,double lo=0,double hi=1){return x<lo?lo:x>hi?hi:x;}
double rnd(double x){return floor(x+.5);}
bool equal(V a,V b){return a.x==b.x&&a.y==b.y&&a.z==b.z;}
bool same(const History& h,int n){
    if(!h.valid||n!=h.size)return false;
    for(int i=0;i<n;i++)if(h.ids[i]!=items[i].id)return false;
    return true;
}
void remember(History& h,int n){
    h.f=f;h.valid=true;h.size=n;
    for(int i=0;i<n;i++)h.ids[i]=int(items[i].id);
}
bool reuse(int n){
    auto& p=cached.f;
    return !f.land&&p.camera==f.camera&&p.revision==f.revision&&p.hasRevision==f.hasRevision&&
        p.w==f.w&&p.h==f.h&&p.night==f.night&&p.time==f.time&&p.ambient==f.ambient&&
        p.hasAmbient==f.hasAmbient&&p.az==f.az&&p.alt==f.alt&&p.pages==f.pages&&same(cached,n);
}
void fade(int n){
    out.save=out.reproject=out.retention=0;
    if(!f.duration||f.shot||!n){prior.valid=false;progress=1;out.active=0;return;}
    const Frame& p=prior.f;
    bool reset=!prior.valid||p.city!=f.city||p.w!=f.w||p.h!=f.h||fabs(p.zoom-f.zoom)>.35||
        fabs(p.night-f.night)>.001||hypot(p.eye.x-f.eye.x,p.eye.y-f.eye.y)>f.distance*.38||
        (f.lots&&(p.bearing!=f.bearing||p.pitch!=f.pitch));
    bool changed=p.ground!=f.ground||!same(prior,n);
    if(reset)progress=1;
    else if(changed)progress=progress<1?fmin(.34,progress):0;
    if(progress<1&&prior.valid&&f.ready){
        double next=fmin(1,progress+clamp(f.now-p.now,1,changed?16.67:36)/f.duration);
        out.retention=next>=1?0:(.5+.5*cos(next*3.141592653589793))/(.5+.5*cos(progress*3.141592653589793));
        progress=next;out.reproject=1;
        double from[16]={};
        for(int i=0;i<3;i++){
            double r=1/(i==0?f.scaleX:i==1?f.scaleY:1);
            auto at=[i](V v){return i==0?v.x:i==1?v.y:v.z;};
            from[i]=at(f.right)*r*f.width/f.focal;
            from[i+4]=at(f.up)*r*f.height/f.focal;
            from[i+8]=at(f.forward)*r-from[i]*f.offsetX/f.width+from[i+4]*f.offsetY/f.height;
            from[i+12]=at(f.target)+(at(f.eye)-at(f.target))*r;
        }
        from[15]=1;
        for(int i=0;i<16;i++){
            double v=0;
            for(int k=0;k<4;k++)v+=p.matrix[4*k+(i&3)]*from[(i&12)+k];
            out.priorClip[i]=v;
        }
    }
    out.active=progress<1;out.save=1;remember(prior,n);
}
bool motion(int n,int count){
    bool changed=oldSize!=n;
    int cursor=0;
    slots[0]={0,0,0,-1};
    for(int j=0;j<n;j++){
        auto& m=items[j];int k=int(m.keys);
        if(k<0||k==1||k>count-cursor)return false;
        if(k){
            const Key* list=keys+cursor;
            double t=m.ambient&&f.hasAmbient?(list[k-1].t>0?fmod(f.ambient,list[k-1].t):0):f.time;
            int i=1;
            while(i<k-1&&list[i].t<t)i++;
            auto a=list[i-1],b=list[i];double u=clamp((t-a.t)/(b.t-a.t));
            m.x=a.x+(b.x-a.x)*u;m.y=a.y+(b.y-a.y)*u;m.z=a.z+(b.z-a.z)*u;
        }
        cursor+=k;
        Slot s={float(m.x),float(m.y),float(m.z),int(m.level)};
        const auto& old=oldSlots[j+1];
        changed|=s.x!=old.x||s.y!=old.y||s.z!=old.z||s.page!=old.page;
        slots[j+1]=oldSlots[j+1]=s;
    }
    oldSize=n;
    if(changed)emit(Upload);
    return cursor==count;
}
void shadows(int n){
    double w=fmax(256,exp2(ceil(log2(f.mpp*fmax(f.width,f.height)*1.74)*2)/2)),grid=w/8;
    V p={rnd(f.target.x/grid)*grid,rnd(f.target.y/grid)*grid,rnd(f.target.z/grid)*grid};
    bool fixed=true,place=shadow.valid&&w==oldWidth&&equal(p,oldPivot)&&equal(out.sun,oldSun)&&
        ((f.mpp>.55)==(shadow.f.mpp>.55));
    // The reference pose includes animated batches only, in draw order.
    int pose=0;
    for(int i=0;i<n;i++){
        auto& b=items[i];fixed&=bool(b.fixed);
        if(b.keys&&!equal(oldOffsets[pose++],{b.x,b.y,b.z}))place=false;
    }
    place &= pose==oldPoseSize;
    bool moving=f.camera!=shadowCamera;shadowCamera=f.camera;
    if(place&&same(shadow,n))return;
    if(place&&moving&&f.now-shadowStamp<100){out.late=1;return;}
    out.added=0;
    if(fixed&&oldFixed&&place&&f.camera==shadow.f.camera&&shadow.size&&n>shadow.size){
        int j=0,k=0;
        for(int i=0;i<n;i++){
            if(j<shadow.size&&items[i].id==shadow.ids[j])j++;
            else inserted[k++]=i;
        }
        if(j==shadow.size)out.added=k;
    }
    const auto s=out.sun;
    const double l=hypot(s.x,s.y);
    V r={-s.y/l,s.x/l,0},u={-s.x*s.z/l,-s.y*s.z/l,l};
    for(int j=0;j<3;j++){
        V v=j==0?r:j==1?u:s;
        for(int i=0;i<4;i++){
            double a=i==0?v.x:i==1?v.y:i==2?v.z:-(p.x*v.x+p.y*v.y+p.z*v.z);
            float val=float(j==2?a*(-1.55/fmax(w,1200)):a*2/w);
            out.shadowMatrix[i*4+j]=i==3&&j<2?rnd(val*f.resolution*.5)*2/f.resolution:val;
        }
    }
    out.shadowMatrix[15]=1;out.shadowWidth=w;out.pivot=p;
    oldWidth=w;oldPivot=p;oldSun=s;shadowStamp=f.now;oldFixed=fixed;
    oldPoseSize=0;
    for(int i=0;i<n;i++)if(items[i].keys)oldOffsets[oldPoseSize++]={items[i].x,items[i].y,items[i].z};
    remember(shadow,n);emit(Shadow);
}
}
extern "C" Frame* frame(){return &f;}
extern "C" Result* result(){return &out;}
extern "C" Item* itemsPtr(){return items;}
extern "C" Key* motionKeys(){return keys;}
extern "C" int* operations(){return ops;}
extern "C" int* additions(){return inserted;}
extern "C" Slot* placement(){return slots;}
extern "C" int render(int n,int count){
    if(n<0||n>limit||count<0||count>keyLimit)return -1;
    out.calls++;length=0;
    f.alt=clamp(f.alt,9,89);
    double az=f.az*rad,alt=f.alt*rad;
    out.taps=f.quality==2?24:f.quality==0?6:12;
    out.radius=clamp(f.mpp*24,2.1,27);
    out.focal=f.focal*f.h/f.height;
    out.focus=f.distance*f.focus;
    out.aperture=f.aperture*f.h/1080;
    out.reuse=reuse(n);
    if(!out.reuse){
        if(f.land)emit(Land);
        if(!motion(n,count))return -1;
        out.sun={sin(az)*cos(alt),cos(az)*cos(alt),sin(alt)};
        out.shadow=!f.ground&&f.mpp<5&&f.night<1;
        out.late=0;
        if(out.shadow)shadows(n);
        out.samples=f.quality==0||f.w*f.h>5000000?1:4;
        double t=clamp((out.sun.z-.22)/.47),a=f.night;
        double low=(1-t*t*(3-2*t))*(1-a),dusk=a*(1-a)*4;
        out.sky={.909-.828*a+.211*dusk+.11*low,.947-.82*a+.088*dusk-.078*low,.99-.754*a+.055*dusk-.187*low};
        out.detail=clamp(1.4-f.mpp*.94);
        out.phase=a==0?1:a==1&&!out.shadow?2:0;
        out.soft=f.quality==2?2:1;
        emit(Target);
        if(!f.ground&&!f.compact&&f.mpp<(f.quality==2?3.15:1.78)){
            double scale=fmin(f.quality==2?.8:.5,2048/fmax(f.w,f.h));
            out.mirrorW=fmax(1,rnd(f.w*scale));out.mirrorH=fmax(1,rnd(f.h*scale));
            emit(Mirror);emit(Reflection);
            if(a>.015)emit(ReflectionLights);
        }
        emit(Main);
        if(f.shot&&f.forward.z+fabs(f.up.z)*.5*f.height/f.focal>-.02)emit(Sky);
        emit(Surface);emit(Wires);emit(End);
        if(a>.015)emit(Light);
        if(a>.07)emit(Bloom);
        if(!f.ground&&!out.late)remember(cached,n);
        else cached.valid=false;
    }
    fade(n);emit(Present);
    return length;
}
namespace {
struct WallInput {double ax,ay,bx,by,height,ground,lo,hi,limited;};
struct Water {double x,y,z,area,model;};
struct MirrorResult {double index,x,y,z,strength;};
WallInput walls[4096];
Water pools[8192];
MirrorResult selected;
struct Level {double z,score;int generation;};
Level levels[8192];
double area,best,level,lastZ,lastScore;
int generation;
double depth(double x,double y,double z){
    return f.forward.x*(x-f.eye.x)+f.forward.y*(y-f.eye.y)+f.forward.z*(z-f.eye.z);
}
double planes[24];
int bucket(double z){
    int i=int(fabs(z)*10+.5)&8191;
    for(int j=0;j<8192;j++){
        if(levels[i].generation!=generation||levels[i].z==z)return i;
        i=(i+1)&8191;
    }
    return -1;
}
bool settle(){
    int at=bucket(lastZ);
    if(at<0)return false;
    levels[at]={lastZ,lastScore,generation};
    if(lastScore>best){best=lastScore;level=lastZ;}
    return true;
}
}
extern "C" WallInput* facades(){return walls;}
extern "C" Water* water(){return pools;}
extern "C" MirrorResult* mirror(){return &selected;}
extern "C" double* clipping(){return planes;}
extern "C" int chooseWall(int n){
    if(n<0||n>4096)return -2;
    selected={-1,0,0,0,0};
    for(int i=0;i<n;i++){
        auto b=walls[i];
        double w=hypot(b.bx-b.ax,b.by-b.ay);
        if(w<=0)continue;
        double x=(b.by-b.ay)/w,y=(b.ax-b.bx)/w,d=-b.ax*x-b.ay*y;
        double distance=f.eye.x*x+f.eye.y*y+d;
        if(distance<1)continue;
        double mx=(b.ax+b.bx)*.5,my=(b.ay+b.by)*.5;
        double ob=distance/fmax(1,hypot(f.eye.x-mx,f.eye.y-my));
        double centre=b.height*.42;
        if(b.limited){
            bool hidden=false;
            for(int j=0;j<24;j+=4){
                auto p=planes+j;
                if(fmax(p[0]*b.ax+p[1]*b.ay,p[0]*b.bx+p[1]*b.by)+p[2]*(b.ground+(p[2]>0?b.hi:b.lo))+p[3]<0){hidden=true;break;}
            }
            if(hidden)continue;
            centre=b.ground+(b.lo+b.hi)*.5;
        }
        double size=w*ob*f.focal/fmax(1,depth(mx,my,centre));
        double power=clamp((size-35)/110)*clamp((ob-.1)*5)*clamp((1.7-f.mpp)*2);
        if(power>=.02&&power>selected.strength)selected={double(i),x,y,d,power};
    }
    generation++;
    if(generation==2147483647){for(auto& l:levels)l.generation=0;generation=1;}
    area=best=level=lastZ=lastScore=0;
    return int(selected.index);
}
extern "C" int vote(int n,int final){
    if(n<0||n>8192)return -1;
    for(int i=0;i<n;i++){
        auto p=pools[i];
        double d=depth(p.x,p.y,p.z);
        if(d<=f.nearClip)continue;
        double scale=f.focal/d,size=p.area*scale*scale*fmin(1,fabs(f.eye.z-p.z)/d);
        area+=size;
        double z=p.model?rnd(p.z*10)*.1:rnd(p.z*2)*.5;
        if(z!=lastZ){
            if(!settle())return -1;
            int at=bucket(z);if(at<0)return -1;
            lastScore=levels[at].generation==generation?levels[at].score:0;lastZ=z;
        }
        lastScore+=size*(p.model?3:1);
    }
    if(!final)return 0;
    if(!settle())return -1;
    double power=clamp((area/(f.width*f.height)-.003)*45)*clamp(((f.quality==2?3.15:1.78)-f.mpp)*1.4)*clamp((f.pitch-12)/18);
    selected={-1,0,0,level,power};
    return power>=.025;
}
namespace {
uint32_t counts[8],bases[16],order[16];
constexpr int kinds[]={0,1,2,3,4,5,6,7,0,1,2,0,0,0};
constexpr int lods[]={0,0,0,0,0,0,0,0,1,1,1,2,3,4};
constexpr int sorted[]={0,2,8,10,11,12,13,1,9,3,4,5,6,7};
}
extern "C" uint32_t* totals(){return counts;}
extern "C" uint32_t* starts(){return bases;}
extern "C" uint32_t* commands(){return order;}
extern "C" unsigned reserve(int sun){
    unsigned base=0,k=0,mask=0;
    for(int i=0;i<14;i++){
        bases[i]=base;
        int kind=kinds[i],lod=lods[i];
        bool used=sun?((lod==0&&kind!=7)||i==10||i==12):lod!=3;
        unsigned n=counts[kind]+((i==12||i==13)?counts[1]:0);
        if(used&&n){base+=n;mask|=1u<<i;}
    }
    for(int i:sorted)if((mask&(1u<<i))&&kinds[i]!=7)order[++k]=i;
    order[0]=k;order[15]=mask;
    return base;
}
