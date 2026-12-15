import test from 'node:test';
import assert from 'node:assert/strict';
import * as THREE from '../js/vendor/three.module.min.js';
import {d20Faces} from '../js/d20-state.mjs';
import {createRoll,animateRoll,REST_HEIGHT} from '../js/dice-motion.mjs';

const geometry=new THREE.IcosahedronGeometry(.083,0),faces=d20Faces(geometry);
function die(face){
  const model=new THREE.Group();
  model.add(new THREE.Mesh(geometry));
  model.position.z=REST_HEIGHT;
  model.quaternion.copy(face.orientation);
  return model;
}

test('all twenty rolls stay inside the tray, clear the felt and settle on the chosen face',()=>{
  const vertex=new THREE.Vector3(),previous=new THREE.Quaternion();
  for(const [index,face] of faces.entries()){
    const model=die(faces[(index+7)%20]);
    const motion=createRoll(model,face.orientation,()=>index/20);
    let travel=0,peak=0;
    for(let frame=0;frame<=240;frame++){
      previous.copy(model.quaternion);
      animateRoll(model,motion,frame/240);
      assert.ok(previous.angleTo(model.quaternion)<.15,'rotation stays continuous');
      const {x,y,z}=model.position;
      travel=Math.max(travel,Math.hypot(x,y));
      peak=Math.max(peak,z-REST_HEIGHT);
      for(let i=0;i<geometry.attributes.position.count;i++){
        vertex.fromBufferAttribute(geometry.attributes.position,i).applyQuaternion(model.quaternion).add(model.position);
        assert.ok(vertex.z>=-1e-7,'no corner falls through the felt');
        assert.ok(Math.hypot(vertex.x,vertex.y)<.235,'all vertices stay inside the octagon');
      }
    }
    assert.ok(travel>.135&&peak>.07);
    assert.ok(model.position.distanceTo(new THREE.Vector3(0,0,REST_HEIGHT))<1e-7);
    assert.ok(face.normal.clone().applyQuaternion(model.quaternion).distanceTo(new THREE.Vector3(0,0,1))<1e-6);
    assert.ok(face.up.clone().applyQuaternion(model.quaternion).distanceTo(new THREE.Vector3(0,1,0))<1e-6);
  }
});

test('a repeated result still tumbles, and sampling is independent of frame rate',()=>{
  const model=die(faces[0]),motion=createRoll(model,faces[0].orientation,()=>.2);
  animateRoll(model,motion,.13);
  assert.ok(model.quaternion.angleTo(faces[0].orientation)>2);
  const position=model.position.clone(),orientation=model.quaternion.clone();
  animateRoll(model,motion,.8);animateRoll(model,motion,.13);
  assert.deepEqual(model.position,position);
  assert.ok(model.quaternion.equals(orientation));
  animateRoll(model,motion,1);
  assert.ok(model.quaternion.angleTo(faces[0].orientation)<1e-6);
});
