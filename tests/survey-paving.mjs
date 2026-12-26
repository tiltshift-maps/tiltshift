// Run with node tests/survey-paving.mjs. Exercise the actual compositor
// without a tile download. Pixels are host ground, paving, water and a wall.
import {strict as assert} from 'node:assert';
import {chromium} from 'playwright';
import {source} from './modules.mjs';

const {combine}=await source('src/gl/composite.ts');
const {fullScreen}=await source('src/gl/shaders.ts');
const browser=await chromium.launch(process.env.CHANNEL?{channel:process.env.CHANNEL}:{});
try{
  const page=await browser.newPage();
  const result=await page.evaluate(({fullScreen,combine})=>{
    const canvas=document.createElement('canvas');
    canvas.width=4;canvas.height=1;
    const gl=canvas.getContext('webgl2',{alpha:true,antialias:false,premultipliedAlpha:false});
    if(!gl)throw Error('WebGL 2 required');
    const program=gl.createProgram();
    for(const [type,code] of [[gl.VERTEX_SHADER,fullScreen],[gl.FRAGMENT_SHADER,combine]]){
      const shader=gl.createShader(type);
      gl.shaderSource(shader,code);
      gl.compileShader(shader);
      if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(shader));
      gl.attachShader(program,shader);
    }
    gl.linkProgram(program);
    if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
    gl.useProgram(program);
    const at=key=>gl.getUniformLocation(program,key);
    function texture(key,index,w,h,bytes){
      gl.activeTexture(gl.TEXTURE0+index);
      gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);
      gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);
      gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(bytes));
      gl.uniform1i(at(key),index);
    }
    texture('image',0,4,1,[0,1,254,255].flatMap(a=>[0,255,0,a]));
    texture('coverage',1,4,4,Array(64).fill(255));
    texture('ink',2,1,1,[255,0,0,255]);
    texture('zbuf',3,1,1,[128,0,0,0]);
    gl.uniform1i(at('hasDepth'),1);
    gl.uniform1f(at('opacity'),1);
    gl.uniform2f(at('band'),.1,.2);
    gl.uniform2f(at('clip'),.5,100);
    gl.uniform4f(at('limits'),-50,-50,50,50);
    gl.uniform3f(at('origin'),0,0,-10);
    gl.uniform3f(at('forward'),0,0,-1);
    function draw(drape){
      gl.uniform1i(at('drape'),drape);
      gl.drawArrays(gl.TRIANGLES,0,3);
      const pixels=new Uint8Array(16);
      gl.readPixels(0,0,4,1,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
      if(gl.getError()!==gl.NO_ERROR)throw Error('Surface test draw failed');
      return [...pixels];
    }
    return [draw(0),draw(1)];
  },{fullScreen,combine});
  const clear=[0,0,0,0],green=[0,255,0,255],red=[255,0,0,255];
  assert.deepEqual(result[0],[...clear,...green,...clear,...green]);
  assert.deepEqual(result[1],[...clear,...red,...clear,...green]);
}finally{
  await browser.close();
}
