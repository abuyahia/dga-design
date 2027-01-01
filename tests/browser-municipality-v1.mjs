import path from 'node:path';
import {pathToFileURL} from 'node:url';

// Municipality V1 browser gate: layout at 320/768/1280 in RTL and LTR, interactions, no-JS and reduced motion.
export async function runMunicipality({send,evaluate,wait,root}) {
 const results=[],base=path.join(root,'dist/products/municipality');
 const load=async(page,width=1280,dir='rtl')=>{await send('Emulation.setDeviceMetricsOverride',{width,height:950,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:pathToFileURL(path.join(base,page.split('?')[0])).href+(page.includes('?')?'?'+page.split('?')[1]:'')});await wait(120);await evaluate(`document.documentElement.dir=${JSON.stringify(dir)}`);};
 const pages=['index.html','city-home.html','municipalities.html','municipality-ufuq.html','services.html','service-commercial-license.html','report.html','notices.html','notice-n01.html','notice-n03.html','projects.html','project-pr01.html','consultations.html','consultation-c03.html','you-said-we-did.html','transparency.html','news.html','news-nw01.html','regulations.html','open-data.html','organization.html','mayor.html','contact.html','search.html'];
 for(const page of pages)for(const dir of ['rtl','ltr'])for(const width of [320,768,1280]){
  await load(page,width,dir);
  const checks=await evaluate(`(async()=>{document.querySelectorAll('img[loading=lazy]').forEach(x=>x.loading='eager');await Promise.all([...document.images].map(x=>x.complete?0:new Promise(r=>{x.onload=x.onerror=r;})));const failures=[...document.querySelectorAll('body *')].filter(x=>{const r=x.getBoundingClientRect();return r.width>0&&(r.left < -1||r.right>innerWidth+1)}).slice(0,8).map(x=>({tag:x.tagName,class:x.className,left:x.getBoundingClientRect().left,right:x.getBoundingClientRect().right}));return {fits:document.documentElement.scrollWidth<=innerWidth,h1:document.querySelectorAll('h1').length===1,styles:[...document.querySelectorAll('link[rel=stylesheet]')].every(x=>x.sheet),images:[...document.images].every(x=>x.naturalWidth>0),alts:[...document.images].every(x=>x.hasAttribute('alt')),cardsFill:[...document.querySelectorAll('.record-card')].every(x=>{const p=x.parentElement;if(getComputedStyle(p).display!=='grid')return true;const track=parseFloat(getComputedStyle(p).gridTemplateColumns.split(' ')[0]);return x.getBoundingClientRect().width>=track-2}),failures}})()`);
  results.push({page,dir,width,checks,pass:checks.fits&&checks.h1&&checks.styles&&checks.images&&checks.alts&&checks.cardsFill});
 }
 const check=async(name,expression)=>results.push({name,pass:await evaluate(expression)});
 const visible=`[...document.querySelectorAll('[data-record]')].filter(x=>!x.hidden).length`;
 await load('notices.html?kind=investment',430);await check('notices: URL parameter preselects type',`${visible}===2`);
 await check('notices: status filter',`(()=>{const s=document.querySelector('[data-filter-kind]');s.value='';s.dispatchEvent(new Event('input'));const t=document.querySelector('[data-filter-status]');t.value='closed';t.dispatchEvent(new Event('input'));return ${visible}===1})()`);
 await check('notices: reference search and empty state',`(()=>{document.querySelector('[data-filter-status]').value='';const q=document.querySelector('[data-filter-query]');q.value='UF-EXP';q.dispatchEvent(new Event('input'));const one=${visible}===1;q.value='zzz';q.dispatchEvent(new Event('input'));return one&&!document.querySelector('[data-filter-empty]').hidden})()`);
 await load('notices.html',430);await check('notices: how-to accordion collapses and toggles',`(()=>{const t=[...document.querySelectorAll('.municipality-accordion .accordion__trigger')];if(t.length!==5||t.some(x=>x.getAttribute('aria-expanded')!=='false'))return false;t[0].click();return t[0].getAttribute('aria-expanded')==='true'&&!document.getElementById(t[0].getAttribute('aria-controls')).hidden})()`);
 await load('projects.html?municipality=m-ufuq',430);await check('projects: municipality from URL',`${visible}===2`);
 await load('services.html?task=pay',430);await check('services: task facet from URL',`[...document.querySelectorAll('[data-service-card]')].filter(x=>!x.hidden).length===1&&document.querySelector('[data-task-filter="pay"]').getAttribute('aria-pressed')==='true'`);
 await load('service-commercial-license.html',430);await check('service tabs enhanced',`document.querySelector('#tab-requirements').click();!document.querySelector('#panel-requirements').hidden`);
 await load('notices.html',1280);await check('whole card is clickable and keyboard focusable',`(()=>{const link=document.querySelector('.municipality-card__link');link.focus();const card=link.closest('.municipality-card');const r=card.getBoundingClientRect();const hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height-8);return document.activeElement===link&&(hit===link||link.contains(hit)||getComputedStyle(link,'::after').position==='absolute')})()`);
 await load('index.html',375);await check('mobile navigation opens',`document.querySelector('.site-menu-toggle').focus();document.querySelector('.site-menu-toggle').click();document.querySelector('.site-menu-toggle').getAttribute('aria-expanded')==='true'`);
 await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});await check('mobile navigation closes with Escape',`document.querySelector('.site-menu-toggle').getAttribute('aria-expanded')==='false'`);
 const perRow=sel=>`(()=>{const el=document.querySelector(${JSON.stringify(sel)});const k=[...el.children];const t=k[0].getBoundingClientRect().top;return k.filter(x=>Math.abs(x.getBoundingClientRect().top-t)<2).length})()`;
 const gutter=sel=>`getComputedStyle(document.querySelector(${JSON.stringify(sel)})).columnGap===getComputedStyle(document.documentElement).getPropertyValue(${JSON.stringify('--grid-desktop-gutter')}).trim()`;
 await load('index.html',1320);await check('grid: desktop quarters (tasks) = 4 per row on 12 columns',`${perRow('.municipality-task-grid')}===4&&${gutter('.municipality-task-grid')}`);
 await check('grid: desktop card grids = 3 per row with the desktop gutter',`${perRow('[aria-labelledby="home-municipalities"] .ds-grid')}===3&&${perRow('[aria-labelledby="home-services"] .ds-grid')}===3&&${gutter('[aria-labelledby="home-municipalities"] .ds-grid')}`);
 await load('regulations.html',1320);await check('grid: resource library = 3 per row',`${perRow('.ds-grid')}===3`);
 await load('index.html',800);await check('grid: tablet = 2 per row',`${perRow('.municipality-task-grid')}===2&&${perRow('[aria-labelledby="home-municipalities"] .ds-grid')}===2`);
 await load('index.html',375);await check('grid: mobile = 1 per row',`${perRow('.municipality-task-grid')}===1&&${perRow('[aria-labelledby="home-municipalities"] .ds-grid')}===1`);
 await load('index.html',1280);await check('home search submits to search page',`document.querySelector('.municipality-home-search').getAttribute('action')==='search.html'`);
 await load('search.html?q=رخصة',430);await check('search finds licences',`[...document.querySelectorAll('[data-search-record]')].filter(x=>!x.hidden).length>=3`);
 await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]});await load('index.html',1280);await check('reduced motion honored',`[...document.querySelectorAll('*')].every(x=>{const s=getComputedStyle(x);return parseFloat(s.animationDuration||0)===0&&parseFloat(s.transitionDuration||0)===0})`);await send('Emulation.setEmulatedMedia',{features:[]});
 await send('Emulation.setScriptExecutionDisabled',{value:true});
 await load('notices.html',320);await check('no JS: notices complete, controls hidden',`document.querySelectorAll('[data-record]').length===6&&[...document.querySelectorAll('[data-record]')].every(x=>!x.hidden)&&document.querySelector('.record-collection__controls').hidden`);
 await load('notices.html',320);await check('no JS: how-to steps readable',`[...document.querySelectorAll('.municipality-accordion .accordion__panel')].every(x=>!x.hidden)`);
 await load('projects.html',320);await check('no JS: projects complete',`document.querySelectorAll('[data-record]').length===5`);
 await load('services.html',320);await check('no JS: services complete',`[...document.querySelectorAll('[data-service-card]')].every(x=>!x.hidden)&&document.querySelectorAll('[data-service-card]').length===8`);
 await load('report.html',320);await check('no JS: report categories readable',`document.querySelectorAll('.municipality-issue-category').length===6`);
 await send('Emulation.setScriptExecutionDisabled',{value:false});
 return results;
}
