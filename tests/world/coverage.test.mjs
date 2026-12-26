import assert from 'node:assert/strict';
import test from 'node:test';
import {json,source} from '../modules.mjs';

const {coverageAt,coverageBand,groundMix,field,local,sample,solidAt,survey}=await source('src/catalog.ts');
const {lotRegion}=await source('src/lot.ts');
const somerset=()=>lotRegion(json('examples/somerset/cities/somerset/landmarks/colonial/lot.json'));
const {cities}=json('tiles/catalog.json');
const cell=256;

// The catalog saturates after six cells. Give it two parallel edges,
// with an empty cell on either side and room for an opaque center.
function strip(){
  const width=38,height=6;
  const bytes=Buffer.alloc(width*height);
  for(let i=0;i<bytes.length;i++){
    const x=i%width;
    bytes[i]=Math.round(255*Math.min(1,x/6,(width-1-x)/6));
  }
  return {origin:[0,0],scale:[1e5,1e5],bounds:[0,0,width*cell,height*cell],places:[],
    coverage:{width,height,values:bytes.toString('base64')}};
}

test('the overview tapers past the saturated contour on both banks',()=>{
  const r=strip(),{width}=r.coverage;
  const depth=i=>coverageAt(r,(i+.5)*cell,2.5*cell);
  const [start,end]=coverageBand(12);
  assert.ok(depth(1)<start&&depth(6)<end&&depth(16)>solidAt(12));
  for(let i=1;i<16;i++){
    assert.ok(depth(i)>=depth(i-1));
    assert.ok(Math.abs(depth(i)-depth(width-1-i))<1e-8);
    if(depth(i)<end)assert.ok(depth(i)>depth(i-1));
  }
  assert.equal(sample(r,6.5*cell,2.5*cell),255,'markers still read the original footprint');
  assert.equal(field(r),field(r),'compute only once per region');
});

test('the host starts the world before either renderer exposes it',()=>{
  const r=strip();
  let x=6.5*cell,zoom=12;
  const point=()=>({toArray:()=>[x/1e5,2.5*cell/1e5]});
  const map={getRoll:()=>0,getZoom:()=>zoom,getCenter:point,unproject:point,
    getCanvas:()=>({clientWidth:640,clientHeight:400})};
  assert.equal(survey(map,[r]).full,false);
  zoom=16;
  assert.equal(survey(map,[r]).full,true);
  for(zoom=12;zoom<=18;zoom+=.25){
    const [start,end]=coverageBand(zoom);
    assert.ok(0<start&&start<end&&end<solidAt(zoom)&&solidAt(zoom)<1);
    assert.ok(end<=coverageBand(zoom-.25)[1]);
    for(x=cell;x<14*cell;x+=8){
      const value=coverageAt(r,x,2.5*cell);
      if(survey(map,[r])?.full)assert.ok(value>end);
    }
  }
});

test('edge landmarks keep their detail without expanding outside coverage',()=>{
  for(const r of cities){
    const raw=Buffer.from(r.coverage.values,'base64'),depth=field(r);
    for(let i=0;i<raw.length;i++)if(!raw[i])assert.equal(depth[i],0);
    for(const place of r.places){
      const at=coverageAt(r,...local(r,place.center));
      assert.ok(at>=coverageBand(place.zoom)[1],r.id+'/'+place.id);
    }
  }
});

test('the published survey leaves the opposite bank open and keeps enclosed parks',()=>{
  const ny=cities.find(c=>c.id==='new-york');
  const [start,end]=coverageBand(14);
  const depth=point=>coverageAt(ny,...local(ny,point));
  assert.ok(depth([-74.012,40.782])<start,'West New York needs world streets');
  assert.ok(depth([-73.967,40.78])>end,'keep Central Park');
  assert.ok(depth([-74.03,40.743])>end,'keep surveyed Hoboken');
});

test('a cut beside a surveyed roof fades at overview scale and stays solid up close',()=>{
  const r=strip(),{width}=r.coverage;
  const bytes=Buffer.from(r.coverage.values,'base64');
  // The compiler trims an unsurveyed bank right up to the last roof.
  for(let j=0;j<r.coverage.height;j++)bytes.fill(0,j*width,j*width+10);
  r.coverage.values=bytes.toString('base64');
  const depth=x=>coverageAt(r,(x+.5)*cell,2.5*cell);
  const [start,end]=coverageBand(12);
  assert.equal(depth(9),0);
  assert.ok(depth(10)>start&&depth(10)<end);
  assert.ok(depth(10)>=solidAt(16));
});

test('sparse ground outside Eastern Avenue leaves room for the world street grid',()=>{
  const dc=cities.find(c=>c.id==='washington-dc');
  const [start,end]=coverageBand(15.7);
  const depth=point=>coverageAt(dc,...local(dc,point));
  assert.ok(depth([-76.960,38.933])<start,'expose the streets of Mount Rainier');
  assert.ok(depth([-76.963,38.931])>end,'keep the surveyed blocks in D.C.');
});

// A camera straight above a point. Its view is `metres` wide.
function above(r,[x,y],metres,zoom){
  const at=([px,py])=>({toArray:()=>[r.origin[0]+(x+(px-300)*metres/600)/r.scale[0],
    r.origin[1]+(y-(py-300)*metres/600)/r.scale[1]]});
  return {getRoll:()=>0,getZoom:()=>zoom,getCenter:()=>at([300,300]),unproject:at,
    getCanvas:()=>({clientWidth:600,clientHeight:600})};
}

test('a single lot is solid at every zoom and its lawn fades over a few metres',()=>{
  const r=somerset();
  for(const zoom of [12,13,14,16,18,21]){
    const [start,end]=coverageBand(zoom,r);
    for(const p of [[0,0],[1,-5],[2,5]])assert.ok(coverageAt(r,...p)>=end,'opaque at '+p+' z'+zoom);
    for(const p of [[-24,0],[26,0],[0,-30],[0,30]])assert.ok(coverageAt(r,...p)<=start,'world at '+p+' z'+zoom);
    const lawn=[-12,-9,-6].map(x=>coverageAt(r,x,0));
    assert.ok(lawn[0]<lawn[1]&&lawn[1]<lawn[2]&&lawn[0]<end,'a gradual edge');
  }
});

test('a lot between the viewport probes is still found',()=>{
  const r=somerset();
  for(const at of [[0,0],[170,90],[-230,140]]){
    const found=survey(above(r,at,700,16),[r]);
    assert.equal(found?.region,r);
    assert.equal(found.full,false,'the world stays awake around it');
  }
  assert.equal(survey(above(r,[900,0],700,16),[r]),undefined,'off screen');
  assert.equal(survey(above(r,[0,0],9000,11.9),[r]),undefined,'before basemap buildings appear');
});

test('small surveys leave overview ground to the host until street scale',()=>{
  // Keep testing the original 2 km ground transition even when the
  // catalog has absorbed both example regions into larger surveys.
  const checkSmall=r=>{
    assert.equal(groundMix(13,r),0);
    assert.equal(groundMix(15,r),.5);
    assert.ok(solidAt(15,r)>1);
    assert.equal(groundMix(16,r),1);
    assert.ok(solidAt(16,r)<1);
  };
  checkSmall({bounds:[-1024,-1024,1024,1024],coverage:{width:8,height:8}});
  for(const [id,city,landmark] of [
    ['chicago-lakefront','chicago','soldier-field'],
    ['seattle-sports','seattle','lumen-field']
  ]){
    const original=cities.find(r=>r.id===id);
    const municipal=cities.find(r=>r.id===city);
    assert.ok(original||municipal,id);
    assert.ok(!(original&&municipal),'duplicate survey for '+landmark);
    assert.ok((original||municipal).places.some(p=>p.id===landmark),landmark);
    if(original)checkSmall(original);
    else{
      // Building-only surveys rely on host streets at all zooms.
      assert.equal(municipal.surveyContext,true);
      for(const zoom of [13,15,16]){
        assert.equal(groundMix(zoom,municipal),0);
        assert.equal(solidAt(zoom,municipal),Infinity);
      }
    }
  }
  assert.equal(groundMix(13,somerset()),1);
  assert.equal(groundMix(13,cities.find(city=>city.id==='boston')),1);
});
