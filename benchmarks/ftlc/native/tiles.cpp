#include <math.h>
#include <stdint.h>
namespace {
struct Camera {double planes[6][4],eye[3],forward[3],focal,x,y,mpp,limits[4];} v;
struct Node {int i,j,level,top,pad,first,end,crowded;};
struct Row {double level,i,j,priority,parent;};
constexpr int cap=65536;
constexpr int sizes[]={8192,2048,1024,512};
uint8_t ceilings[2*cap];
Node nodes[cap];
Row rows[16384];
int west,south,east,north,total,used;
bool heights,small;
// Precompute bounds once for all current and forecast cameras.
int build(int level,int i,int j){
 const int side=sizes[level]/512;
 if(i*side>=east||(i+1)*side<=west||j*side>=north||(j+1)*side<=south)return 0;
 if(total>=cap)return -1;
 Node& b=nodes[total++];
 b={i,j,level,0,0,total,total,0};
 if(level==3){
  int at=2*((j-south)*(east-west)+i-west);
  b.top=heights?ceilings[at]*4:780;b.pad=heights?ceilings[at+1]*8:90;
 }else{
  const int n=sizes[level]/sizes[level+1];
  for(int x=0;x<n;x++)for(int y=0;y<n;y++){
   int before=total;
   if(build(level+1,i*n+x,j*n+y)<0)return -1;
   if(before<total){
    auto child=nodes[before];
    if(child.top>b.top)b.top=child.top;
    if(child.pad>b.pad)b.pad=child.pad;
   }
  }
  b.end=total;
  if(level==1&&heights){
   int low=1024,seen=0,high=0;
   for(int k=b.first;k<b.end;k++)if(nodes[k].level==3){
    seen++;if(nodes[k].top<low)low=nodes[k].top;
   }
   if(seen<16)low=0;
   for(int k=b.first;k<b.end;k++)if(nodes[k].level==3&&nodes[k].top>=low+130)high++;
   b.crowded=high>=8;
  }
 }
 return 1;
}
bool visit(int index,int parent){
 auto b=nodes[index];
 int d=b.level;
 double size=sizes[d],r=size/2,x=(b.i+.5)*size,y=(b.j+.5)*size;
 for(auto& p:v.planes)
  if(p[0]*x+p[1]*y+p[3]+(r+b.pad)*(fabs(p[0])+fabs(p[1]))+fmax(p[2]*b.top,0)<0)return true;
 if(used>=16384)return false;
 int at=used++;
 double z=v.forward[0]*(x-v.eye[0])+v.forward[1]*(y-v.eye[1])-v.forward[2]*v.eye[2];
 double distance=fmax(v.mpp*(d==0?.87:d==1?.77:.68),(z-r*.65)/v.focal);
 if(d<3&&distance<(small&&b.crowded?1.3:v.limits[d])){
  for(int k=b.first;k<b.end;k=nodes[k].end)if(!visit(k,at))return false;
  if(used==at+1){--used;return true;}
 }
 rows[at]={double(d),double(b.i),double(b.j),hypot(v.x-x,v.y-y)/size,double(parent)};
 return true;
}
}
extern "C" Camera* camera(){return &v;}
extern "C" uint8_t* grid(){return ceilings;}
extern "C" Row* output(){return rows;}
extern "C" int load(int w,int s,int e,int n,int data){
 total=0;
 if(w< -100000||s< -100000||e>100000||n>100000||e<=w||n<=s||int64_t(e-w)*(n-s)>cap)return -1;
 west=w;south=s;east=e;north=n;heights=data;
 for(int i=int(floor(w/16.));i*16<e;i++)for(int j=int(floor(s/16.));j*16<n;j++)
  if(build(0,i,j)<0){total=0;return -1;}
 return total;
}
extern "C" int traverse(int mobile){
 used=0;small=mobile;
 for(int k=0;k<total;k=nodes[k].end)if(!visit(k,-1))return -1;
 return used;
}
