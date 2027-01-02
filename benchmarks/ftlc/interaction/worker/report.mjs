import {readFileSync} from 'node:fs';
function median(values){
  if(!values.length)return "—";
  const a=values.toSorted((x,y)=>x-y), i=a.length>>1;
  return a.length%2?a[i]:(a[i]+a[i-1])/2;
}
const p95=a=>a.toSorted((x,y)=>x-y)[Math.ceil(.95*a.length)-1];
const peak=a=>Math.max(...a);
function gaps(a,start,end){
  return a.slice(1).flatMap((t,i)=>a[i]>=start&&a[i]<end?[Math.round((t-a[i])*1000)/1000]:[]);
}
function sample(d){
  const {frames,raf,origin,start,end,input,cpu,stops}=d;
  const ticks=frames.map(x=>x[0]);
  const inside=([t])=>t>=start&&t<end;
  // Multiple camera samples can share the source packet timestamp.
  const first=new Map();
  for(const [timestamp,latency] of input)if(!first.has(timestamp))first.set(timestamp,latency);
  const changes=cpu.flatMap(([t,ms],i)=>d.poses?.[i]?.some((v,j)=>v!==d.poses[i-1]?.[j])?[t+ms]:[]);
  return {camera:gaps(changes,start,end),frames:gaps(ticks,start,end),returns:gaps(cpu.map(([t,ms])=>t+ms),start,end),release:gaps(ticks,end,end+3200),ui:gaps(raf,start,end),
    uiRelease:gaps(raf,end,end+3200),input:[...first.values()],cpu:cpu.filter(inside).map(x=>x[1]),
    requests:d.net.map(x=>x[1]).filter(r=>inside([r.startTime-origin])&&r.responseEnd>0).map(r=>r.responseEnd),
    updates:gaps(input.map(x=>x[0]+x[1]),start,end),drags:[d.drags],stops:[stops.length]};
}
const groups={};
const row=(...args)=>console.log('| '+args.map(x=>typeof x==='number'?+x.toFixed(2):x).join(' | ')+' |');
function show(name,d){
  const {frames,returns,release,ui,uiRelease,input,cpu,requests,updates,drags}=d;
  row(name,median(frames),p95(frames),peak(frames),frames.filter(x=>x>16.7).length+'/'+frames.length,
    frames.filter(x=>x>25).length,peak(release),median(ui),peak(ui),peak(uiRelease),median(cpu),p95(cpu),median(returns),peak(returns),
    median(input),p95(input),peak(input),peak(updates),input.length+'/'+drags.reduce((a,b)=>a+b),requests.length,median(requests),median(d.camera),p95(d.camera)??"—");
}
row('Run','Frame p50','p95','Worst','Above 16.7','Above 25','Release worst','UI p50','UI worst','UI release','CPU p50','CPU p95','Render interval p50','Render interval peak','Input p50','Input p95','Input worst','Update peak','Unique timestamps / drag events','Requests','Network p50','Camera return p50','Camera return p95');
row('---',...Array(22).fill('---:'));
for(const file of process.argv.slice(2)){
  const d=JSON.parse(readFileSync(file));
  const name=file.split('/').at(-1).replace('.json','');
  if(d.errors.length||d.workerError||!d.drags||!d.after.draws||!d.input.length)throw Error('Invalid sample '+file);
  const s=sample(d);
  show(name,s);
  const group=groups[name.replace(/\d+$/,'')]??={};
  for(const [k,v] of Object.entries(s))(group[k]??=[]).push(...v);
}
for(const [name,s] of Object.entries(groups))show(name,s);
