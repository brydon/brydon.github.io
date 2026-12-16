import * as THREE from './vendor/three.module.min.js';

/** Photograph a prop with the cabin's renderer without moving it or the player's camera. */
export function renderCloseup(renderer,prop,{pitch,yaw=0,roll=0,height}){
  const width=960,scene=new THREE.Scene(),model=new THREE.Group();
  // The mug's drifting steam particles don't belong in a still exposure.
  for(const part of prop.children)if(part.visible&&!part.isInstancedMesh){
    const copy=part.clone();
    if(copy.material.envMap){
      copy.material=copy.material.clone();
      copy.material.envMapIntensity=2.3;
    }
    model.add(copy);
  }
  model.rotation.set(pitch,yaw,roll,'ZXY');
  const bounds=new THREE.Box3().setFromObject(model,true),size=bounds.getSize(new THREE.Vector3());
  model.position.copy(bounds.getCenter(new THREE.Vector3())).negate();
  const scale=Math.max(size.x/width,size.y/height)*.54;
  const camera=new THREE.OrthographicCamera(-width*scale,width*scale,height*scale,-height*scale,.1,2);
  camera.position.z=1;
  const key=new THREE.DirectionalLight('#fff0d9',2.55),rim=new THREE.DirectionalLight('#dcecff',1.8);
  key.position.set(-4,5,6);rim.position.set(5,3,-4);
  const windowLight=new THREE.DirectionalLight('#e4f2ff',.48);
  windowLight.position.set(6,-3,0);
  scene.add(model,key,rim,windowLight,new THREE.HemisphereLight('#f1f6ff','#bfa17c',1.35));

  const previous=renderer.getRenderTarget();
  const target=new THREE.WebGLRenderTarget(width,height,{colorSpace:THREE.SRGBColorSpace});
  const pixels=new Uint8Array(width*height*4);
  try{
    renderer.setRenderTarget(target);
    renderer.render(scene,camera);
    renderer.readRenderTargetPixels(target,0,0,width,height,pixels);
  }finally{
    renderer.setRenderTarget(previous);
    target.dispose();
    for(const part of model.children)if(part.material.envMap)part.material.dispose();
  }
  // WebGL reads from the bottom row up. Canvas uses the opposite origin.
  const canvas=document.createElement('canvas');canvas.width=width;canvas.height=height;
  const context=canvas.getContext('2d'),image=context.createImageData(width,height),stride=width*4;
  for(let y=0;y<height;y++)image.data.set(pixels.subarray(y*stride,(y+1)*stride),(height-1-y)*stride);
  context.putImageData(image,0,0);
  return canvas;
}
