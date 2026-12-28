// One instance per map. A gesture packet may arrive immediately after the
// worker animation tick. Pull a pending frame forward once per refresh.
static double period=1000.0/60, lastTick=-1, lastInput=-1000;
extern "C" void tick(double timestamp){
    const double delta=timestamp-lastTick;
    if(lastTick>=0 && delta>=4 && delta<22)period+=(delta-period)*.2;
    lastTick=timestamp;
}
extern "C" int immediate(double now,double input,int pending){
    if(!pending || now-input>period*3 || now-lastInput<period*.68)return 0;
    lastInput=now;
    return 1;
}

// Only divide a segment if another refresh normally fits before the next
// packet. Bound latency to one tick and catch up immediately after a stall.
extern "C" double fraction(double sampleSpan,double age,double tickSpan){
    if(sampleSpan<=0 || sampleSpan>40 || age<0 || age>=period ||
       tickSpan<period*.65 || tickSpan>period*1.55 || sampleSpan<period*1.55)return 1;
    return .5;
}
extern "C" double interpolate(double from,double to,double weight){
    return from+(to-from)*weight;
}
