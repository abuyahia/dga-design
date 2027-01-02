import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Places in the Figma frames: [top from the start of the title band, height].
const FRAMES={
 1440:{hero:180,title:[40,60],text:[116,24],body:{faq:360,'faq-categories':548},field:[220,40],tabs:[324,52],list:{faq:[220,280],'faq-categories':[408,280]},contact:308,card:[40,228],search:320,gap:16},
 430:{hero:188,title:[40,44],text:[100,48],body:{faq:360,'faq-categories':492},field:[228,40],tabs:[300,44],list:{faq:[228,280],'faq-categories':[360,280]},contact:332,card:[40,252],search:263,gap:12},
};
export async function runFaqPage({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width,height=900)=>{await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/faq-page/pages',file)).href});await wait(250);};
 const press=async selector=>{
  const {x,y}=await evaluate(`(()=>{const e=document.querySelector(${JSON.stringify(selector)});e.scrollIntoView({block:'center',behavior:'instant'});const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2}})()`);
  for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});
  await wait(60);
 };
 const key=async(name,code)=>{for(const type of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:name,code:name,windowsVirtualKeyCode:code,...(name==='Enter'&&type==='keyDown'?{text:'\r'}:{})});await wait(60);};
 const type=async text=>{await send('Input.insertText',{text});await wait(60);};
 const box=selector=>`document.querySelector(${JSON.stringify(selector)}).getBoundingClientRect()`;
 const inside=`[...document.querySelectorAll('main *')].filter(e=>{const b=e.getBoundingClientRect();return b.width>1&&b.height>1&&!e.closest('.tooltip')&&getComputedStyle(e).visibility!=='hidden'&&(b.left<-1||b.right>innerWidth+1)}).length===0&&document.documentElement.scrollWidth<=innerWidth`;
 const shown=`[...document.querySelectorAll('[data-faq-item]')].filter(e=>!e.hidden).map(e=>e.dataset.faqCategory).join()`;
 const tabs=`[...document.querySelectorAll('.tab')].filter(t=>!t.hidden).map(t=>t.dataset.faqCategory||'all').join()`;
 const selected=`(document.querySelector('.tab[aria-selected=true]').dataset.faqCategory||'all')`;
 const field='[data-faq-search] input',filter='.filtration__trigger',apply='.filtration__panel [type=submit]',more='.tab-more > button';
 const option=n=>`.filtration__options li:nth-child(${n}) label`,question=n=>`.accordion:nth-child(${n}) .accordion__trigger`;
 // FAQ_PAGE=<name> checks one page, so the four can run side by side.
 const names=process.env.FAQ_PAGE?[process.env.FAQ_PAGE]:['faq','faq-en','faq-categories','faq-categories-en'];
 for(const file of names.map(n=>n+'.html')) {
  const name=file.replace(/(-en)?\.html$/,''),rtl=!file.includes('-en'),classified=name==='faq-categories';
  for(const width of [320,375,430,767,768,1024,1440,1920]) {
   await open(file,width);
   await check(`${file} ${width}: nothing passes the edge of the screen`,inside);
   if(!classified)continue;
   await check(`${file} ${width}: tabs on one line, ${width<768?'at most five places':'all of them'}`,`(()=>{const t=[...document.querySelectorAll('.tab,.tab-more')].filter(e=>!e.hidden);return new Set(t.map(e=>{const b=e.getBoundingClientRect();return Math.round(b.top+b.height/2)})).size===1&&${width<768?`t.length<=5&&!document.querySelector('.tab-more').hidden&&${tabs}.startsWith('all,1')`:`t.length===6&&document.querySelector('.tab-more').hidden`}})()`);
   await press(filter);
   await check(`${file} ${width}: the filter panel ends at the edge of its button, 16px under it`,`(()=>{const p=${box('.filtration__panel')},b=${box(filter)};return Math.abs(p.width-Math.min(300,innerWidth-32))<1&&Math.abs(p.${rtl?'left':'right'}-b.${rtl?'left':'right'})<1&&Math.abs(p.top-b.bottom-16)<1&&${inside}})()`);
  }
  for(const width of [1440,430]) {
   const at=`${file} ${width}`,f=FRAMES[width];
   await open(file,width);
   const place=(selector,[top,height])=>`(()=>{const b=${box(selector)},h=${box('.faq-hero')};return Math.abs(b.top-h.top-${top})<.6&&Math.abs(b.height-${height})<1.1})()`;
   await check(`${at}: title band, body and contact as high as in Figma`,`[['.faq-hero',${f.hero}],['.faq-body',${f.body[name]}],['.faq-contact',${f.contact}]].every(([s,h])=>Math.abs(document.querySelector(s).getBoundingClientRect().height-h)<.6)`);
   await check(`${at}: title and text`,`${place('.faq-hero h1',f.title)}&&${place('.faq-hero p',f.text)}&&getComputedStyle(document.querySelector('.faq-hero')).backgroundColor==='rgb(247, 253, 249)'&&getComputedStyle(document.querySelector('h1')).fontWeight==='600'`);
   await check(`${at}: five closed questions, 56px each`,`${place('.faq-list',f.list[name])}&&[...document.querySelectorAll('.accordion')].length===5&&[...document.querySelectorAll('.accordion')].every(a=>a.getBoundingClientRect().height===56&&a.querySelector('button').getAttribute('aria-expanded')==='false')`);
   await check(`${at}: no line above the first question`,`getComputedStyle(document.querySelector('.accordion')).borderTopColor==='rgba(0, 0, 0, 0)'`);
   await check(`${at}: contact card`,`(()=>{const c=${box('.faq-contact .card')},s=${box('.faq-contact')},i=${box('.service-card__icon')},v=${box('.service-card__icon svg')};return Math.abs(c.top-s.top-${f.card[0]})<.6&&Math.abs(c.height-${f.card[1]})<.6&&i.width===48&&v.width===24&&Math.abs(v.left-i.left-12)<.6})()`);
   await check(`${at}: the date stands at the edge of Figma`,`(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('.t-updated p'));return Math.abs(innerWidth-${width===1440?80:16}-r.getBoundingClientRect().right)<1})()`);
   if(classified) {
    await check(`${at}: search, filter and tabs as in Figma`,`${place('.search-box__field',f.field)}&&${place('.faq-tabs',f.tabs)}&&Math.abs(${box('.search-box__field')}.width-${f.search})<1&&Math.abs((${rtl}?${box('.search-box__field')}.left-${box(filter)}.right:${box(filter)}.left-${box('.search-box__field')}.right)-${f.gap})<.6`);
    await check(`${at}: categories of Figma`,`${tabs}==='${width===1440?'all,1,2,3,4,5':'all,1,2,3'}'&&${selected}==='all'`);
    const top=await evaluate(`${box('.faq-tabs')}.top+scrollY`);
    await press(filter);await press(option(1));await press(option(2));await press(option(3));await press(apply);
    await check(`${at}: applied filters stand under the field and ${width===1440?'leave the tabs in place':'move the tabs by their own row'}`,`(()=>{const c=[...document.querySelectorAll('.filtration__results button')].map(e=>e.getBoundingClientRect()),s=${box('.search-box__field')};return c.length===3&&c[0].${rtl?'right':'left'}===s.${rtl?'right':'left'}&&Math.abs(c[0].top-s.bottom-${f.gap})<.6&&Math.abs(${box('.faq-tabs')}.top+scrollY-${top}-${width===1440?0:44})<.6&&${inside}})()`);
   }
  }
  // Questions open and close with the mouse and the keyboard, each on its own.
  await open(file,1440);
  await press(question(1));await press(question(2));
  await check(`${file}: two questions stay open together`,`[...document.querySelectorAll('.accordion__trigger')].map(b=>b.getAttribute('aria-expanded')).join()==='true,true,false,false,false'&&${box('.accordion__panel')}.height>0`);
  await key('Enter',13);
  await check(`${file}: Enter closes the question`,`document.querySelector(${JSON.stringify(question(2))}).getAttribute('aria-expanded')==='false'`);
  if(!classified) {
   await send('Emulation.setScriptExecutionDisabled',{value:true});await open(file,1440);
   await check(`${file}: every answer is readable without JavaScript`,`[...document.querySelectorAll('.accordion__panel')].every(p=>p.getBoundingClientRect().height>24)`);
   await send('Emulation.setScriptExecutionDisabled',{value:false});
   continue;
  }

  // Search
  await open(file,1440);
  const word=rtl?'كيف':'HOW',found='2,5';
  await press('#faq-tab-3');
  await check(`${file}: a category shows its question`,`${shown}==='3'&&${selected}==='3'&&document.querySelector('#faq-panel').getAttribute('aria-labelledby')==='faq-tab-3'`);
  await press(field);await type(word);
  await check(`${file}: typing shows the results in "All" and marks the word`,`${selected}==='all'&&${shown}==='${found}'&&[...document.querySelectorAll('.accordion:not([hidden]) .accordion__title mark')].map(m=>m.textContent.toLowerCase()).join()===${JSON.stringify([word,word].join().toLowerCase())}&&document.activeElement===document.querySelector(${JSON.stringify(field)})`);
  await check(`${file}: the number of questions is announced`,`document.querySelector('[data-faq-status]').textContent.endsWith(': 2')&&document.querySelector('[data-faq-status]').getAttribute('role')==='status'`);
  await press('#faq-tab-5');
  await check(`${file}: a category narrows the results`,`${shown}==='5'&&document.querySelectorAll('.accordion:not([hidden]) mark').length>0`);
  await press(field);await key('Enter',13);
  await check(`${file}: Enter keeps the page and the text`,`location.search===''&&document.querySelector(${JSON.stringify(field)}).value===${JSON.stringify(word)}`);
  await key('Tab',9);await key('Enter',13);
  await check(`${file}: the clear button shows the questions of the category without marks`,`${shown}==='5'&&document.querySelectorAll('mark').length===0&&document.querySelector(${JSON.stringify(field)}).value===''`);
  await type('qqq');
  await check(`${file}: no result`,`${shown}===''&&!document.querySelector('[data-faq-empty]').hidden&&document.querySelector('[data-faq-empty]').textContent===${JSON.stringify(rtl?'لا توجد بيانات':'No Data Found')}`);

  // Filter
  await open(file,1440);
  await press(filter);await press(option(2));await press(option(3));
  await check(`${file}: a choice waits for the button`,`${shown}==='1,2,3,4,5'`);
  await press(apply);
  await check(`${file}: the filter shows its questions`,`${shown}==='2,3'&&${box('.filtration__panel')}.height===0`);
  await press('.filtration__results button');
  await check(`${file}: removing one choice updates the questions`,`${shown}==='3'&&document.querySelectorAll('.filtration__results button').length===1`);
  await press(filter);await press('.filtration__panel [type=reset]');await press(apply);
  await check(`${file}: clearing the filter shows every question`,`${shown}==='1,2,3,4,5'&&document.querySelector('.filtration__results').hidden`);

  // Tabs: keyboard, menu, more names than places
  await press('#faq-tab-all');
  await key(rtl?'ArrowLeft':'ArrowRight',rtl?37:39);
  await check(`${file}: arrows follow the reading direction`,`${shown}==='1'&&document.activeElement.id==='faq-tab-1'`);
  await key('End',35);
  await check(`${file}: End opens the last category`,`${shown}==='5'&&document.activeElement.id==='faq-tab-5'`);
  await open(file,430);
  await press(more);
  await check(`${file}: the menu lists the categories without a place, inside the screen`,`[...document.querySelectorAll('.menu__item')].filter(i=>!i.hidden).length===2&&document.activeElement.textContent===document.querySelector('#faq-tab-4').textContent&&(()=>{const b=${box('.menu')};return b.left>=0&&b.right<=innerWidth})()`);
  await key('ArrowDown',40);await key('Enter',13);
  await check(`${file}: the chosen category takes the last place and the focus`,`${tabs}==='all,1,2,5'&&${selected}==='5'&&${shown}==='5'&&document.activeElement.id==='faq-tab-5'&&!document.querySelector('.menu').matches(':popover-open')`);
  await key('Home',36);
  await check(`${file}: going back to "All" restores the row`,`${tabs}==='all,1,2,3'&&${shown}==='1,2,3,4,5'`);
  await key('End',35);
  await check(`${file}: the keyboard reaches a category inside the menu`,`${tabs}==='all,1,2,5'&&document.activeElement.id==='faq-tab-5'`);
  await open(file,1024);
  await evaluate(`(async()=>{document.querySelectorAll('.tab__text').forEach((t,i)=>{if(i)t.textContent='${rtl?'اسم طويل لتصنيف الأسئلة':'A long name of a category'} '+i});document.body.style.width='1000px';for(let i=0;i<40&&document.querySelector('.tab-more').hidden;i++)await new Promise(r=>setTimeout(r,50))})()`);
  await check(`${file}: long names move to the menu on a wide screen`,`(()=>{const t=[...document.querySelectorAll('.tab')].filter(e=>!e.hidden);return t.length>1&&t.length<6&&!document.querySelector('.tab-more').hidden&&t.every(e=>{const b=e.getBoundingClientRect(),p=${box('.faq-tabs')};return b.left>=p.left-1&&b.right<=p.right+1})&&${inside}})()`);

  // Rating
  const yes='.accordion:first-child .faq-rate button[value=yes]',second=yes.replace('first-child','nth-child(2)'),no=yes.replace('first-child','nth-child(3)').replace('yes]','no]');
  const said=n=>`document.querySelector('.accordion:nth-child(${n}) .faq-rate [role=status]').textContent`;
  await open(file,1440);
  await press(question(1));
  await check(`${file}: the rating stands 32px under the answer`,`Math.abs(${box('.faq-rate__ask')}.top-${box('.accordion__body p')}.bottom-32)<.6&&${box('.faq-rate__ask')}.height===40`);
  await press(yes);
  await check(`${file}: without a server the page says that nothing was sent`,`${said(1)}===document.querySelector('[data-faq]').dataset.ratePreview&&document.activeElement.matches('.faq-rate__done')&&${box('.faq-rate__ask')}.height===0`);
  await evaluate(`window.sent=[];FaqPage.setRatingHandler(async rating=>{sent.push(rating);if(sent.length===2)throw new Error('offline');return true})`);
  await press(question(2));await press(second);
  await check(`${file}: a sent rating is confirmed`,`${said(2)}===document.querySelector('[data-faq]').dataset.rateDone&&JSON.stringify(sent)==='[{"question":"faq-2","useful":true}]'`);
  await press(question(3));await press(no);
  await check(`${file}: a failed rating keeps the buttons and says so`,`sent[1].useful===false&&!document.querySelector('.accordion:nth-child(3) .feedback-error').hidden&&${box('.accordion:nth-child(3) .faq-rate__ask')}.height===40`);

  // Every part is optional
  await send('Page.addScriptToEvaluateOnNewDocument',{source:`document.addEventListener('readystatechange',()=>{if(document.readyState==='interactive'&&window.name==='parts'){document.querySelector('.faq-tabs').remove();document.querySelector('.faq-filter').remove();document.querySelectorAll('.faq-rate').forEach(e=>e.remove())}})`});
  await evaluate(`window.name='parts'`);
  await send('Page.reload');await wait(300);
  await press(field);await type(word);
  await check(`${file}: search works without categories, filter and rating`,`!document.querySelector('.tab')&&${shown}==='${found}'&&document.querySelectorAll('.accordion__title mark').length===2`);
  await evaluate(`window.name=''`);

  await send('Emulation.setScriptExecutionDisabled',{value:true});await open(file,1440);
  await check(`${file}: without JavaScript every answer and the filter are readable`,`[...document.querySelectorAll('.accordion__panel')].every(p=>p.getBoundingClientRect().height>24)&&${box('.filtration__panel')}.height>100&&${box('.filtration__panel')}.bottom<${box('.faq-list')}.top&&${box('.tab-list')}.height===0&&${box('.faq-rate')}.height===0&&${inside}`);
  await send('Emulation.setScriptExecutionDisabled',{value:false});
 }
 return results;
}
