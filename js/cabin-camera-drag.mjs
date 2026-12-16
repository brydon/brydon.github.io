// Hotspots share the scene with the camera. Leave the press with the object
// until the pointer has moved far enough to distinguish a drag from a click.
export function bindCameraDrag(stage, enabled, drag) {
  const doc = stage.ownerDocument;
  let press = null;
  let suppressClick = false;

  function finish() {
    if (!press) return;
    const { id } = press;
    press = null;
    stage.classList.remove('is-dragging');
    if (stage.hasPointerCapture(id)) stage.releasePointerCapture(id);
  }

  stage.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0 || press) return;
    suppressClick = false;
    if (!enabled() || (event.target !== stage && !event.target.closest('#cabin-canvas, .scene-secret'))) return;
    press = { id: event.pointerId, x: event.clientX, y: event.clientY, dragging: false };
  });
  stage.addEventListener('dragstart', event => {
    if (press) event.preventDefault(); // The blue jay is a link.
  });

  doc.addEventListener('pointermove', event => {
    if (event.pointerId !== press?.id) return;
    if (!(event.buttons & 1) || !enabled()) return finish();
    const dx = event.clientX - press.x, dy = event.clientY - press.y;
    if (!press.dragging) {
      if (Math.hypot(dx, dy) < 5) return;
      stage.setPointerCapture(press.id);
      stage.classList.add('is-dragging');
      press.dragging = true;
      suppressClick = true;
    }
    press.x = event.clientX;
    press.y = event.clientY;
    drag(dx, dy);
  });

  for (const type of ['pointerup', 'pointercancel']) doc.addEventListener(type, event => {
    if (event.pointerId === press?.id) finish();
  });
  stage.addEventListener('lostpointercapture', event => {
    // Touching a hotspot first gives the child implicit capture.
    if (event.target === stage && event.pointerId === press?.id) finish();
  });
  doc.defaultView.addEventListener('blur', finish);
  stage.addEventListener('click', event => {
    if (!suppressClick || event.detail === 0) return;
    suppressClick = false;
    event.preventDefault();
    event.stopPropagation();
  }, true);
}
