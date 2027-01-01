import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Real mouse presses: a press moves the focus to the nearest focusable ancestor, which .click() does not do.
export async function runEParticipation({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)});
 const open=async(file,width)=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final',file.split('#')[0])).href+(file.includes('#')?'#'+file.split('#')[1]:'')});};
 const press=async target=>{
  const {x,y}=await evaluate(`(()=>{const e=${target};e.scrollIntoView({block:'center',behavior:'instant'});const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2}})()`);
  for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});
 };
 await send('Emulation.setFocusEmulationEnabled',{enabled:true});
 const pages='t-components/e-participation/pages/';
 for(const file of ['statistics.html','statistics-en.html']) {
  await open(pages+file,1440);
  const filter=`document.querySelector('[data-ep-filter]')`,rows=`[...${filter}.closest('.ep-panel').querySelectorAll('.charts tbody tr')].map(r=>+!r.hidden).join('')`;
  await press(filter+`.querySelector('.filtration__trigger')`);
  await press(filter+`.querySelectorAll('.filtration__option')[1]`);
  await check(`${file}: a mouse press ticks a value and the panel stays open`,`${filter}.querySelectorAll('input')[1].checked&&!${filter}.querySelector('form').hidden`);
  await press(filter+`.querySelector('[type=submit]')`);
  await check(`${file}: apply keeps the chosen value`,`${rows}==='01000'&&${filter}.querySelector('form').hidden`);
  await press(filter+`.querySelector('.filtration__trigger')`);await press(`document.querySelector('.ep-panel__title')`);
  await check(`${file}: a press outside closes the panel`,`${filter}.querySelector('form').hidden`);
 }
 const inside=`(()=>{const a=document.querySelector('.ep-tabs').getBoundingClientRect(),b=document.querySelector('.ep-tabs [aria-selected=true]').getBoundingClientRect();return b.left>=a.left-1&&b.right<=a.right+1})()`;
 for(const [file,key,code] of [['open-data.html','ArrowLeft',37],['open-data-en.html','ArrowRight',39]]) {
  await open(pages+file+'#open-data-events',390);
  await check(`${file}: a link opens its tab inside the visible list`,`document.querySelector('[aria-selected=true]').id==='tab-open-data-events'&&${inside}`);
  await evaluate(`history.replaceState(null,'',location.pathname);dispatchEvent(new HashChangeEvent('hashchange'));document.querySelector('.ep-tabs .tab').focus()`);
  await check(`${file}: an address without a name opens the first tab`,`document.querySelector('.ep-tabs .tab').getAttribute('aria-selected')==='true'&&${inside}`);
  let seen=true;
  for(let i=0;i<6;i++){for(const type of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key,code:key,windowsVirtualKeyCode:code});await wait(50);seen=seen&&await evaluate(inside);}
  results.push({name:`${file}: every tab reached by the arrows is fully visible`,pass:seen});
 }
 await open('s-components/date-picker/showcases/index.html',1440);
 await evaluate(`document.querySelector('main, body').tabIndex=-1`);
 const picker=`[...document.querySelectorAll('.date-picker')].find(p=>p.querySelector('.date-picker__toggle')&&p.querySelector('.date-picker__popup')?.hidden)`;
 await evaluate(`window.picker=${picker}`);
 await press(`picker.querySelector('.date-picker__toggle')`);
 await check('date picker: opens',`!picker.querySelector('.date-picker__popup').hidden`);
 await press(`picker.querySelector('.date-picker__popup th')`);
 await check('date picker: a press on a weekday name keeps the calendar open',`!picker.querySelector('.date-picker__popup').hidden`);
 return results;
}
