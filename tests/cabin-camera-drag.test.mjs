import test from 'node:test';
import assert from 'node:assert/strict';
import {bindCameraDrag} from '../js/cabin-camera-drag.mjs';

const hotspot = {closest: selector => selector.includes('.scene-secret')};
function fixture() {
  const win = new EventTarget(), doc = new EventTarget(), stage = new EventTarget();
  doc.defaultView = win;
  stage.ownerDocument = doc;
  stage.classList = new Set();
  stage.classList.remove = stage.classList.delete;
  stage.setPointerCapture = id => { stage.captured = id; };
  stage.hasPointerCapture = id => stage.captured === id;
  stage.releasePointerCapture = () => { stage.captured = null; };
  const moves = [];
  stage.enabled = true;
  bindCameraDrag(stage, () => stage.enabled, (dx,dy) => moves.push([dx,dy]));
  function send(type, fields = {}) {
    const event = Object.assign(new Event(type, {cancelable: true}), {
      isPrimary: true, pointerId: 1, button: 0, buttons: 1, clientX: 0, clientY: 0, detail: 1,
    });
    for (const [key,value] of Object.entries(fields)) Object.defineProperty(event, key, {value});
    const target = type === 'blur' ? win : ['pointermove','pointerup','pointercancel'].includes(type) ? doc : stage;
    target.dispatchEvent(event);
    return event.defaultPrevented;
  }
  return {stage, moves, send};
}

test('a small wobble still lets a cabin object receive a click', () => {
  const {stage, moves, send} = fixture();
  send('pointerdown', {target: hotspot});
  send('pointermove', {clientX: 4, clientY: 1});
  assert.ok(!stage.hasPointerCapture(1));
  send('pointerup');
  assert.equal(send('click', {target: hotspot}), false);
  assert.deepEqual(moves, []);
});

test('dragging from a hotspot captures after five pixels and consumes only the pointer click', () => {
  const {stage, moves, send} = fixture();
  send('pointerdown', {target: hotspot});
  assert.equal(send('dragstart'), true);
  send('pointermove', {clientX: 2});
  send('pointermove', {clientX: 3, clientY: 4});
  assert.ok(stage.hasPointerCapture(1));
  send('lostpointercapture', {target: hotspot});
  send('pointermove', {clientX: 20, pointerId: 2});
  send('pointerup', {pointerId: 2});
  send('pointermove', {clientX: 8, clientY: 1});
  assert.deepEqual(moves, [[3,4],[5,-3]]);
  send('pointerup');
  assert.ok(!stage.hasPointerCapture(1));
  assert.equal(send('click', {detail: 0}), false);
  assert.equal(send('click'), true);
  assert.equal(send('click'), false);
});

test('non-primary buttons and pointers, controls and disabled views cannot start a drag', () => {
  const {stage, moves, send} = fixture();
  for (const fields of [{button: 2}, {isPrimary: false}, {target: {closest: () => null}}]) {
    send('pointerdown', fields);
    send('pointermove', {clientX: 24});
    send('pointerup');
  }
  stage.enabled = false;
  send('pointerdown');
  stage.enabled = true;
  send('pointermove', {clientX: 24});
  assert.deepEqual(moves, []);
});

test('interrupted drags release the camera and preserve the next tap', () => {
  for (const type of ['pointercancel','lostpointercapture','blur','disabled','released']) {
    const {stage, moves, send} = fixture();
    send('pointerdown');
    send('pointermove', {clientX: -7});
    if (type === 'disabled') stage.enabled = false;
    else if (type === 'released') send('pointermove', {buttons: 0});
    else send(type);
    send('pointermove', {clientX: 30});
    assert.ok(!stage.hasPointerCapture(1));
    assert.ok(!stage.classList.has('is-dragging'));
    stage.enabled = true;
    send('pointerdown');
    send('pointerup');
    assert.equal(send('click'), false);
    assert.deepEqual(moves, [[-7,0]]);
  }
});
