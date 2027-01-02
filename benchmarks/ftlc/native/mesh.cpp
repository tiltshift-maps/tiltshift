#include <stdint.h>
namespace {
constexpr int capacity=262144;
struct Vertex {uint32_t lane[8];};
Vertex src[capacity];
uint32_t remap[capacity],recent[1024];
int count,flags;
}
extern "C" Vertex* vertices(){return src;}
extern "C" uint32_t* mapping(){return remap;}
extern "C" int material(){return flags;}
// Match shareCorners' single-candidate table. Keep every attribute bit, including NaN payloads.
extern "C" int prepare(int n,int share,int plain){
 if(n<0||n>capacity)return -1;
 if(share)for(auto& v:recent)v=0;
 count=0;flags=(plain&&n)?2:0;
 for(int i=0;i<n;i++){
  auto& v=src[i];auto p=v.lane;
  if((p[4]&255)==24)flags|=1;
  if(p[5]|p[6]|p[7])flags&=~2;
  if(share){
   uint32_t slot=((p[0]+31u*p[1]+73u*p[2])*0x9e3779b1u)>>22;
   auto other=recent[slot];
   if(other){
    int j=0;while(j<8&&p[j]==src[other-1].lane[j])j++;
    if(j==8){remap[i]=other-1;continue;}
   }
   recent[slot]=count+1;
   remap[i]=count;
   if(count!=i)src[count]=v;
  }
  count++;
 }
 return count;
}
extern "C" void pack(){
 if(!(flags&2))return;
 auto dst=reinterpret_cast<unsigned char*>(src);
 for(int i=0;i<count;i++){
  auto p=reinterpret_cast<const unsigned char*>(&src[i]);
  for(int j=0;j<20;j++)dst[20*i+j]=p[j];
 }
}

// Produce one transferable vertex/index payload. Keep the original 16/32
// bit index format unless corner sharing crosses the 16-bit threshold.
namespace {
constexpr int indexLimit=capacity*3;
alignas(4) unsigned char sourceIndices[4*indexLimit];
}
extern "C" unsigned char* indexSource(){return sourceIndices;}
extern "C" int combine(int size,int width,int original){
    if(size<1||size>indexLimit||(width!=2&&width!=4)||original<count||original>capacity)return 0;
    const int bytes=count*((flags&2)?20:32);
    const int stride=original>count&&count<=65535?2:width;
    if(bytes+size*stride>int(sizeof(src)))return 0;
    auto dst=reinterpret_cast<unsigned char*>(src)+bytes;
    for(int i=0;i<size;i++){
        unsigned v=sourceIndices[i*width]|(unsigned(sourceIndices[i*width+1])<<8);
        if(width==4)v|=(unsigned(sourceIndices[i*width+2])<<16)|(unsigned(sourceIndices[i*width+3])<<24);
        if(v>=unsigned(original))return 0;
        v=remap[v];
        for(int j=0;j<stride;j++)dst[i*stride+j]=static_cast<unsigned char>(v>>(8*j));
    }
    return stride;
}
