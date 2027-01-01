import path from 'node:path';
import {pathToFileURL} from 'node:url';
export async function runContentPage({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)});
 const open=async(file,width)=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/content-page/pages',file)).href});};
 const press=async target=>{
  const {x,y}=await evaluate(`(()=>{const b=${target}.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2}})()`);
  for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});
  await wait(150);
 };
 const toc=`document.querySelector('.table-of-contents')`,current=`[...document.querySelectorAll('.table-of-contents__link[aria-current=location]')].map(a=>a.hash).join()`;
 for(const file of ['content-page.html','content-page-en.html','heavy-content-page.html','heavy-content-page-en.html'])
  for(const width of [320,430,768,1024,1440]) {
   await open(file,width);
   await check(`${file} ${width}: no horizontal scrolling`,`document.documentElement.scrollWidth<=innerWidth`);
   await check(`${file} ${width}: the shared footer keeps its spacing`,`getComputedStyle(document.querySelector('.t-footer__date')).marginTop==='8px'`);
   if(!file.startsWith('heavy'))continue;
   await check(`${file} ${width}: contents ${width<1024?'above':'beside'} the text`,`(()=>{const a=${toc}.getBoundingClientRect(),b=document.querySelector('.cp-sections').getBoundingClientRect();return ${width<1024?'a.bottom<=b.top':'Math.abs(a.top-b.top)<1&&(a.right<=b.left||a.left>=b.right)'}})()`);
  }
 for(const file of ['heavy-content-page.html','heavy-content-page-en.html']) {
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
 return results;
}
