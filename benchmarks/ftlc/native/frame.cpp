#include <math.h>
namespace {
constexpr int limit=16384;
struct V {double x,y,z;};
struct Plane {V n;double d;};
struct View {Plane clip[6]; V eye,forward; double focal,zoom,nearPlane,x,y,mpp;};
struct Model {double x,y,top,radius,extent,train,z,height,detail;};
struct Rank {double pixels,far,priority;};
static_assert(sizeof(Model)==9*sizeof(double)&&sizeof(View)==36*sizeof(double)&&sizeof(Rank)==3*sizeof(double));
View view;
Model models[limit];
Rank ranks[limit];
int selected[limit];
double hi(double a,double b){return a>b?a:b;}
double depth(const Model& m,double z){
    return view.forward.x*(m.x-view.eye.x)+view.forward.y*(m.y-view.eye.y)+view.forward.z*(z-view.eye.z);
}
bool inside(const Model& m){
    if(m.train&&view.zoom<15.5)return false;
    for(const Plane& p:view.clip){
        if(p.n.x*m.x+p.n.y*m.y+p.d+m.radius*(fabs(p.n.x)+fabs(p.n.y))+hi(p.n.z*m.top,0)<0)return false;
    }
    return m.extent/hi(.001,depth(m,m.top*.55)/view.focal)>.7;
}
Rank rankModel(const Model& m,bool small){
    const double pp=hi(m.radius,m.height*.245)*view.focal/hi(view.nearPlane,depth(m,m.z+m.height*.43));
    const double distance=hypot(m.x-view.x,m.y-view.y);
    const bool later=small&&distance>=hi(m.radius,140);
    const double d=distance/hi(hi(m.radius,150),view.mpp*420);
    const double priority=(d<1.8&&pp>35?-4:pp>33?.9:4.5)+d*.24-fmin(2,pp/220);
    return {pp,pp<m.detail*(later?2:1)?1.:0.,priority};
}
}
extern "C" Model* catalog(){return models;}
extern "C" View* camera(){return &view;}
extern "C" int* indices(){return selected;}
extern "C" Rank* scores(){return ranks;}
extern "C" int capacity(){return limit;}
extern "C" int visible(int count,int rank,int small){
    if(count<0||count>limit)return -1;
    int n=0;
    for(int i=0;i<count;++i){
        if(!inside(models[i]))continue;
        selected[n]=i;
        if(rank)ranks[n]=rankModel(models[i],small);
        ++n;
    }
    return n;
}

// Sort only integer handles, never JS jobs. Preserve insertion order for
// equal priorities, including signed zero. Non-finite priorities fall back.
namespace {
double costs[limit];
int order[limit],tmp[limit];
}
extern "C" double* priorities(){return costs;}
extern "C" int* schedule(int n){
    if(n<0||n>limit)return nullptr;
    for(int i=0;i<n;i++){
        if(!isfinite(costs[i]))return nullptr;
        order[i]=i;
    }
    int *a=order,*b=tmp;
    for(int span=1;span<n;span*=2){
        for(int i=0;i<n;i+=2*span){
            int l=i,r=i+span,mid=r<n?r:n,end=r+span<n?r+span:n;
            for(int j=i;j<end;j++){
                bool left=r>=end||(l<mid&&costs[a[l]]<=costs[a[r]]);
                b[j]=left?a[l++]:a[r++];
            }
        }
        auto swap=a;a=b;b=swap;
    }
    return a;
}
