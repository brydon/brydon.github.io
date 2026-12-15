import * as THREE from './vendor/three.module.min.js';
import {REST_HEIGHT} from './dice-motion.mjs';

const HALF_SIDE=Math.tan(Math.PI/8),FELT=.235;

// The texture of each rail follows its own long edge, including across the bevels.
function surface(width,height,paint){
  const canvas=document.createElement('canvas');canvas.width=width;canvas.height=height;
  paint(canvas.getContext('2d'),width,height);
  const map=new THREE.CanvasTexture(canvas);map.colorSpace=THREE.SRGBColorSpace;map.anisotropy=4;
  return map;
}

function walnut(c,w,h){
  c.fillStyle='#693820';c.fillRect(0,0,w,h);
  for(let i=0;i<1400;i++){
    const y=Math.random()*h,drift=Math.sin(y/32)*13;
    c.strokeStyle=i%3?'#2710061a':'#ffc9801a';c.lineWidth=.4+Math.random()**4*4;
    c.beginPath();c.moveTo(0,y);
    c.bezierCurveTo(w*.24,y+drift+Math.random()*4,w*.71,y-10-drift,w,y+Math.sin(y/30)*8);
    c.stroke();
  }
}

function felt(c,w,h){
  const fibres=c.createImageData(w,h);
  for(let i=0;i<fibres.data.length;i+=4){
    const shade=(Math.random()-.5)*40;
    fibres.data[i]=28+shade;fibres.data[i+1]=81+shade;fibres.data[i+2]=74+shade;fibres.data[i+3]=255;
  }
  c.putImageData(fibres,0,0);c.translate(w/2,h/2);
  // Darken the nap where it meets the wooden walls, with a fine stitched seam.
  for(let i=0;i<8;i++){
    const shade=c.createLinearGradient(0,h*.36,0,h/2);
    shade.addColorStop(0,'#03151100');shade.addColorStop(.75,'#03151132');shade.addColorStop(1,'#020f0ec9');
    c.fillStyle=shade;c.fillRect(-w/2,h*.36,w,h*.14);
    c.rotate(Math.PI/4);
  }
  const edge=h*.458;
  const seam=new Path2D();
  for(let i=0;i<8;i++){
    const angle=(2*i+1)*Math.PI/8,r=edge/Math.cos(Math.PI/8);
    seam.lineTo(r*Math.cos(angle),r*Math.sin(angle));
  }
  seam.closePath();c.setLineDash([9,7]);c.lineWidth=3;c.strokeStyle='#091e1aaa';c.stroke(seam);
  c.translate(0,-1.5);c.lineWidth=2;c.strokeStyle='#cbb88b99';c.stroke(seam);
}

// A mitred cross section, swept around the eight sides. Z=0 is the playable floor.
function rails(){
  const profile=[[.235,0],[.235,.034],[.238,.039],[.242,.041],[.252,.041],[.254,.041],
    [.264,.041],[.270,.037],[.272,.032],[.272,-.016],[.269,-.021],[.264,-.024]];
  const positions=[],uv=[],woodIndices=[],brassIndices=[];
  const geometry=new THREE.BufferGeometry();
  for(let side=0;side<8;side++){
    const angle=side*Math.PI/4,cos=Math.cos(angle),sin=Math.sin(angle);
    for(let i=1;i<profile.length;i++){
      const n=positions.length/3;
      for(const [r,z] of [profile[i-1],profile[i]])for(const end of [-1,1]){
        const y=r*HALF_SIDE*end;
        positions.push(r*cos-y*sin,r*sin+y*cos,z);
        uv.push(.5+y/.235,(i<8?z+r-.235:.144-z)*4+side*.045);
      }
      const indices=i===5?brassIndices:woodIndices;
      indices.push(n,n+2,n+1,n+1,n+2,n+3);
    }
  }
  geometry.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
  geometry.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
  geometry.setIndex(woodIndices.concat(brassIndices));
  geometry.addGroup(0,woodIndices.length,0);
  geometry.addGroup(woodIndices.length,brassIndices.length,1);
  geometry.computeVertexNormals();
  const wood=new THREE.MeshStandardMaterial({map:surface(768,512,walnut),roughness:.54});
  const brass=new THREE.MeshStandardMaterial({color:'#e5ac5c',roughness:.34,metalness:.43});
  const frame=new THREE.Mesh(geometry,[wood,brass]);
  frame.receiveShadow=frame.castShadow=true;
  return frame;
}

export function createDiceTray(){
  const tray=new THREE.Group();
  const floor=new THREE.CircleGeometry(FELT/Math.cos(Math.PI/8),8,Math.PI/8);
  // Map the octagon's straight edges to the edges of the felt texture.
  const uv=floor.attributes.uv,position=floor.attributes.position;
  for(let i=0;i<uv.count;i++)uv.setXY(i,.5+position.getX(i)/(2*FELT),.5+position.getY(i)/(2*FELT));
  const liner=new THREE.Mesh(floor,new THREE.MeshStandardMaterial({map:surface(1024,1024,felt),roughness:1}));
  liner.receiveShadow=true;
  tray.add(rails(),liner);

  // Soft contact darkening fades as the die rises above its directional shadow.
  const shade=surface(128,128,c=>{
    const grad=c.createRadialGradient(64,64,0,64,64,64);
    grad.addColorStop(0,'#06110eff');grad.addColorStop(.5,'#06110eb0');grad.addColorStop(1,'#06110e00');
    c.fillStyle=grad;c.fillRect(0,0,128,128);
  });
  const contact=new THREE.Mesh(new THREE.PlaneGeometry(.202,.202),new THREE.MeshBasicMaterial({map:shade,transparent:true,depthWrite:false}));
  tray.add(contact);
  return {tray,track({x,y,z}){
    contact.position.set(x,y,.0002);
    contact.material.opacity=.84*Math.exp(-20*Math.max(0,z-REST_HEIGHT));
  }};
}
