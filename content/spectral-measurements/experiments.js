'use strict';
(()=>{
const blue='#275fbb',green='#047766',pink='#ac286b',ink='#213145',soft='#526175',light='#d2dbe6',orange='#8c511b';
const make=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
const line=(x,y,u,v,c=light,w=1.15)=>`<path d="M${x} ${y} L${u} ${v}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
const dot=(x,y,c,r=3.4)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const ring=(x,y,r,c=light)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${c}" stroke-width="1.2"/>`;
const txt=(x,y,text,c=soft,s=12,anchor='middle')=>`<text x="${x}" y="${y}" fill="${c}" text-anchor="${anchor}" font-size="${s}">${text}</text>`;
const svg=(w,h,s,label)=>`<svg role="img" viewBox="0 0 ${w} ${h}" aria-label="${label}" xmlns="http://www.w3.org/2000/svg">${s}</svg>`;
const radial=(x,y,r,t)=>[x+r*Math.sin(t),y-r*Math.cos(t)];
const clocks=[[0,32,15,47],[20,12,15,47]],rad=Math.PI/180;
function plotClocks(k){
 let g='',rows=[];
 for(let row=0;row<2;row++){
  const cx=75+row*150,cy=75,c=row?pink:blue;
  g+=ring(cx,cy,60)+make(60,i=>line(...radial(cx,cy,i%5?56:52,i*6*rad),...radial(cx,cy,59,i*6*rad),i%5?light:soft,i%5?.9:1.45));
  for(const i of [0,15,30,45])g+=txt(...radial(cx,cy,69,i*6*rad).map((a,j)=>a+(j?3:0)),i,soft,8);
  const arr=clocks[row].map(v=>(v*k)%60).sort((a,b)=>a-b);
  rows.push(arr.join('  ·  '));
  for(let p of arr){
    const xy=radial(cx,cy,60,p*6*rad);
    g+=line(cx,cy,...radial(cx,cy,60,p*6*rad),c,2)+dot(...xy,c,3.9);
  }
  g+=dot(cx,cy,c,3)+txt(cx,165,rows[row],c,13);
 }
 return svg(300,172,g,'Clock A reads '+rows[0]+'. Clock B reads '+rows[1])+`<p class="verdict">${rows[0]===rows[1]?'The two photographs agree.':'These readings distinguish the two systems.'}</p>`;
}
const times=[2,3,4,5,6,7,9,11];
function cover(ns){
 const primes=[2,3,5,7,11];
 for(let k=1;k<=5;k++)for(let b=1;b<32;b++){
  const pp=primes.filter((_,i)=>b&(1<<i));
  if(pp.length===k&&ns.every(n=>pp.some(p=>n%p===0)))return pp;
 }
 return null;
}
const Y=(a,b)=>`<div class="decision"><span>${a}</span><b class="${b?'yes':'no'}">${b?'Yes':'No'}</b></div>`;
function schedule(ns){
 if(!ns.length)return '<p>Pick an observation time.</p>';
 const orig=cover(ns),red=ns.map(n=>n/(n%2?1:2)),short=cover(red);
 const split=ns.some(n=>n%2)&&(!short||short.length>2);
 return Y('Can you recover all four speeds?',orig.length>3)+Y('Can you recover distance to a split?',split)+`<p class="labnote">Smallest prime cover · ${orig.join(', ')}<br>After halving even times · ${red.join(', ')}<br>${short?'New prime cover · '+short.join(', '):'The reduced list includes 1, so no cover exists.'}</p>`
}
const fields=[3,5,7,9,11,13,25,27,49];
function elliptic(q,ns){
 if(!ns.length)return '<p>Choose at least one degree.</p>';
 const p=[3,5,7,11,13].find(p=>q%p===0),top=Math.floor(2*Math.sqrt(q)),square=Number.isInteger(Math.sqrt(q));
 let groups=[],best=ns.length;
 for(let t=top;t>=-top;t--){
  if(t%p===0&&!(t===0?(!square||p%4!==1):square?(t*t===4*q||p%3!==1&&t*t===q):p===3&&t*t===3*q))continue;
  let s=[2,t];
  for(let k=2;k<=7;k++)s.push(t*s[k-1]-q*s[k-2]);
  const vals=ns.map(n=>q**n+1-s[n]);
  for(const g of groups){
   const d=g.vals.filter((x,i)=>x!==vals[i]).length;
   best=Math.min(best,d);
   if(!d)g.tie=true;
  }
  groups.push({K:q+1-t,vals,tie:groups.some(g=>String(g.vals)===String(vals))});
 }
 const old=groups.find(g=>g.tie),tied=old?groups.filter(g=>String(g.vals)===String(old.vals)).map(g=>g.K):[];
 const field=f=>Number(f).toLocaleString('en-CA');
 const report=!best?'The original counts '+tied.join(' and ')+' give the same readings.':'Every original count is identifiable. '+(best<3?'One incorrect reading can still cause a decoding error.':'You can correct '+Math.floor((best-1)/2)+' wrong reading'+(best>=5?'s.':'.'));
 return `<p class="verdict">${report}</p><p class="labnote">Minimum number of differing readings · ${best}</p><div class="tablewrap" tabindex="0" role="region" aria-label="Point counts by extension degree"><table><thead><tr><th>Original</th>${ns.map(n=>'<th>Degree '+n+'</th>').join('')}</tr></thead><tbody>${groups.map(g=>`<tr class="${g.tie?'tied':''}"><th>${g.K}${g.tie?' *':''}</th>${g.vals.map(x=>'<td>'+field(x)+'</td>').join('')}</tr>`).join('')}</tbody></table></div><p class="labnote">Each row is a possible original count over a field of size ${q}. An asterisk marks a tie across all selected degrees.</p>`
}
const angles=[-2.461778105762,-1.643606887567,-.955316618125,-.553983647191,.553983647191,.955316618125,1.643606887567,2.461778105762];
function match(ids){
 if(!ids.length)return [[]];
 const [a,...others]=ids;
 return others.flatMap(b=>match(others.filter(v=>v!==b)).map(m=>[[a,b],...m]))
}
const pairs=match(angles.map((_,i)=>i)).map(rows=>{
 const gaps=rows.map(([i,j])=>Math.acos(Math.cos(angles[i]-angles[j]))/rad);
 const err=(Math.max(...gaps)-Math.min(...gaps))/4;
 return {rows,gaps,err};
}).sort((a,b)=>Math.round(a.err*1e7)-Math.round(b.err*1e7));
function pairing(index){
 const {rows,gaps,err}=pairs[index-1];
 let g=ring(82,84,71);
 rows.forEach(([i,j],a)=>{
  const c=[blue,green,pink,orange][a],p=radial(82,84,71,angles[i]),q=radial(82,84,71,angles[j]);
  g+=line(...p,...q,c,2.25)+dot(...p,c,4)+dot(...q,c,4);
  g+=line(186,45+a*24,201,45+a*24,c,3)+txt(263,49+a*24,gaps[a].toFixed(2)+'°',c,13,'end')
 });
 g+=txt(225,25,'Pair gaps',soft,13);
 return svg(286,165,g,'Four gaps of '+gaps.map(x=>x.toFixed(2)).join(', ')+' degrees')+
 `<p class="verdict">Minimum tolerance · ${err.toFixed(4)}°</p><p class="labnote">Pairing ${index} of 105 in order of increasing error. ${index<=3?'One of three tied for best.':'The best needs only '+pairs[0].err.toFixed(4)+'°.'}</p>`
}
function graph(which){
 const result=[['Baseline','−25/18','Every swing gets smaller.'],['Two crossings','−91/54','The first cycle repels. The second attracts.'],['Reversed stability','−1409/1890','The first cycle attracts. The second repels.']][which];
 const f=(w,x)=>w===0?-5*(x+2)/72:(x*x-.25)*(w===1?-(5/3+25*x/126):1+(1-x*x)*(20/3-35*x/36));
 const px=x=>153+126*x,py=y=>103-40*y;
 let g=line(25,103,281,103,soft)+line(27,14,27,190,soft);
 for(let y of [-2,-1,0,1,2])g+=txt(15,py(y)+4,y,soft,10);
 for(let i=0;i<5;i++)g+=txt(px(-1+i*.5),204,1+i*.5,soft,11);
 for(const w of which?[0,which]:[0]){
   const path=make(241,i=>{const x=i/120-1;return (i?'L':'M')+px(x).toFixed(2)+' '+py(f(w,x)).toFixed(2)});
   g+=`<path d="${path}" fill="none" stroke="${w?green:blue}" stroke-width="${w?2.6:2}"${!w&&which?' stroke-dasharray="4 3"':''}/>`
 }
 if(which)for(const x of [-.5,.5])g+=dot(px(x),103,pink,4.6);
 return svg(300,215,g,result[2])+`<p class="verdict">${result[2]}</p><div class="decision">Area<b>−5/18</b></div><div class="decision">Area weighted by u<b>−65/108</b></div><div class="decision">Area weighted by u²<b>${result[1]}</b></div><p class="labnote">Limiting displacement versus squared amplitude u. Blue shows the baseline. The graph uses the explicit polynomials, not a simulation of the tank.</p>`
}


function laws(deg){
 if(deg===45)return [1,1,1];
 const t=1-deg/45,z=Math.PI*t,u=Math.sin(z)/z,v=t**3,g=v*(1-u);
 return [1-g*(1+u*Math.cos(z)-2*u*u),1-g,1-v];
}
function random(r){
 const cols=[blue,pink,green],labels=['Haar U','Square','Cube / independent'];
 const px=x=>31+249*x/45,py=y=>147-y*133;
 let g='';
 for(let i=0;i<=4;i++)g+=line(31,py(i/4),280,py(i/4),light,.8)+txt(27,py(i/4)+3,i*25+'%',soft,9,'end');
 for(let x=0;x<=45;x+=9)g+=txt(px(x),161,x+'°',soft,10);
 g+=line(px(r),14,px(r),147,ink,1.2);
 const vals=laws(r);
 cols.forEach((c,k)=>{
  g+=`<path d="${make(181,i=>(i?'L':'M')+px(i/4).toFixed(2)+' '+py(laws(i/4)[k]).toFixed(2))}" fill="none" stroke="${c}" stroke-width="2.2"/>`+dot(px(r),py(vals[k]),c,3.8);
 });
 return svg(300,173,g,'Probability of fitting within the tolerance on the horizontal axis')+make(3,i=>`<div class="decision"><span style="color:${cols[i]}">${labels[i]}</span><b>${(100*vals[i]).toFixed(2)}%</b></div>`)+`<p class="labnote">Probability of fitting a product within ${r}° per point. Exact formulas, rounded to two decimal places.</p>`
}
const slider=(name,min,max,value,unit='')=>`<label class="range"><span>${name}</span><input type="range" min="${min}" max="${max}" value="${value}" data-unit="${unit}"><b aria-hidden="true">${value}${unit}</b></label>`;
const checkboxes=(nums,active)=>`<fieldset><legend>Choose any combination</legend><div class="pick">${nums.map(x=>`<label><input type="checkbox" value="${x}"${active.includes(x)?' checked':''}><span>${x}</span></label>`).join('')}</div></fieldset>`;
const select=(name,opts,active)=>`<label class="choice"><span>${name}</span><select>${opts.map(([k,text])=>`<option value="${k}"${k===active?' selected':''}>${text}</option>`).join('')}</select></label>`;
const experiments={
 clock:['Photograph both clocks',select('Seconds',[[1,'One'],[2,'Two'],[3,'Three'],[5,'Five'],[7,'Seven'],[15,'Fifteen']],1),plotClocks,[1]],
 powers:['Which times are enough?',checkboxes(times,[3,5]),schedule,[[3,5]]],
 local:['Count over larger fields',select('Field size',fields.map(v=>[v,v]),7)+checkboxes([2,3,4,5,6,7],[2,3]),elliptic,[7,[2,3]]],
 tensor:['Try all 105 pairings',slider('Pairing',1,105,1),pairing,[1]],
 dynamics:['Three return graphs',select('Graph',[[0,'Baseline'],[1,'Two crossings'],[2,'Reverse both']],1),graph,[1]],
 haar:['How often does a product fit?',slider('Tolerance',0,45,9,'°'),random,[9]]
};
function box(id){
 const [head,controls,fn,args]=experiments[id];
 return `<section class="lab" data-case="${id}" aria-label="${head}"><h3>${head}</h3><div class="controls" hidden>${controls}</div><div class="answer" aria-live="polite">${fn(...args)}</div></section>`
}
if(typeof module!=='undefined')module.exports={box,laws,elliptic,schedule,cover,pairs};
if(typeof document!=='undefined')document.querySelectorAll('.lab').forEach(el=>{
 const key=el.dataset.case;
 function refresh(){
  const inputs=Array.from(el.querySelectorAll('select,input[type=range]'));
  for(const input of inputs)if(input.type==='range'){
    input.nextElementSibling.textContent=input.value+input.dataset.unit;
    input.setAttribute('aria-valuetext',input.value+input.dataset.unit);
  }
  const args=inputs.map(x=>+x.value);
  if(el.querySelector('fieldset'))args.push(Array.from(el.querySelectorAll('input:checked'),x=>+x.value));
  el.querySelector('.answer').innerHTML=experiments[key][2](...args)
 }
 el.querySelector('.controls').hidden=false;
 el.addEventListener('input',refresh);el.addEventListener('change',refresh);refresh();
});
})();
