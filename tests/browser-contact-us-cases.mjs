import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Places in the Figma frames [left, top, width, height] in the English direction; top counts from the start of the section.
// The Arabic page is the same picture mirrored. text: height of the paragraph, which is one line shorter in Arabic on phones.
const FRAMES=[
 {width:1440,left:80,field:404,step:[428,92],title:84,card:[944,40,416,768],pad:40,fields:400,total:848,text:{ar:48,en:48},band:23,feedback:88},
 {width:430,left:16,field:398,step:[0,92],title:76,card:[16,0,398,768],pad:16,fields:816,total:0,text:{ar:72,en:96},band:16,feedback:156},
];
const STRONG='rgb(22, 22, 22)',GRAY='rgb(108, 115, 127)',GREEN='rgb(27, 131, 84)',RED='rgb(180, 35, 24)',OK='rgb(6, 118, 71)',FILL='rgb(243, 244, 246)',LINE='rgb(210, 214, 219)',TITLE='rgb(31, 42, 55)',BAND='rgb(247, 253, 249)';
export async function runContactUs({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width,query='')=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/contact-us/pages',file)).href+query});await wait(200);};
 const key=async name=>{const code={Tab:9,Enter:13,ArrowDown:40}[name];for(const type of ['rawKeyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:name,code:name,windowsVirtualKeyCode:code,...(type==='rawKeyDown'&&name==='Enter'?{type:'keyDown',text:'\r'}:{})});};
 const click=async selector=>{const [x,y]=await evaluate(`(()=>{const e=document.querySelector(${JSON.stringify(selector)});e.scrollIntoView({block:'center',behavior:'instant'});const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]})()`);for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});await wait(150);};
 const inside=`[...document.querySelectorAll('main *')].filter(e=>e.checkVisibility()&&!e.closest('.sr-only')).every(e=>{const b=e.getBoundingClientRect();return b.left>=0&&b.right<=innerWidth})`;
 // Position from the reading start and from the top of the section.
 const at=`(s=>{const e=typeof s==='string'?document.querySelector(s):s,b=e.getBoundingClientRect();return [document.dir==='rtl'?innerWidth-b.right:b.left,b.top-document.querySelector('main').getBoundingClientRect().top,b.width,b.height]})`;
 const near=(got,want)=>`((a,b)=>b.every((v,i)=>v===null||Math.abs(a[i]-v)<.6))(${got},${JSON.stringify(want)})`;
 const css=(selector,name,pseudo='')=>`getComputedStyle(document.querySelector(${JSON.stringify(selector)})${pseudo?`,'${pseudo}'`:''}).${name}`;
 const choose=(name,size)=>evaluate(`(()=>{const d=new DataTransfer(),i=document.querySelector('#attachment');d.items.add(new File([new Uint8Array(${size})],${JSON.stringify(name)}));i.files=d.files;i.dispatchEvent(new Event('change',{bubbles:true}))})()`);
 const fill=`for(const [id,v] of Object.entries({'first-name':'نورة','last-name':'Ali','email':'a@b.sa','phone':'501234567'}))document.getElementById(id).value=v;`;
 // CONTACT_PAGE=contact-us or contact-us-en runs one page, so that both can run side by side.
 for(const file of ['contact-us.html','contact-us-en.html'].filter(f=>!process.env.CONTACT_PAGE||f===process.env.CONTACT_PAGE+'.html')) {
  const lang=file.includes('-en')?'en':'ar';
  for(const width of [320,430,767,768,1023,1024,1440,1920]) {
   await open(file,width);
   const where=`${file} ${width}`;
   await check(`${where}: nothing passes the edge of the screen`,`document.documentElement.scrollWidth<=innerWidth&&${inside}`);
   await check(`${where}: two fields in a row from 768px, one on phones`,`(()=>{const [a,b]=[...document.querySelectorAll('.contact-us-fields>*')].map(i=>i.getBoundingClientRect());return ${width>767?'a.top===b.top&&Math.abs(a.width-b.width)<.1':'a.left===b.left&&b.top-a.bottom===24'}})()`);
   await check(`${where}: the card stands ${width>1023?'beside':'under'} the form`,`(()=>{const c=document.querySelector('.contact-us-card').getBoundingClientRect(),i=document.querySelector('.contact-us-intro').getBoundingClientRect(),f=document.querySelector('.contact-us-form').getBoundingClientRect();return ${width>1023?'c.top===i.top&&(document.dir==="rtl"?c.right<f.left:c.left>f.right)':'Math.abs(c.top-f.bottom-32)<.6&&c.width===f.width'}})()`);
   await check(`${where}: no text is cut`,`[...document.querySelectorAll('.contact-us-card *,.contact-us-form label,.contact-us-form p,.input-affix')].filter(e=>e.checkVisibility()&&!(e instanceof SVGElement)&&!e.closest('.sr-only,.btn__icon,.t-icon')).every(e=>e.scrollWidth<=e.clientWidth+2||getComputedStyle(e).display==='inline')`); // a copy button passes its row by 2px on purpose
  }
  for(const frame of FRAMES) {
   await open(file,frame.width);
   const where=`${file} ${frame.width}`,text=frame.text[lang],phone=frame.width===430;
   const fields=frame.title+38+16+text+32,send_=fields+frame.fields+32,card=phone?[16,send_+40+32,398,768]:frame.card,total=phone?card[1]+768+40:frame.total;
   await check(`${where}: breadcrumb, title and text stand where Figma puts them`,`${near(`${at}('.breadcrumb')`,[frame.left,40,null,20])}&&${near(`${at}('h1')`,[frame.left,frame.title,null,38])}&&${near(`${at}('.contact-us-intro p')`,[frame.left,frame.title+54,null,text])}`);
   await check(`${where}: title is 30/38 bold, the text 16/24`,`(()=>{const h=getComputedStyle(document.querySelector('h1')),p=getComputedStyle(document.querySelector('.contact-us-intro p'));return h.fontSize==='30px'&&h.lineHeight==='38px'&&h.fontWeight==='700'&&h.color==='${STRONG}'&&p.fontSize==='16px'&&p.lineHeight==='24px'&&p.color==='${STRONG}'})()`);
   await check(`${where}: the pale band ends ${frame.band}px under the text and adds no width`,`(()=>{const s=getComputedStyle(document.querySelector('.contact-us-intro'));return s.backgroundColor==='${BAND}'&&s.boxShadow.startsWith('${BAND}')&&new RegExp('^inset\\\\(-40px .* -${frame.band}px\\\\)$|^inset\\\\(-40px -\\\\S+ -${frame.band}px\\\\)$').test(s.clipPath)&&document.documentElement.scrollWidth===innerWidth})()`);
   await check(`${where}: eight controls have the places and heights of Figma`,`(()=>{const at=${at},h=[68,68,68,68,68,68,124,116];let top=${fields};return [...document.querySelectorAll('.contact-us-fields>*')].every((f,i)=>{const g=at(f),x=${frame.left}+(i%2)*${frame.step[0]},ok=Math.abs(g[0]-x)<.6&&Math.abs(g[1]-top)<.6&&Math.abs(g[2]-${frame.field})<.6&&g[3]===h[i];${phone?'top+=h[i]+24':'if(i%2)top+=h[i-1]+24'};return ok})})()`);
   await check(`${where}: button, card and section end where Figma ends them`,`${near(`${at}('.contact-us-form>.btn')`,[frame.left,send_,null,40])}&&${near(`${at}('.contact-us-card')`,card)}&&Math.abs(document.querySelector('main').getBoundingClientRect().height-${total})<.6`);
   await check(`${where}: last-modified line and feedback follow`,`document.querySelector('.t-updated').offsetHeight===52&&Math.abs(document.querySelector('.page-feedback').getBoundingClientRect().height-${frame.feedback})<.6&&document.querySelector('.t-updated').classList.contains('t-updated--end')===${lang==='en'}`);
   await check(`${where}: fields are gray without a border, labels semibold 14/20 with a red star`,`[...document.querySelectorAll('.contact-us-fields .text-input')].every((f,i)=>{const l=f.querySelector('label'),s=getComputedStyle(l),star=l.querySelector('.label__required'),b=getComputedStyle(f.querySelector('.text-input__field'));return s.fontWeight==='600'&&s.fontSize==='14px'&&s.lineHeight==='20px'&&b.backgroundColor==='${FILL}'&&b.borderTopColor==='rgba(0, 0, 0, 0)'&&!!star===(i<4)&&(!star||getComputedStyle(star).color==='${RED}')})`);
   await check(`${where}: the country code is 16px, text, 4px, arrow 20px, 16px`,`(()=>{const at=${at},a=at('.input-affix'),s=at('.input-affix__select'),r=at('.input-affix__arrow'),f=at('#phone'),field=at(document.querySelector('.input-affix').parentElement),c=getComputedStyle(document.querySelector('.input-affix__select'));return a[0]===field[0]&&a[2]===s[2]&&s[3]===40&&a[2]>92&&a[2]<97&&r[2]===20&&Math.abs(a[0]+a[2]-r[0]-20-16)<.6&&c.paddingInlineStart==='16px'&&c.paddingInlineEnd==='40px'&&c.color==='${STRONG}'&&${css('.input-affix','backgroundColor')}==='${FILL}'&&Math.abs(f[0]-a[0]-a[2]-(document.dir==='rtl'?16:8))<.6})()`);
   await check(`${where}: the phone number reads from the left and starts beside the country code`,`(()=>{const p=document.querySelector('#phone'),s=getComputedStyle(p);return s.direction==='ltr'&&s.textAlign===(document.dir==='rtl'?'right':'start')})()`);
   await check(`${where}: the category is gray, 16px from the edge, with the arrow of 11.25 by 6.25px`,`(()=>{const at=${at},f=at(document.querySelector('#category').closest('.text-input__field')),s=at('#category'),c=at('.select-input__chevron');return ${css('#category','color')}==='${GRAY}'&&Math.abs(s[0]-f[0]-16)<.1&&Math.abs(c[2]-11.25)<.1&&Math.abs(c[3]-6.25)<.1&&Math.abs(f[0]+f[2]-c[0]-c[2]-20.375)<.1&&Math.abs(c[1]+c[3]/2-f[1]-20)<.1})()`);
   await check(`${where}: file upload has a semibold label 16/24, a text 12/18 in two lines and the small button`,`(()=>{const l=getComputedStyle(document.querySelector('.file-upload__label')),h=document.querySelector('.file-upload__helper'),b=document.querySelector('[data-file-browse]');return l.fontWeight==='600'&&l.fontSize==='16px'&&getComputedStyle(h).fontSize==='12px'&&h.offsetHeight===36&&b.offsetHeight===32&&!document.querySelector('.file-upload__file').checkVisibility()})()`);
   await check(`${where}: card has the border, radius and padding of Figma`,`(()=>{const at=${at},c=at('.contact-us-card'),g=at('.contact-us-group'),s=getComputedStyle(document.querySelector('.contact-us-card'));return g[0]-c[0]===${frame.pad}&&g[1]-c[1]===40&&c[2]-g[2]===${2*frame.pad}&&s.borderRadius==='16px'&&s.borderTopWidth==='1px'&&s.borderTopColor==='${LINE}'&&s.backgroundColor==='rgb(255, 255, 255)'})()`);
   await check(`${where}: titles, channels, accounts, line and numbers stand where Figma puts them`,`(()=>{const at=${at},top=at('.contact-us-card')[1]+40,t=s=>[...document.querySelectorAll(s)].map(e=>Math.round(at(e)[1]-top)).join();return t('.contact-us-card h2')==='0,384,500'&&t('.contact-us-channel')==='44,112,180,248,316'&&t('.contact-us-social .btn')==='420,420,420'&&t('.contact-us-card .divider')==='475'&&t('.contact-us-group:last-child li')==='544,584,624'&&t('.contact-us-group:last-child>.link')==='664'})()`);
   await check(`${where}: titles are 18/28 bold, names bold 16/24, values green`,`[...document.querySelectorAll('.contact-us-card h2')].every(e=>{const s=getComputedStyle(e);return s.fontSize==='18px'&&s.lineHeight==='28px'&&s.fontWeight==='700'&&s.color==='${TITLE}'})&&[...document.querySelectorAll('.contact-us-name')].every(e=>{const s=getComputedStyle(e);return s.fontSize==='16px'&&s.lineHeight==='24px'&&s.fontWeight==='700'})&&[...document.querySelectorAll('.contact-us-value>:is(.link,.contact-us-plain,.btn),.contact-us-channel>.t-icon')].every(e=>getComputedStyle(e).color==='${GREEN}')&&[...document.querySelectorAll('.contact-us-value strong')].every(e=>getComputedStyle(e).fontWeight==='600')`);
   await check(`${where}: copy icons are 20px, 8px after the value, in a button of 24px`,`[...document.querySelectorAll('.t-copy')].every(b=>{const at=${at},i=at(b.querySelector('.btn__icon')),v=at(b.previousElementSibling),x=at(b);return x[2]===24&&x[3]===24&&i[2]===20&&i[3]===20&&Math.abs(i[0]-v[0]-v[2]-8)<.6&&Math.abs(i[1]-x[1]-2)<.1&&!b.querySelector('.t-copy__done').checkVisibility()})&&document.querySelectorAll('.t-copy').length===7`);
   await check(`${where}: accounts are 32px apart by 8px with icons of 20px`,`(()=>{const at=${at},b=[...document.querySelectorAll('.contact-us-social .btn')].map(at);return b.length===3&&b.every((x,i)=>x[2]===32&&x[3]===32&&Math.abs(x[0]-b[0][0]-40*i)<.6)&&at('.contact-us-social .btn__icon')[2]===20&&${css('.contact-us-social .btn','color')}==='${STRONG}'})()`);
  }
  // The form
  const copy=lang==='ar'?{form:'تواصل معنا',card:'تواصل مع آمر',code:'رمز الدولة',copy:'نسخ رقم الجوال: 9200343222',copied:'تم النسخ',type:/صيغة/,size:/أكبر/,empty:/فارغ/,placeholder:'اقتراحات',files:'رفع المرفقات',browse:'تصفح الملفات'}
   :{form:'Contact us',card:'Contact Amer',code:'Country code',copy:'Copy Phone: 9200343222',copied:'Copied',type:/format/,size:/larger/,empty:/empty/,placeholder:'Suggestion',files:'Upload files',browse:'Browse Files'};
  await open(file,1440);
  await check(`${file}: an empty form is not sent, and the first required field gets the focus`,`(()=>{const f=document.querySelector('.contact-us-form');let sent=false;f.addEventListener('submit',e=>{sent=true;e.preventDefault()});f.querySelector('[type=submit]').click();return !sent&&document.activeElement.id==='first-name'})()`);
  await check(`${file}: an email without @ is refused`,`(()=>{${fill}const e=document.querySelector('#email');e.value='a.b.sa';const wrong=!e.validity.valid;e.value='a@b.sa';return wrong&&document.querySelector('.contact-us-form').checkValidity()})()`);
  await open(file,1440);
  await evaluate(`${fill}document.querySelector('.input-affix__select').value='+965';document.querySelector('#category').value='complaint'`);
  await check(`${file}: a chosen category is dark, a longer code keeps the arrow free`,`${css('#category','color')}==='${STRONG}'&&document.querySelector('.input-affix__select').selectedOptions[0].textContent==='\\u200e+965'&&${inside}`);
  await evaluate(`document.querySelector('#subject').focus()`);await key('Enter');await wait(400);
  await check(`${file}: a complete form is sent with Enter and holds every field`,`(()=>{const q=new URLSearchParams(location.search);return q.get('first-name')==='نورة'&&q.get('phone-code')==='+965'&&q.get('phone')==='501234567'&&q.get('category')==='complaint'&&[...q.keys()].join()==='first-name,last-name,email,phone-code,phone,subject,category,message,attachment'})()`);
  // The file
  await open(file,1440);
  const row=`document.querySelector('.file-item')`,message=`document.querySelector('[data-file-error]').textContent`;
  await choose('report.PDF',2*1024*1024);
  await check(`${file}: a file of exactly 2MB is accepted, with the green icon and its name`,`${row}.checkVisibility()&&!${row}.classList.contains('file-item--error')&&document.querySelector('[data-file-name]').textContent==='report.PDF'&&document.querySelector('.file-item__icon--success').checkVisibility()&&!document.querySelector('.file-item__icon--error').checkVisibility()&&${css('.file-item__icon--success','color')}==='${OK}'&&document.querySelector('[data-file-status]').textContent==='report.PDF'`);
  for(const [name,size,kind] of [['a.pdf',2*1024*1024+1,'size'],['a.docx',5,'type'],['pdf',5,'type'],['a.png',0,'empty']]) {
   await choose(name,size);
   await check(`${file}: ${name} of ${size} bytes shows its message in red`,`${row}.classList.contains('file-item--error')&&${copy[kind]}.test(${message})&&document.querySelector('.file-item__error-row').checkVisibility()&&document.querySelector('.file-item__icon--error').checkVisibility()&&!document.querySelector('.file-item__icon--success').checkVisibility()&&${css('.file-item__icon--error','color')}==='${RED}'&&document.querySelector('[data-file-status]').textContent.includes(${message})`);
  }
  await check(`${file}: a wrong file stops the form and moves the focus to the browse button`,`(()=>{${fill}let prevented=false;const f=document.querySelector('.contact-us-form');addEventListener('submit',e=>{prevented=e.defaultPrevented;e.preventDefault()},{once:true});f.requestSubmit();return prevented&&document.activeElement.matches('[data-file-browse]')})()`);
  await click('[data-file-remove]');
  await check(`${file}: removing the file hides the row, frees the form and returns the focus`,`!${row}.checkVisibility()&&document.querySelector('#attachment').files.length===0&&document.activeElement.matches('[data-file-browse]')&&(()=>{let prevented=true;addEventListener('submit',e=>{prevented=e.defaultPrevented;e.preventDefault()},{once:true});document.querySelector('.contact-us-form').requestSubmit();return !prevented})()`);
  await check(`${file}: the browse button opens the list of files`,`(()=>{let opened=0;const i=document.querySelector('#attachment');i.click=()=>opened++;document.querySelector('[data-file-browse]').click();return opened===1})()`);
  // Copy
  await open(file,1440);
  await evaluate(`window.copied=[];document.addEventListener('copy',()=>copied.push(document.getSelection().toString()||document.activeElement.value));Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{copied.push(t)}}})`);
  await click('.t-copy');
  await check(`${file}: the button copies the value, shows a tick and says so`,`copied.join()==='9200343222'&&document.querySelector('.t-copy__done').checkVisibility()&&!document.querySelector('.t-copy .btn__icon').checkVisibility()&&document.querySelector('body>p[role=status]').textContent==='${copy.copied}'&&document.activeElement.matches('.t-copy')&&document.querySelector('.t-copy').offsetWidth===24`);
  await wait(2100);
  await check(`${file}: the copy icon comes back after two seconds`,`!document.querySelector('.t-copy__done').checkVisibility()&&document.querySelector('.t-copy .btn__icon').checkVisibility()`);
  await evaluate(`copied.length=0;Object.defineProperty(navigator,'clipboard',{configurable:true,value:undefined})`);
  await click('.contact-us-channel:nth-child(4) .t-copy');
  await check(`${file}: without the clipboard of the browser the older way copies too`,`copied.join()==='00966-11-434-6654'&&document.querySelector('.contact-us-channel:nth-child(4) .t-copy').classList.contains('is-copied')&&!document.querySelector('textarea.sr-only')&&document.activeElement.matches('.contact-us-channel:nth-child(4) .t-copy')`);
  await evaluate(`document.execCommand=()=>false`);
  await click('.contact-us-channel:nth-child(2) .t-copy');
  await check(`${file}: a failed copy shows no tick and says so`,`!document.querySelector('.contact-us-channel:nth-child(2) .t-copy').classList.contains('is-copied')&&document.querySelector('body>p[role=status]').textContent===document.querySelector('.t-copy').dataset.failed`);
  // Keyboard
  await open(file,1440);
  await evaluate(`document.querySelector('.breadcrumb a').focus()`);
  const order=[];
  for(let i=0;i<14;i++){await key('Tab');order.push(await evaluate(`(e=>e.id||e.name||e.getAttribute('href')||e.dataset.copy||(e.matches('[data-file-browse]')?'browse':e.type))(document.activeElement)`));
   if(order.at(-1)==='phone-code')await check(`${file}: the country list shows its ring inside the field`,`${css('.input-affix','outlineStyle')}==='solid'&&${css('.input-affix','outlineOffset')}==='-4px'`);}
  results.push({name:`${file}: Tab goes through the form, then the card, in reading order`,pass:order.join()==='first-name,last-name,email,phone-code,phone,subject,category,message,browse,submit,tel:9200343222,9200343222,sms:199099,199099'});
  // Names
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  const named=(role,name)=>nodes.some(n=>!n.ignored&&n.role?.value===role&&n.name?.value===name);
  const find=(role,name)=>nodes.find(n=>!n.ignored&&n.role?.value===role&&n.name?.value===name);
  results.push({name:`${file}: form, card, country list and copy button have their names`,pass:named('form',copy.form)&&named('complementary',copy.card)&&nodes.some(n=>!n.ignored&&/combobox|MenuListPopup/i.test(n.role?.value||'')&&n.name?.value===copy.code)&&named('button',copy.copy)});
  results.push({name:`${file}: the browse button is described by the label and the limits`,pass:(d=>d.startsWith(copy.files)&&d.includes('.pdf'))(find('button',copy.browse)?.description?.value||'')});
  await send('Accessibility.disable');
  // Long texts
  await open(file,320);
  await choose(`${'long-file-name-'.repeat(8)}.pdf`,10);
  await evaluate(`document.querySelectorAll('.contact-us-form label,.contact-us-card :is(h2,p.contact-us-name,strong)').forEach(e=>e.append(' ${lang==='ar'?'نص طويل يحتاج إلى أكثر من سطر واحد على شاشة الجوال':'a long text that needs more than one line on the screen of a phone'}'));document.querySelectorAll('.contact-us-channel .link')[2].textContent='a.very.long.address.of.the.contact.centre@ministry.example.gov.sa'`);
  await check(`${file}: long labels, names, addresses and file names wrap; icons keep their size`,`document.documentElement.scrollWidth<=320&&${inside}&&[...document.querySelectorAll('.contact-us-channel>.t-icon')].every(e=>e.offsetWidth===24)&&[...document.querySelectorAll('.t-copy')].every(e=>e.offsetWidth===24)`);
 }
 return results;
}
