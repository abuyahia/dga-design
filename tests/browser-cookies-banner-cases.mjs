import path from 'node:path';
import {pathToFileURL} from 'node:url';
export async function runCookiesBanner({send,evaluate,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)});
 const key=async(key,code,n,text)=>{for(const type of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key,code,windowsVirtualKeyCode:n,...(type==='keyDown'&&text?{text}:{})});};
 const url=pathToFileURL(path.join(root,'final/s-components/cookies-banner/showcases/index.html')).href;
 await send('Emulation.setFocusEmulationEnabled',{enabled:true});
 const press=action=>evaluate(`document.querySelector('#live-ar .cookies-banner__view:not([hidden]) [data-cookies-action="${action}"]').click()`);
 const view=name=>`!document.querySelector('#live-ar').hidden&&[...document.querySelectorAll('#live-ar [data-cookies-view]')].filter(v=>!v.hidden).map(v=>v.dataset.cookiesView).join()==='${name}'&&document.activeElement===document.querySelector('#live-ar-${name}-title')`;
 for(const width of [1440,390]) {
  await send('Emulation.setDeviceMetricsOverride',{width,height:800,deviceScaleFactor:1,mobile:false});
  await send('Page.navigate',{url});
  await evaluate(`window.log=[];for(const t of ['choice','undo','close'])document.addEventListener('cookies:'+t,e=>log.push([t,e.detail]))`);
  await check(`${width}: hidden until opened`,`document.querySelector('#live-ar').hidden`);
  await evaluate(`document.querySelector('[data-cookies-open=live-ar]').focus()`);await key('Enter','Enter',13,'\r');
  await check(`${width}: opens, focus on the title`,view('default'));
  await check(`${width}: fixed at the bottom without overflow`,`(()=>{const r=document.querySelector('#live-ar').getBoundingClientRect();return Math.abs(r.bottom-innerHeight)<1&&r.left===0&&r.right===document.documentElement.clientWidth&&r.top>=0&&document.querySelector('#live-ar').scrollWidth<=r.width})()`);
  await key('Tab','Tab',9);
  await check(`${width}: Tab goes to the close button`,`document.activeElement.matches('#live-ar [data-cookies-view=default] .btn-close')`);
  await press('manage');
  await check(`${width}: manage view`,view('manage'));
  await check(`${width}: necessary category is locked on`,`(()=>{const i=document.querySelector('#live-ar [name=necessary]');return i.checked&&i.disabled})()`);
  await evaluate(`document.querySelector('#live-ar [name=performance]').focus()`);await key(' ','Space',32,' ');
  await press('confirm');
  await check(`${width}: confirm reports the switches`,`JSON.stringify(log.at(-1))===JSON.stringify(['choice',{action:'confirm',choices:{necessary:true,performance:false,functional:true,targeting:true}}])`);
  await check(`${width}: message view`,view('message'));
  await check(`${width}: the page keeps room for the banner`,`new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>{const h=document.querySelector('#live-ar').offsetHeight+'px';r(document.body.style.paddingBlockEnd===h&&document.documentElement.style.scrollPaddingBlockEnd===h)})))`);
  await press('undo');
  await check(`${width}: undo returns the switches to the markup`,`[...document.querySelectorAll('#live-ar .switch__input')].every(i=>i.checked===i.defaultChecked)`);
  await check(`${width}: undo asks again`,`log.at(-1)[0]==='undo'&&${view('default')}`);
  await press('reject');
  await check(`${width}: reject keeps only the necessary category`,`Object.entries(log.at(-1)[1].choices).every(([k,v])=>v===(k==='necessary'))`);
  await press('undo');await press('accept');
  await check(`${width}: accept allows all`,`Object.values(log.at(-1)[1].choices).every(Boolean)&&[...document.querySelectorAll('#live-ar .switch__input')].every(i=>i.checked)`);
  await evaluate(`document.querySelector('[data-cookies-open=live-en]').click()`);
  await check(`${width}: one fixed banner at a time`,`document.querySelector('#live-ar').hidden&&!document.querySelector('#live-en').hidden`);
  await evaluate(`document.querySelector('[data-cookies-open=live-ar]').focus();document.querySelector('[data-cookies-open=live-ar]').click()`);
  await press('close');
  await check(`${width}: the room is given back`,`new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(document.body.style.paddingBlockEnd===''))))`);
  await check(`${width}: close returns focus to the opener`,`document.querySelector('#live-ar').hidden&&document.activeElement.matches('[data-cookies-open=live-ar]')&&log.at(-1)[0]==='close'`);
 }
 // A banner with a key asks once.
 await send('Page.navigate',{url});await evaluate(`localStorage.removeItem('cookies-test')`);
 const script=`new Promise(r=>{document.querySelectorAll('.cookies-banner[data-cookies-banner]').forEach(b=>{const c=b.cloneNode(true);c.hidden=true;b.replaceWith(c)});document.querySelector('#live-en').dataset.cookiesKey='cookies-test';const s=document.createElement('script');s.src='../cookies-banner.js';s.onload=()=>r(!document.querySelector('#live-en').hidden);document.body.append(s)})`;
 results.push({name:'Key: shown while there is no choice',pass:await evaluate(script)});
 await evaluate(`PlatformCookies.mount(document.querySelector('#live-en'));document.querySelector('#live-en [data-cookies-action=reject]').click()`);
 await send('Page.navigate',{url});
 results.push({name:'Key: stays hidden after a choice, and the choice is read',pass:await evaluate(script)===false&&await evaluate(`PlatformCookies.mount(document.querySelector('#live-en')).choices.performance===false`)});
 await evaluate(`localStorage.setItem('cookies-test','{broken')`);await send('Page.navigate',{url});
 results.push({name:'Key: broken stored data asks again',pass:await evaluate(script)});
 await evaluate(`localStorage.removeItem('cookies-test')`);
 return results;
}
