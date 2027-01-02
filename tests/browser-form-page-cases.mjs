import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Places in the Figma frames [left, top, width, height] in the English direction; top counts from the start of the section.
// The Arabic page is the same picture mirrored. text: height of the paragraph, which is one line shorter in Arabic on phones.
const FRAMES=[
 {width:1440,crumb:[80,40],progress:[944,40,416,384],title:[80,84],field:[404,428],gap:0,end:40,text:{ar:48,en:48},feedback:88,below:16},
 {width:430,crumb:[16,40],progress:[16,92,398,112],title:[16,236],field:[398,0],gap:84,end:40,text:{ar:72,en:96},feedback:156,below:24},
];
const HEIGHTS=[68,68,68,68,104,104,68];
const RED='rgb(180, 35, 24)',LABEL='rgb(22, 22, 22)',BORDER='rgb(157, 164, 174)',PALE='rgb(210, 214, 219)',TEXT='rgb(56, 66, 80)',GREEN='rgb(27, 131, 84)';
export async function runFormPage({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width,query='')=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/form-page/pages',file)).href+query});await wait(200);};
 const key=async name=>{for(const type of ['rawKeyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:name,code:name,windowsVirtualKeyCode:name==='Tab'?9:13,...(type==='rawKeyDown'&&name==='Enter'?{type:'keyDown',text:'\r'}:{})});};
 const inside=`[...document.querySelectorAll('main *')].filter(e=>e.checkVisibility()).every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth})`;
 // Position from the reading start and from the top of the section.
 const at=`(s=>{const e=typeof s==='string'?document.querySelector(s):s,b=e.getBoundingClientRect();return [document.dir==='rtl'?innerWidth-b.right:b.left,b.top-document.querySelector('main').getBoundingClientRect().top,b.width,b.height]})`;
 const near=(got,want)=>`((a,b)=>b.every((v,i)=>Math.abs(a[i]-v)<.6))(${got},${JSON.stringify(want)})`;
 const inputs=`[...document.querySelectorAll('.form-page-fields .text-input')]`;
 const css=(element,name)=>`getComputedStyle(${element}).${name}`;
 for(const file of ['form.html','form-en.html']) {
  const lang=file.includes('-en')?'en':'ar';
  for(const width of [320,430,767,768,1024,1440,1920]) {
   await open(file,width);
   const where=`${file} ${width}`;
   await check(`${where}: nothing passes the edge of the screen`,`document.documentElement.scrollWidth<=innerWidth&&${inside}`);
   await check(`${where}: one view of the steps shows`,`document.querySelector('.progress-indicator__steps').checkVisibility()===${width>767}&&document.querySelector('.radial-stepper').checkVisibility()===${width<768}`);
   await check(`${where}: two fields in a row from 768px, one on phones`,`(()=>{const [a,b]=${inputs}.map(i=>i.getBoundingClientRect());return ${width>767?'a.top===b.top&&a.width===b.width':'a.left===b.left&&b.top-a.bottom===16'}})()`);
   await check(`${where}: no text in the steps or the fields is cut`,`[...document.querySelectorAll('.progress-indicator *,.text-input__label,.text-input__helper,.input-affix')].filter(e=>e.checkVisibility()&&!(e instanceof SVGElement)).every(e=>e.scrollWidth<=e.clientWidth+1||getComputedStyle(e).display==='inline')`);
  }
  for(const frame of FRAMES) {
   await open(file,frame.width);
   const where=`${file} ${frame.width}`,text=frame.text[lang],phone=frame.width===430;
   const note=frame.title[1]+38+frame.below+text+24,fields=note+20+32,total=phone?1352:692;
   await check(`${where}: breadcrumb and steps stand where Figma puts them`,`${near(`${at}('.breadcrumb')`,frame.crumb)}&&${near(`${at}('.progress-indicator')`,frame.progress)}&&${css(`document.querySelector('.progress-indicator')`,'backgroundColor')}==='rgb(249, 250, 251)'`);
   await check(`${where}: title, text and note stand where Figma puts them`,`${near(`${at}('h1')`,frame.title)}&&${near(`${at}('.form-page-main>p')`,[frame.title[0],frame.title[1]+38+frame.below])}&&document.querySelector('.form-page-main>p').offsetHeight===${text}&&${near(`${at}('.form-page-note')`,[frame.title[0],note])}`);
   await check(`${where}: title is 30/38 bold, the note red 14/20`,`(()=>{const h=getComputedStyle(document.querySelector('h1')),n=getComputedStyle(document.querySelector('.form-page-note'));return h.fontSize==='30px'&&h.lineHeight==='38px'&&h.fontWeight==='700'&&n.fontSize==='14px'&&n.lineHeight==='20px'&&n.color==='${RED}'})()`);
   await check(`${where}: fields have the places and heights of Figma`,`(()=>{let top=${fields};const at=${at},h=${JSON.stringify(HEIGHTS)},f=${inputs};return f.length===14&&h.every((v,i)=>{const a=at(f[2*i]),b=at(f[2*i+1]),ok=[[a,${frame.title[0]},top],[b,${frame.title[0]}+${frame.field[1]},top+(${frame.gap}?v+16:0)]].every(([g,x,y])=>Math.abs(g[0]-x)<.6&&Math.abs(g[1]-y)<.6&&Math.abs(g[2]-${frame.field[0]})<.6&&g[3]===v);top+=(${frame.gap}?2*v+16:v)+24;return ok})})()`);
   await check(`${where}: buttons, section and feedback end where Figma ends them`,`(()=>{const at=${at},[back,next]=[...document.querySelectorAll('.form-page-actions .btn')].map(at),main=document.querySelector('main').getBoundingClientRect(),f=document.querySelector('.page-feedback').getBoundingClientRect();return Math.abs(back[1]-${fields+total+32})<.6&&back[3]===40&&next[3]===40&&Math.abs(back[0]-${frame.title[0]})<.6&&Math.abs(next[0]-back[0]-back[2]-24)<.6&&Math.abs(main.height-${fields+total+32+40+frame.end})<.6&&Math.abs(f.top-main.bottom)<.6&&Math.abs(f.height-${frame.feedback})<.6})()`);
   await check(`${where}: labels are semibold 14/20 with a red star, gray when disabled`,`${inputs}.every((f,i)=>{const l=f.querySelector('label'),s=getComputedStyle(l),star=l.querySelector('.label__required'),off=i>11;return s.fontWeight==='600'&&s.fontSize==='14px'&&s.lineHeight==='20px'&&s.color===(off?'${BORDER}':'${LABEL}')&&!!star===(i%2===0)&&(!star||getComputedStyle(star).color===(off?'${BORDER}':'${RED}'))})`);
   await check(`${where}: borders are gray, red for an error, pale when disabled`,`${inputs}.every((f,i)=>getComputedStyle(f.querySelector('.text-input__field')).borderTopColor===(i>11?'${PALE}':i>9?'${RED}':'${BORDER}')&&f.querySelector('.text-input__field').offsetHeight===40)`);
   await check(`${where}: helper text is 8px under the field: icon 16px, 8px, text 14/20`,`${inputs}.slice(8,12).every((f,i)=>{const h=f.querySelector('.text-input__helper'),s=getComputedStyle(h),b=h.getBoundingClientRect(),icon=h.querySelector('svg').getBoundingClientRect(),r=document.createRange();r.selectNodeContents(h.lastChild);const t=r.getBoundingClientRect(),rtl=document.dir==='rtl';return b.height===28&&b.top-f.querySelector('.text-input__field').getBoundingClientRect().bottom===8&&icon.width===16&&icon.height===16&&Math.abs(icon.top-b.top-6)<.1&&Math.abs((rtl?icon.left-t.right:t.left-icon.right)-8)<.6&&s.fontSize==='14px'&&s.lineHeight==='20px'&&s.color===(i>1?'${RED}':'${TEXT}')})`);
   await check(`${where}: search icon 20px and the affixes stand at their side`,`(()=>{const at=${at},f=${inputs},o=i=>at(f[i].querySelector('.text-input__field')),icon=at(f[2].querySelector('.text-input__icon')),pre=at(f[4].querySelector('.input-affix')),suf=at(f[6].querySelector('.input-affix')),rtl=document.dir==='rtl';return icon[2]===20&&icon[3]===20&&Math.abs(icon[0]-o(2)[0]-(rtl?16:8))<.6&&Math.abs(pre[0]-o(4)[0])<1.1&&Math.abs(suf[0]+suf[2]-o(6)[0]-o(6)[2])<1.1&&getComputedStyle(f[4].querySelector('.input-affix')).backgroundColor==='rgb(243, 244, 246)'})()`);
   if(phone) await check(`${where}: ring 64px with step 2 of 3 in the box of 112px`,`(()=>{const b=document.querySelector('.radial-stepper__circle').getBoundingClientRect();return b.width===64&&b.height===64&&/2.*3/.test(document.querySelector('.radial-stepper__count').textContent)&&document.querySelector('.radial-stepper__next').checkVisibility()})()`);
   else await check(`${where}: steps 128px apart, one done, one current, one to come`,`(()=>{const at=${at},i=[...document.querySelectorAll('.progress-indicator__item')],m=i.map(x=>x.querySelector('.progress-indicator__marker')),line=n=>getComputedStyle(i[n],'::after').backgroundColor,w=i.map(x=>getComputedStyle(x.querySelector('strong')).fontWeight);return m.every((x,n)=>Math.abs(at(x)[1]-80-128*n)<.6&&at(x)[2]===32)&&getComputedStyle(m[0]).backgroundColor==='${GREEN}'&&getComputedStyle(m[1]).color==='${GREEN}'&&getComputedStyle(m[2]).color==='${PALE}'&&line(0)==='${GREEN}'&&line(1)==='${PALE}'&&w.join()==='400,500,400'})()`);
  }
  // Behavior
  await open(file,1440);
  await check(`${file}: an empty form is not sent, and the first required field gets the focus`,`(()=>{const f=document.querySelector('.form-page-form');let sent=false;f.addEventListener('submit',e=>{sent=true;e.preventDefault()});f.querySelector('[type=submit]').click();return !sent&&document.activeElement.id==='default-required'&&!document.activeElement.validity.valid})()`);
  await open(file,1440);
  await evaluate(`document.querySelectorAll('.form-page-form input:required:enabled').forEach((f,i)=>f.value='v'+i);document.getElementById('default-optional').focus()`);
  await key('Enter');await wait(400);
  await check(`${file}: a complete form is sent with Enter; disabled fields are left out`,`(()=>{const q=new URLSearchParams(location.search);return q.get('default-required')==='v0'&&q.get('error-required')==='v5'&&q.size===12&&!q.has('disabled-required')})()`);
  await open(file,1440);
  await evaluate(`document.querySelector('.breadcrumb a').focus()`);
  const order=[];
  for(let i=0;i<14;i++){await key('Tab');order.push(await evaluate(`document.activeElement.id||document.activeElement.className.match(/btn--\\S+/)?.[0]`));}
  results.push({name:`${file}: Tab goes through the fields in reading order, then Back and Next`,pass:order.join()===[...['default','icon','prefix','suffix','helper','error'].flatMap(s=>[`${s}-required`,`${s}-optional`]),'btn--secondary-outline','btn--primary'].join()});
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  const boxes=nodes.filter(n=>n.role?.value==='textbox'&&!n.ignored).slice(0,14),value=(n,p)=>n.properties?.find(x=>x.name===p)?.value.value;
  const copy=lang==='ar'?{r:'إدخال النص الإلزامي',o:'إدخال النص الاختياري',pre:'نص',suf:'نص',help:'نص مساعد',form:'حقول النص'}:{r:'Mandatory Text Input',o:'Optional Text Input',pre:'Prefix',suf:'Suffix',help:'Help Text',form:'Text Fields'};
  const described=['','',copy.pre,copy.suf,copy.help,copy.help,''];
  const got=boxes.map(n=>[n.name.value,n.description?.value||'',value(n,'required')===true,value(n,'invalid')==='true',value(n,'disabled')===true].join());
  results.push({name:`${file}: screen readers get name, description and state of every field`,pass:got.join('|')===Array.from({length:14},(_,i)=>[i%2?copy.o:copy.r,described[i>>1],i%2===0,i>>1===5,i>11].join()).join('|')});
  results.push({name:`${file}: the form is named by the title`,pass:nodes.some(n=>n.role?.value==='form'&&n.name?.value===copy.form)});
  await send('Accessibility.disable');
  await open(file,320);
  await evaluate(`document.querySelectorAll('.text-input__label,.text-input__helper').forEach(e=>e.append(' ${lang==='ar'?'نص طويل يحتاج إلى أكثر من سطر واحد على شاشة الجوال':'a long text that needs more than one line on the screen of a phone'}'))`);
  await check(`${file}: long labels and messages wrap; the icon stays on the first line`,`${inside}&&[...document.querySelectorAll('.text-input__helper')].every(h=>h.offsetHeight>=48&&h.firstElementChild.getBoundingClientRect().top-h.getBoundingClientRect().top===6&&h.firstElementChild.getBoundingClientRect().width===16)`);
 }
 return results;
}
