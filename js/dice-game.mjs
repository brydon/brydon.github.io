import * as THREE from './vendor/three.module.min.js';
import {createDiceTray} from './dice-tray.mjs';
import {animateRoll,createRoll,REST_HEIGHT,ROLL_MS} from './dice-motion.mjs';
import {createD20} from './cabin-shelf-props.mjs';
import {rollD20,dinerFrame,DINER_BEATS} from './d20-state.mjs';

export function createDiceGame(dialog,{onRoll,onResult,onDim,onStatic,random=Math.random}){
  const $=selector=>dialog.querySelector(selector),canvas=$('#dice-canvas'),stage=$('#dice-content'),roll=$('#dice-roll'),status=$('#dice-status');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)'),model=createD20(4),world=new THREE.Scene(),camera=new THREE.PerspectiveCamera(29,1,.01,10);
  const renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'low-power'});
  renderer.setPixelRatio(Math.min(devicePixelRatio||1,2));renderer.outputColorSpace=THREE.SRGBColorSpace;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.2;
  const {tray,track}=createDiceTray();
  const face=value=>model.userData.faces.find(face=>face.value===value).orientation;
  model.quaternion.copy(face(20));model.position.z=REST_HEIGHT;
  camera.position.set(0,-.25,1.19);camera.lookAt(0,0,0);
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFShadowMap;
  const key=new THREE.DirectionalLight('#fff0d5',3.2);key.position.set(-.43,.3,1.15);key.castShadow=true;
  key.shadow.mapSize.set(1024,1024);
  Object.assign(key.shadow.camera,{left:-.4,right:.4,top:.4,bottom:-.4,near:.1,far:2});
  key.shadow.camera.updateProjectionMatrix();key.shadow.normalBias=.001;key.shadow.radius=8;
  const fill=new THREE.DirectionalLight('#ddd6ff',1.0);fill.position.set(2,-2,1);
  world.add(tray,model,key,fill,new THREE.HemisphereLight('#fff3da','#afa1ad',1.55));
  let raf=0,last=0,motion=null,story=null,shown=false,lost=false,cancelSound=()=>{},lastGrain=-1;
  const noise=$('#diner-static'),grain=noise.getContext('2d'),pixels=grain.createImageData(160,90);
  noise.width=160;noise.height=90;
  function resize(){
    const {width,height}=stage.getBoundingClientRect();if(!width||!height)return;
    renderer.setSize(width,height,false);camera.aspect=width/height;camera.updateProjectionMatrix();render();
  }
  function render(){if(shown&&!lost&&!story){track(model.position);renderer.render(world,camera);}}
  const observer=new ResizeObserver(resize);
  function result(value){
    model.quaternion.copy(face(value));model.position.set(0,0,REST_HEIGHT);
    status.textContent=value===20?'Natural 20.':'You rolled a '+value+'.';roll.setAttribute('aria-label','Roll the twenty-sided die. Last roll: '+value);onResult?.(value);
  }
  function beginStory(){
    story={elapsed:0,static:false,announced:-1};lastGrain=-1;dialog.classList.add('diner-mode');dialog.setAttribute('aria-labelledby','diner-title');
    $('#dice-content').hidden=true;$('#diner-scene').hidden=false;$('#diner-return').focus({preventScroll:true});
    $('#diner-text').replaceChildren();$('#diner-announcement').textContent='';onDim?.(0);
  }
  function paintStory(){
    const frame=dinerFrame(story.elapsed,reduced.matches);onDim?.(Math.min(1,story.elapsed/900));
    const container=$('#diner-text');
    frame.segments.forEach((segment,i)=>{
      let span=container.children[i];
      if(!span){span=document.createElement(segment.conclusion?'strong':'span');if(segment.paragraph)span.className='diner-paragraph';container.append(span);}
      if(span.textContent!==segment.text)span.textContent=segment.text;
    });
    const completed=frame.segments.findLastIndex((segment,i)=>segment.text.length===DINER_BEATS[i].text.length);
    if(completed>story.announced){$('#diner-announcement').textContent=DINER_BEATS.slice(story.announced+1,completed+1).map(beat=>beat.text).join('');story.announced=completed;}
    noise.hidden=!frame.static;
    if(frame.static&&!story.static){story.static=true;cancelSound();cancelSound=onStatic?.()||(()=>{});}
    if(frame.static&&(!reduced.matches||lastGrain===-1)&&Math.floor(story.elapsed/100)!==lastGrain){
      lastGrain=Math.floor(story.elapsed/100);
      // Low-contrast grain, with no full-screen light/dark flashes.
      for(let i=0;i<pixels.data.length;i+=4){const value=55+Math.floor(Math.random()*65);pixels.data[i]=pixels.data[i+1]=pixels.data[i+2]=value;pixels.data[i+3]=255;}
      grain.putImageData(pixels,0,0);noise.classList.toggle('still-grain',reduced.matches);
    }
    if(frame.done)close();
  }
  function frame(now){
    raf=0;if(!shown||document.hidden||lost)return;
    const dt=last?Math.min(100,now-last):0;last=now;
    if(motion){
      motion.elapsed+=dt;
      const t=Math.min(1,motion.elapsed/ROLL_MS);
      animateRoll(model,motion,t);
      if(t===1&&!motion.settled){result(motion.value);motion.settled=true;}
      if(t===1&&(motion.value!==20||motion.elapsed>=ROLL_MS+700)){
        const value=motion.value;motion=null;
        roll.removeAttribute('aria-disabled');
        if(value===20)beginStory();
      }
      render();
    }
    if(story){story.elapsed+=dt;paintStory();}
    if(shown&&(motion||story))raf=requestAnimationFrame(frame);
  }
  function resume(){last=0;if(shown&&!document.hidden&&!lost&&!raf&&(motion||story))raf=requestAnimationFrame(frame);}
  function stop(){if(raf)cancelAnimationFrame(raf);raf=0;last=0;cancelSound();cancelSound=()=>{};}
  function cleanup(){
    if(!shown)return;
    shown=false;stop();observer.disconnect();if(motion&&!motion.settled)result(motion.value);motion=null;story=null;roll.removeAttribute('aria-disabled');onDim?.(0);
    dialog.classList.remove('diner-mode');dialog.removeAttribute('aria-labelledby');$('#dice-content').hidden=false;$('#diner-scene').hidden=true;noise.hidden=true;
  }
  function close(){cleanup();if(dialog.open)dialog.close();}
  roll.addEventListener('click',()=>{
    if(motion||story||lost||!shown)return;
    const value=rollD20(random);
    motion={...createRoll(model,face(value)),value,elapsed:reduced.matches?ROLL_MS:0};
    const impacts=reduced.matches?[0]:motion.impacts.map(hit=>hit.time*ROLL_MS/1000);
    cancelSound();cancelSound=onRoll?.(impacts)||(()=>{});
    roll.setAttribute('aria-disabled','true');status.textContent='Rolling…';
    resume();
  });
  $('#dice-close').addEventListener('click',close);$('#diner-return').addEventListener('click',close);
  dialog.addEventListener('cancel',event=>{event.preventDefault();close();});dialog.addEventListener('close',cleanup);
  dialog.addEventListener('click',event=>{if(event.target===dialog&&!story)close();});
  document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();else{render();resume();}});
  canvas.addEventListener('webglcontextlost',event=>{event.preventDefault();lost=true;close();});
  canvas.addEventListener('webglcontextrestored',()=>{lost=false;});
  return {open(){shown=true;dialog.showModal();observer.observe(stage);resize();roll.focus({preventScroll:true});}};
}
