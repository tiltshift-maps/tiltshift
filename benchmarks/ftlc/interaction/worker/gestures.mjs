import {setTimeout as delay} from 'node:timers/promises';

/** Use a wall-clock input trace. Waiting for Chrome to acknowledge each
 * event first can halve the requested input rate on a busy renderer. */
export async function gestures(page){
  const jobs=[];
  const start=performance.now();
  const sent=[];
  const send=async(i,fn)=>{
    const due=start+i*1000/60;
    while(performance.now()<due)await delay(Math.max(1,due-performance.now()));
    sent.push(performance.now()-start);
    jobs.push(fn());
  };
  for(let i=0;i<12;i++){
    const [x,y,u,v]=[[1100,600,300,370],[960,420,320,680],[320,650,1140,380],[300,400,1020,630]][i%4];
    await send(i*14,()=>page.mouse.move(x,y));
    jobs.push(page.mouse.down());
    for(let j=1;j<=13;j++){
      await send(i*14+j,()=>page.mouse.move(x+(u-x)*j/13,y+(v-y)*j/13));
    }
    await send(i*14+13.5,()=>page.mouse.up());
  }
  await Promise.all(jobs);
  return sent;
}
