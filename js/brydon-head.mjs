import * as THREE from './vendor/three.module.min.js';

const {sin,cos,abs,PI,pow}=Math;
const {lerp,clamp,smoothstep}=THREE.MathUtils;
const color=hex=>new THREE.Color(hex);
const bump=(x,w)=>Math.exp(-((x/w)**2));

// Sections in millimetres relative to eye level. The chin comes forward as
// the jaw tapers, while the cranium is fuller behind the ears.
// y, half-width, centre z, front z, back z
const profile=[
  [-233,0,112,112,112],[-229,44,103,155,55],[-219,75,87,177,5],
  [-201,105,56,187,-44],[-178,128,37,185,-83],[-154,140,18,180,-109],
  [-132,145,5,187,-129],[-107,149,-2,187,-147],[-82,154,-7,184,-165],
  [-55,161,-10,180,-179],[-32,165,-12,177,-191],[-8,164,-12,175,-198],
  [17,163,-12,178,-203],[37,164,-12,181,-204],[72,162,-13,178,-201],
  [105,159,-16,170,-193],[133,153,-18,158,-183],[157,143,-20,141,-170],
  [181,127,-21,114,-155],[202,103,-22,83,-135],[217,74,-22,53,-105],
  [228,38,-22,16,-63],[232,0,-22,-22,-22]
];
// Bridge, tip, and underside. Each row gives height, projection and width.
const nose=[[-91,0,12],[-87,15,14],[-81,31,21],[-75,42,25],[-68,50,26],
  [-61,48,26],[-52,44,24],[-32,33,21],[-9,21,19],[15,11,20],[40,0,24]];

function section(rows,y){
  const i=rows.findIndex(row=>row[0]>=y);
  if(i<=0)return i===0?rows[0]:rows.at(-1);
  const a=rows[i-1],b=rows[i],t=(y-a[0])/(b[0]-a[0]);
  return a.map((value,j)=>lerp(value,b[j],t));
}

// Shared by the skin, eyes, lips and beard so the details hug the cheek
// from any camera direction, including the profile seen from the motorcycle.
function relief(x,y){
  const d=abs(x);
  const socket=-10*bump(d-66,44)*bump(y+4,19);
  const lid=5*bump(d-66,26)*bump(y+5,13)-1.8*bump(d-68,30)*bump(y+23,6);
  const cheek=13*bump(d-105,45)*bump(y+46,30);
  const brow=10*bump(d-57,59)*bump(y-24,16);
  if(y<-91||y>40)return cheek+brow;
  const [,depth,width]=section(nose,y);
  return socket+lid+cheek+brow+depth*bump(x,width)+19*bump(d-25,13)*bump(y+75,10);
}
function surface(a,y,extra=0){
  const [,w,mid,front,back]=section(profile,y),c=cos(a),s=sin(a),x=w*s;
  const z=c>0?mid+(front-mid)*pow(c,.8)+relief(x,y):mid+(mid-back)*c;
  return [x+extra*s,y,z+extra*c];
}
function face(x,y,extra=0){
  const [,w]=section(profile,y);
  return [x,y,surface(Math.asin(clamp(x/w,-1,1)),y)[2]+extra];
}

// Batch the curved patches by finish. Each patch can have its own vertex
// colours without adding a draw call per eyebrow, strand or glasses hinge.
function surfaceBatch(head,name,options={}){
  const positions=[],colors=[],indices=[];
  function patch(cols,rows,shade,point){
    for(let j=0;j<=rows;j++)for(let i=0;i<=cols;i++){
      const u=2*i/cols-1,v=j/rows,n=positions.length/3;
      positions.push(...point(u,v,j));
      const tint=typeof shade==='function'?shade(u,v,j):shade;
      colors.push(tint.r,tint.g,tint.b);
      if(i&&j)indices.push(n-cols-2,n-cols-1,n,n-cols-2,n,n-1);
    }
  }
  function finish(offsetY=0){
    const g=new THREE.BufferGeometry();
    g.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
    g.setAttribute('color',new THREE.Float32BufferAttribute(colors,3));
    g.setIndex(indices);g.scale(.001,.001,.001);g.computeVertexNormals();
    const material=new THREE.MeshStandardMaterial({vertexColors:true,side:THREE.DoubleSide,roughness:.84,...options});
    const part=new THREE.Mesh(g,material);part.name=name;
    part.position.y=offsetY;
    part.castShadow=part.receiveShadow=!material.transparent;
    head.add(part);
  }
  return {patch,finish};
}

const skin=color('#bf8b69');

function sculptFace(patch){
  const shadow=color('#916448');
  // Denser sampling around the nose and lids; the back needs fewer facets.
  const heights=[...new Set([...profile,...nose].map(row=>row[0]).concat([-25,-20,-15,-4,0,6,10,26,48,-42,-65]))].sort((a,b)=>a-b);
  const angle=u=>PI*u*(.29+.71*abs(u));
  patch(76,heights.length-1,(u,v,j)=>{
    const y=heights[j],x=abs(surface(angle(u),y)[0]);
    const shade=.17*bump(x-65,45)*bump(y+2,23)+.36*bump(x,40)*bump(y+87,9)
      +.14*bump(x-24,11)*bump(y+45,27)+.31*bump(y-138,22);
    return skin.clone().lerp(shadow,shade);
  },(u,v,j)=>surface(angle(u),heights[j]));

  for(const side of [-1,1]){
    // Ears with a rolled rim, darker concha and separate lobe.
    const ear=[[0,10],[.48,13],[.68,24],[.83,27],[1,11],[.8,-10],[0,-18]];
    patch(20,ear.length-1,(u,v)=>shadow.clone().lerp(skin,Math.min(1,v*2.6)),(u,v,j)=>{
      const [r,z]=ear[j],x=cos(u*PI)*r,y=sin(u*PI)*r;
      return [side*(167+27*x+5*y),-31+49*y,z-9-12*x];
    });
    patch(12,4,color('#76503c'),(u,v)=>face(side*(20+u*8),-80-2*Math.sqrt(1-u*u)*(1-2*v)+2*u,1.8));
  }

  // Small freckle just beyond the left lens.
  patch(10,2,color('#946b50'),(u,v)=>face(118+2.4*u,-62+2.1*(2*v-1)*Math.sqrt(1-u*u),1.5));

  // The moustache covers the top lip. Only a narrow crease and the soft
  // underside of the lower lip are visible above the chin.
  const mouth=x=>-123+4*x*x+1.7*x+.6*cos(7*x);
  patch(26,2,color('#8d6349'),(u,v)=>face(61*u,mouth(u)+7*v,6));
  patch(26,4,(u,v)=>color('#a97455').lerp(color('#95644b'),v),(u,v)=>
    face(61*u,mouth(u)-11*(1-u*u)*(1-v),4+4*sin(PI*v)*(1-u*u)));
  patch(26,1,color('#62412e'),(u,v)=>face(61*u,mouth(u)+(v-.5)*(3-2*u*u),8));
}

function eyes(patch){
  for(const side of [-1,1]){
    const center=side*66,width=31.5;
    const lid=(u,top)=>-6+.45*u+(top?10-1.9*u:-7.8)*pow(Math.max(0,1-u*u),.74);
    function eye(u,y,d){
      return face(center+side*u*width,y,d+3.8*(1-u*u)*bump(y+5,18));
    }
    patch(18,6,(u,v)=>color('#d1c4b1').multiplyScalar(1-.44*v*v),(u,v)=>
      eye(u,lerp(lid(u,false),lid(u,true),v),1));
    // Clip the irises to the almond-shaped opening between the lids.
    for(const [radius,d,tint] of [[12.8,2,'#574933'],[7,3,'#241e17']]){
      patch(16,5,(u,v)=>color(tint).multiplyScalar(1.18-v*.74),(u,v)=>{
        const q=(u*radius-1)/width,h=radius*Math.sqrt(1-u*u);
        return eye(q,lerp(Math.max(-5-h,lid(q,false)),Math.min(-5+h,lid(q,true)),v),d);
      });
    }
    patch(8,2,color('#fff2d8'),(u,v)=>eye((2.5*u-1-side*4)/width,-1+2.5*(2*v-1)*Math.sqrt(1-u*u),4));
    // A fine shadow just inside the top lid.
    patch(22,1,(u,v)=>skin.clone().multiplyScalar(.28+.34*v),
      (u,v)=>eye(u,lid(u,true)+(v-.45)*(2.7-u*u),3.5));
    // Low, slightly swept brows, thinning out at the temples.
    patch(38,4,(u,v)=>color('#684830').lerp(skin,.06+.32*v**4+.15*abs(u)**4+.04*sin(44*u-5*v)),(u,v)=>{
      const h=35+4*cos(2.6*u)-3*u+side*1.4;
      const thickness=(13.5-3*u)*(1-u**6)+.76*sin(31*u-v*4);
      return face(side*(72+51*u),h+(v-.5)*thickness,2+1.6*sin(PI*v));
    });
  }
}

function facialHair(patch){
  // Beard edge, from below the lip around the jaw to the sideburn and nape.
  // Each pair gives the angle around the head and the height of the cheek line.
  const cheekLine=[[0,-134],[.19,-132],[.32,-127],[.41,-113],[.49,-96],
    [.68,-85],[.94,-66],[1.16,-43],[1.32,-18],[1.39,16],[1.54,11],
    [1.64,-69],[1.85,-137],[2.16,-189],[2.5,-220],[PI,-233]];
  const brown=color('#644733'),ginger=color('#9a6e4a'),straw=color('#bc926a');
  function beardTone(a,v){
    const edge=.48+.07*sin(6*v+3*a)+.036*sin(29*a-7*v);
    const fair=1-smoothstep(abs(a),edge-.42,edge+.5);
    const base=brown.clone().lerp(ginger,fair).lerp(straw,.16*fair*bump(v-.45,.27));
    const fade=smoothstep(v,.72,1)*smoothstep(abs(a),.39,.73)*(1-smoothstep(abs(a),1.18,1.48));
    const lipShadow=.32*bump(a,.25)*bump(v-.94,.17);
    return base.multiplyScalar(.78+.22*smoothstep(v,0,.28)-lipShadow).lerp(skin,.8*fade);
  }
  function beardPoint(a,v,lift=0){
    const top=section(cheekLine,abs(a))[1]+2*sin(57*a)+sin(101*a);
    const y=lerp(-233,top,v);
    const chin=bump(a,.72);
    const volume=1+sin(PI*v)*(5+5*chin);
    const p=surface(a,y,(volume+lift)*smoothstep(v,0,.14));
    p[1]-=(7+lift)*(1-v)**2;
    return p;
  }
  patch(128,19,(u,v)=>beardTone(u*PI,v),(u,v)=>beardPoint(u*PI,v));

  // Local seed keeps the grain of the beard fixed as the camera moves.
  let seed=2718;
  function random(){
    seed=(Math.imul(1664525,seed)+1013904223)>>>0;
    return seed/4294967296;
  }
  // Short, overlapping hairs follow the jaw and feather the upper edge.
  for(let i=0;i<2200;i++){
    const a=(random()-.5)*3.36,v=.13+random()*.93;
    const length=.029+random()*.05,halfWidth=.005+random()*.007;
    const lean=.015*sin(a)+.022*(random()-.5);
    const tone=beardTone(a,v-.08).multiplyScalar(.56+.94*random());
    patch(1,1,tone,(u,t)=>beardPoint(a-lean*(1-t)+u*halfWidth*(.1+.9*t),v-length*(1-t),1.7-t*.8));
  }

  // The moustache falls over the lip, blending into the beard at both corners.
  function moustache(side,t,v,lift=0){
    const upper=-90+3*sin(t*PI)-21*t*t,lower=-121+2*sin(t*PI)-18*t**3;
    const depth=(10+9*sin(PI*v)+2*(1-t))*(1-smoothstep(t,.64,1)*.78);
    return face(side*t*89,lerp(lower,upper,v),depth+lift);
  }
  for(const side of [-1,1]){
    patch(24,7,(u,v)=>ginger.clone().lerp(brown,.32+.32*(1-v)),(u,v)=>moustache(side,(u+1)/2,v));
    for(let i=0;i<170;i++){
      const t=random()*.94,v=.32+random()*.68;
      const length=Math.min(v+.055,.19+random()*.4);
      const hue=ginger.clone().lerp(brown,.1+.64*random());
      patch(1,1,hue,(u,k)=>moustache(side,t+.064*(1-k)+.014*u*k,v-length*(1-k),2.7-k));
    }
  }
}

// Sweep an elliptical cross-section along a path. The changing radius and
// local surface normal let a lock of hair twist and narrow towards its tip.
function sweep(patch,points,shade,normal,depth,steps=12,closed=false){
  const curve=new THREE.CatmullRomCurve3(points.map(p=>new THREE.Vector3(...p)),closed);
  let center,wide,lift;
  patch(10,steps,shade,(u,v)=>{
    if(u===-1){
      const t=v*(points.length-(closed?0:1)),i=Math.floor(t)%points.length;
      const radius=lerp(points[i][3],points[(i+1)%points.length][3],t%1);
      center=curve.getPoint(v);
      const dir=curve.getTangent(v);
      wide=dir.clone().cross(normal(center)).normalize();
      lift=wide.clone().cross(dir).multiplyScalar(depth*radius);
      wide.multiplyScalar(radius);
    }
    return center.clone().addScaledVector(wide,cos(u*PI)).addScaledVector(lift,sin(u*PI)).toArray();
  });
  return curve;
}

function hair(patch){
  const hairline=[[0,139],[.4,142],[.85,116],[1.05,96],[1.21,55],[1.32,0],
    [1.55,18],[1.72,17],[1.86,-31],[2.24,-99],[PI,-133]];
  const roots=color('#30251e'),fade=color('#70523d');
  patch(96,20,(u,v)=>roots.clone().lerp(fade,.85*(1-v)**4).multiplyScalar(1+.11*sin(111*abs(u)+30*v)+.06*cos(84*v+15*u)),(u,v)=>{
    const a=u*PI,edge=section(hairline,abs(a))[1]+5*sin(4*a);
    const t=sin(smoothstep(v,0,1)*PI/2),y=lerp(edge,232,t);
    const puff=v===0?-4:(5+19*smoothstep(y,55,170)+3*cos(38*abs(a)+30*v)*t)*Math.sqrt(1-t*t);
    const p=surface(a,y,puff);
    p[1]+=14*t*t; p[0]-=6*t*t;
    return p;
  });
  function lock(hex,points){
    const hue=color(hex).multiply(color('#d8e1e6'));
    sweep(patch,points,(u,v)=>hue.clone().multiplyScalar(.7+.33*sin(PI*u)+.2*sin(16*u+3*v)+.13*v),
      p=>new THREE.Vector3(p.x,p.y*.78,p.z+22),.57,8);
  }
  // The longer crown meets a closely tapered undercut above the ears.
  for(const s of [-1,1]){
    lock('#443125',[[74*s,164,76,3],[119*s,163,66,19],[161*s,127,26,24],[166*s,87,-20,14],[159*s,55,-64,0]]);
    lock('#3e2c23',[[93*s,148,102,1],[139*s,135,84,18],[161*s,108,56,16],[175*s,86,10,0]]);
    lock('#453025',[[55*s,202,56,2],[105*s,196,37,16],[148*s,160,0,20],[154*s,131,-69,18],[122*s,68,-136,0]]);
    lock('#423022',[[24*s,220,-48,1],[92*s,204,-32,17],[127*s,168,-70,19],[123*s,126,-119,13],[85*s,79,-178,0]]);
  }
  // Side part, longer on top, with a few loose ends over the forehead.
  lock('#3d2c23',[[64,155,87,8],[30,202,95,44],[-44,221,63,47],[-118,178,17,37],[-169,99,-44,1]]);
  lock('#483126',[[61,175,61,6],[21,223,70,32],[-56,222,36,39],[-122,189,-30,23],[-151,136,-77,0]]);
  lock('#5b3e2d',[[64,146,126,6],[39,202,131,33],[-29,205,124,38],[-114,161,99,29],[-169,117,31,0]]);
  lock('#493022',[[70,136,137,7],[24,172,157,30],[-57,166,145,28],[-117,135,107,26],[-166,70,41,0]]);
  lock('#563928',[[59,148,136,4],[6,153,166,20],[-46,135,167,17],[-93,124,145,10],[-126,95,120,0]]);
  lock('#6d492d',[[53,140,143,3],[15,153,164,14],[-15,130,175,13],[-34,108,172,6],[-48,105,176,0]]);
  lock('#563a26',[[76,133,126,1],[66,175,129,12],[41,205,138,10],[20,227,108,0]]);
  lock('#583f2f',[[64,161,103,3],[100,168,103,28],[143,141,60,26],[169,89,9,16],[166,47,-26,0]]);
  lock('#492e21',[[63,137,137,2],[103,144,122,22],[143,115,91,25],[168,79,40,12],[169,50,13,0]]);
  lock('#483125',[[65,193,68,6],[113,181,54,24],[149,148,14,19],[179,119,-32,0]]);
  lock('#50382a',[[57,159,119,6],[57,207,106,24],[14,236,95,24],[-54,219,89,16],[-97,205,81,0]]);
  lock('#6b4730',[[23,181,135,3],[49,217,118,10],[34,242,95,12],[-8,249,68,0]]);
  lock('#483121',[[7,207,-79,12],[23,233,-29,22],[43,236,30,26],[70,223,85,17],[57,181,123,0]]);
  lock('#614432',[[56,164,130,4],[21,185,159,10],[-43,185,153,12],[-108,159,117,2]]);
  lock('#533828',[[67,146,121,5],[86,171,125,14],[133,155,88,14],[167,110,76,0]]);
  lock('#684431',[[94,141,120,2],[132,127,107,9],[160,99,87,8],[173,97,69,0]]);
  lock('#543726',[[49,156,129,4],[7,191,150,9],[-70,183,138,12],[-135,149,92,13],[-178,106,55,0]]);
  lock('#573725',[[71,147,133,4],[71,191,115,10],[58,231,91,11],[35,250,80,0]]);
  lock('#4e3425',[[78,135,113,7],[106,164,107,11],[159,134,68,14],[186,93,41,0]]);
  lock('#66432f',[[-56,150,139,3],[-117,128,120,10],[-151,102,82,8],[-165,65,60,0]]);
  // Break the skyline at the cowlick and above each temple.
  lock('#543923',[[58,159,99,7],[44,211,118,22],[16,242,104,21],[-23,253,86,9],[-63,240,60,0]]);
  lock('#583f2d',[[69,175,99,4],[61,216,104,12],[29,248,108,9],[7,264,84,0]]);
  lock('#604530',[[56,199,119,6],[26,222,125,16],[-22,248,92,12],[-55,262,56,0]]);
  lock('#4b3527',[[-35,196,113,4],[-71,209,106,10],[-117,194,95,9],[-142,171,99,0]]);
  lock('#463225',[[73,151,131,2],[103,166,111,10],[146,153,83,10],[177,126,71,0]]);
  lock('#543b26',[[81,171,108,7],[107,179,102,11],[136,168,95,9],[159,159,87,0]]);
  lock('#593c2a',[[-51,157,145,3],[-89,154,150,8],[-142,134,103,9],[-180,115,62,0]]);
}

function glasses(head){
  const lenses=surfaceBatch(head,'Lenses',{transparent:true,opacity:.042,depthWrite:false,roughness:.15});
  const frames=surfaceBatch(head,'Clear acetate',{transparent:true,opacity:.46,depthWrite:false,roughness:.16});
  const front=()=>new THREE.Vector3(0,0,1);
  const glint=color('#fffff9'),edge=color('#846d52');
  const amber=(u,v)=>edge.clone().lerp(glint,.15+.75*bump(u-.36,.2)+.08*cos(v*2*PI));
  for(const side of [-1,1]){
    const outline=[[17,19,6],[29,32,7],[81,38,7],[136,35,7],[149,24,7],[146,-13,5],
      [135,-44,5],[108,-53,4.5],[59,-54,4.5],[36,-47,5],[22,-22,5]];
    const rim=sweep(frames.patch,outline.map(([x,y,r])=>[side*x,y,207-x*x*.00155,r*.84]),amber,front,1.06,44,true);
    lenses.patch(44,1,color('#bfd8e0'),(u,v)=>v?rim.getPoint((u+1)/2).toArray():[side*83,-7,199]);
    const temple=[[147,25,174,8],[156,25,167,7],[169,20,100,4],[174,14,16,4],[168,-16,-43,4]];
    sweep(frames.patch,temple.map(([x,y,z,r])=>[x*side,y,z,r]),amber,()=>new THREE.Vector3(side,0,0),.7);
    sweep(frames.patch,[[side*154,25,170,3],[side*170,20,95,2.5],[side*174,14,10,2]],color('#53391b'),front,1,8);
    sweep(frames.patch,[[side*145,25,180,2.5],[side*152,25,179,2.5]],glint,front,1,1);
  }
  sweep(frames.patch,[[-19,16,209,6],[-11,22,211,5],[0,24,212,5],[11,22,211,5],[19,16,209,6]],amber,front,1.2);
  lenses.finish(-.005);frames.finish(-.005);
}

export function createBrydonHead(){
  const head=new THREE.Group();
  head.name='Brydon';
  head.position.set(0,1.615,.018);
  head.rotation.set(-.065,.10,-.025);
  const opaque=surfaceBatch(head,'Face and hair');
  sculptFace(opaque.patch);
  eyes(opaque.patch);
  facialHair(opaque.patch);
  hair(opaque.patch);
  opaque.finish();
  glasses(head);
  return head;
}
