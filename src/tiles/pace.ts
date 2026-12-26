/** Learns how much the connection can carry from the tiles that arrive.
 * A slow link keeps the foreground to itself during a gesture. A quick one
 * should fill the edge of the screen while the finger is still moving. */
export class Pace {
  /** Transfers that can share the link without holding each other up. */
  window=3;
  /** Small models can overlap more round trips at rest without telling
   * us the link has room for large tiles or for prediction during a pan.
   * Start wide, since only a wide start helps when latency is high. */
  models=24;
  /** HTTP/1.1 opens six connections to a host, so more would only queue. */
  private most=24;
  /** The quickest recent answer. A distant host is not a stalled one. */
  private trip=600;
  private since=0;
  private small=0;
  get roomy(){return this.window>=6;}
  /** `beside` counts the extra models that shared the wire with this file.
   * Those are `extra` themselves. They are sent last and wait longest,
   * so only the others can show that the link is late. */
  arrived(ms:number,bytes:number,url='',model=false,beside=0,extra=false) {
    const entry=latest(url);
    const host=url.split('/',3).join('/');
    // The browser stops recording once its log is full, so remember this.
    if(entry?.nextHopProtocol?.startsWith('http/1'))six.add(host);
    if(six.has(host))this.models=Math.min(this.models,this.most=6);
    // Without a record of this transfer, assume that an instant answer
    // was a cached one.
    if(entry&&entry.startTime>=performance.now()-ms-5?cached(entry):ms<20)return;
    // One round trip and a share of about 1.6 Mbps per transfer.
    const due=120+bytes/200;
    // Allow the time that each extra model takes on such a link.
    const own=ms-40*beside;
    if(!extra){
      if(own>2*due+this.trip)this.models=Math.max(6,this.models>>1);
      else if(model&&bytes<12000&&ms>=20&&own<=due+this.trip)this.models=Math.min(this.most,this.models+1);
    }
    // Rise slowly again. A cached answer that the browser doesn't tell us
    // about, or a quicker network that is gone, must not count for good.
    if(ms>=20)this.trip=Math.min(600,ms,this.trip+(extra?0:10));
    if(!extra&&own>2*due)this.narrow();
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
      if(this.window>=8)this.window=quick?Math.min(24,this.window+2):extra?this.window:Math.max(8,this.window-2);
      else if(ms<=due)this.window++;
    }
  }
  /** A transfer was given up on because it took too long. */
  stalled(){
    this.narrow();
    this.models=Math.max(6,this.models>>1);
  }
  private narrow(){
    this.small=0;
    this.window=Math.max(2,this.window>>1);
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

/** Hosts that were seen to use HTTP/1.x, for every stream on the page. */
const six=new Set<string>();
const latest=(url:string)=>performance.getEntriesByName(url).at(-1) as PerformanceResourceTiming|undefined;
/** The body came from the browser's own cache, perhaps after a short
 * check with the server. That says nothing about the link. */
const cached=(entry?:PerformanceResourceTiming)=>!!entry&&entry.encodedBodySize>0&&entry.transferSize<entry.encodedBodySize;
