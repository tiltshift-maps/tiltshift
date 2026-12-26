/** Learns how much the connection can carry from the tiles that arrive.
 * A slow link keeps the foreground to itself during a gesture. A quick one
 * should fill the edge of the screen while the finger is still moving. */
export class Pace {
  /** Transfers that can share the link without holding each other up. */
  window=3;
  /** Small models can overlap more round trips at rest without telling
   * us the link has room for large tiles or for prediction during a pan. */
  models=6;
  private since=0;
  private small=0;
  /** Downloads so far that came over the network. */
  heard=0;
  get roomy(){return this.window>=6;}
  arrived(ms:number,bytes:number,url='',model=false) {
    const entry=latest(url);
    // The browser stops recording once its log is full. Without a record
    // of this transfer, assume that an instant answer was a cached one.
    if(entry&&entry.startTime>=performance.now()-ms-5?cached(entry):ms<20)return;
    this.heard++;
    // One round trip and a share of about 1.6 Mbps per transfer.
    const due=120+bytes/200;
    if(model&&bytes<12000&&ms>=20&&ms<=1.5*due)this.models=Math.min(24,this.models+1);
    if(ms>2*due)this.stalled();
    // A tiny file alone only measures latency. In a dense view several
    // small models can arrive together. Count the whole transfer time
    // from the earliest request, including its round trip.
    else if(model&&bytes<12000&&ms>=20&&ms<=80&&this.window<16){
      const now=performance.now();
      if(!this.small||now-this.since>120){this.since=now-ms;this.small=0;}
      this.since=Math.min(this.since,now-ms);
      this.small+=bytes;
      if(this.small>=40000){
        this.window=Math.min(16,Math.max(6,this.window)+4);
        this.small=0;
      }
    }
    else if(bytes>=12000){
      // Most tiles are small, so a round trip costs more than their bytes.
      // Go past eight while they still arrive at twice that rate, and return
      // before the transfers start to hold each other up.
      const quick=ms<=80+bytes/400;
      if(this.window>=8)this.window=quick?Math.min(24,this.window+2):Math.max(8,this.window-2);
      else if(ms<=due)this.window++;
    }
  }
  /** A transfer was given up on because it took too long. */
  stalled(){
    this.small=0;
    this.window=Math.max(2,this.window>>1);
    this.models=Math.max(6,this.models>>1);
  }
  /** Start from the city's own files, if the browser will tell. */
  seed(url:string) {
    if(!globalThis.location)return;
    const entry=latest(new URL(url,location.href).href);
    if(!entry?.transferSize||cached(entry)||entry.encodedBodySize<30000)return;
    // Three files share the link, so this is a low estimate.
    if(entry.encodedBodySize/Math.max(1,entry.responseEnd-entry.responseStart)>400)this.window=6;
  }
}

const latest=(url:string)=>performance.getEntriesByName(url).at(-1) as PerformanceResourceTiming|undefined;
/** The body came from the browser's own cache, perhaps after a short
 * check with the server. That says nothing about the link. */
const cached=(entry?:PerformanceResourceTiming)=>!!entry&&entry.encodedBodySize>0&&entry.transferSize<entry.encodedBodySize;
