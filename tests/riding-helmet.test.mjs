import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from '../js/vendor/three.module.min.js';
import {createHelmet} from '../js/riding-helmet.mjs';
import {propArea} from '../js/cabin-shelf-props.mjs';

test('the riding helmet rests on its rim, fits the porch and presents the shield to the camera',()=>{
  const helmet=createHelmet();
  const visor=helmet.getObjectByName('Black visor');
  const bounds=new THREE.Box3().setFromObject(helmet,true);
  assert.equal(bounds.min.y,0);
  assert.ok(bounds.max.y>.3&&bounds.max.y<.42);
  assert.ok(visor.material.color.toArray().every(channel=>channel<.01));
  // Both the exterior and the close-up should see the shield ahead of the shell.
  for(const [x,y,z] of [[.8,.5,1],[1,.28,1],[0,0,1]]){
    const direction=new THREE.Vector3(x,y,z).normalize();
    const origin=new THREE.Vector3(0,.18,.20).add(direction);
    const ray=new THREE.Raycaster(origin,direction.negate());
    assert.equal(ray.intersectObject(helmet)[0].object.name,visor.name);
  }
  helmet.position.set(2,.435,2.47);helmet.rotation.y=-.12;
  for(const [x,y,z] of propArea(helmet)){
    assert.ok(x<2.23&&y>=.435&&z>2.11,'clear of the porch post, floor and wall');
  }
});
