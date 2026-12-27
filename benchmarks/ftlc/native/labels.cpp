#include <math.h>
namespace {
constexpr int cap=256;
constexpr double pi=3.14159265358979323846;
struct View {double width,height,near,distance,focal,zoom,framed,eye[3],forward[3],right[3],up[3],matrix[16];} v;
struct Point {double x,y;};
struct Anchor {
 double x,y,z,role,rank,leader,dot,pinned,height,stop,kind,featured,importance,weight,alternate,colors;
 double incumbent,previous,advance,tx,ty,tz;
} a[cap];
struct Result {
 double pin,y,depth,zoom,size,repeat,strength,angle,x,w,h,c,s,opacity,score,leader;
} out[cap];
struct Box {double x,y,w,h,c,s;} areas[128];
int ids[cap];
double clamp(double x,double l,double h){return fmin(h,fmax(l,x));}
double ramp(double l,double h,double x){double t=clamp((x-l)/(h-l),0,1);return t*t*(3-2*t);}
double mix(double l,double h,double t){return l+(h-l)*t;}
double dot(const double* d,double x,double y,double z){return d[0]*x+d[1]*y+d[2]*z;}
Point project(double x,double y,double z,double& depth){
 const auto m=v.matrix;
 double i=x-v.eye[0],j=y-v.eye[1],k=z-v.eye[2];
 depth=dot(v.forward,i,j,k);
 double w=v.framed?m[3]*x+m[7]*y+m[11]*z+m[15]:depth;
 if(!(w>=v.near))return {NAN,NAN};
 if(v.framed)return {v.width*(1+(m[0]*x+m[4]*y+m[8]*z+m[12])/w)/2,
                     v.height*(1-(m[1]*x+m[5]*y+m[9]*z+m[13])/w)/2};
 return {v.width/2+dot(v.right,i,j,k)*v.focal/w,v.height/2-dot(v.up,i,j,k)*v.focal/w};
}
double priority(const Anchor& b,double z){
 if(b.stop)return 218;
 switch(int(b.kind)){
 case 0:return 94+(b.rank-50)*.4;
 case 1:return 125+(b.rank-150)*.65;
 case 2:return 115+clamp((b.rank-90)*1.9,0,94);
 case 3:return 205+fmin(b.rank,200)*.1-54*ramp(12.7,14,z);
 case 4:return 178+54*ramp(12.7,14,z);
 case 6:return 162;
 default:return b.importance+(b.featured?90+64*ramp(12.7,14,z):70+40*ramp(15,17,z));
 }
}
double gap(const Result& p,double y,const Box& b){
 double x=b.x-p.x; y=b.y-y;
 double c=fabs(p.c*b.c+p.s*b.s),s=fabs(p.c*b.s-p.s*b.c);
 return fmax(fmax(fabs(x*p.c+y*p.s)-p.w-c*b.w-s*b.h,fabs(y*p.c-x*p.s)-p.h-s*b.w-c*b.h),
             fmax(fabs(x*b.c+y*b.s)-b.w-c*p.w-s*p.h,fabs(y*b.c-x*b.s)-b.h-s*p.w-c*p.h));
}
}
extern "C" View* view(){return &v;}
extern "C" Anchor* anchors(){return a;}
extern "C" Result* results(){return out;}
extern "C" int* visible(){return ids;}
extern "C" Box* obstacles(){return areas;}
// Reject before the browser needs a string key, font metrics or a second terrain sample.
extern "C" int projectLabels(int n){
 if(n<0||n>cap)return -1;
 int count=0;
 for(int i=0;i<n;i++){
  auto& b=a[i];auto& p=out[i];
  auto q=project(b.x,b.y,b.z,p.depth);
  p.pin=q.x;p.x=q.x+b.leader;p.y=q.y-(b.dot?31:0);
  if(!isfinite(p.x)||p.x<0||p.x>v.width||q.y<0||q.y>v.height+25||
    (!b.pinned&&p.depth>1.4*v.distance))continue;
  double d=fmax(v.near,p.depth),z=p.zoom=v.zoom+log2(clamp(v.distance/d,.28,1.6)),r=b.rank;
  p.repeat=INFINITY;
  if(b.role==0){
   double t=r>=178?12.68:r>=150?13.36:15.61;
   p.size=mix(r>=150?11.5:11,r>=150?17.4:16.5,ramp(13.8,20.2,z));
   p.repeat=mix(485,320,ramp(14,18,z));
   p.strength=ramp(t,t+1.02,z)*(1-ramp(1.04,1.34,p.depth/v.distance));
  }else if(b.role==1){
   double t=r>=120?11.25:r>=100?12.75:r>=90?13.95:15.1;
   p.size=mix(r>=120?14:12,16,ramp(13,18,z));p.strength=ramp(t,t+1.05,z);
  }else if(b.role==2){
   double t=r<100?12.35:r<150?11.8:10.25;
   p.size=mix(11,14,ramp(11,15,z));p.strength=(1-ramp(14.25,15.35,z))*ramp(t,t+1,z);
  }else{
   p.size=mix(12,16.2,ramp(12,19.5,z))*(b.stop?.92:1);
   if(b.stop)p.repeat=150;
   double t=b.stop?15.8:b.kind==4?11.95:(b.kind==2||b.kind==6)?(b.featured?12.15:13):(b.featured?11.6:15.35);
   t-=1.6*ramp(60,170,b.height*v.focal/d*fabs(v.up[2]));
   p.strength=b.pinned?1:ramp(t,t+(b.stop?.4:1.2),z)*(1-ramp(1.2,2.34,p.depth/v.distance));
  }
  if(p.strength>=.2)ids[count++]=i;
 }
 return count;
}
extern "C" int placeLabels(int n,int boxes){
 if(n<0||n>cap||boxes<0||boxes>128)return -1;
 int count=0;
 for(int j=0;j<n;j++){
  int i=ids[j];if(i<0||i>=cap)return -1;
  auto& b=a[i];auto& p=out[i];
  if(p.strength<(b.incumbent?.2:.3))continue;
  bool road=b.role==0;
  double angle=0;
  if(road){
   double d;auto q=project(b.tx,b.ty,b.tz,d);
   if(!isfinite(q.x))continue;
   angle=atan2(q.y-p.y,q.x-p.x);
   if(angle>pi/2)angle-=pi;
   if(angle< -pi/2)angle+=pi;
   if(fabs(angle)>pi*.448&&((isnan(b.previous)||fabs(b.previous)<1)?angle>0:b.previous*angle<0))
      angle+=angle>0?-pi:pi;
  }
  p.angle=angle;p.s=sin(angle);p.c=cos(angle);
  double w=b.advance*p.size/32,h=p.size*.57,px=fabs(w*p.c)+fabs(h*p.s),py=fabs(w*p.s)+fabs(h*p.c);
  p.leader=b.leader;
  if(b.height&&p.pin>=6&&p.pin<=v.width-6&&2*(px+18)<v.width){
   double x=clamp(p.x,px+18,v.width-px-18);
   if(x!=p.x&&fabs(x-p.pin)<=55){p.x=x;p.leader=x-p.pin;}
  }
  double edge=fmin(fmin(p.x-px,v.width-p.x-px),fmin(p.y-py,v.height-p.y-(b.dot?36:py)));
  p.opacity=ramp(2,22,edge);
  if(p.opacity<.006)continue;
  p.w=fmax(w+(road?13:9),fmax(8.4*b.colors/2+5,fabs(p.leader)+6));
  p.h=b.dot?25:h+(road?11:8);
  double room=15;
  for(int k=0;k<boxes&&room>0;k++)room=fmin(room,gap(p,p.y+(b.dot?12:0),areas[k]));
  p.opacity*=ramp(0,15,room);
  if(p.opacity<.006)continue;
  double base=b.pinned?0:priority(b,p.zoom)*clamp(b.weight,0,2);
  p.score=base-hypot(p.x/v.width-.5,p.y/v.height-.5)*56+p.opacity*p.strength*40+
    (b.incumbent?36*ramp(0,.6,p.opacity):0)-(b.alternate?12:0);
  p.y+=b.dot?12:0;
  ids[count++]=i;
 }
 return count;
}

// Track retained names directly in projection output. Avoid expanding
// rejected anchors to JS objects and then packing their bounds back to WASM.
namespace {
int names[cap];
bool conflict(int i,int j){
    auto& p=out[i];auto& q=out[j];
    double dx=q.x-p.x,dy=q.y-p.y,r=p.w+p.h+q.w+q.h;
    if(fabs(dx)<=r&&fabs(dy)<=r&&gap(p,p.y,{q.x,q.y,q.w,q.h,q.c,q.s})<0)return true;
    return names[i]==names[j]&&hypot(dx,dy)<fmax(p.repeat,q.repeat);
}
}
extern "C" int* nameIds(){return names;}
extern "C" int trackLabels(int n,int boxes){
    int count=placeLabels(n,boxes);
    if(count<0)return count;
    int used=0;
    for(int j=0;j<count;j++){
        int i=ids[j],k=0;
        while(k<used&&!conflict(i,ids[k]))k++;
        if(k==used)ids[used++]=i;
    }
    return used;
}
