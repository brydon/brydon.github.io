import * as THREE from './vendor/three.module.min.js';

export const ROLL_MS=1500;
// Inradius of the .083-radius icosahedron. The tray's felt is the XY plane.
export const REST_HEIGHT=.083*Math.sqrt((5+2*Math.sqrt(5))/15);
const vertex=new THREE.Vector3(),spin=new THREE.Quaternion();

// Time, forward travel, sideways travel, and turns about the toss axis.
// The first impact sends the die back across the tray. Each rebound is smaller.
const contacts=[
  [.31,.146,0,1.12],
  [.575,.040,.036,.32],
  [.775,-.030,.027,-.105],
  [.91,-.008,.008,-.022],
  [1,0,0,0]
];

function supportHeight(model,q){
  const positions=model.children[0].geometry.attributes.position;
  let height=0;
  for(let i=0;i<positions.count;i++){
    vertex.fromBufferAttribute(positions,i).applyQuaternion(q);
    height=Math.max(height,-vertex.z);
  }
  return height;
}

function orient(out,motion,t,turns){
  // Blend fixed endpoints, then spin in world space. Interpolating from a
  // spinning quaternion instead would flip the short arc halfway through.
  const blend=THREE.MathUtils.smoothstep(t,0,.78);
  out.slerpQuaternions(motion.from,motion.target,blend);
  return out.premultiply(spin.setFromAxisAngle(motion.axis,turns*2*Math.PI));
}

export function createRoll(model,target,random=Math.random){
  const angle=(random()-.5)*1.55+(random()<.5?0:Math.PI),c=Math.cos(angle),s=Math.sin(angle);
  const motion={
    from:model.quaternion.clone(),target:target.clone(),
    axis:new THREE.Vector3(-s,c,.42).normalize(),
    impacts:[{time:0,position:model.position.clone(),turns:0}]
  };
  const q=new THREE.Quaternion();
  for(const [time,x,y,turns] of contacts){
    const z=time===1?REST_HEIGHT:supportHeight(model,orient(q,motion,time,turns));
    motion.impacts.push({time,position:new THREE.Vector3(x*c-y*s,x*s+y*c,z),turns});
  }
  return motion;
}

export function animateRoll(model,motion,t){
  t=THREE.MathUtils.clamp(t,0,1);
  const i=motion.impacts.findIndex((impact,index)=>index>0&&impact.time>=t);
  const a=motion.impacts[i-1],b=motion.impacts[i],u=(t-a.time)/(b.time-a.time);
  const progress=b.time===1?u*(2-u):u;
  orient(model.quaternion,motion,t,THREE.MathUtils.lerp(a.turns,b.turns,progress));
  model.position.lerpVectors(a.position,b.position,progress);
  // Ballistic flight between exact contacts. The final slow rock rides on
  // the lowest vertex instead of cutting a corner through the felt.
  const lift=3.3*(t-a.time)*(b.time-t);
  model.position.z=Math.max(supportHeight(model,model.quaternion),model.position.z+lift);
}
