import {chromium} from 'playwright';
import {mkdirSync,writeFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {preview} from '../preview.mjs';

// Run the same NYC to Philly transition on one page at a time. Local
// previews need both city releases and the normal hosted survey sources.
const target = process.argv[2];
const host = target ? null : await preview();
const out = process.env.OUT || '.cache/drag';
const rounds = Number(process.env.ROUNDS || 3);
const browser = await chromium.launch({channel:'chrome'});
mkdirSync(out,{recursive:true});

async function run(page,wide) {
  const errors = [];
  const network = [];
  page.on('requestfinished',request=>{
    const {startTime,responseStart,responseEnd}=request.timing();
    network.push({url:request.url().split('?')[0],startTime,responseStart,responseEnd});
  });
  page.on('pageerror',err=>errors.push(err.message));
  await page.goto(target || host.url,{waitUntil:'domcontentloaded'});
  await page.waitForFunction(()=>window.map?.tiltshift?.getStats().groundTiles>0);
  await page.waitForTimeout(1300);
  await page.evaluate(()=>{
    const city = document.querySelector('#city');
    const entry = Array.from(city.options).find(option=>/philadelphia/i.test(option.text));
    if(!entry) throw Error('Philadelphia is missing from the selected catalog');
    city.value = entry.value;
    city.dispatchEvent(new Event('change',{bubbles:true}));
  });
  await page.waitForFunction(()=>Math.abs(map.getCenter().lng+75.16)<.06 &&
    Math.abs(map.getCenter().lat-39.95)<.06 && !map.isMoving());
  if(wide) {
    await page.evaluate(()=>map.jumpTo({center:[-75.1636,39.9526],zoom:15.5,pitch:45,bearing:25}));
    await page.waitForTimeout(350);
  }
  await page.evaluate(()=>{
    const counts = ()=>({...map._vectorUploads?.stats,plans:window.__tiltshiftTrial?.pass?.callCount(4)});
    const data = window.dragSample = {frames:[],gaps:[],callbacks:[],clock:[],latency:[],origin:performance.timeOrigin,start:performance.now(),counts,before:counts(),zoom:map.getZoom(),
      backend:map.tiltshift.backend,draws:map.painter.context.basemap?.stats.draws};
    let last, input;
    const render = map._render;
    map.on('drag',e=>{input=e.originalEvent?.timeStamp;});
    map._render = function(...args){
      const t = performance.now();
      try {return render.apply(this,args);}
      finally {
        const end = performance.now();
        if(input!=null) data.latency.push(end-input);
        input=undefined;
        data.frames.push({start:t,cpu:end-t});
      }
    };
    requestAnimationFrame(function tick(frameTime){
      const now=performance.now();
      data.callbacks.push(now);
      data.clock.push(frameTime);
      if(last && (!data.end || last<data.end)) data.gaps.push(Math.round((now-last)*1000)/1000);
      last=now;
      if(!data.end || now-data.end<3200) requestAnimationFrame(tick);
    });
  });
  const path=[[1100,600,300,370],[960,420,320,680],[320,650,1140,380],[300,400,1020,630]];
  for(let i=0;i<12;i++) {
    const [x,y,u,v]=path[i%path.length];
    await page.mouse.move(x,y);
    await page.mouse.down();
    await page.mouse.move(u,v,{steps:13});
    await page.mouse.up();
  }
  const result=await page.evaluate(async()=>{
    const data=window.dragSample;
    data.end=performance.now();
    data.after=data.counts();
    const snapshot=structuredClone({...data,counts:undefined});
    let stable=0;
    snapshot.settled=null;
    while(performance.now()-data.end<15000) {
      await new Promise(r=>setTimeout(r,50));
      const stats=map.tiltshift.getStats();
      if(!map.isMoving()&&!stats.pending&&!stats.refining&&map.areTilesLoaded()&&!map._vectorUploads?.pending) {
        if(++stable===2) {snapshot.settled=performance.now()-data.end;break;}
      } else stable=0;
    }
    const remaining=3200-(performance.now()-data.end);
    if(remaining>0) await new Promise(r=>setTimeout(r,remaining));
    snapshot.callbacks=data.callbacks;
    snapshot.clock=data.clock;
    snapshot.gaps=data.gaps;
    return snapshot;
  });
  assert.deepEqual(errors,[]);
  assert.ok(result.latency.length>0);
  result.network=network.filter(r=>r.startTime>=result.start+result.origin && r.startTime<result.end+result.origin);
  return result;
}

try {
  for(let round=0;round<rounds;round++)for(const wide of [false,true]) {
    const page=await browser.newPage({viewport:{width:1440,height:900}});
    const result=await run(page,wide);
    const p95=a=>a.slice().sort((a,b)=>a-b)[Math.ceil(a.length*.95)-1];
    const name=(wide?'wide':'picker')+'-'+round;
    writeFileSync(out+'/'+name+'.json',JSON.stringify(result));
    const median=values=>{
      const a=values.slice().sort((x,y)=>x-y);
      const mid=Math.floor(a.length/2);
      return a.length%2?a[mid]:(a[mid-1]+a[mid])/2;
    };
    const times=result.frames.map(x=>x.cpu);
    const tail=result.callbacks.slice(1).map((t,i)=>result.callbacks[i]>=result.end?t-result.callbacks[i]:0);
    console.log(name,{frameP50:median(result.gaps),cpu50:median(times),afterRelease:Math.max(...tail),
      aboveBudget:result.gaps.filter(x=>x>16.7).length,intervals:result.gaps.length,
      network95:p95(result.network.map(x=>x.responseEnd).filter(x=>x>=0)),cpu95:p95(result.frames.map(x=>x.cpu)),drag95:p95(result.latency),
      worstGap:Math.max(...result.gaps),slow:result.gaps.filter(x=>x>25).length,settled:result.settled});
    await page.close();
  }
} finally {
  await browser.close();
  host?.close();
}
