import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Places of the icons inside the drawing of each Figma frame: left, top, size.
const DESKTOP={width:458,height:324,top:144,code:200,section:696,icons:[[434,29,16],[316,265,16],[81,278,24],[16,131,16],[205,29,24],[145,308,16],[434,117,24],[394.5,269,24],[281,0,16],[57,67,24],[257,297,24],[351,25,24],[442,198,16],[0.5,214,24],[105,21,16]]};
const PHONE={width:332,height:239,code:128,section:587,icons:[[314.1,21.4,11.8],[227.1,195.3,11.8],[53.9,204.9,17.7],[6,96.6,11.8],[145.3,21.4,17.7],[101.1,227,11.8],[314.1,86.2,17.7],[285,198.3,17.7],[201.3,0,11.8],[36.2,49.4,17.7],[183.6,218.9,17.7],[252.9,18.4,17.7],[320,145.9,11.8],[0,158,17.7],[71.6,15.5,11.8]]};
export async function runPageNotFound({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width)=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/page-not-found/pages',file)).href});await wait(200);};
 const box=selector=>`document.querySelector(${JSON.stringify(selector)}).getBoundingClientRect()`;
 const inside=`[...document.querySelectorAll('main *')].every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth})`;
 for(const file of ['page-not-found.html','page-not-found-en.html']) {
  for(const width of [320,430,767,768,1024,1440]) {
   await open(file,width);
   await check(`${file} ${width}: nothing passes the edge of the screen`,`document.documentElement.scrollWidth<=innerWidth&&${inside}`);
   await check(`${file} ${width}: drawing, title and button are centred and do not meet`,`(()=>{const b=[${['.nf-art','.nf-message h1','.nf-message p','.nf .btn'].map(box)}];return b.every((r,i)=>Math.abs((r.left+r.right)/2-innerWidth/2)<1&&(!i||r.top>=b[i-1].bottom))})()`);
   await check(`${file} ${width}: no icon covers the number`,`(()=>{const n=document.createRange();n.selectNodeContents(document.querySelector('.nf-art__code'));const r=n.getBoundingClientRect(),size=parseFloat(getComputedStyle(document.querySelector('.nf-art__code')).fontSize),mid=(r.top+r.bottom)/2;return [...document.querySelectorAll('.nf-art__icon')].every(e=>{const b=e.getBoundingClientRect();return b.right<=r.left||b.left>=r.right||b.bottom<=mid-size*.37||b.top>=mid+size*.37})})()`);
  }
  for(const [width,frame] of [[1440,DESKTOP],[430,PHONE]]) {
   await open(file,width);
   await check(`${file} ${width}: sizes of the Figma frame`,`(()=>{const a=${box('.nf-art')},s=${box('.nf')};return Math.abs(a.width-${frame.width})<.6&&Math.abs(a.height-${frame.height})<.6&&Math.abs(s.height-${frame.section})<1&&Math.abs(parseFloat(getComputedStyle(document.querySelector('.nf-art__code')).fontSize)-${frame.code})<.5${frame.top?`&&s.top===${frame.top}`:''}})()`);
   await check(`${file} ${width}: every icon stands where Figma puts it`,`(()=>{const a=${box('.nf-art')},p=${JSON.stringify(frame.icons)},i=[...document.querySelectorAll('.nf-art__icon')];return i.length===15&&i.every((e,n)=>{const b=e.getBoundingClientRect();return Math.abs(b.left-a.left-p[n][0])<.6&&Math.abs(b.top-a.top-p[n][1])<.6&&Math.abs(b.width-p[n][2])<.2&&Math.abs(b.height-p[n][2])<.2})})()`);
   await check(`${file} ${width}: colours of the icons and the number`,`(()=>{const c=s=>new Set([...document.querySelectorAll(s)].map(e=>getComputedStyle(e).color)),is=(s,v)=>c(s).size===1&&c(s).has(v);return is('.nf-art__icon:not(.nf-art__icon--sm)','rgb(157, 164, 174)')&&is('.nf-art__icon--sm','rgb(210, 214, 219)')&&is('.nf-art__code','rgb(56, 66, 80)')})()`);
   await check(`${file} ${width}: the digits are centred`,`(()=>{const e=document.querySelector('.nf-art__code'),r=document.createRange();r.selectNodeContents(e);const b=r.getBoundingClientRect(),space=parseFloat(getComputedStyle(e).letterSpacing);return Math.abs((b.left+b.right-space)/2-innerWidth/2)<.5})()`);
   if(width===430)await check(`${file}: the logo is in the middle of the phone header`,`(()=>{const b=[...document.querySelectorAll('.nav-header__brand > *')].map(e=>e.getBoundingClientRect());return Math.abs((Math.min(...b.map(r=>r.left))+Math.max(...b.map(r=>r.right)))/2-innerWidth/2)<1})()`);
   await check(`${file} ${width}: weight of the title`,`getComputedStyle(document.querySelector('h1')).fontWeight==='${width===430?500:600}'`);
  }
  await open(file,320);
  await evaluate(`document.querySelector('.nf-actions').insertAdjacentHTML('beforeend','<button class="btn btn--secondary-outline" type="button"><span class="btn__text">${file.includes('-en')?'Go Back':'الرجوع للصفحة السابقة'}</span></button>')`);
  await check(`${file}: a second action fits on a narrow phone`,`${inside}&&(()=>{const [a,b]=[...document.querySelectorAll('.nf-actions .btn')].map(e=>e.getBoundingClientRect());return b.top>=a.bottom||b.left>=a.right||b.right<=a.left})()`);
 }
 return results;
}
