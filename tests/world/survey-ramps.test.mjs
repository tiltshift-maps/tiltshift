import assert from 'node:assert/strict';
import test from 'node:test';
import {createPropertyExpression,latest} from '@maplibre/maplibre-gl-style-spec';
import {source} from '../modules.mjs';

const {roadWidth,bindWorld,OPENFREEMAP}=await source('src/world.ts');

function evaluator(casing,survey){
  const expr=createPropertyExpression(roadWidth(10.7,casing,survey),'line-width',latest.paint_line['line-width']);
  assert.equal(expr.result,'success');
  assert.equal(expr.value.kind,survey?'composite':'camera');
  return (zoom,properties={})=>expr.value.evaluate({zoom},{type:2,properties});
}

test('ordinary streets, unmarked directions and low zooms retain the original width curve',()=>{
  for(const casing of [false,true]){
    for(const size of [1.6,4.9,6.7,8.2,10.7]){
      const major=size>=8, width=size+(casing?(major?2.3:1.5):0);
      assert.deepEqual(roadWidth(size,casing),['interpolate',['exponential',1.47],['zoom'],
        5,major?(casing?1.04:.72):.28,9,width*.115,12,width*.12,15,width*.77,19,width*7.48,22,width*53]);
    }
    const plain=evaluator(casing,false),survey=evaluator(casing,true);
    for(const z of [4,5,8,9,10.75,12]){
      assert.equal(survey(z,{ramp:1,oneway:1}),plain(z));
    }
    for(const z of [12.1,14,15,16.9,19,21.5,22]){
      for(const p of [{},{ramp:0,oneway:0},{ramp:'1',oneway:'yes'},{brunnel:'tunnel'}]){
        assert.equal(survey(z,p),plain(z));
      }
    }
  }
});

test('ramps take precedence over direction and the casing stays outside the pavement',()=>{
  const baseline=evaluator(false,false),fill=evaluator(false,true),edge=evaluator(true,true);
  for(const z of [15,16.91,19,21,22]){
    for(const [props,factor] of [[{ramp:1},.40],[{ramp:1,oneway:1},.40],[{oneway:1},.72],[{oneway:-1},.72]]){
      assert.ok(Math.abs(fill(z,props)/baseline(z)-factor)<1e-9);
      assert.ok(edge(z,props)>fill(z,props));
      assert.equal(baseline(z,props),baseline(z));
    }
  }
});

test('only explicit surveys on the default source switch widths and restore both on exit',async()=>{
  for(const src of [OPENFREEMAP,{type:'vector',url:OPENFREEMAP},false]){
    const writes=[];
    // Keep existing layer handles at globe zoom to exercise the source
    // handoff without creating vector sources or requesting any tiles.
    const map={version:'6.20',getZoom:()=>4,on(){},getLayer:()=>true,
      setPaintProperty:(id,name,value)=>writes.push([id,name,value])};
    const layer=Object.assign(new EventTarget(),{
      id:'test',surveyInfill:true,infillCity:{},covered:false,setWorldInfill(){}
    });
    const start=bindWorld(map,layer,src);
    start();
    assert.equal(writes.length,0);
    layer.infillCity={surveyContext:true};
    for(const ev of ['region','coverage','region']){
      layer.dispatchEvent(new Event(ev));
      await Promise.resolve();
    }
    const enabled=src===OPENFREEMAP;
    assert.equal(writes.length,enabled?2:0);
    layer.infillCity=undefined;
    layer.surveyInfill=false;
    layer.dispatchEvent(new Event('region'));
    await Promise.resolve();
    assert.equal(writes.length,enabled?4:0);
    for(const [i,[id,name,value]] of writes.entries()){
      assert.equal(id,i%2?'bk-express':'bk-express-case');
      assert.equal(name,'line-width');
      assert.deepEqual(value,roadWidth(10.7,i%2===0,i<2));
    }
  }
});
