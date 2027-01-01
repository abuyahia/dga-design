import path from 'node:path';
import {pathToFileURL} from 'node:url';
export async function runSearchPage({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width,height=900)=>{await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/search-page/pages',file)).href});await wait(200);};
 const press=async selector=>{
  const {x,y}=await evaluate(`(()=>{const e=document.querySelector(${JSON.stringify(selector)});e.scrollIntoView({block:'center',behavior:'instant'});const b=e.getBoundingClientRect();return {x:b.x+b.width/2,y:b.y+b.height/2}})()`);
  for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x,y,button:'left',clickCount:1});
  await wait(60);
 };
 const key=async(name,code)=>{for(const type of ['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:name,code:name,windowsVirtualKeyCode:code,...(name==='Enter'&&type==='keyDown'?{text:'\r'}:{})});await wait(60);};
 const type=async text=>{await send('Input.insertText',{text});await wait(60);};
 const shown=`[...document.querySelectorAll('[data-sp-item]')].filter(e=>!e.hidden).length`,count=`document.querySelector('[data-sp-count]').textContent`,marks=`[...document.querySelectorAll('mark')].map(m=>m.textContent)`;
 const box=selector=>`document.querySelector(${JSON.stringify(selector)}).getBoundingClientRect()`;
 const field='[data-sp-search] input',filter='.filtration__trigger',apply='.filtration__panel [type=submit]',more='.pagination__item--overflow';
 // SEARCH_PAGE=<name> checks one page in both languages, so the three can run side by side.
 const inside=`[...document.querySelectorAll('.sp-page *')].filter(e=>{const b=e.getBoundingClientRect();return b.width>1&&b.height>1&&!e.closest('.tooltip')&&getComputedStyle(e).visibility!=='hidden'&&(b.left<-1||b.right>innerWidth+1)}).length===0`;
 const pages=(process.env.SEARCH_PAGE?[process.env.SEARCH_PAGE+'.html']:['search-services.html','search-services-grid.html','search-general.html']).flatMap(p=>[p,p.replace('.html','-en.html')]);
 for(const file of pages) {
  const total=file.includes('general')?8:file.includes('grid')?15:6,rtl=!file.includes('-en');
  for(const width of [320,430,768,1024,1440]) {
   await open(file,width);
   await check(`${file} ${width}: nothing passes the edge of the screen`,`document.documentElement.scrollWidth<=innerWidth&&${inside}`);
   await check(`${file} ${width}: search button ${width<768?'hidden':'shown'}`,`(${box('.sp-search__submit')}.width>0)===${width>=768}`);
   if(file.includes('grid'))await check(`${file} ${width}: columns`,`new Set([...document.querySelectorAll('.sp-list>li')].map(e=>Math.round(e.getBoundingClientRect().left))).size===${width<768?1:width<1024?2:3}`);
   await press(filter);
   await check(`${file} ${width}: the filter panel stays inside the page`,`(()=>{const b=${box('.filtration__panel')},m=${box('.sp-body')};return b.width>=280&&b.left>=m.left&&b.right<=m.right})()`);
   if(width>=1024)await check(`${file} ${width}: the panel ends at the edge of its button`,`Math.abs(${box('.filtration__panel')}.${rtl?'left':'right'}-${box(filter)}.${rtl?'left':'right'})<1`);
   await press('.filtration__options li:nth-child(1) label');await press('.filtration__options li:nth-child(2) label');await press('.filtration__options li:nth-child(3) label');await press(apply);
   await check(`${file} ${width}: applied filters stay inside the page and do not cover the title`,`(()=>{const c=[...document.querySelectorAll('.filtration__results button')].map(e=>e.getBoundingClientRect()),h=${box('.sp-head__text')},m=${box('.sp-body')};return c.length===3&&c.every(b=>b.left>=m.left&&b.right<=m.right&&(b.right<=h.left||b.left>=h.right||b.top>=h.bottom||h.top>=b.bottom))&&document.documentElement.scrollWidth<=innerWidth})()`);
  }
  for(const width of [1024,1440]) {
   await open(file,width);
   await press(filter);await evaluate(`(document.querySelector('[data-filtration-more]:not([hidden])')||{click(){}}).click()`);await evaluate(`document.querySelectorAll('.filtration__options input').forEach(i=>{i.checked||i.click()})`);
   const top=await evaluate(`document.querySelector('.sp-list').getBoundingClientRect().top+scrollY`);
   await press(apply);
   if(file.includes('general'))await check(`${file} ${width}: one row of applied filters does not move the results`,`Math.abs(document.querySelector('.sp-list').getBoundingClientRect().top+scrollY-${top})<1`);
   await evaluate(`document.querySelector('[data-sp-query]').textContent='word '.repeat(40)`);
   await check(`${file} ${width}: a long title does not meet all the applied filters`,`(()=>{const a=${box('.sp-head__text')},b=${box('.filtration__results')},l=${box('.sp-list')};return (b.left>=a.right||b.right<=a.left)&&b.bottom<=l.top&&${inside}})()`);
  }
  await open(file,1440);
  await check(`${file}: starts with every result and no mark`,`${shown}===${total}&&${count}==='50'&&${marks}.length===0`);
  await press(field);await type(rtl?'الانشاء':'HOUSING');
  await check(`${file}: typing marks the words and keeps the text of the results`,`${marks}.length===${total}&&${marks}.every(t=>t===${JSON.stringify(rtl?'الإنشاء':'housing')})&&document.querySelector('[data-sp-query]').textContent===${JSON.stringify(rtl?'الانشاء':'HOUSING')}`);
  await key('Enter',13);
  await check(`${file}: the text stays after the search`,`document.querySelector(${JSON.stringify(field)}).value!==''&&location.search===''`);
  await key('Tab',9);
  await check(`${file}: the clear button is reached with the keyboard`,`document.activeElement.matches('.search-box__clear')`);
  await key('Enter',13);
  await check(`${file}: clearing returns the first state`,`document.querySelector(${JSON.stringify(field)}).value===''&&${marks}.length===0&&${count}==='50'&&document.querySelector('[data-sp-query]').textContent===${JSON.stringify(rtl?'السكنية':'housing')}`);
  await type('qqq');
  await check(`${file}: no result`,`${shown}===0&&${count}==='0'&&!document.querySelector('[data-sp-empty]').hidden&&document.querySelector('.pagination').hidden`);
  await key('a',65);await open(file,1440);
  await press(filter);await press('.filtration__options li:nth-child(2) label');await press(apply);
  const one=await evaluate(`Number(document.querySelectorAll('.filtration__options .filtration__count')[1].textContent.match(/\\d+/)[0])`);
  await check(`${file}: the filter shows its results`,`${shown}===${one}&&${count}==='${one}'&&document.querySelectorAll('.filtration__results button').length===1`);
  await press('.filtration__results button');
  await check(`${file}: removing the filter shows every result`,`${shown}===${total}&&${count}==='50'&&!document.querySelector('.pagination').hidden`);
  await press(filter);await press('.filtration__panel .search-box__input');await type('qqq');
  await check(`${file}: a missing option is reported`,`!document.querySelector('.filtration__empty').hidden`);
  await open(file,1440);
  const state=`[document.querySelector('.sp-sort').dataset.spSort,[...document.querySelectorAll('.sp-sort svg')].filter(s=>getComputedStyle(s).display!=='none').map(s=>s.dataset.icon+getComputedStyle(s).transform).join()].join(' ')`;
  const order=`[...document.querySelectorAll('[data-sp-item]')].map(e=>e.dataset.spItem).join()`,first=await evaluate(order);
  const down='asc sort-by-down-02none',up='desc sort-by-down-02matrix(1, 0, 0, -1, 0, 0)';
  if(!file.includes('general')){await check(`${file}: not sorted at first`,`${state}===' sorting-05none'`);await press('.sp-sort');}
  await check(`${file}: ascending`,`${state}==='${down}'&&${order}==='${first}'`);
  await press('.sp-sort');
  await check(`${file}: descending`,`${state}==='${up}'&&${order}==='${first.split(',').reverse().join()}'`);
  const current=`[...document.querySelectorAll('[data-sp-page][aria-current=page]')].map(a=>a.dataset.spPage).join()`,prev='[data-sp-step="-1"]',next='[data-sp-step="1"]';
  await check(`${file}: no previous page on page 1`,`!document.querySelector('${prev}').hasAttribute('href')&&document.querySelector('${prev}').getAttribute('aria-disabled')==='true'`);
  await press(next);
  await check(`${file}: next page`,`${current}==='2'&&document.querySelector('${prev}').hasAttribute('href')&&!document.querySelector('${prev}').hasAttribute('aria-disabled')`);
  await press(more);
  await check(`${file}: more pages open`,`document.querySelector('${more}').getAttribute('aria-expanded')==='true'&&${box('.pagination__overflow-panel')}.height>0`);
  await key('Escape',27);
  await check(`${file}: Escape closes them and keeps the focus`,`document.querySelector('${more}').getAttribute('aria-expanded')==='false'&&document.activeElement.matches('${more}')`);
  await press(more);await press('h1');
  await check(`${file}: a press outside closes them`,`document.querySelector('${more}').getAttribute('aria-expanded')==='false'`);
  await press(more);await press('[data-sp-page="5"]');
  await check(`${file}: a page of the list`,`${current}==='5'&&document.querySelector('${more}').classList.contains('pagination__item--current')&&document.querySelector('${more}').getAttribute('aria-expanded')==='false'&&document.activeElement.matches('${more}')&&[...document.querySelectorAll('.pagination__overflow-check')].filter(s=>getComputedStyle(s).display!=='none').length===1`);
  await press('[data-sp-page="999"]');
  await check(`${file}: no next page on the last one`,`${current}==='999'&&!document.querySelector('${next}').hasAttribute('href')`);
 }
 const mark=(html,query)=>`(()=>{const n=document.querySelector('[data-sp-text]'),f=document.querySelector('${field}');n.innerHTML=${JSON.stringify(html)};f.value=${JSON.stringify(query)};f.dispatchEvent(new Event('input',{bubbles:true}));return n.innerHTML.replaceAll(' class="sp-mark"','')})()`;
 await open('search-general.html',1440);
 for(const [name,html,query,expected] of [
  ['tashkeel','الحَجْزُ &lt;b&gt; حجز','حجز','ال<mark>حَجْزُ</mark> &lt;b&gt; <mark>حجز</mark>'],
  ['words apart','housing under construction','construction  HOUS','<mark>hous</mark>ing under <mark>construction</mark>'],
  ['overlapping words','abcabc','abca bc','<mark>abcabc</mark>'],
  ['part of a ligature','سﻻم','ل','س<mark>ﻻ</mark>م'],
  ['an icon stays','link <svg></svg>units','units link','<mark>link</mark> <svg></svg><mark>units</mark>'],
  ['letters of two units','a😀b','b','a😀<mark>b</mark>'],
  ['no word','housing','   ','housing'],
 ])results.push({name:`marking: ${name}`,pass:await evaluate(mark(html,query))===expected});
 await check('live results: the filter and the links follow the query',`(()=>{const r=document.querySelector('.sp-page');SearchPage.update(r,'قرض & سكن',7);return [...r.querySelectorAll('.sp-sort,[data-sp-pages] a[href]')].every(a=>new URLSearchParams(a.getAttribute('href')).get('q')==='قرض & سكن')&&r.querySelector('[data-sp-filter]').elements.q.value==='قرض & سكن'&&r.querySelector('[data-sp-count]').textContent==='7'})()`);
 await send('Network.enable');await send('Network.setBlockedURLs',{urls:['*.js']});
 for(const file of pages) {
  await open(file,430);
  await check(`${file}: without JavaScript the filter stands in the page`,`document.documentElement.scrollWidth<=innerWidth&&${box('.filtration__panel')}.height>200&&${box('.filtration__panel')}.bottom<=${box('.sp-list')}.top`);
 }
 await send('Network.setBlockedURLs',{urls:[]});
 return results;
}
