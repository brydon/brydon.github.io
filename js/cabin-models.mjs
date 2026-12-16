import * as THREE from './vendor/three.module.min.js';
import {createBrydonHead} from './brydon-head.mjs';
import {dressBrydon} from './brydon-flannel.mjs';

// Import the detailed motorcycle under a different name,
// so it does not conflict with our cabin factory below.
import {
  createIron883 as createDetailedIron883,
} from './iron883.js';

// Allow the scene to import these controls from cabin-module.mjs too.
export {
  setIron883Mirrors,
  setIron883Steering,
  disposeIron883,
} from './iron883.js';

const cache=new Map();
function material(color,metal=false){const key=color+metal;if(!cache.has(key))cache.set(key,new THREE.MeshStandardMaterial({color,roughness:metal?.34:.9,metalness:metal?.78:0,flatShading:true}));return cache.get(key);}
function mesh(parent,geometry,color,position,metal=false){const object=new THREE.Mesh(geometry,material(color,metal));object.position.set(...position);object.castShadow=true;object.receiveShadow=true;parent.add(object);return object;}
function box(parent,size,position,color){return mesh(parent,new THREE.BoxGeometry(...size),color,position);}
function ellipsoid(parent,size,position,color){const object=mesh(parent,new THREE.SphereGeometry(1,12,8),color,position);object.scale.set(...size);return object;}
function rod(parent,a,b,radius,color,metal=false){const start=new THREE.Vector3(...a),end=new THREE.Vector3(...b),delta=end.clone().sub(start);const object=mesh(parent,new THREE.CylinderGeometry(radius,radius,delta.length(),8),color,start.add(end).multiplyScalar(.5).toArray(),metal);object.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),delta.normalize());return object;}
function pipe(parent,points,radius,color,metal=false){const curve=new THREE.CatmullRomCurve3(points.map(p=>new THREE.Vector3(...p)));return mesh(parent,new THREE.TubeGeometry(curve,24,radius,7,false),color,[0,0,0],metal);}

/** Brydon in his grey plaid flannel over a dark tee, clear glasses, worn jeans and riding boots. */
export function createBrydon(){
  const person=new THREE.Group();person.name='Brydon in plaid flannel';
  const fabric=color=>new THREE.MeshStandardMaterial({color,roughness:.9});
  const denim=fabric('#354e60'),cuff=fabric('#637787'),leather=fabric('#805536'),rubber=fabric('#2e2823');
  // Shape each garment from rounded sections, with a squarer toe on the boots.
  function shape(parent,surface,sections,power=.94){
    const positions=[],faces=[],steps=16;
    const round=n=>Math.sign(n)*Math.abs(n)**power;
    sections.forEach(([y,width,back,front,x=0],row)=>{
      for(let i=0;i<steps;i++){
        const a=i*2*Math.PI/steps;
        positions.push(x+width*round(Math.sin(a)),y,(back+front+(front-back)*round(Math.cos(a)))/2);
        const n=row*steps+i,next=row*steps+(i+1)%steps;
        if(row)faces.push(n-steps,next-steps,n,n,next-steps,next);
      }
    });
    const geometry=new THREE.BufferGeometry();
    geometry.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
    geometry.setIndex(faces);
    geometry.computeVertexNormals();
    const object=new THREE.Mesh(geometry,surface);
    object.castShadow=object.receiveShadow=true;
    parent.add(object);
  }
  for(const side of [-1,1]){
    const leg=new THREE.Group();
    leg.position.x=side*.132;
    person.add(leg);
    // A slight bend at the knee and a continuous taper into the rolled cuff.
    shape(leg,denim,[
      [.209,.085,-.091,.088],[.250,.090,-.094,.091],[.270,.094,-.098,.090],
      [.304,.089,-.096,.085],[.405,.097,-.095,.103,-side*.006],
      [.460,.098,-.079,.118,-side*.010],[.484,.100,-.083,.114,-side*.011],
      [.542,.106,-.099,.116,-side*.013],[.667,.117,-.128,.124,-side*.018],
      [.755,.125,-.136,.129,-side*.023],[.855,.123,-.129,.127,-side*.026],
    ]);
    shape(leg,cuff,[
      [.197,.077,-.086,.087],[.199,.096,-.103,.104],[.247,.098,-.105,.105],
      [.251,.095,-.101,.101],[.250,.085,-.087,.089],
    ]);
    const boot=new THREE.Group();
    boot.rotation.y=side*.085;
    leg.add(boot);
    shape(boot,rubber,[
      [.007,0,.057,.057],[.007,.091,-.100,.214],[.016,.099,-.106,.226],
      [.034,.099,-.106,.226],[.040,.094,-.101,.221],
    ],.74);
    shape(boot,leather,[
      [.039,.094,-.101,.220],[.065,.094,-.100,.219],[.088,.091,-.098,.210],
      [.103,.087,-.096,.189],[.121,.084,-.094,.150],[.141,.082,-.093,.123],
      [.163,.080,-.090,.106],[.184,.079,-.088,.097],[.223,.077,-.086,.092],
    ],.79);
    for(const [y,z] of [[.121,.150],[.141,.123],[.163,.106],[.184,.097]]){
      const arc=new THREE.QuadraticBezierCurve3(
        new THREE.Vector3(-.045,y,z-.011),new THREE.Vector3(0,y,z+.018),new THREE.Vector3(.045,y,z-.011)
      );
      mesh(boot,new THREE.TubeGeometry(arc,6,.0045,6,false),'#b7976b',[0,0,0]);
    }
  }
  shape(person,denim,[
    [.674,.120,-.043,.032],[.708,.153,-.092,.082],
    [.780,.224,-.133,.126],[.855,.228,-.139,.132],
  ]);
  person.userData.arms=dressBrydon(person);
  person.add(createBrydonHead());
  return person;
}

export {createHelmet} from './riding-helmet.mjs';

/** A resting Bernese mountain dog, modelled from volumes rather than a billboard. */
export function createDog(){
  const dog=new THREE.Group();dog.name='Sleeping Bernese mountain dog';
  const black='#282827',tan='#956133',white='#e4ddc5';
  ellipsoid(dog,[.65,.31,.37],[.17,.35,0],black);
  ellipsoid(dog,[.43,.27,.32],[.61,.3,.035],black);
  ellipsoid(dog,[.37,.28,.3],[-.3,.31,.045],black);
  ellipsoid(dog,[.43,.16,.24],[.12,.19,.19],tan);
  // Forelegs and pale paws tuck in front of the muzzle.
  for(const x of [-.68,-.23]){
    ellipsoid(dog,[.14,.105,.31],[x,.105,.33],tan);
    ellipsoid(dog,[.14,.09,.15],[x,.087,.55],white);
    for(let i=0;i<3;i++)box(dog,[.012,.025,.045],[x-.065+i*.061,.124,.66],'#b3ab97');
  }
  ellipsoid(dog,[.25,.11,.2],[.64,.11,.31],tan);
  ellipsoid(dog,[.16,.09,.12],[.68,.085,.46],white);
  const headStart=dog.children.length;
  ellipsoid(dog,[.29,.23,.26],[-.46,.31,.27],black);
  ellipsoid(dog,[.18,.14,.16],[-.46,.19,.465],white);
  // The broad white blaze, russet cheeks, and hanging dark ears.
  ellipsoid(dog,[.065,.19,.065],[-.46,.34,.494],white);
  ellipsoid(dog,[.1,.065,.045],[-.615,.325,.468],tan);
  ellipsoid(dog,[.1,.065,.045],[-.305,.325,.468],tan);
  for(const x of [-.75,-.17]){
    const ear=ellipsoid(dog,[.115,.255,.17],[x,.255,.285],black);ear.rotation.z=x<-.4?-.3:.3;
    ellipsoid(dog,[.07,.15,.11],[x,.145,.32],'#463a2b');
  }
  ellipsoid(dog,[.088,.055,.055],[-.46,.198,.617],'#171e1c');
  for(const x of [-.59,-.33]){const eye=box(dog,[.085,.016,.022],[x,.31,.517],'#171e1c');eye.rotation.z=x<-.4?-.12:.12;}
  const head=new THREE.Group(),pivot=new THREE.Vector3(-.46,.2,.3),headParts=dog.children.slice(headStart);
  head.position.copy(pivot);dog.add(head);headParts.forEach(part=>{part.position.sub(pivot);head.add(part);});
  const tail=new THREE.Group();tail.position.set(.66,.23,-.18);dog.add(tail);
  pipe(tail,[[0,0,0],[.3,-.06,0],[.41,-.11,.22],[.34,-.15,.42]],.10,black);
  pipe(tail,[[.37,-.14,.34],[.34,-.15,.45],[.25,-.15,.49]],.092,white);
  dog.userData.head=head;dog.userData.tail=tail;
  // Coarse fur facets around the ruff and spine give the silhouette texture.
  for(let i=0;i<9;i++){
    const tuft=mesh(dog,new THREE.IcosahedronGeometry(.10,0),i<3?white:black,[-.32+i*.12,.57+Math.sin(i)*.025,-.02]);
    tuft.scale.set(1,.5,.85);
  }
  return dog;
}

/** A low-poly 2015 Iron 883: peanut tank, V-twin, mag wheels, twin chrome pipes. */
/*
                              ___
                             / _/
                    ____    / /
                 __/ __ \_____/|
                /_  /  \__   / |
              .-._\_/_____\_/_.-.
             ( (_) )       ( (_) )
              '---'         '---'

        883 cc. No particularly urgent destination.
*/

/** Detailed Iron 883, keeping the cabin module's existing factory name. */
export function createIron883(options = {}) {
  return createDetailedIron883({
    quality: 'high',
    finish: 'denim',
    optimize: true,
    mirrors: 'drop',

    // Explicit options passed by the scene override these defaults.
    ...options,
  });
}
