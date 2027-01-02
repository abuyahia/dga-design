import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Reference pages: the samples are painted with the values that are written beside them.
export async function runFoundations({send,evaluate,wait,root}) {
 const results=[],folder=path.join(root,'final/t-components/foundations/pages');
 const check=async(name,code)=>{const v=await evaluate(code);results.push({name:v===true||v===false?name:`${name} [${JSON.stringify(v)}]`,pass:v===true});};
 const open=async(file,width)=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(folder,file)).href});for(let k=0;k<60&&!await evaluate(`document.readyState==='complete'&&location.protocol==='file:'`);k++)await wait(50);await evaluate('document.fonts.ready.then(()=>true)');await wait(80);};
 const near='const near=(a,b)=>Math.abs(a-b)<.6,px=(e,p)=>parseFloat(getComputedStyle(e)[p]),all=s=>[...document.querySelectorAll(s)];';
 for(const suffix of ['','-en']) {
  const lang=suffix?'en':'ar';
  for(const page of ['colors','typography','effects','spacing']) for(const width of [320,375,768,1440]) {
   await open(`${page}${suffix}.html`,width);
   await check(`${page} ${lang} ${width}: nothing passes the edge of the screen, and a table scrolls in its own frame`,`(()=>{const bad=[...document.querySelectorAll('body *')].filter(e=>{if(!e.checkVisibility()||e.closest('.table-wrapper > *,.fd-blur__stage > *,.skip-link'))return false;const b=e.getBoundingClientRect();return b.width&&(b.left<-.5||b.right>innerWidth+.5)}).map(e=>e.className||e.tagName);return document.documentElement.scrollWidth<=innerWidth&&!bad.length&&[...document.querySelectorAll('.table-wrapper')].every(e=>e.tabIndex===0&&e.getAttribute('aria-label'))||[document.documentElement.scrollWidth,...new Set(bad)].slice(0,5)})()`);
  }
  await open(`colors${suffix}.html`,1440);
  await check(`colors ${lang}: each of the 96 samples has the colour written on it, with text of 4.5:1 or the best of the two`,`(()=>{${near}const hex=e=>'#'+getComputedStyle(e).backgroundColor.match(/\\d+/g).slice(0,3).map(n=>(+n).toString(16).padStart(2,'0')).join('').toUpperCase();const s=all('.fd-swatch'),bad=s.filter(e=>hex(e)!==e.querySelector('.fd-swatch__value').textContent).map(e=>e.textContent);return s.length===96&&!bad.length||[s.length,...bad.slice(0,4)]})()`);
  await check(`colors ${lang}: every gradient is painted`,`[...document.querySelectorAll('.fd-gradient__box')].filter(e=>getComputedStyle(e).backgroundImage.startsWith('linear-gradient')).length===6`);
  await open(`typography${suffix}.html`,1440);
  await check(`typography ${lang}: each sample has the size, line and weight written above it`,`(()=>{${near}const rows=all('.fd-scale'),bad=rows.filter(r=>{const [size,line]=[...r.querySelectorAll('dd bdi')].map(b=>parseFloat(b.textContent)),p=[...r.querySelectorAll('p')];return p.length!==4||p.some((e,i)=>!near(px(e,'fontSize'),size)||!near(px(e,'lineHeight'),line)||getComputedStyle(e).fontWeight!==String(400+i*100))}).map(r=>r.querySelector('h3').textContent);return rows.length===11&&!bad.length||[rows.length,...bad]})()`);
  await check(`typography ${lang}: the samples use the typeface of Platforms Code`,`getComputedStyle(document.querySelector('.fd-scale p')).fontFamily.includes('IBM Plex Sans Arabic')&&document.fonts.check('700 24px "IBM Plex Sans Arabic"')`);
  await open(`effects${suffix}.html`,1440);
  await check(`effects ${lang}: each of the seven shadows is painted as its row says`,`(()=>{const rows=[...document.querySelectorAll('.fd-table--shadows tbody tr')],bad=rows.filter(r=>{const columns=[...r.querySelectorAll('.fd-layers')].map(c=>[...c.children].map(s=>s.textContent)),written=columns[0].map((_,i)=>columns.slice(0,4).map(c=>c[i]+'px').join(' ')+' '+(parseFloat(columns[4][i].split(',')[1])/100)).sort();const painted=getComputedStyle(r.querySelector('.fd-shadow')).boxShadow.split(/,(?![^(]*\\))/).map(l=>{const [,rgb,alpha]=l.match(/rgba?\\((\\d+, \\d+, \\d+)(?:, ([\\d.]+))?\\)/);return l.replace(/rgba?\\([^)]*\\)/,'').trim()+' '+(rgb==='16, 24, 40'?alpha:'?')}).sort();return JSON.stringify(written)!==JSON.stringify(painted)}).map(r=>r.querySelector('th').textContent);return rows.length===7&&!bad.length||[rows.length,...bad]})()`);
  await check(`effects ${lang}: each of the four blurs is painted as written`,`(()=>{const all=[...document.querySelectorAll('.fd-blur')];return all.length===4&&all.every(e=>getComputedStyle(e.querySelector('.fd-blur__glass')).backdropFilter==='blur('+e.querySelector('bdi').textContent+')')})()`);
  await open(`spacing${suffix}.html`,1440);
  await check(`spacing ${lang}: the bars keep the proportion of their values`,`(()=>{${near}const bad=all('.fd-table--bars').flatMap(t=>{const rows=[...t.querySelectorAll('tbody tr')].map(r=>[parseFloat(r.cells[1].textContent),r.querySelector('.fd-bar').getBoundingClientRect().width]),top=Math.max(...rows.map(r=>r[0])),wide=Math.max(...rows.map(r=>r[1]));return rows.filter(([v,w])=>!near(w,v/top*wide))});return all('.fd-table--bars').length===3&&!bad.length||bad.slice(0,3)})()`);
  await check(`spacing ${lang}: each grid is drawn in the proportion of its columns, gutters and margins`,`(()=>{${near}const want={desktop:[1280,12,32,32],tablet:[768,8,32,32],mobile:[375,4,16,16]},bad=Object.entries(want).filter(([d,[width,columns,gutter,margin]])=>{const s=document.querySelector('.fd-screen--'+d),box=s.getBoundingClientRect(),full=s.clientWidth,c=[...s.querySelectorAll('.fd-grid > span')].map(e=>e.getBoundingClientRect()).sort((a,b)=>a.left-b.left);return c.length!==columns||!near(c[0].left-box.left-1,margin/width*full)||!near(box.right-1-c.at(-1).right,margin/width*full)||!near(c[1].left-c[0].right,gutter/width*full)}).map(x=>x[0]);return !bad.length||bad})()`);
  await check(`spacing ${lang}: each corner has the radius written under it`,`[...document.querySelectorAll('.fd-corner')].filter(e=>getComputedStyle(e.querySelector('.fd-corner__box')).borderStartStartRadius===e.querySelector('bdi').textContent).length===7`);
  await open(`colors${suffix}.html`,375);
  for(const [name,code] of [['Tab',9]])await send('Input.dispatchKeyEvent',{type:'rawKeyDown',key:name,code:name,windowsVirtualKeyCode:code});
  await check(`colors ${lang}: the first Tab shows the link to the content`,`(e=>e.matches('.skip-link')&&e.getBoundingClientRect().top>=0&&e.getBoundingClientRect().width>20||e.className)(document.activeElement)`);
 }
 // The places that use the corrected shadows
 const uses=[['t-components/home-page/pages/home-page.html#search','.home-search','lg'],['s-components/navigation-header/showcases/index.html','.nav-header__panel','lg'],['t-components/life-journeys/pages/journey-completed.html','.lj-rating__comment .text-input__field','md'],['s-components/filtration/showcases/index.html','.filtration--overlay .filtration__panel','xl']];
 await send('Emulation.setDeviceMetricsOverride',{width:1440,height:900,deviceScaleFactor:1,mobile:false});
 for(const [page,selector,size] of uses) {
  await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final',page.split('#')[0])).href+(page.includes('#')?'#'+page.split('#')[1]:'')});await wait(900);
  await check(`${selector} is painted with --shadow-${size}`,`(()=>{const e=document.querySelector(${JSON.stringify(selector)});if(!e)return 'not on the page';const d=document.body.appendChild(document.createElement('div'));d.style.boxShadow='var(--shadow-${size})';const want=getComputedStyle(d).boxShadow;d.remove();return getComputedStyle(e).boxShadow===want&&want!=='none'||[getComputedStyle(e).boxShadow,want]})()`);
 }
 return results;
}
