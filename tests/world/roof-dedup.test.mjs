import assert from 'node:assert/strict';
import test from 'node:test';
import {source} from '../modules.mjs';

const {replacedRoofs,surveyMatcher,bindWorld,OPENFREEMAP}=await source('src/world.ts');
const city={origin:[0,0],scale:[1,1],surveyContext:true};
const box=(w,e,s=1,n=5)=>[[w,s],[e,s],[e,n],[w,n],[w,s]];
const site=(id,w,e)=>({...city,id,replace:[box(w,e)]});
const first=site('first',0,2),second=site('second',8,10);
const podium={id:4,rings:[box(0,10)]};

test('a shared podium follows the union of active models, counting overlaps only once',()=>{
  assert.deepEqual(replacedRoofs([first],[podium]),[]);
  assert.deepEqual(replacedRoofs([first,first],[podium]),[]);
  assert.deepEqual(replacedRoofs([first,second],[podium]),[4]);
  assert.deepEqual(replacedRoofs([second,first],[podium]),[4]);
  assert.deepEqual(replacedRoofs([first,second],[podium,{id:4,rings:[box(20,30)]}]),[]);
  assert.deepEqual(replacedRoofs([first,second],[{id:4,rings:[...podium.rings,box(20,30)]}]),[]);
});

test('remove the shared host only while both sites are active and restore it without moving',t=>{
  let now=1000;
  t.mock.method(performance,'now',()=>now);
  const events=new Map(),changes=[];
  let queries=0,extra=false;
  const map={
    version:'6.20',getZoom:()=>17,isMoving:()=>false,getBounds:()=>({contains:()=>true}),
    on:(key,fn)=>events.set(key,fn),getLayer:()=>true,getSource:()=>({}),isSourceLoaded:()=>true,
    querySourceFeatures:()=>{queries++;return (extra?[podium,{id:4,rings:[box(20,30)]}]:[podium]).map(
      ({id,rings})=>({id,geometry:{type:'Polygon',coordinates:rings}}));},
    setPaintProperty(){},setLayoutProperty(){},setGlobalStateProperty(){},
    setFilter(id,f){if(id==='bk-shadow')changes.push(f[0]==='all'?f.at(-1)[1][2][1]:[]);}
  };
  const layer=Object.assign(new EventTarget(),{
    id:'test',covered:false,regions:[first],setWorldInfill(){},setWorldDepth(){},setWorldGround(){}
  });
  const start=bindWorld(map,layer,OPENFREEMAP);
  const host=globalThis.window;
  try{
    globalThis.window={setTimeout:()=>0};

    const render=events.get('render');
    start();
    render();
    assert(!changes.at(-1).includes(4));
    layer.regions=[first,second];
    render();
    assert(changes.at(-1).includes(4));
    const before=queries;
    render();
    assert.equal(queries,before);
    for(const visible of [true,false]){
      extra=visible;
      now+=600;
      events.get('sourcedata')({sourceId:'bk-planet',tile:{}});
      render();
      assert.equal(changes.at(-1).includes(4),!extra);
    }
    layer.regions=[second];
    render();
    assert(!changes.at(-1).includes(4));
  }finally{if(host===undefined)delete globalThis.window;else globalThis.window=host;}
});

test('a split tile ID cannot leave a duplicate shell or window strip behind',()=>{
  const east={x:2,y:1,z:2},west={x:1,y:1,z:2};
  const host=(id,tile,w,e,h=42,base=0)=>({id,tile,properties:{render_height:h,render_min_height:base},
    geometry:{type:'Polygon',coordinates:[box(w,e)]}});
  const main=host(3,east,-1.25,5.5),sliver=host(9,west,-1.5,1.5);
  const roof={field:{x:2,y:0,width:6,height:6,step:1,values:new Uint16Array(36).fill(600)},landmark:'hotel'};
  const uploads=[];
  const match=surveyMatcher((_,walls)=>uploads.push(walls));
  assert.deepEqual(match(city,[roof],true,()=>[sliver,main]),[3,9]);
  assert.deepEqual(uploads,[]);
  for(const neighbor of [host(9,west,-13,-8),host(9,west,-4,1.5),
    host(9,west,-1.5,1.5,65),host(9,west,-1.5,1.5,42,5),host(9,east,-1.5,1.5)]){
    assert.deepEqual(match(city,[roof],true,()=>[main,sliver,neighbor]),[3]);
  }
  assert.deepEqual(match(city,[roof],true,()=>[main,sliver]),[3,9]);
  assert.deepEqual(match(city,[],false,()=>assert.fail()),[]);
  assert.deepEqual(match(city,[roof],true,()=>[sliver]),[]);
});

test('one site cannot make another site eligible outside its 200 m vertex margin',()=>{
  const local={...city,scale:[100,100]};
  const huge={...local,replace:[box(-4,4,-4,4)]};
  const small={...local,replace:[box(0,.01,0,.1)]};
  const roof={id:7,rings:[box(0,.1,0,.1)]};
  assert.deepEqual(replacedRoofs([huge,small],[roof]),[]);
  assert.deepEqual(replacedRoofs([small,huge],[roof]),[]);
  assert.deepEqual(replacedRoofs([{...local,replace:[...huge.replace,...small.replace]}],[roof]),[7]);
});
