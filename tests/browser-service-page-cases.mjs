import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Places in the Figma frames [from the reading start, from the top of the page, width, height]; null is not checked.
// Where the page is taller than the frame (a text that wraps), the contract says why.
const FRAMES={
 'ar 1440':{h1:[80,212,null,38],start:[812.4,210,99.6,40],lead:[80,306,720,48],link:[80,370,null,24],tab:[64,458,null,44],video:[80,526,832,344],list:[80,894,832,264],card:[944,184,416,927.4],related:[0,1198,1440,544],slide:[-112,1366,320,276],comments:[0,1742,1440,308],updated:[null,2050,null,52],rating:[0,2102,1440,88],feedback:[0,2190,1440,88],height:2782,band:24},
 'en 1440':{h1:[80,212,null,38],start:[795.7,210,116.3,40],lead:[80,306,720,48],link:[80,370,null,24],tab:[64,458,null,44],video:[80,526,832,344],list:[80,894,832,312],card:[944,184,416,927.4],related:[0,1246,1440,544],slide:[-112,1414,320,276],comments:[0,1790,1440,308],updated:[null,2098,null,52],rating:[0,2150,1440,88],feedback:[0,2238,1440,88],height:2846,band:24},
 'ar 430':{h1:[16,200,null,38],start:[314.4,198,99.6,40],lead:[16,294,398,72],link:[16,382,null,24],tab:[0,470,null,44],video:[16,538,398,344],list:[16,906,398,360],card:[16,1298,398,927.4],related:[0,2265.4,430,568],slide:[-281,2457.4,320,276],comments:[0,2833.4,430,332],updated:[null,3165.4,null,52],rating:[0,3217.4,430,176],feedback:[0,3393.4,430,156],height:null,band:36},
 'en 430':{h1:[16,220,null,38],start:[297.7,218,116.3,40],lead:[16,314,398,96],link:[16,426,null,24],tab:[0,514,null,44],video:[16,582,398,344],list:[16,950,398,480],card:[16,1462,398,927.4],related:[0,2429.4,430,592],slide:[-281,2645.4,320,276],comments:[0,3021.4,430,332],updated:[null,3353.4,null,52],rating:[0,3405.4,430,176],feedback:[0,3581.4,430,156],height:null,band:36},
};
const PARTS={h1:'h1',start:'.lj-intro .btn',lead:'.lj-lead',link:'.lj-intro>.link',tab:'.tab',video:'.service-video',list:'.service-page-list',card:'.lj-sidebar',related:'.lj-section--brand',slide:'.carousel .card',comments:'.lj-section:not(.lj-section--brand)',updated:'.t-updated',rating:'.service-rating',feedback:'.page-feedback'};
const STRONG='rgb(22, 22, 22)',GREEN='rgb(27, 131, 84)',PLAY='rgb(7, 148, 85)',OK='rgb(6, 118, 71)',GRAY='rgb(249, 250, 251)',LINE='rgb(210, 214, 219)',BAND='rgb(247, 253, 249)';
export async function runServicePage({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width,hash='')=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/service-page/pages',file)).href+hash});await wait(250);};
 const key=async name=>{const code={Tab:9,Enter:13,ArrowLeft:37,ArrowRight:39,End:35}[name];for(const type of ['rawKeyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:name,code:name,windowsVirtualKeyCode:code,...(type==='rawKeyDown'&&name==='Enter'?{type:'keyDown',text:'\r'}:{})});await wait(60);};
 const css=(selector,name)=>`getComputedStyle(document.querySelector(${JSON.stringify(selector)})).${name}`;
 const at=`(s=>{const b=document.querySelector(s).getBoundingClientRect();return [document.dir==='rtl'?innerWidth-b.right:b.left,b.top+scrollY,b.width,b.height]})`;
 const video=`document.querySelector('.service-video video')`,play=`document.querySelector('.service-video__play')`,note=`document.querySelector('.service-video__note').textContent`;
 // SERVICE_LANG=ar or en runs one page, so that both can run side by side.
 for(const lang of ['ar','en'].filter(l=>!process.env.SERVICE_LANG||l===process.env.SERVICE_LANG)) {
  const file=lang==='ar'?'service-page.html':'service-page-en.html';
  for(const width of [320,375,430,767,768,1024,1279,1280,1440,1920]) {
   await open(file,width);
   const where=`${file} ${width}`;
   await check(`${where}: nothing passes the edge of the screen but the row of cards`,`document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('main *')].filter(e=>e.checkVisibility()&&!e.closest('.sr-only,.carousel__track,.tab-list')).every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth})`);
   await check(`${where}: the card stands ${width>1279?'beside the service':'under the steps'}`,`(()=>{const c=document.querySelector('.lj-sidebar').getBoundingClientRect(),m=document.querySelector('.lj-journey__main').getBoundingClientRect();return ${width>1279?'c.top===m.top&&(document.dir==="rtl"?c.right<m.left:c.left>m.right)':'Math.abs(c.top-m.bottom-32)<.6&&Math.abs(c.width-m.width)<.6'}})()`);
   await check(`${where}: the button stays at the end of the title`,`(()=>{const at=${at},b=at('.lj-intro .btn'),m=at('.lj-journey__main');return Math.abs(b[0]+b[2]-m[0]-m[2])<.6&&b[3]===40})()`);
   await check(`${where}: cards reach both edges`,`(()=>{const b=[...document.querySelectorAll('.carousel .card')].map(e=>e.getBoundingClientRect());return Math.min(...b.map(x=>x.left))<=0&&Math.max(...b.map(x=>x.right))>=innerWidth})()`);
   await check(`${where}: no text is cut`,`[...document.querySelectorAll('.lj-sidebar :is(h2,h3,dt,dd,a),.lj-intro :is(h1,p,a),.service-page-list span')].filter(e=>e.checkVisibility()).every(e=>e.scrollWidth<=e.clientWidth+1||getComputedStyle(e).display==='inline')`);
  }
  for(const width of [1440,430]) {
   const frame=FRAMES[`${lang} ${width}`],where=`${file} ${width}`;
   await open(file,width);
   for(const [name,selector] of Object.entries(PARTS))
    await check(`${where}: ${name} stands where Figma puts it`,`((a,b)=>b.every((v,i)=>v===null||Math.abs(a[i]-v)<.8))(${at}(${JSON.stringify(selector)}),${JSON.stringify(frame[name])})`);
   if(frame.height)await check(`${where}: the page has the height of the frame`,`document.documentElement.scrollHeight===${frame.height}`);
   await check(`${where}: the pale band ends ${frame.band}px above the end of the introduction`,`(()=>{const d=document.createElement('i');document.body.append(d);d.style.cssText='position:absolute;margin-left:var(--lj-detail-band-end)';const v=getComputedStyle(d).marginLeft;d.remove();return v==='-${frame.band}px'})()`);
   await check(`${where}: the label of the first tab starts with the text of the page`,`(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('.tab'));const b=r.getBoundingClientRect(),v=document.querySelector('.service-video').getBoundingClientRect();return Math.abs(document.dir==='rtl'?b.right-v.right:b.left-v.left)<1})()`);
   await check(`${where}: title 30/38 bold, text 16/24, steps dark with 16px between them`,`${css('h1','fontSize')}==='30px'&&${css('h1','lineHeight')}==='38px'&&${css('h1','fontWeight')}==='700'&&${css('.lj-lead','fontSize')}==='16px'&&${css('.service-page-list .list__text','color')}==='${STRONG}'&&(()=>{const [a,b]=[...document.querySelectorAll('.service-page-list li')].map(e=>e.getBoundingClientRect());return b.top-a.bottom===16})()`);
   await check(`${where}: a number stands beside the first line of its step`,`(()=>{const li=[...document.querySelectorAll('.service-page-list li')],s=li[4].querySelector('.list__text').getBoundingClientRect();return ${width===430?'s.height>=48':'s.height>=24'}&&s.top===li[4].getBoundingClientRect().top&&getComputedStyle(li[4]).alignItems!=='center'})()`);
   await check(`${where}: video box is gray with a round green button of 48px in the middle`,`(()=>{const at=${at},v=at('.service-video'),b=at('.service-video__play'),i=at('.service-video__play .t-icon');return ${css('.service-video','backgroundColor')}==='${GRAY}'&&${css('.service-video','borderRadius')}==='16px'&&b[2]===48&&b[3]===48&&Math.abs(b[0]+24-v[0]-v[2]/2)<.6&&Math.abs(b[1]+24-v[1]-172)<.6&&i[2]===24&&${css('.service-video__play','backgroundColor')}==='${PLAY}'&&${css('.service-video__play','color')}==='rgb(255, 255, 255)'&&!${video}.controls&&!${play}.hidden})()`);
   await check(`${where}: card has the border, radius and padding of Figma, icons green`,`(()=>{const s=getComputedStyle(document.querySelector('.lj-sidebar')),at=${at},c=at('.lj-sidebar'),g=at('.lj-facts');return s.borderRadius==='16px'&&s.borderTopColor==='${LINE}'&&Math.abs(g[1]-c[1]-40)<.1&&Math.abs(g[0]-c[0]-${width>767?40:16})<.1&&[...document.querySelectorAll('.lj-fact>.t-icon')].every(e=>e.offsetWidth===24&&getComputedStyle(e).color==='${GREEN}')})()`);
   await check(`${where}: icon of a card is 24px green in a circle of 48px`,`(()=>{const at=${at};return at('.service-card__icon')[2]===48&&at('.service-card__icon svg')[2]===24&&${css('.service-card__icon','color')}==='${OK}'&&${css('.lj-section--brand','backgroundColor')}==='${BAND}'})()`);
   await check(`${where}: last-modified line stands at the ${lang==='ar'&&width===430?'start':'end'}`,`(()=>{const walk=document.createTreeWalker(document.querySelector('.t-updated'),NodeFilter.SHOW_TEXT),boxes=[];while(walk.nextNode()){const r=document.createRange();r.selectNodeContents(walk.currentNode);boxes.push(...r.getClientRects())}const left=Math.min(...boxes.map(b=>b.left)),right=Math.max(...boxes.map(b=>b.right)),gap=${width===430?16:80};return ${lang==='ar'&&width===1440?'Math.abs(left-gap)<1':'Math.abs(innerWidth-right-gap)<1'}})()`);
  }
  // Tabs
  await open(file,1440);
  const panels=`[...document.querySelectorAll('[role=tabpanel]')].map(p=>p.checkVisibility()).join()`,forward=lang==='ar'?'ArrowLeft':'ArrowRight';
  await evaluate(`document.querySelector('.tab').focus()`);await key(forward);
  await check(`${file}: an arrow opens the next tab`,`document.activeElement.getAttribute('aria-controls')==='conditions'&&${panels}==='false,true,false'`);
  await key('End');
  await check(`${file}: End opens the last tab`,`${panels}==='false,false,true'&&document.querySelectorAll('#documents li').length===3`);
  await open(file,1440,'#conditions');
  await check(`${file}: an address opens its tab`,`${panels}==='false,true,false'&&document.querySelector('[aria-controls=conditions]').getAttribute('aria-selected')==='true'`);
  // Cards
  await open(file,1440);
  await evaluate(`document.querySelectorAll('.carousel__controls button')[1].click()`);await wait(700);
  await check(`${file}: a dot moves the row and becomes the current one`,`document.querySelectorAll('.carousel__controls button').length===4&&document.querySelectorAll('.carousel__controls button')[1].getAttribute('aria-current')==='true'&&Math.abs(document.querySelector('.carousel__track').scrollLeft)>100`);
  // Video
  await open(file,1440);
  await evaluate(`${play}.focus()`);
  await key('Tab');await send('Input.dispatchKeyEvent',{type:'rawKeyDown',key:'Tab',code:'Tab',windowsVirtualKeyCode:9,modifiers:8});await wait(250);
  await check(`${file}: the play button shows the focus ring`,`document.activeElement===${play}&&${css('.service-video__play','outlineStyle')}!=='none'||${css('.service-video__play','boxShadow')}!=='none'`);
  await key('Enter');
  await check(`${file}: without a file the button says that no video is added`,`${note}===document.querySelector('.service-video').dataset.empty&&!${play}.hidden&&document.activeElement===${play}`);
  await evaluate(`(async()=>{const c=document.createElement('canvas');c.width=64;c.height=36;const x=c.getContext('2d'),r=new MediaRecorder(c.captureStream(25),{mimeType:'video/webm'}),parts=[];r.ondataavailable=e=>parts.push(e.data);r.start();for(let i=0;i<20;i++){x.fillStyle=i%2?'red':'blue';x.fillRect(0,0,64,36);await new Promise(d=>setTimeout(d,40))}await new Promise(d=>{r.onstop=d;r.stop()});${video}.muted=true;${video}.src=URL.createObjectURL(new Blob(parts,{type:'video/webm'}))})()`);
  await key('Enter');await wait(300);
  await check(`${file}: the video starts, its own controls replace the button and take the focus`,`${video}.currentTime>0&&!${video}.error&&${video}.controls&&${play}.hidden&&!${play}.checkVisibility()&&document.activeElement===${video}&&${note}===''`);
  await open(file,1440);
  await evaluate(`${video}.src='data:video/mp4;base64,AAAA';${play}.click()`);await wait(400);
  await check(`${file}: a broken file shows a message, and the button comes back with the focus`,`${note}===document.querySelector('.service-video').dataset.failed&&!${play}.hidden&&!${video}.controls&&document.activeElement===${play}`);
  await open(file,1440);
  await evaluate(`${video}.innerHTML='<source src="missing.mp4" type="video/mp4">';${video}.load();${play}.click()`);await wait(400);
  await check(`${file}: a missing file shows the same message`,`${note}===document.querySelector('.service-video').dataset.failed&&!${play}.hidden`);
  // Without JavaScript
  await send('Emulation.setScriptExecutionDisabled',{value:true});await open(file,1440);
  await check(`${file}: without JavaScript the steps, the cards and the controls of the video stay`,`${video}.controls&&!${play}.checkVisibility()&&document.querySelector('#steps').checkVisibility()&&document.querySelectorAll('.carousel .card').length===8`);
  await send('Emulation.setScriptExecutionDisabled',{value:false});
  // Names
  await open(file,1440);
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  const named=(role,name)=>nodes.some(n=>!n.ignored&&n.role?.value===role&&n.name?.value===name);
  const names=lang==='ar'?['معلومات الخدمة','تفاصيل الخدمة','تشغيل فيديو خطوات الخدمة','خدمات ذات صلة','مدى']:['Service information','Service details','Play the video of the service steps','Related Services','mada'];
  results.push({name:`${file}: card, tabs, play button, section and logos have their names`,pass:['complementary','tablist','button','region','image'].every((role,i)=>named(role,names[i]))});
  await send('Accessibility.disable');
  // Long texts
  await open(file,320);
  await evaluate(`document.querySelectorAll('h1,.lj-sidebar :is(h2,h3,dt,dd),.service-page-list span').forEach(e=>e.append(' ${lang==='ar'?'نص طويل يحتاج إلى أكثر من سطر واحد على شاشة الجوال':'a long text that needs more than one line on the screen of a phone'}'))`);
  await check(`${file}: long texts wrap and icons keep their size`,`document.documentElement.scrollWidth<=320&&[...document.querySelectorAll('.lj-fact>.t-icon')].every(e=>e.offsetWidth===24)`);
 }
 return results;
}
