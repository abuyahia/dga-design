import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Measures of the Figma frames. Tops count from the start of the section, sides from the reading start.
// Only the number of text lines differs between the languages.
const FRAMES=[
 {width:1440,side:80,lead:{ar:24,en:24},columns:3,card:{width:410.67,ar:332,en:356},feedback:88},
 {width:430,side:16,lead:{ar:48,en:72},columns:1,card:{width:398,ar:332,en:356},feedback:156},
];
const TITLE='rgb(22, 22, 22)',TEXT='rgb(31, 42, 55)',BORDER='rgb(210, 214, 219)',PALE='rgb(243, 252, 246)',GREEN='rgb(27, 131, 84)',DARK='rgb(20, 87, 58)',BUTTON='rgb(243, 244, 246)';
export async function runHelpSupport({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width)=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/help-support/pages',file)).href});await wait(200);};
 const tab=async()=>{for(const type of ['rawKeyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:'Tab',code:'Tab',windowsVirtualKeyCode:9});};
 const inside=`[...document.querySelectorAll('main *')].filter(e=>e.checkVisibility()).every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth})`;
 // [side, top, width, height] of an element, from the reading start of its box.
 const at=`((e,box=document.querySelector('main'))=>{const b=e.getBoundingClientRect(),o=box.getBoundingClientRect();return [document.dir==='rtl'?o.right-b.right:b.left-o.left,b.top-o.top,b.width,b.height]})`;
 const near=`((a,b)=>b.every((v,i)=>v===null||Math.abs(a[i]-v)<.6))`;
 const cards=`[...document.querySelectorAll('.help-support-cards>li')]`;
 const sameSize=`new Set(${cards}.map(c=>{const b=c.getBoundingClientRect();return [b.width.toFixed(1),b.height.toFixed(1)].join()})).size===1`;
 for(const file of ['help-support.html','help-support-en.html']) {
  const lang=file.includes('-en')?'en':'ar';
  for(const width of [320,430,767,768,1023,1024,1440,1920]) {
   await open(file,width);
   const columns=width<768?1:width<1024?2:3;
   await check(`${file} ${width}: nothing passes the edge of the screen`,`document.documentElement.scrollWidth<=innerWidth&&${inside}`);
   await check(`${file} ${width}: cards of one size, ${columns} in a row, 24px apart`,`(()=>{const c=${cards}.map(x=>${at}(x)),n=${columns};return c.length===6&&${sameSize}&&c.every((a,i)=>(i%n===0||(a[1]===c[i-1][1]&&Math.abs(a[0]-c[i-1][0]-a[2]-24)<.6))&&(i<n||Math.abs(a[1]-c[i-n][1]-a[3]-24)<.6))&&c.filter(a=>a[1]===c[0][1]).length===n})()`);
   await check(`${file} ${width}: every arrow stands at the bottom, at the end edge`,`${cards}.every(c=>{const a=${at}(c.querySelector('.btn'),c),b=c.getBoundingClientRect();return Math.abs(a[0]+a[2]-b.width+16)<.6&&Math.abs(a[1]+a[3]-b.height+16)<.6})`);
  }
  for(const frame of FRAMES) {
   await open(file,frame.width);
   const where=`${file} ${frame.width}`,lead=frame.lead[lang],height=frame.card[lang],first=40+20+24+38+16+lead+32,rows=6/frame.columns,end=first+rows*height+(rows-1)*24+40;
   await check(`${where}: breadcrumb, title and text stand where Figma puts them`,`(()=>{const at=${at},near=${near},q=s=>at(document.querySelector(s));return near(q('.breadcrumb'),[${frame.side},40,null,20])&&near(q('h1'),[${frame.side},84,null,38])&&near(q('.help-support-hero p'),[${frame.side},138,null,${lead}])})()`);
   await check(`${where}: title is 30/38 bold, the text 16/24 regular`,`(()=>{const h=getComputedStyle(document.querySelector('h1')),p=getComputedStyle(document.querySelector('.help-support-hero p'));return [h.fontSize,h.lineHeight,h.fontWeight,h.color,p.fontSize,p.lineHeight,p.fontWeight,p.color].join('|')==='30px|38px|700|${TITLE}|16px|24px|400|${TITLE}'})()`);
   await check(`${where}: cards have the places and sizes of Figma`,`${cards}.every((c,i)=>${near}(${at}(c),[${frame.side}+(i%${frame.columns})*(${frame.card.width}+24),${first}+Math.floor(i/${frame.columns})*${height+24},${frame.card.width},${height}]))`);
   await check(`${where}: card is white with a gray line and round corners of 16px`,`${cards}.every(c=>{const s=getComputedStyle(c);return s.backgroundColor==='rgb(255, 255, 255)'&&s.borderTopWidth==='1px'&&s.borderTopColor==='${BORDER}'&&s.borderTopLeftRadius==='16px'&&s.boxShadow==='none'})`);
   await check(`${where}: icon is 24px green in a pale circle of 48px`,`${cards}.every(c=>{const i=c.querySelector('.service-card__icon'),s=getComputedStyle(i),g=i.querySelector('svg'),near=${near},at=${at};return near(at(i,c),[16,16,48,48])&&near(at(g,i),[12,12,24,24])&&s.backgroundColor==='${PALE}'&&s.color==='${GREEN}'&&parseFloat(s.borderTopLeftRadius)>=24})`);
   await check(`${where}: title 18/28 bold 24px under the icon, the text 8px under it`,`${cards}.every(c=>{const t=c.querySelector('.card__title'),p=c.querySelector('.card__body'),s=getComputedStyle(t),z=getComputedStyle(p),near=${near},at=${at};return near(at(t,c),[16,88,null,28])&&near(at(p,c),[16,124,null,${lang==='ar'?48:72}])&&[s.fontSize,s.lineHeight,s.fontWeight,s.color,z.fontSize,z.lineHeight,z.fontWeight,z.color].join('|')==='18px|28px|700|${TEXT}|16px|24px|400|${TEXT}'})`);
   await check(`${where}: availability and response lines are 16px apart with a dark green label`,`${cards}.every((c,i)=>{const f=[...c.querySelectorAll('.t-card__fact')],near=${near},at=${at};return f.length===(i%3===1?0:2)&&f.every((p,n)=>{const s=getComputedStyle(p.querySelector('strong'));return near(at(p,c),[16,${124+(lang==='ar'?48:72)+16}+40*n,null,24])&&s.color==='${DARK}'&&s.fontWeight==='600'})})`);
   await check(`${where}: arrow button is 56 by 40 and points to the end`,`${cards}.every(c=>{const b=c.querySelector('.btn'),r=b.getBoundingClientRect(),m=getComputedStyle(b.querySelector('.t-arrow')).transform;return r.width===56&&r.height===40&&getComputedStyle(b).backgroundColor==='${BUTTON}'&&(document.dir==='rtl'?m==='matrix(-1, 0, 0, 1, 0, 0)':m==='none')})`);
   await check(`${where}: section, date and feedback end where Figma ends them`,`(()=>{const m=document.querySelector('main').getBoundingClientRect(),u=document.querySelector('.t-updated').getBoundingClientRect(),f=document.querySelector('.page-feedback').getBoundingClientRect();return Math.abs(m.height-${end})<.6&&Math.abs(u.top-m.bottom)<.6&&Math.abs(u.height-52)<.6&&Math.abs(f.top-u.bottom)<.6&&Math.abs(f.height-${frame.feedback})<.6})()`);
   await check(`${where}: the date stands at the right edge in both languages`,`(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('.t-updated p'));return Math.abs(innerWidth-r.getBoundingClientRect().right-${frame.side})<1})()`);
  }
  // Behavior
  await open(file,1440);
  await evaluate(`document.querySelector('.breadcrumb a').focus()`);
  const order=[];
  for(let i=0;i<7;i++){await tab();order.push(await evaluate(`${cards}.findIndex(c=>c.contains(document.activeElement)&&document.activeElement.matches('a:focus-visible')&&getComputedStyle(document.activeElement).boxShadow+getComputedStyle(document.activeElement).outlineStyle!=='nonenone')`));}
  results.push({name:`${file}: Tab stops once at each card, in reading order, with a visible focus`,pass:order.join()==='0,1,2,3,4,5,-1'});
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  await send('Accessibility.disable');
  const contact=lang==='ar'?'اتصل بنا':'Contact us',faq=lang==='ar'?'الأسئلة الشائعة':'FAQs',want=[contact,faq,contact,contact,faq,contact].join();
  const named=(role,list)=>nodes.filter(n=>!n.ignored&&n.role?.value===role&&list.includes(n.name?.value)).map(n=>n.name.value).join();
  results.push({name:`${file}: screen readers get a heading and a named link in every card`,pass:named('heading',[contact,faq])===want&&named('link',[contact,faq]).startsWith(want)});
  results.push({name:`${file}: the cards are a list`,pass:await evaluate(`(()=>{const l=document.querySelector('.help-support-cards');return l.getAttribute('role')==='list'&&[...l.children].every(c=>c.tagName==='LI')})()`)===true});
  for(const width of [320,768,1440]) {
   await open(file,width);
   await evaluate(`(()=>{const c=${cards}[1];c.querySelector('.card__body').append(' ${lang==='ar'?'نص طويل يصف القناة ويحتاج إلى أسطر كثيرة. ':'a long text about the channel that needs many lines. '}'.repeat(12));c.querySelector('.card__title').append('${'x'.repeat(80)}')})()`);
   await check(`${file} ${width}: a long text makes all cards taller and nothing is cut`,`${sameSize}&&document.documentElement.scrollWidth<=innerWidth&&${cards}[0].offsetHeight>${lang==='ar'?332:356}&&${cards}.every(c=>c.scrollHeight<=c.clientHeight&&c.scrollWidth<=c.clientWidth&&c.querySelector('.card__actions').getBoundingClientRect().top-c.querySelector('.card__content').getBoundingClientRect().bottom>=23.4)`);
  }
 }
 return results;
}
