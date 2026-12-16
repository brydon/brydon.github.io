import assert from 'node:assert/strict';
import test from 'node:test';
import * as THREE from '../js/vendor/three.module.min.js';
import {createBrydon} from '../js/cabin-models.mjs';

test('Brydon fits the porch and keeps his feet grounded through the walk cycle',()=>{
  const person=createBrydon();
  const [left,right]=person.userData.arms;
  assert.ok(left.position.x<0&&right.position.x>0);
  for(const arm of [left,right])assert.equal(arm.parent,person);
  for(const swing of [-.3,0,.3]){
    left.rotation.x=swing;
    right.rotation.x=-swing;
    const bounds=new THREE.Box3().setFromObject(person,true);
    assert.ok(bounds.min.y>=0&&bounds.min.y<.01);
    assert.ok(bounds.max.y>1.8&&bounds.max.y<2);
    assert.ok(bounds.min.x>-.4&&bounds.max.x<.4);
  }
});

test('the face and clear glasses render from finite geometry without a photo texture',()=>{
  const person=createBrydon();
  const face=person.getObjectByName('Face and hair');
  assert.ok(face.material.vertexColors);
  assert.equal(face.material.map,null);
  for(const name of ['Lenses','Clear acetate']){
    const part=person.getObjectByName(name);
    assert.equal(part.parent,face.parent);
    assert.ok(part.material.transparent&&part.material.opacity<1);
    assert.equal(part.material.depthWrite,false);
  }
  person.traverse(part=>{
    if(!part.isMesh)return;
    for(const attr of Object.values(part.geometry.attributes))assert.ok(attr.array.every(Number.isFinite));
  });
});
