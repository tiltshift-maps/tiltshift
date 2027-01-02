// One worker-local batch. All offsets are in doubles. Coordinates and IDs
// retain JS precision, heights are the original packed decimetres.
#include <math.h>
#include <stdint.h>
extern "C" __attribute__((import_module("host"),import_name("masked")))
int masked(int field,double x,double y);
namespace {
constexpr int capacity=8*1024*1024;
double arena[capacity];
struct Box {double w,s,e,n;};
struct Roof {
    Box box;
    double id,height,base,clipped;
    Box clip;
    double first,rings,hidden,detail,result;
};
struct Field {
    Box box;
    double x,y,step,width,height,dx,dy,dz,landmark,values,mask;
};
static_assert(sizeof(Roof)==17*sizeof(double));
static_assert(sizeof(Field)==15*sizeof(double));
bool intersects(const Box& a,const Box& b){
    return a.e>b.w && a.w<b.e && a.n>b.s && a.s<b.n;
}
bool inside(const Roof& p,double x,double y){
    const double* r=arena+int(p.first);
    for(int k=0;k<p.rings;k++){
        const int n=int(*r++);
        bool in=false;
        for(int i=0,j=n-1;i<n;j=i++){
            const double yi=r[i*2+1],yj=r[j*2+1];
            if((yi>y)!=(yj>y) && x<(r[j*2]-r[i*2])*(y-yi)/(yj-yi)+r[i*2])in=!in;
        }
        if(in!=(k==0))return false;
        r+=2*n;
    }
    return p.rings>0;
}
double area(const Roof& p){
    const double* r=arena+int(p.first);
    double total=0;
    for(int k=0;k<p.rings;k++){
        int n=int(*r++);
        double a=0;
        for(int i=0,j=n-1;i<n;j=i++)a+=r[2*j]*r[2*i+1]-r[2*j+1]*r[2*i];
        total+=k?-fabs(a):fabs(a);
        r+=2*n;
    }
    return total;
}
double sample(double a,double b,int i){return a+(i+.5)*(b-a)/8;}
bool repeated(const Roof& p,const Roof* begin,const Roof* end,double threshold){
    if(!p.clipped || !p.rings)return false;
    for(auto q=begin;q<end;q++){
        if(q->hidden!=1||!q->clipped||q->height!=p.height||q->base!=p.base||!intersects(p.box,q->box))continue;
        const Box& a=p.clip; const Box& b=q->clip;
        if(a.w==b.w&&a.s==b.s&&a.e==b.e&&a.n==b.n)continue;
        int count=0,shared=0;
        for(int i=0;i<8;i++)for(int j=0;j<8;j++){
            double x=sample(p.box.w,p.box.e,i),y=sample(p.box.s,p.box.n,j);
            if(inside(p,x,y)){count++;if(inside(*q,x,y))shared++;}
        }
        if(!count||double(shared)/count<threshold)continue;
        double size=area(p);
        if(size>0&&(1-double(shared)/count)*size<threshold*area(*q))return true;
    }
    return false;
}
void classify(Roof& p,const Field* fields,int nf,double threshold){
    p.hidden=p.detail=0;
    if(!p.rings)return;
    const auto& b=p.box;
    int count=0,hits=0;
    bool tower=p.height<80,near=false;
    // Generate the interior samples once, then test only intersecting fields.
    double xs[64],ys[64];
    uint64_t seen=0;
    for(int f=0;f<nf;f++){
        const Field& a=fields[f];
        if(!intersects(a.box,b))continue;
        if(!near){
            near=true;
            for(int i=0;i<8;i++)for(int j=0;j<8;j++){
                double x=sample(b.w,b.e,i),y=sample(b.s,b.n,j);
                if(inside(p,x,y)){xs[count]=x;ys[count++]=y;}
            }
        }
        const auto values=reinterpret_cast<const uint16_t*>(arena+int(a.values));
        for(int i=0;i<count;i++){
            uint64_t bit=uint64_t(1)<<i;
            if(tower&&(seen&bit))continue;
            double x=xs[i]-a.dx,y=ys[i]-a.dy;
            int u=int(floor((x-a.x)/a.step)),v=int(floor((y-a.y)/a.step));
            if(u<0||v<0||u>=a.width||v>=a.height)continue;
            double h=values[u+v*int(a.width)]*.1;
            if(h<=(1-a.dz)+1 || (a.mask&&masked(f,x,y)))continue;
            if(!(seen&bit)){hits++;seen|=bit;}
            if(a.landmark||h>(p.height/1.5-1-a.dz)+1)tower=true;
            if(tower&&double(hits)/count>=threshold){p.hidden=1;return;}
        }
    }
    p.detail=near&&p.clipped&&p.height>=30&&p.base>=0&&p.height-p.base>=3;
}
}
extern "C" double* buffer(){return arena;}
extern "C" int size(){return capacity;}
extern "C" void match(int nr,int fieldOffset,int nf,int dirtyOffset,int nd,int lotsOffset,int nl,int survey,double threshold){
    auto roofs=reinterpret_cast<Roof*>(arena);
    auto fields=reinterpret_cast<Field*>(arena+fieldOffset);
    auto dirty=reinterpret_cast<Box*>(arena+dirtyOffset);
    auto lots=arena+lotsOffset;
    for(int i=0;i<nr;){
        int end=i+1;
        while(end<nr&&roofs[end].id==roofs[i].id)end++;
        bool any=false,uncovered=false;
        for(int j=i;j<end;j++){
            auto& p=roofs[j];
            p.result=0;
            if(survey&&p.rings&&(p.box.w==p.box.e||p.box.s==p.box.n||(p.clipped&&!intersects(p.box,p.clip))))continue;
            bool check=p.hidden<0;
            for(int k=0;k<nd&&!check;k++)check=intersects(p.box,dirty[k]);
            if(check)classify(p,fields,nf,threshold);
            if(p.hidden==1){any=true;continue;}
            uncovered=true;
            if(!p.detail)continue;
            p.result=2;
            for(int k=0;k<nl;k++){
                const auto& q=roofs[int(lots[k])];
                if(p.id==q.id||(p.height==q.height&&intersects(p.box,q.box))){p.result=0;break;}
            }
        }
        if(any&&uncovered)for(int j=i;j<end;j++){
            if(roofs[j].hidden==0&&!repeated(roofs[j],roofs+i,roofs+end,threshold)){any=false;break;}
        }
        if(any)for(int j=i;j<end;j++)roofs[j].result=j==i?1:0;
        i=end;
    }
}
