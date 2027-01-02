import path from 'node:path';
import {pathToFileURL} from 'node:url';
export async function runContentPage({send,evaluate,wait,root}) {
 const results=[];
 // CONTENT_PAGE=<name> checks one page, so the four can run side by side.
 const chosen=files=>files.filter(f=>!process.env.CONTENT_PAGE||f===process.env.CONTENT_PAGE+'.html');
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)});
 const open=async(file,width,height=900,hash='')=>{await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/content-page/pages',file)).href+hash});await wait(150);};
 const toEnd=async()=>{await evaluate(`scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})`);await wait(150);};
 const nudge=async()=>{await evaluate(`scrollBy({top:-5,behavior:'instant'})`);await wait(150);};
 const press=async target=>{
  const {x,y}=await evaluate(`(()=>{const b=${target}.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2}})()`);
  for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});
  await wait(150);
 };
 const toc=`document.querySelector('.table-of-contents')`,current=`[...document.querySelectorAll('.table-of-contents__link[aria-current=location]')].map(a=>a.hash).join()`;
 for(const file of chosen(['content-page.html','content-page-en.html','heavy-content-page.html','heavy-content-page-en.html']))
  for(const width of [320,430,768,1024,1440]) {
   await open(file,width);
   await check(`${file} ${width}: no horizontal scrolling`,`document.documentElement.scrollWidth<=innerWidth`);
   await check(`${file} ${width}: the shared footer keeps its spacing`,`getComputedStyle(document.querySelector('.t-footer__date')).marginTop==='8px'`);
   if(!file.startsWith('heavy'))continue;
   await check(`${file} ${width}: contents ${width<1024?'above':'beside'} the text`,`(()=>{const a=${toc}.getBoundingClientRect(),b=document.querySelector('.cp-sections').getBoundingClientRect();return ${width<1024?'a.bottom<=b.top':'Math.abs(a.top-b.top)<1&&(a.right<=b.left||a.left>=b.right)'}})()`);
  }
 for(const file of chosen(['heavy-content-page.html','heavy-content-page-en.html'])) {
  await open(file,1440);
  await check(`${file}: starts at the first section`,`${current}==='#section-1'`);
  await evaluate(`scrollTo({top:document.getElementById('section-3').getBoundingClientRect().top+scrollY-100,behavior:'instant'})`);await wait(150);
  await check(`${file}: scrolling marks the section being read`,`${current}==='#section-3'`);
  await check(`${file}: contents stay in view`,`(()=>{const b=${toc}.getBoundingClientRect();return b.top>=0&&b.bottom<=innerHeight})()`);
  for(const id of ['section-4-2','section-6']) {
   await press(`document.querySelector('.table-of-contents__link[href="#${id}"]')`);
   await check(`${file}: an entry opens ${id} and marks it`,`location.hash==='#${id}'&&${current}==='#${id}'&&(()=>{const t=document.getElementById('${id}').getBoundingClientRect().top;return t>=0&&t<innerHeight/2})()`);
  }
 }
 for(const file of chosen(['heavy-content-page.html','heavy-content-page-en.html'])) {
  for(const [width,height] of [[1440,900],[1080,1750],[1920,1600]]) {
   const at=`${file} ${width}x${height}`;
   await open(file,width,height);
   const seen=await evaluate(`(async()=>{const seen=[];for(let y=0;y<=document.documentElement.scrollHeight;y+=10){scrollTo({top:y,behavior:'instant'});await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const now=${current};if(seen.at(-1)!==now)seen.push(now)}return seen.join()})()`);
   await check(`${at}: scrolling down marks every entry once, in order`,`${JSON.stringify(seen)}===[...document.querySelectorAll('.table-of-contents__link')].map(a=>a.hash).join()`);
   for(const id of ['section-5','section-6']) {
    await evaluate(`scrollTo({top:0,behavior:'instant'})`);await wait(100);
    await press(`document.querySelector('.table-of-contents__link[href="#${id}"]')`);await nudge();
    await check(`${at}: ${id} stays marked after a small scroll`,`${current}==='#${id}'`);
   }
   await open(file,width,height,'#section-6');
   await check(`${at}: the address marks its section`,`${current}==='#section-6'`);
  }
  await open(file,1920,1080);
  await evaluate(`[...document.querySelectorAll('.cp-section')].at(-1).querySelector('.cp-flow').replaceChildren(Object.assign(document.createElement('p'),{textContent:'x'}))`);await toEnd();
  await check(`${file}: a short last section is marked at the end`,`${current}==='#section-6'`);
  await open(file,1100,300);await toEnd();
  await check(`${file}: the marked entry stays in view in long contents`,`(()=>{const a=document.querySelector('.table-of-contents__link[aria-current]').getBoundingClientRect(),b=${toc}.getBoundingClientRect();return a.top>=b.top-1&&a.bottom<=b.bottom+1})()`);
  await open(file,375);
  await evaluate(`document.querySelector('.cp-media').replaceChildren(document.createElement('video'))`);
  await check(`${file}: a video is not cropped`,`getComputedStyle(document.querySelector('.cp-media video')).objectFit==='contain'`);
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  const names=nodes.filter(n=>n.role?.value==='heading').map(n=>n.name?.value||'');
  const titles=await evaluate(`[...document.querySelectorAll('.cp-section h3')].map(h=>h.textContent.trim())`);
  results.push({name:`${file}: subsection headings are named by their titles`,pass:titles.length>0&&titles.every(t=>names.includes(t))});
  await send('Accessibility.disable');
  for(const width of [320,375]) {
   await open(file,width);
   await evaluate(`document.querySelectorAll('.cp-hero h1,.cp-section h2,.cp-section h3').forEach(h=>h.textContent='Telecommunications')`);
   await check(`${file} ${width}: a long word does not widen the page`,`document.documentElement.scrollWidth<=innerWidth`);
  }
 }
 return results;
}
