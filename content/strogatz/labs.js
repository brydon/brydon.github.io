'use strict';
(function () {
const blue='#285fbf',green='#087967',pink='#ab2c73',muted='#596577',light='#d5dce5';
const dot=(x,y,r=3,c=blue)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const line=(x,y,u,v,c=light,w=1.4)=>`<path d="M${x} ${y}L${u} ${v}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
const label=(x,y,s,c=muted,sz=12)=>`<text x="${x}" y="${y}" fill="${c}" font-size="${sz}" font-weight="550" text-anchor="middle">${s}</text>`;
const circle=(x,y,r,c=light)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${c}" stroke-width="1.4"/>`;
const svg=(w,h,s,alt)=>`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${alt}" xmlns="http://www.w3.org/2000/svg">${s}</svg>`;
const point=(x,y,r,a)=>[x+r*Math.cos(a),y-r*Math.sin(a)];
const seq=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('');
const signed=n=>String(n).replace('-','−');
const powers=n=>[-3,-2,-1,0,1,2,3].map(t=>{let a=2,b=t;for(let i=1;i<n;i++)[a,b]=[b,t*b-3*a];return b});
function phases(R){
 const r=Math.SQRT1_2;
 const f=a=>2*Math.cos(R*a)-2*r*Math.cos((R+1)*a)-(1-r*r)*r**R;
 return Array.from({length:R},(_,i)=>{
   let lo=i*Math.PI/R,hi=(i+1)*Math.PI/R;
   for(let j=0;j<56;j++){const mid=(lo+hi)/2;if(f(mid)*(-1)**i>0)lo=mid;else hi=mid}
   return (lo+hi)/2
 });
}
function compass(x,y,k){
 const a=k*Math.PI/2,b=point(x,y,20,a),p=point(...b,7,a+2.5),q=point(...b,7,a-2.5);
 return circle(x,y,25)+line(x,y,...b,pink,2.5)+line(...b,...p,pink,2.5)+line(...b,...q,pink,2.5)+dot(x,y,3,pink);
}
const trials=[[13,64,6998.66,12.9287,1.19614],[19,95,8469.58,20.0501,2.23895],[23,115,9114.1,23.7286,2.84765],[29,145,9802.12,28.0422,3.61421],[37,185,10409.44,32.1879,4.39998],[53,265,11107.64,37.3533,5.44065],[67,335,11455.22,40.0864,6.01716],[31,78,12179.72,46.2488,7.39853],[31,248,9846.45,28.3327,3.66757]];
const limits=[12557.438,49.4767758,8.123581443];
const controls={
 twist:['Multiply the three factors',['Experiment',['Original','Twisted'],1]],
 matrix:['Which point counts share a clue?',['Power',12,5]],
 channels:['Design the echoes',['Echoes to match',6,2]],
 orbits:['Follow the cards',['Steps',8,1],['Direction',['Forward','Reverse'],0]],
 displacement:['Fraction of the proposed limit',['Window / modes',trials.map(t=>t[0]+' / '+t[1]),6]],
 norms:['Read the size of u',['Multiplier',8,2]],
 tensor:['Choose the top row',['First digit',8,3,0],['Second digit',8,6,0]]
};
function draw(key,a,b) {
 let chart='',msg='',caption='';
 if(key==='twist'){
   const entries=a?[['−','−','0','1 + 2z + z²'],['0','0','−','1 + z²']]:[['+','−','0','1 − z²'],['0','0','+','1 − z²']];
   let z=label(68,16,'0')+label(107,16,'1')+label(146,16,'±i')+label(228,16,'Product');
   entries.forEach((row,i)=>{
     const y=42+i*37;z+=label(19,y+5,i?'B':'A',muted,14)+label(228,y+5,row[3],i?green:blue,15);
     row.slice(0,3).forEach((s,k)=>{z+=dot(68+39*k,y,13,s==='0'?light:s==='+'?green:pink)+label(68+39*k,y+5,s,s==='0'?muted:'white',16)});
   });
   chart=svg(290,103,z,a?'Twisted products differ by 2z':'Both products are one minus z squared');
   msg=a?'The coefficient of z is 2 in A and 0 in B.':'The same product comes from different signs.';
   caption='Columns show the signs at 0, 1 and the roots of x² + 1.';
 }
 if(key==='matrix'){
   const v=powers(a),distinct=new Set(v).size;
   chart='<table><thead><tr><th>Points</th><th>Cards</th><th>Clue</th></tr></thead><tbody>'+v.map((s,i)=>`<tr class="${v.indexOf(s)!==v.lastIndexOf(s)?'tie':''}"><td>${i+1}</td><td>${[1,3,3,4,3,3,1][i]}</td><td>${signed(s)}</td></tr>`).join('')+'</tbody></table>';
   msg=distinct===7?'All seven counts are distinguishable.':`Only ${distinct} distinct clues for seven counts.`;
   caption=`Power ${a} · The average over all 18 cards is ${(v.reduce((s,t,i)=>s+t*[1,3,3,4,3,3,1][i],0)/18).toLocaleString('en',{maximumFractionDigits:3})}.`;
 }
 if(key==='channels'){
   const ang=phases(a);
   let g=circle(68,74,59)+line(9,74,127,74)+line(68,15,68,133);
   for(const u of ang)for(const h of [u,-u]){let [x,y]=point(68,74,59,h);g+=line(68,74,x,y,blue,1.3)+dot(x,y,4,blue)}
   g+=dot(68,74,2.6,muted)+label(168,23,'Echo')+label(211,23,'Target')+label(264,23,'Sum');
   for(let k=1;k<=a+1;k++){
     const y=24+16*k,c=k>a?pink:green;
     g+=label(168,y,k,c)+label(211,y,signed((-(Math.SQRT1_2**k)).toFixed(3)),c)+label(264,y,signed(ang.reduce((s,v)=>s+2*Math.cos(k*v),0).toFixed(3)),c);
   }
   chart=svg(290,150,g,`${2*a} paths. The first ${a} echoes match, then the next one misses.`);
   msg=`${2*a} paths match ${a===1?'one echo':a+' echoes'}. Echo ${a+1} misses.`;
   caption='The sums use the actual angles found by solving the polynomial. Values shown to three decimals.';
 }
 if(key==='orbits'){
   const k=(b?8-a:a)%4;
   const cycles=[[1,2,4,8],[7,14,13,11]];
   let g='';
   for(let i=0;i<2;i++){
     const x=49+i*105,y=55;g+=circle(x,y,34);
     cycles[i].forEach((v,n)=>{const [u,w]=point(x,y,34,n*Math.PI/2);g+=dot(u,w,13,n===k?blue:'#eaf0f8')+label(u,w+4,v,n===k?'white':muted,13)});
   }
   g+=compass(251,55,k);
   chart=svg(290,112,g,`Cards ${cycles[0][k]} and ${cycles[1][k]}, relative turn ${['right','up','left','down'][k]}`);
   msg=`1 → ${cycles[0][k]} and 7 → ${cycles[1][k]}. The turn multiplies both arrows by ${['1','i','−1','−i'][k]}.`;
   caption=`${b?'Reverse':'Forward'} · ${a} ${a===1?'step':'steps'} of length log 2. ${k?'No cards are home.':'All eight cards are home.'}`;
 }
 if(key==='displacement'){
   const row=trials[a],ratios=limits.map((x,i)=>100*row[2+i]/x);
   chart=ratios.map((v,i)=>`<div class="barline"><span>Zero ${i+1}</span><div><i style="width:${v}%"></i></div><b>${v.toFixed(1)}%</b></div>`).join('');
   msg=`At window ${row[0]} with ${row[1]} positive modes, the third ratio is ${row[4].toFixed(3)} billion.`;
   caption='Each bar ends at 100% of its own prediction. The window parameter is exp(L).';
 }
 if(key==='norms'){
   let g=line(13,29,277,29)+seq(8,i=>dot(13+264*(i+1)/8,29,3,light));
   g+=line(13,29,13+264/2,29,blue,5)+dot(145,29,5,blue)+label(145,15,'Original · 1/2',blue);
   const x=13+264/2**a;
   g+=line(13,62,277,62)+line(13,62,x,62,green,5)+dot(x,62,5,green)+label(145,87,`Rescaled · 1/${2**a}`,green);
   chart=svg(290,96,g,'Sizes one half and one over '+(2**a));
   msg=(a&(a-1))===0?(a===1?'The starting ruler.':`A return. Apply squaring ${['','','once','','twice','','','','three times'][a]}.`):`No return. The exponent 1/${a} is unavailable.`;
   caption=`Time log ${a} ≈ ${Math.log(a).toFixed(3)}. The slider samples integer multipliers.`;
 }
 if(key==='tensor'){
   const ok=a%3===0&&b%3===0;
   let g=label(166,11,'Second digit',muted,11)+label(24,99,'First',muted,11)+label(24,112,'digit',muted,11);
   for(let i=0;i<9;i++){
     g+=label(95+18*i,30,i)+label(75,49+18*i,i);
     for(let j=0;j<9;j++)g+=dot(95+18*j,45+18*i,i%3===0&&j%3===0?5.6:3.6,i%3===0&&j%3===0?green:light);
   }
   g+=circle(95+18*b,45+18*a,8,blue);
   chart=svg(290,205,g,'Nine green pairs out of 81. Selected '+a+', '+b);
   msg=`3 × ${a} leaves ${3*a%9}. 3 × ${b} leaves ${3*b%9}. ${ok?'All 81 bottom rows work.':'No bottom row can fix this pair.'}`;
   caption='Green dots work for both curves. The blue ring marks your selection.';
 }
 return `<div class="graphic">${chart}</div><p class="outcome">${msg}</p><p class="caption">${caption}</p>`
}


function lab(key) {
 const [title,...settings]=controls[key];
 const ctrls=settings.map(([name,max,start,min=1],i)=>{
   const control=Array.isArray(max)?`<select name="c${i}">${max.map((x,k)=>`<option value="${k}"${k===start?' selected':''}>${x}</option>`).join('')}</select>`:
     `<input type="range" name="c${i}" min="${min}" max="${max}" value="${start}"><b class="number" aria-hidden="true">${start}</b>`;
   return `<label><span>${name}</span>${control}</label>`;
 }).join('');
 return `<section class="sample" data-key="${key}" aria-labelledby="experiment"><h3 id="experiment">${title}</h3><div class="settings" hidden>${ctrls}</div><div class="reply" aria-live="polite">${draw(key,...settings.map(s=>s[2]))}</div></section>`
}
if(typeof module!=='undefined')module.exports={lab,powers,phases,draw};
if(typeof document!=='undefined')document.querySelectorAll('.sample').forEach(el=>{
 const fields=[...el.querySelectorAll('input,select')],holder=el.querySelector('.reply');
 function refresh(){
   for(const f of fields)if(f.nextElementSibling)f.nextElementSibling.textContent=f.value;
   holder.innerHTML=draw(el.dataset.key,...fields.map(f=>Number(f.value)))
 }
 el.querySelector('.settings').hidden=false;
 el.addEventListener('input',refresh);
 el.addEventListener('change',refresh);
 refresh();
});
})();
