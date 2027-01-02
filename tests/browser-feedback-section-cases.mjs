import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Places in the Figma frames [side, top, width, height], sides from the reading start. Section tops count from its green line.
const PAGE={1440:{main:{ar:848,en:848},side:80,field:404,second:[508,246],button:{ar:678,en:678},card:[944,112,416,768],footer:{ar:224,en:240}},430:{main:{ar:654,en:678},side:16,field:398,second:{ar:[16,362],en:[16,386]},button:{ar:646,en:670},card:null,footer:{ar:426,en:466}}};
const HEIGHT={1440:{default:88,yes:440,no:440,submitted:72},362:{default:156,yes:{ar:916,en:936},no:{ar:916,en:936},submitted:108}};
const GREEN='rgb(27, 131, 84)',STRONG='rgb(22, 22, 22)';
const STATES={default:'',yes:'-yes',no:'-no',submitted:'-submitted'};
export async function runFeedbackSection({send,evaluate,wait,root}) {
 const results=[],folder=path.join(root,'final/t-components/feedback-section');
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width)=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(folder,file)).href});await wait(120);};
 const key=async(name,code)=>{for(const type of ['rawKeyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:name,code:name,windowsVirtualKeyCode:code});};
 const click=async selector=>{const [x,y]=await evaluate(`(()=>{const e=document.querySelector(${JSON.stringify(selector)});e.scrollIntoView({block:'center',behavior:'instant'});const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]})()`);for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});await wait(360);};
 const connect=answer=>evaluate(`PlatformFeedback.setSubmitHandler(document.querySelector('.page-feedback'),async()=>${answer})`);
 const at=`((e,box)=>{const b=e.getBoundingClientRect(),top=box?box.getBoundingClientRect().top:-scrollY;return [document.dir==='rtl'?innerWidth-b.right:b.left,b.top-top,b.width,b.height]})`;
 const near=`((a,b)=>b.every((v,i)=>v===null||Math.abs(a[i]-v)<.6))`;
 const q=selector=>`document.querySelector(${JSON.stringify(selector)})`;
 const state=value=>`${q('.page-feedback')}.dataset.state==='${value}'&&${q('.feedback-form')}.checkVisibility()===${value==='open'}&&${q('.feedback-result')}.checkVisibility()===${value==='submitted'}`;
 const snippet=fs.readFileSync(path.join(folder,'feedback-section.contract.md'),'utf8').match(/```js\n(.*?)```/s)[1];
 for(const lang of process.env.FEEDBACK_LANG?[process.env.FEEDBACK_LANG]:['ar','en']) {
  const suffix=lang==='en'?'-en':'',pick=v=>v&&typeof v==='object'&&!Array.isArray(v)?v[lang]:v;
  const words=lang==='ar'?{question:'هل كانت هذه الصفحة مفيدة؟',reasons:'من فضلك أخبرنا بالسبب',gender:'أنا',preview:'اكتملت المعاينة محليًا؛ لم تُرسل بيانات.',sent:'تم إرسال ردك بنجاح',failed:'تعذر إرسال التقييم. حاول مرة أخرى.',reason:'اختر سببًا واحدًا على الأقل.'}
   :{question:'Was this page useful?',reasons:'Please tell us why',gender:'I’m',preview:'The local preview is complete; nothing was sent.',sent:'Your feedback is submitted!',failed:'Your feedback was not sent. Try again.',reason:'Choose at least one reason.'};
  for(const [name,part] of Object.entries(STATES)) {
   const file=`pages/feedback-section${part}${suffix}.html`;
   for(const width of [320,362,430,767,768,1024,1440,1920]) {
    await open(file,width);
    const where=`${name} ${lang} ${width}`;
    await check(`${where}: nothing passes the edge of the screen, every picture loads`,`document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('main *,.feedback-section *')].filter(e=>e.checkVisibility()&&!e.closest('.sr-only')).every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth})&&[...document.images].every(i=>i.complete&&i.naturalWidth>0)`);
    await check(`${where}: the section stands between the content and the footer, in its state`,`${q('.feedback-section')}.getBoundingClientRect().top===${q('main')}.getBoundingClientRect().bottom&&${q('.feedback-section')}.getBoundingClientRect().bottom===${q('footer')}.getBoundingClientRect().top&&${state(name==='yes'||name==='no'?'open':name)}`);
    if(!HEIGHT[width])continue;
    await connect(true);
    await check(`${where}: connected, the section is as tall as in Figma and has no note`,`Math.abs(${q('.page-feedback')}.getBoundingClientRect().height-${pick(HEIGHT[width][name])})<.6&&!${q('.feedback-note')}${width===1440?`&&${q('.t-updated')}.offsetHeight===52`:''}`);
    await check(`${where}: a green line of 2px starts the section`,`(s=>s.borderTopWidth==='2px'&&s.borderTopColor==='${GREEN}'&&s.backgroundColor==='rgb(255, 255, 255)')(getComputedStyle(${q('.page-feedback')}))`);
   }
  }
  const first=`pages/feedback-section${suffix}.html`;
  for(const width of [1440,430]) {
   await open(first,width);
   const p=PAGE[width],where=`sample ${lang} ${width}`;
   await check(`${where}: header, title and first fields stand where Figma puts them`,`(()=>{const at=${at},near=${near},f=document.querySelectorAll('.contact-us-fields>*'),top=${width===430&&lang==='ar'?270:width===430?294:246};return near(at(${q('.t-header')}),[0,0,innerWidth,72])&&near(at(${q('h1')}),[${p.side},112,null,38])&&near(at(${q('.contact-us-intro p')}),[${p.side},166,null,null])&&near(at(f[0]),[${p.side},top,${p.field},68])&&near(at(f[1]),${JSON.stringify(pick(p.second))})})()`);
   await check(`${where}: ${width===430?'four fields and no card':'eight fields beside the card'}`,`[...document.querySelectorAll('.contact-us-fields>*')].filter(e=>e.checkVisibility()).length===${width===430?4:8}&&${p.card?`${near}(${at}(${q('.contact-us-card')}),${JSON.stringify(p.card)})`:`!${q('.contact-us-card')}.checkVisibility()`}`);
   await check(`${where}: button, content, section and footer end where Figma ends them`,`(()=>{const at=${at},near=${near},end=72+${pick(p.main)};return near(at(${q('.contact-us-form>.btn')}),[${p.side},${pick(p.button)},null,40])&&near(at(${q('.feedback-section')}),[0,end,innerWidth,52+${width===430?156:88}])&&near(at(${q('footer')}),[0,end+52+${width===430?156:88},innerWidth,${pick(p.footer)}])})()`);
   await check(`${where}: question and answers stand where Figma puts them`,`(()=>{const at=${at},near=${near},s=${q('.page-feedback')},b=[...document.querySelectorAll('[data-feedback]')].map(e=>at(e,s)),h=at(${q('.page-feedback h2')},s),t=at(${q('.feedback-summary .feedback-statistics')},s);return near(h,[${p.side},${width===430?24:32},null,24])&&${width===430?`near(t,[16,64,null,20])&&near(b[0],[16,100,null,32])&&Math.abs(b[1][0]-b[0][0]-b[0][2]-8)<.6`:`near(t,[null,34,null,20])&&Math.abs(t[0]+t[2]-1360)<.6&&near(b[0],[h[0]+h[2]+24,24,null,40])&&Math.abs(b[1][0]-b[0][0]-b[0][2]-16)<.6`}})()`);
   await check(`${where}: the last-modified line stands at the right edge, 14/20`,`(()=>{const r=document.createRange(),p=${q('.t-updated p')},s=getComputedStyle(p);r.selectNodeContents(p);return Math.abs(innerWidth-r.getBoundingClientRect().right-${p.side})<1&&s.fontSize==='14px'&&s.lineHeight==='20px'&&s.color==='${STRONG}'})()`);
   await check(`${where}: logo and badge are 42px high; ${width===430?'the tools stand first':'no links above'}`,`[...${q('.ds-footer__logos')}.children].map(e=>Math.round(e.getBoundingClientRect().height)).join()==='42,42'&&Math.abs(${q('.feedback-section-badge')}.getBoundingClientRect().width-127.4)<.6&&${q('.ds-footer__tools')}.checkVisibility()===${width===430}${width===430?`&&Math.abs(${at}(${q('.ds-footer__tools')},${q('footer')})[1]-40)<.6`:''}`);
  }
  // Behavior, from the first page
  for(const width of [1440,362]) {
   const where=`use ${lang} ${width}`;
   await open(first,width);
   await click('[data-feedback=yes]');
   await check(`${where}: Yes opens its four reasons and moves the focus to the first`,`${state('open')}&&document.querySelectorAll('.feedback-reason:not([hidden])[data-reason-group=yes]').length===4&&document.querySelectorAll('.feedback-reason:not([hidden])').length===4&&document.activeElement===${q('[data-reason-group=yes] input')}&&${q('[data-feedback=yes]')}.getAttribute('aria-expanded')==='true'&&!${q('.feedback-summary .feedback-statistics')}.checkVisibility()`);
   await check(`${where}: the form says that nothing is sent`,`${q('.feedback-note')}.checkVisibility()&&${q('.page-feedback [type=submit]')}.getAttribute('aria-describedby')===${q('.feedback-note')}.id`);
   await check(`${where}: reasons ${width===1440?'beside':'above'} the comment, ${width===1440?'two':'three'} answers for the gender`,`(()=>{const [a,b]=[...${q('.feedback-body')}.children].map(e=>e.getBoundingClientRect());return ${width===1440?'a.top===b.top&&a.width===b.width':'b.top-a.bottom===32&&a.width===b.width'}&&[...document.querySelectorAll('.feedback-gender .radio')].filter(e=>e.checkVisibility()).length===${width===1440?2:3}})()`);
   await evaluate(`${q('.page-feedback form')}.requestSubmit()`);
   await check(`${where}: a reason is required`,`${q('.feedback-error')}.checkVisibility()&&${q('.feedback-error')}.textContent==='${words.reason}'&&${state('open')}`);
   await click('.feedback-reason:not([hidden])');
   await click('[data-feedback=no]');
   await check(`${where}: No shows its own reasons and clears the first ones`,`document.querySelectorAll('.feedback-reason:not([hidden])[data-reason-group=no]').length===4&&document.querySelectorAll('.feedback-reason:not([hidden])').length===4&&document.querySelectorAll('[name=reason]:checked').length===0`);
   await key('Escape',27);await wait(360);
   await check(`${where}: Escape closes the form and returns to the button`,`${state('default')}&&document.activeElement===${q('[data-feedback=no]')}`);
   await click('[data-feedback=no]');await click('[data-feedback-close]');
   await check(`${where}: Close closes the form and returns to the button`,`${state('default')}&&document.activeElement===${q('[data-feedback=no]')}`);
   await click('[data-feedback=no]');await click('.feedback-reason:not([hidden])');await click('.page-feedback [type=submit]');
   await check(`${where}: without a server the confirmation does not claim that anything was sent`,`${state('submitted')}&&${q('.feedback-status [role=status]')}.textContent==='${words.preview}'&&document.activeElement===${q('.feedback-result')}&&${q('.feedback-result .feedback-statistics')}.checkVisibility()`);
  }
  // The connection of the contract, with a server of our own
  await open(first,1440);
  await evaluate(`window.calls=[];window.ok=false;window.fetch=async(...a)=>{calls.push(a);return {ok}};${snippet}`);
  await click('[data-feedback=no]');
  await check(`contract ${lang}: the connection removes the note`,`!${q('.feedback-note')}&&!${q('.page-feedback [type=submit]')}.hasAttribute('aria-describedby')`);
  await click('.feedback-reason:not([hidden]):nth-of-type(6)');
  await evaluate(`${q('.feedback-comment textarea')}.value='نص <b>'`);
  await click('.page-feedback [type=submit]');
  await check(`contract ${lang}: a refused answer shows a message and keeps the text`,`${state('open')}&&${q('.feedback-error')}.textContent==='${words.failed}'&&${q('.feedback-comment textarea')}.value==='نص <b>'&&document.querySelectorAll('[name=reason]:checked').length===1`);
  await evaluate('ok=true');await click('.page-feedback [type=submit]');
  await check(`contract ${lang}: the saved answer holds the page, the choice and the reasons, and is confirmed`,`(()=>{const [url,o]=calls.at(-1),a=JSON.parse(o.body);return calls.length===2&&url==='/api/feedback'&&o.method==='POST'&&a.kind==='page'&&a.subject==='feedback-section'&&a.useful===false&&a.reasons.join()==='1'&&a.comment==='نص <b>'&&a.gender==='unspecified'})()&&${state('submitted')}&&${q('.feedback-status [role=status]')}.textContent==='${words.sent}'`);
  // Pages that start in another state
  for(const answer of ['yes','no']) {
   await open(`pages/feedback-section-${answer}${suffix}.html`,1440);
   await check(`start ${answer} ${lang}: the page is open with its reasons and the sample comment`,`${state('open')}&&document.querySelectorAll('.feedback-reason:not([hidden])[data-reason-group=${answer}]').length===4&&${q('.feedback-comment textarea')}.value.length>5&&${q(`[data-feedback=${answer}]`)}.getAttribute('aria-expanded')==='true'`);
   await click('[data-feedback-close]');
   await check(`start ${answer} ${lang}: Close returns to its button`,`${state('default')}&&document.activeElement===${q(`[data-feedback=${answer}]`)}`);
  }
  // Names, motion, no script, long texts
  await open(`pages/feedback-section-yes${suffix}.html`,1440);
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  await send('Accessibility.disable');
  const named=(role,start)=>nodes.some(n=>!n.ignored&&n.role?.value===role&&(n.name?.value||'').startsWith(start));
  results.push({name:`names ${lang}: region, reasons and gender have their names`,pass:named('region',words.question)&&named('group',words.reasons)&&named('group',words.gender)});
  await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]});
  await open(first,1440);
  await check(`motion ${lang}: with reduced motion the form opens at once`,`(()=>{${q('[data-feedback=yes]')}.click();return ${q('.page-feedback')}.getAnimations({subtree:true}).filter(a=>!(a instanceof CSSTransition)).length===0&&${state('open')}})()`);
  await send('Emulation.setEmulatedMedia',{features:[]});
  await open(first,1440);
  await check(`motion ${lang}: otherwise it takes 300ms`,`(()=>{${q('[data-feedback=yes]')}.click();return ${q('.page-feedback')}.getAnimations({subtree:true}).some(a=>a.effect.getTiming().duration===300&&a.effect.getTiming().easing===getComputedStyle(document.documentElement).getPropertyValue('--ease-in').trim())})()`);
  await send('Emulation.setScriptExecutionDisabled',{value:true});
  await open(first,430);
  await check(`no script ${lang}: the buttons are hidden and a line explains why`,`!${q('[data-feedback=yes]')}.checkVisibility()&&!${q('.feedback-form')}.checkVisibility()&&${q('.feedback-section noscript')}.textContent.includes('JavaScript')&&document.documentElement.scrollWidth<=innerWidth`);
  await send('Emulation.setScriptExecutionDisabled',{value:false});
  await open(`pages/feedback-section-yes${suffix}.html`,320);
  await evaluate(`document.querySelectorAll('.feedback-section :is(h2,.feedback-reason>span:last-child,.radio__label,.feedback-statistics,.t-updated p)').forEach(e=>e.append(' ${lang==='ar'?'نص طويل يحتاج إلى أكثر من سطر واحد على شاشة الجوال':'a long text that needs more than one line on the screen of a phone'}'))`);
  await check(`long texts ${lang}: they wrap and nothing passes the edge`,`document.documentElement.scrollWidth<=320&&[...document.querySelectorAll('.feedback-section *')].filter(e=>e.checkVisibility()&&!e.closest('.sr-only')).every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=320})&&[...document.querySelectorAll('.feedback-reason:not([hidden]) .checkbox')].every(e=>e.offsetWidth===24)`);
 }
 await open('showcases/index.html',1440);await wait(1200);
 await check('gallery: it opens at its top and lists the eight pages with their frames',`scrollY===0&&document.querySelectorAll('iframe').length===8&&document.querySelectorAll('.t-gallery__states a').length===20`);
 return results;
}
