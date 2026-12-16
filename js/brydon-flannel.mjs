import * as THREE from './vendor/three.module.min.js';

function flannel(){
  // A broad taupe band and a narrower grey stripe in charcoal yarn.
  const yarn=Array.from({length:64},(_,i)=>{
    const d=Math.abs(i-31.5);
    return d<10?[117,113,99]:d<14?[75,76,68]:d>20&&d<24?[79,80,74]:[29,32,32];
  });
  const pixels=new Uint8Array(64*64*4);
  let i=0;
  for(const warp of yarn)for(const weft of yarn){
    for(let c=0;c<3;c++)pixels[i++]=(warp[c]+weft[c])/2;
    pixels[i++]=255;
  }
  const map=new THREE.DataTexture(pixels,64,64);
  map.colorSpace=THREE.SRGBColorSpace;
  map.wrapS=map.wrapT=THREE.RepeatWrapping;
  map.generateMipmaps=true;
  map.minFilter=THREE.LinearMipmapLinearFilter;
  map.magFilter=THREE.LinearFilter;
  map.needsUpdate=true;
  return new THREE.MeshStandardMaterial({map,side:THREE.DoubleSide,roughness:1});
}

// Stitch successive horizontal sections, bottom to top. Each sample gives x,y,z,u,v.
function panel(parent,material,rows,steps,sample,side=1){
  const position=[],uv=[],index=[];
  rows.forEach((row,j)=>{
    for(let i=0;i<=steps;i++){
      const [x,y,z,u=0,v=0]=sample(row,i/steps);
      const n=position.length/3;
      position.push(side*x,y,z);
      uv.push(u,v);
      if(i&&j)index.push(n-steps-2,n-steps-1,n-1,n-1,n-steps-1,n);
    }
  });
  const geometry=new THREE.BufferGeometry();
  geometry.setAttribute('position',new THREE.Float32BufferAttribute(position,3));
  geometry.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
  geometry.setIndex(side<0?index.reverse():index);
  geometry.computeVertexNormals();
  const mesh=new THREE.Mesh(geometry,material);
  mesh.castShadow=mesh.receiveShadow=true;
  parent.add(mesh);
  return mesh;
}

// Height, width and depth radii, optional centre offsets and neckline drop.
function ring([y,w,d,x=0,z=0,drop=0],t){
  const a=(t-.5)*Math.PI*2;
  return [x+w*Math.sin(a),y-drop*Math.max(0,Math.cos(a))**2,z+d*Math.cos(a),2*t,(y-.88)/.232];
}

// Height, width and depth radii, half-width of the opening.
const shirt=[
  [.775,.257,.168,.073],[.813,.254,.165,.072],[.898,.249,.161,.077],
  [.982,.246,.160,.075],[1.066,.248,.164,.068],[1.150,.257,.167,.071],
  [1.234,.248,.153,.078],[1.263,.226,.144,.081],[1.291,.178,.128,.090],
  [1.319,.128,.109,.096],[1.330,.110,.098,.096],
];

function overshirt(person,cloth,button,side){
  function fabric([y,w,d,opening],t){
    const edge=Math.asin(opening/w);
    const a=edge+(Math.PI-edge)*t;
    const hem=y===.775?.025*Math.sin(a)**4:0;
    return [w*Math.sin(a),y+hem,d*Math.cos(a),a*3/Math.PI,(y-.88)/.232];
  }
  panel(person,cloth,shirt,18,fabric,side);
  // Turn back the edges and follow the same curve up to the neck.
  function placket(row,t){
    const [x,y,z,u,v]=fabric(row,0);
    return [x-.013+.029*t,y,z+.013-.009*t,u-.205+.12*t,v];
  }
  panel(person,cloth,shirt.slice(0,-1),2,placket,side);
  if(side===1)for(const row of shirt.slice(1,7)){
    const [x,y,z]=placket(row,.48);
    const stud=new THREE.Mesh(new THREE.CylinderGeometry(.007,.007,.005,8),button);
    stud.rotation.x=Math.PI/2;
    stud.position.set(x,y,z+.002);
    person.add(stud);
  }
  // Patch pockets follow the chest and dip to a shallow point at the bottom.
  panel(person,cloth,[[1.068,.165,.007],[1.095,.166,.008],[1.168,.165,.009],[1.183,.163,.015]],6,
    ([y,d,lift],t)=>{
      const a=.415+.565*t;
      const dip=y===1.068?.015*(1-Math.abs(2*t-1)):0;
      return [.255*Math.sin(a),y-dip,d*Math.cos(a)+lift,a*3/Math.PI,(y-.82)/.232];
    },side);
  // Folded collar, from the two front points around to the nape.
  const lapel=[
    [[.084,1.276,.147],[.175,1.235,.131],[.170,1.282,.073],[.164,1.300,0],[.133,1.307,-.076],[.072,1.310,-.116],[0,1.310,-.131]],
    [[.085,1.309,.106],[.104,1.344,.059],[.112,1.354,.034],[.112,1.357,0],[.094,1.358,-.053],[.054,1.358,-.091],[0,1.358,-.105]],
  ];
  panel(person,cloth,lapel,6,(row,t)=>[...row[Math.round(6*t)],t*1.68,row===lapel[0]?.43:.85],side);
}

function sleeve(person,cloth,skin,side){
  const arm=new THREE.Group();
  arm.position.set(side*.25,1.19,0);
  person.add(arm);
  // Shoulder, elbow and cuff share one surface, local to the walk pivot.
  panel(arm,cloth,[
    [-.382,.046,.050,.053,.031],[-.380,.063,.066,.053,.031],
    [-.329,.066,.071,.054,.018],[-.324,.061,.068,.054,.018],
    [-.314,.072,.079,.054,.014],[-.284,.071,.081,.053,.004],
    [-.212,.077,.087,.048,-.014],[-.190,.074,.081,.047,-.016],
    [-.168,.080,.088,.043,-.016],[-.081,.081,.092,.032,-.009],
    [-.015,.084,.097,.013,0],[.030,.077,.088,-.008,0],
    [.062,.057,.063,-.031,0],[.087,.015,.025,-.060,0],[.088,0,0,-.061,0],
  ],14,ring,side);
  panel(arm,skin,[
    [-.520,0,0,.048,.057],[-.509,.029,.040,.048,.057],
    [-.474,.041,.057,.051,.054],[-.430,.044,.060,.053,.049],
    [-.389,.040,.048,.053,.032],[-.354,.042,.048,.053,.026],
  ],12,ring,side);
  const thumb=new THREE.Mesh(new THREE.SphereGeometry(1,10,6),skin);
  thumb.position.set(side*.024,-.445,.092);
  thumb.scale.set(.022,.045,.023);
  thumb.rotation.x=-.46;
  thumb.castShadow=thumb.receiveShadow=true;
  arm.add(thumb);
  return arm;
}

export function dressBrydon(person){
  const cloth=flannel();
  const skin=new THREE.MeshStandardMaterial({color:'#cd906e',roughness:.88});
  const tee=new THREE.MeshStandardMaterial({color:'#1c2123',roughness:1});
  const button=new THREE.MeshStandardMaterial({color:'#76664c',metalness:.4,roughness:.5});
  panel(person,skin,[
    [1.235,.129,.106],[1.301,.112,.097],[1.388,.098,.091],[1.55,.101,.094],
  ],24,ring);
  panel(person,tee,[
    [.79,.238,.152],[.905,.233,.149],[1.04,.228,.146],[1.16,.239,.152],
    [1.24,.210,.142],[1.287,.166,.125,0,0,.023],[1.320,.125,.113,0,0,.046],
    [1.323,.126,.115,0,0,.046],[1.333,.118,.106,0,0,.046],[1.332,.100,.089,0,0,.046],
  ],28,ring);
  return [-1,1].map(side=>{
    overshirt(person,cloth,button,side);
    return sleeve(person,cloth,skin,side);
  });
}
