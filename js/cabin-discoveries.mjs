import {DISCOVERIES} from './cabin-notes.mjs';
import {REWARD_CODE} from './cabin-reward.mjs';

function link(href,content){
  const a=document.createElement('a');
  a.href=href;a.target='_blank';a.rel='noopener noreferrer';a.append(content);
  return a;
}

// Keep the sign's two lines of type selectable as one continuous code.
function signFace(title){
  const paper=document.createElement('div'),heading=document.createElement('h2');
  const code=document.createElement('code'),contact=document.createElement('p'),thanks=document.createElement('em');
  heading.textContent=title;
  code.textContent=REWARD_CODE;
  contact.append(link('/contact.html','Contact me'),' with this code');
  thanks.textContent='and thanks for taking the time to look around!';
  paper.append(heading,code,contact,thanks);
  return paper;
}

export function createDiscoveryViewer(dialog){
  const object=dialog.querySelector('figure');
  dialog.querySelector('button').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',event=>{if(event.target===dialog)dialog.close();});

  return function discover(id,scene){
    scene.clearKeys();
    const item=DISCOVERIES[id];
    dialog.setAttribute('aria-label',item.title);
    object.className=id;
    if(id==='reward-sign'){
      object.replaceChildren(signFace(item.title));
    }else{
      let art;
      if(item.canvas){
        art=item.canvas(scene);
        art.setAttribute('role','img');art.setAttribute('aria-label',item.alt);
      }else{
        art=new Image();
        art.alt=item.alt;
        art.src=typeof item.src==='function'?item.src(scene):item.src;
      }
      object.replaceChildren(item.linkOriginal?link(item.src,art):art);
      if(id==='wall-poster')object.append(link('https://fishbase.se/glossary/Glossary.php?language=english&q=Red+herring&sc=is','FishBase'));
      if(item.caption||id==='couple-portrait'){
        const caption=document.createElement('figcaption');
        caption.textContent=item.caption||item.title;
        object.append(caption);
      }
    }
    if(!dialog.open)dialog.showModal();
  };
}
