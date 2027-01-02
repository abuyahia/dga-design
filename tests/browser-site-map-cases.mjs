import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Places in the Figma frames. band: height of the title band; row: start of mark and link of each level, from the start edge of the text.
const FRAMES=[{width:1440,gutter:80,band:131},{width:430,gutter:16,band:141}];
const LEVELS='122223432221234222322221222312222122342221222122212222';
const MARKS=[[0,11],[16,26],[32,42],[48,58]];
export async function runSiteMap({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width)=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/site-map/pages',file)).href});await wait(200);};
 const links=`[...document.querySelectorAll('.site-map-tree a')]`;
 const level=`(a=>{let n=0;for(let u=a.closest('ul');u;u=u.parentElement.closest('ul'))n++;return n})`;
 const inside=`[...document.querySelectorAll('main *')].every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth})`;
 for(const file of ['site-map.html','site-map-en.html']) {
  for(const width of [320,430,767,768,1024,1440,1920]) {
   await open(file,width);
   await check(`${file} ${width}: nothing passes the edge of the screen`,`document.documentElement.scrollWidth<=innerWidth&&${inside}`);
   await check(`${file} ${width}: the tree starts 64px below the title`,`Math.abs(document.querySelector('.site-map-tree').getBoundingClientRect().top-document.querySelector('h1').getBoundingClientRect().bottom-64)<.5`);
  }
  for(const {width,gutter,band} of FRAMES) {
   await open(file,width);
   const at=`${file} ${width}`;
   await check(`${at}: title band of the Figma frame`,`(()=>{const b=document.querySelector('.site-map-hero'),s=getComputedStyle(b);return Math.abs(b.getBoundingClientRect().height-${band})<.5&&s.backgroundColor==='rgb(247, 253, 249)'})()`);
   await check(`${at}: title is 30/38 bold, 68px below the top of the band`,`(()=>{const h=document.querySelector('h1'),s=getComputedStyle(h);return s.fontSize==='30px'&&s.lineHeight==='38px'&&s.fontWeight==='700'&&Math.abs(h.getBoundingClientRect().top-document.querySelector('.site-map-hero').getBoundingClientRect().top-68)<.5})()`);
   await check(`${at}: 54 links in the levels of Figma`,`${links}.map(${level}).join('')==='${LEVELS}'`);
   await check(`${at}: one row every 40px, 2144px in all`,`(()=>{const t=document.querySelector('.site-map-tree').getBoundingClientRect();return Math.abs(t.height-2144)<.5&&${links}.every((a,i)=>{const b=a.getBoundingClientRect();return Math.abs((b.top+b.bottom)/2-t.top-12-40*i)<.5})})()`);
   await check(`${at}: marks and links start where Figma puts them`,`(()=>{const rtl=document.dir==='rtl',from=b=>rtl?innerWidth-b.right:b.left,m=${JSON.stringify(MARKS)};return ${links}.every(a=>{const [mark,link]=m[${level}(a)-1];return Math.abs(from(a.parentElement.getBoundingClientRect())-${gutter}-mark)<.5&&Math.abs(from(a.getBoundingClientRect())-${gutter}-link)<.5})})()`);
   await check(`${at}: size and colour of links and marks`,`${links}.every(a=>{const s=getComputedStyle(a),m=getComputedStyle(a.parentElement,'::before'),main=${level}(a)===1;return s.fontSize===(main?'16px':'14px')&&s.lineHeight===(main?'24px':'20px')&&s.textDecorationLine==='none'&&m.color==='rgb(27, 131, 84)'&&(main?m.fontSize==='16px'&&m.content.includes('•'):m.width==='5px'&&m.height==='5px'&&m.borderTopColor===m.color)})`);
   await check(`${at}: 40px below the last link, then the date`,`Math.abs(document.querySelector('.t-updated').getBoundingClientRect().top-document.querySelector('.site-map-tree').getBoundingClientRect().bottom-40)<.5`);
   await check(`${at}: the date stands at the edge of Figma`,`(()=>{const p=document.querySelector('.t-updated p'),r=document.createRange();r.selectNodeContents(p);const b=r.getBoundingClientRect();return ${file.includes('-en')||width===430?`Math.abs(innerWidth-${gutter}-b.right)<1`:`Math.abs(b.left-${gutter})<1`}})()`);
  }
  await open(file,320);
  await evaluate(`${links}.filter(a=>${level}(a)===4).forEach(a=>a.textContent='${file.includes('-en')?'A long name of a page that needs more than one line on a phone':'اسم طويل لصفحة يحتاج إلى أكثر من سطر واحد على شاشة الجوال'}')`);
  await check(`${file}: a long name wraps and its mark stays on the first line`,`${inside}&&${links}.filter(a=>${level}(a)===4).every(a=>{const b=a.getBoundingClientRect(),li=a.parentElement.getBoundingClientRect();return b.height>=40&&Math.abs(b.top-li.top-2)<.5})`);
  await open(file,430);
  await evaluate(`${links}[1].insertAdjacentHTML('beforeend','<svg class="site-map-external" width="16" height="16" viewBox="0 0 20 20"></svg>')`);
  await check(`${file}: the icon of an external link is 16px, 4px after the name, and keeps the row`,`(()=>{const a=${links}[1],b=a.getBoundingClientRect(),i=a.lastChild.getBoundingClientRect(),r=document.createRange();r.selectNodeContents(a.firstChild);const t=r.getBoundingClientRect();return i.width===16&&i.height===16&&b.height===20&&Math.abs((document.dir==='rtl'?t.left-i.right:i.left-t.right)-4)<.5})()`);
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  const text=nodes.filter(n=>!n.ignored&&['StaticText','InlineTextBox','ListMarker'].includes(n.role?.value)).map(n=>n.name?.value||'').join('');
  results.push({name:`${file}: screen readers do not say the marks`,pass:!/[•◦]/.test(text)});
  await send('Accessibility.disable');
 }
 return results;
}
