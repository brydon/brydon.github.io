import * as THREE from './vendor/three.module.min.js';
import {finishGearMaterials} from './gear-materials.mjs';

// Horizontal shell sections, in millimetres at porch scale. +Z faces forward.
// Height, half width, nose, back, and the fore/aft centre of each ellipse.
// The jaw projects in front of the brow and the crown sweeps back over the nape.
const sections=[
  [0,142,190,-135,10],[9,151,205,-151,6],[18,155,216,-158,3],
  [25,157,222,-161,0],[45,164,235,-174,-2],[86,172,251,-194,-6],
  [114,176,249,-201,-8],[141,178,241,-205,-9],[163,179,233,-206,-10],
  [196,178,214,-204,-11],[221,174,199,-200,-12],[241,170,184,-195,-14],
  [268,162,161,-184,-16],[290,151,140,-170,-18],[310,136,117,-155,-19],
  [330,114,90,-134,-21],[346,87,61,-104,-22],[357,54,27,-73,-23],
  [362,27,2,-49,-23],[364,0,-23,-23,-23]
];

function shellPoint(angle,height,offset=0){
  const row=sections.findIndex(([y])=>y>=height),a=sections[Math.max(0,row-1)],b=sections[row];
  const t=row?(height-a[0])/(b[0]-a[0]):0;
  const at=i=>a[i]+(b[i]-a[i])*t;
  const c=Math.cos(angle),s=Math.sin(angle),center=at(4);
  // The neck opening rises toward the back, leaving a flat footprint at the chin.
  const rise=Math.max(0,-c)*Math.max(0,1-height/120)*28;
  return [(at(1)+offset)*s,height+rise,center+((c>0?at(2)-center:center-at(3))+offset)*c];
}

export function createHelmet(){
  const helmet=new THREE.Group();helmet.name='Riding helmet on the porch';
  const paint=(color,roughness,metalness=0)=>new THREE.MeshStandardMaterial({color,roughness,metalness,side:THREE.DoubleSide});
  const shell=paint('#363a40',.54,.18),rubber=paint('#101215',.89),trim=paint('#22252a',.38,.2);
  const shield=paint('#05070c',.16,.34),edge=paint('#535761',.36,.28);
  const latch=paint('#b3291b',.53);
  // Batch the shell panels, seals and vents by finish instead of rendering
  // each slat or panel as a separate object in the outdoor scene.
  const batches=new Map();
  function patch(material,columns,rows,point){
    if(!batches.has(material))batches.set(material,{positions:[],indices:[]});
    const {positions,indices}=batches.get(material);
    for(let j=0;j<=rows;j++)for(let i=0;i<=columns;i++){
      const n=positions.length/3;
      positions.push(...point(2*i/columns-1,j/rows,j));
      if(j&&i)indices.push(n-columns-2,n-columns-1,n,n-columns-2,n,n-1);
    }
  }
  // Wrap a series of [height, half-angle, stand-off] rows around the curved shell.
  function panel(material,rows,center=0,columns=24){
    patch(material,columns,rows.length-1,(u,v,j)=>{
      const [h,span,depth]=rows[j];
      return shellPoint(center+u*span,h,depth);
    });
  }
  panel(shell,sections.map(([y])=>[y,Math.PI,0]),0,48);
  panel(rubber,[[0,Math.PI,1],[4,Math.PI,3],[17,Math.PI,3],[21,Math.PI,.3]],0,48);
  panel(trim,[[20,Math.PI,2],[24,Math.PI,3],[27,Math.PI,.5]],0,48);
  patch(rubber,48,1,(u,v)=>shellPoint(u*Math.PI,0,-v*126));

  // The wraparound shield flares below the temples, tapering into the hinges.
  function visor(material,span,pad,offset){
    patch(material,40,10,(u,v)=>{
      const wing=Math.abs(u),lower=138+11*wing**2+42*wing**5+5*Math.exp(-90*u*u);
      const upper=238-9*wing**2-16*wing**6;
      const h=lower-pad+(upper-lower+2*pad)*v;
      return shellPoint(u*span,h,offset+5*Math.sin(Math.PI*v)+5*(1-wing**2));
    });
  }
  visor(rubber,1.49,7,3);
  visor(trim,1.465,3,6);
  visor(shield,1.45,0,9);

  // Lower edge of the flip-up face cover, with a pronounced cheek ridge.
  for(const side of [-1,1]){
    patch(rubber,22,1,(u,v)=>{
      const f=(u*side+1)/2;
      return shellPoint(side*(.15+1.56*f),33+155*f**3+4*v,2);
    });
    patch(shell,22,3,(u,v,j)=>{
      const f=(u*side+1)/2;
      return shellPoint(side*(.15+1.56*f),38+155*f**3+[0,5,13,24][j]*(1-f**3),[2,7,5,0][j]);
    });
    // A swept cover behind each pivot and a small pin near the shield's edge.
    panel(trim,[[169,.05,2],[181,.18,4],[206,.21,4],[224,.10,2]],side*1.63,14);
    function disc(material,angle,height,radius,depth){
      patch(material,24,1,(u,v)=>{
        const r=radius*(1-v);
        return shellPoint(side*angle+Math.cos(u*Math.PI)*r/178,height+Math.sin(u*Math.PI)*r,depth);
      });
    }
    disc(rubber,1.57,199,26,8);disc(trim,1.57,199,23,11);
    disc(edge,1.57,199,14,13);disc(trim,1.57,199,12,14);disc(rubber,1.57,199,6,15);
    disc(edge,1.08,182,3.6,18);disc(trim,1.08,182,2.2,19);
    panel(trim,[[40,.25,2],[47,.34,5],[70,.31,6],[77,.22,1]],side*1.78,14);
    panel(rubber,[[48,.21,6],[52,.22,7]],side*1.78,10);
    // The crease above the lower trim rises towards the back of the jaw.
    patch(shell,18,2,(u,v,j)=>{
      const f=(1+u*side)/2;
      return shellPoint(side*(.31+1.13*f),62+64*f**2+v*(7+16*f),[0,7,0][j]*Math.sin(Math.PI*f));
    });
  }

  // Chin intake, louvres, small red release, and the centre shield latch.
  panel(trim,[[49,.12,7],[61,.25,11],[101,.31,10],[116,.24,2]]);
  panel(rubber,[[64,.15,12],[75,.21,14],[101,.23,12]]);
  for(const h of [73,83,93])panel(trim,[[h,.18,15],[h+4,.19,16]]);
  panel(latch,[[17,.09,7],[24,.115,8],[35,.10,5]]);
  panel(rubber,[[126,.08,6],[138,.115,14],[149,.085,16]]);
  panel(edge,[[133,.055,14],[137,.065,16]]);

  // Crown intake and the rear exhaust lip follow the shell curvature.
  panel(trim,[[300,.22,4],[310,.29,11],[330,.36,14],[346,.4,8],[357,.36,1]]);
  panel(rubber,[[304,.19,9],[313,.235,14],[320,.20,16]]);
  panel(shell,[[316,.17,18],[326,.21,20],[341,.22,12]]);
  panel(rubber,[[237,.56,1],[247,.67,9],[253,.68,7]],Math.PI);
  panel(shell,[[248,.74,1],[251,.74,12],[257,.76,14],[269,.73,10],[292,.52,1]],Math.PI);

  // A small, curved brow badge. The lettering is drawn locally with the model.
  const badge=paint('#eeeeea',.48);
  panel(rubber,[[247,.12,1],[256,.26,1],[277,.26,1],[286,.12,1]]);
  panel(badge,[[249,.12,2],[257,.25,2],[276,.25,2],[284,.12,2]]);
  const letters={S:['111','100','111','001','111'],H:['101','101','111','101','101'],
    O:['111','101','101','101','111'],E:['111','100','111','100','111'],I:['1','1','1','1','1']};
  let left=-34;
  for(const letter of 'SHOEI'){
    const rows=letters[letter];
    rows.forEach((row,j)=>[...row].forEach((pixel,i)=>{
      if(pixel==='1')patch(rubber,1,1,(u,v)=>shellPoint((left+4*i+2+2.1*u)/161,272-3.6*j+3.65*v,3));
    }));
    left+=4*(rows[0].length+1);
  }

  for(const [material,{positions,indices}] of batches){
    const geometry=new THREE.BufferGeometry();
    geometry.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));
    geometry.setIndex(indices);geometry.scale(.001,.001,.001);geometry.computeVertexNormals();
    const part=new THREE.Mesh(geometry,material);
    if(material===shield)part.name='Black visor';
    helmet.add(part);
  }
  return finishGearMaterials(helmet);
}
