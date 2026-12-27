namespace {
constexpr int maxBatches=8192, maxClusters=65536, maxPlanes=8;
constexpr int maxDraws=maxBatches*3+maxClusters+1;
struct Plane {double x,y,z,d;};
struct Cluster {float start,count,x0,y0,z0,x1,y1,z1;};
struct Batch {int count,ground,panes,clusters,key;};
struct Draw {int slot,start,count,key;};
static_assert(sizeof(Cluster)==32 && sizeof(Batch)==20 && sizeof(Draw)==16);
Batch batches[maxBatches];
Plane planes[maxPlanes];
Cluster clusters[maxClusters];
Draw commands[maxDraws];
int length,split;
bool visible(const Cluster& b,int count){
    for(int i=0;i<count;i++){
        const auto& p=planes[i];
        if(p.x*(p.x<0?b.x0:b.x1)+p.y*(p.y<0?b.y0:b.y1)+p.z*(p.z<0?b.z0:b.z1)+p.d<-.01)return false;
    }
    return true;
}
void emit(int slot,int start,int count,int key){
    commands[length++]={slot,start,count,key};
}
void select(int slot,const Batch& b,int offset,int nPlanes,int join){
    if(b.ground>=0||!b.count)return;
    if(b.clusters<0){emit(slot,0,b.count,b.key);return;}
    const int first=length;
    int end=0;
    for(int j=0;j<b.clusters;j++){
        const auto& c=clusters[offset+j];
        if(!visible(c,nPlanes))continue;
        int start=int(c.start),size=int(c.count);
        if(length>first&&start-end<=join)commands[length-1].count+=start-end+size;
        else emit(slot,start,size,b.key);
        end=start+size;
    }
}
}
extern "C" Batch* metadata(){return batches;}
extern "C" Plane* frustum(){return planes;}
extern "C" Cluster* bounds(){return clusters;}
extern "C" Draw* output(){return commands;}

// Five shape IDs, plus holes and paging bits. The high bits distinguish
// ordinary, flat and translucent material passes. Slot zero is the base plane.
extern "C" int plan(int n,int nPlanes,int nClusters,int ground,int shadow,int join){
    if(n<0||n>maxBatches||nPlanes<0||nPlanes>maxPlanes||nClusters<0||nClusters>maxClusters)return -1;
    length=0;
    if(ground&&!shadow){
        emit(0,0,6,32);
        for(int i=0;i<n;i++){
            const auto& b=batches[i];
            if(!b.count||b.ground<0)continue;
            emit(i+1,0,b.ground,b.key|48);
            emit(i+1,b.ground,b.count-b.ground,b.key|16);
        }
    }
    int cursor=0;
    for(int i=0;i<n;i++){
        const auto& b=batches[i];
        if(b.clusters>nClusters-cursor)return -1;
        select(i+1,b,cursor,nPlanes,join);
        if(b.clusters>0)cursor+=b.clusters;
    }
    if(cursor!=nClusters)return -1;
    split=length;
    if(!shadow)for(int i=0;i<n;i++){
        const auto& b=batches[i];
        if(b.panes)emit(i+1,b.count,b.panes,64|(b.key&7));
    }
    return length;
}
extern "C" int* boundary(){return &split;}
