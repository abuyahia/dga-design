import path from 'node:path';
import {pathToFileURL} from 'node:url';
// Top and height of every part in the Figma frames; null where our phone page differs (the contract says why).
const PHOTO={ar:{hero:[144,491],about:[635,404],services:[1039,560],news:[1599,654],partners:[2253,250],updated:[2503,52],footer:[2555,504]},en:{hero:[144,491],about:[635,428],services:[1063,560],news:[1623,678],partners:[2301,250],updated:[2551,52],footer:[2603,520]}};
const up=(frame,by)=>Object.fromEntries(Object.entries(frame).map(([name,[top,height]])=>[name,[top-by,height]]));
const PHONE={ar:{hero:[132,491],about:[623,662],services:[1285,558],news:[1843,null]},en:{hero:[152,491],about:[643,686],services:[1329,null]}};
const PARTS={hero:'.home-hero',about:'[aria-labelledby=about-title]',services:'[aria-labelledby=services-title]',news:'[aria-labelledby=news-title]',partners:'[aria-labelledby=partners-title]',updated:'.t-updated',footer:'footer'};
const GREEN='rgb(27, 131, 84)',WHITE='rgb(255, 255, 255)',STRONG='rgb(22, 22, 22)',GRAY='rgb(243, 244, 246)',DEEP='rgb(7, 77, 49)';
export async function runHomePage({send,evaluate,wait,root}) {
 const results=[];
 const check=async(name,code)=>results.push({name,pass:await evaluate(code)===true});
 const open=async(file,width,hash='')=>{await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:'about:blank'});await send('Page.navigate',{url:pathToFileURL(path.join(root,'final/t-components/home-page/pages',file)).href+hash});await wait(250);};
 const key=async(name,modifiers=0)=>{const code={Tab:9,Enter:13,Escape:27,ArrowLeft:37,ArrowRight:39}[name];for(const type of ['rawKeyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:name,code:name,modifiers,windowsVirtualKeyCode:code,...(type==='rawKeyDown'&&name==='Enter'?{type:'keyDown',text:'\r'}:{})});await wait(60);};
 const css=(selector,name)=>`getComputedStyle(document.querySelector(${JSON.stringify(selector)})).${name}`;
 const at=`(s=>{const e=typeof s==='string'?document.querySelector(s):s,b=e.getBoundingClientRect();return [document.dir==='rtl'?innerWidth-b.right:b.left,b.top+scrollY,b.width,b.height]})`;
 const panel=`document.querySelector('.home-search')`,opener=`document.querySelector('[data-home-search-open]')`,field=`document.querySelector('.home-search input')`;
 const opened=`(${panel}.checkVisibility()&&${opener}.getAttribute('aria-expanded')==='true')`,closed=`(!${panel}.checkVisibility()&&${opener}.getAttribute('aria-expanded')==='false'&&!${opener}.hasAttribute('data-selected'))`;
 // HOME_LANG=ar or en runs one language, so that both can run side by side.
 for(const lang of ['ar','en'].filter(l=>!process.env.HOME_LANG||l===process.env.HOME_LANG)) {
  const end=lang==='ar'?'.html':'-en.html',other=lang==='ar'?'-en.html':'.html',file='home-page'+end,rtl=lang==='ar';
  for(const variant of ['','-gradient','-illustration','-long-footer']) for(const width of [320,375,430,599,600,767,768,1024,1279,1280,1440,1920]) {
   const page=`home-page${variant}${end}`,where=`${page} ${width}`;
   await open(page,width);
   await check(`${where}: nothing passes the edge of the screen but the rows`,`document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('body *')].filter(e=>e.checkVisibility()&&!e.closest('.sr-only,.skip-link,.carousel__track,.home-partners,.home-hero__art,svg')&&getComputedStyle(e).position!=='absolute').every(e=>{const b=e.getBoundingClientRect();return b.left>=-.5&&b.right<=innerWidth+8})`);
   await check(`${where}: no text is cut`,`[...document.querySelectorAll('main :is(h1,h2,h3,p,strong),main .btn,footer :is(h2,a,p)')].filter(e=>e.checkVisibility()).every(e=>e.scrollWidth<=e.clientWidth+1||getComputedStyle(e).display==='inline')`);
   await check(`${where}: ${width<768?'the news is a row with four dots':width<1280?'four news cards in two columns':'three news cards side by side'}`,`(()=>{const cards=[...document.querySelectorAll('.home-news .card')].filter(e=>e.checkVisibility()),dots=document.querySelector('.home-news .carousel__controls'),tops=new Set(cards.map(c=>Math.round(c.getBoundingClientRect().top))),track=document.querySelector('.home-news .carousel__track');return ${width<768?`cards.length===6&&tops.size===1&&dots.checkVisibility()&&dots.children.length===4&&track.tabIndex===0`:width<1280?`cards.length===4&&tops.size===2&&!dots.checkVisibility()&&!track.hasAttribute('tabindex')`:`cards.length===3&&tops.size===1&&!dots.checkVisibility()&&!track.hasAttribute('tabindex')&&track.scrollWidth<=track.clientWidth+1`}})()`);
   if(variant==='-illustration') await check(`${where}: the illustration does not touch the text`,`(()=>{const a=document.querySelector('.home-hero__art').getBoundingClientRect(),t=document.querySelector('.lj-hero__content>div').getBoundingClientRect(),x=a.width*.2;return ${width<768?'a.bottom<=t.top+.5':'(document.dir==="rtl"?a.right-x<=t.left:a.left+x>=t.right)'}})()`);
  }
  // Places of the desktop frames
  for(const [variant,by] of [['',0],['-gradient',40],['-illustration',40]]) {
   const page=`home-page${variant}${end}`,frame=up(PHOTO[lang],by);
   await open(page,1440);
   for(const [name,selector] of Object.entries(PARTS)) await check(`${page} 1440: ${name} stands where Figma puts it`,`((a,b)=>Math.abs(a[1]-b[0])<.8&&Math.abs(a[3]-b[1])<.8&&(${name==='updated'}||a[2]===1440))(${at}(${JSON.stringify(selector)}),${JSON.stringify(frame[name])})`);
   await check(`${page} 1440: the page has the height of the frame`,`document.documentElement.scrollHeight===${frame.footer[0]+frame.footer[1]}`);
   await check(`${page} 1440: title 60/72 semibold, text 20/30, ${variant==='-illustration'?'dark with a green button':'white with a white button'}`,`${css('h1','fontSize')}==='60px'&&${css('h1','lineHeight')}==='72px'&&${css('h1','fontWeight')}==='600'&&${css('.lj-hero p','fontSize')}==='20px'&&${css('h1','color')}==='${variant==='-illustration'?STRONG:WHITE}'&&${css('.lj-hero .btn','backgroundColor')}==='${variant==='-illustration'?GREEN:WHITE}'`);
   await check(`${page} 1440: four dots, the first one green`,`(()=>{const d=[...document.querySelectorAll('.home-hero .carousel__dot')],c=d.map(e=>getComputedStyle(e).backgroundColor);return d.length===4&&c[0]==='${GREEN}'&&c.slice(1).every(x=>x==='${variant==='-illustration'?'rgb(229, 231, 235)':WHITE}')})()`);
   await check(`${page} 1440: the footer is ${variant==='-illustration'?'gray':'green'}`,`${css('footer','backgroundColor')}==='${variant==='-illustration'?GRAY:DEEP}'&&${css('.ds-footer__logos','opacity')}==='${variant==='-illustration'?'0.7':'1'}'`);
   await check(`${page} 1440: numbers, cards and partners have the sizes of Figma`,`(()=>{const at=${at},s=at('.lj-stat'),n=at('.home-news .card'),p=[...document.querySelectorAll('.lj-partner')].map(at);return s[2]===224&&s[3]===204&&Math.abs(n[2]-416)<.1&&Math.abs(n[0]-80)<.1&&p.every(b=>b[2]===${rtl?98:117}&&b[3]===100)&&Math.abs(p[0][0]-${rtl?140:135})<1&&Math.abs(p.at(-1)[0]+p.at(-1)[2]-${rtl?1300:1305})<1})()`);
  }
  await open('home-page-illustration'+end,1440);
  await check(`illustration ${lang}: fills its half at the end side`,`(()=>{const a=${at}('.home-hero__art');return a[0]===720&&a[2]===828&&${css('.home-hero__art','transform')}==='none'})()`);
  await open('home-page-gradient'+end,430);
  for(const [name,frame] of Object.entries(PHONE[lang])) await check(`gradient ${lang} 430: ${name} stands where Figma puts it`,`((a,b)=>Math.abs(a[1]-b[0])<.8&&(b[1]===null||Math.abs(a[3]-b[1])<.8))(${at}(${JSON.stringify(PARTS[name])}),${JSON.stringify(frame)})`);
  await check(`gradient ${lang} 430: title and text keep the size of the desktop, buttons of the sections are 32px`,`${css('h1','fontSize')}==='60px'&&${css('.lj-hero p','fontSize')}==='20px'&&[...document.querySelectorAll('.lj-section__title .btn')].every(b=>b.offsetHeight===32&&getComputedStyle(b).fontSize==='14px')`);
  await check(`gradient ${lang} 430: the news card is 360px wide in the middle, with both neighbours`,`(()=>{const c=[...document.querySelectorAll('.home-news .card')].map(e=>e.getBoundingClientRect()),m=c.filter(b=>b.left>=0&&b.right<=innerWidth);return m.length===1&&m[0].width===360&&Math.abs((m[0].left+m[0].right)/2-215)<1&&c.some(b=>b.left<0&&b.right>0)&&c.some(b=>b.left<430&&b.right>430)})()`);
  await check(`gradient ${lang} 430: partners pass both edges, with 32px arrows over them`,`(()=>{const c=[...document.querySelectorAll('.lj-partner')].map(e=>e.getBoundingClientRect()),b=[...document.querySelectorAll('.home-partners .btn')].map(e=>e.getBoundingClientRect());return c.some(x=>x.left<0&&x.right>0)&&c.some(x=>x.left<430&&x.right>430)&&b.every(x=>x.width===32&&x.height===32)&&Math.min(...b.map(x=>x.left))===16&&Math.max(...b.map(x=>x.right))===414})()`);
  await evaluate(`document.querySelector('.home-partners ul').scrollLeft=0`);
  await check(`gradient ${lang} 430: the first partner can be scrolled out from under the arrow`,`(()=>{const c=document.querySelector('.lj-partner').getBoundingClientRect(),b=document.querySelector('[data-lj-scroll=previous]').getBoundingClientRect();return ${rtl?'c.right<=b.left':'c.left>=b.right'}})()`);
  const before=await evaluate(`document.querySelector('.home-partners ul').scrollLeft`);
  await evaluate(`document.querySelector('[data-lj-scroll=next]').click()`);await wait(700);
  await check(`gradient ${lang} 430: an arrow moves the partners`,`Math.abs(document.querySelector('.home-partners ul').scrollLeft-${before})>100`);
  // Long footer
  await open('home-page-long-footer'+end,1440);
  await check(`long footer ${lang} 1440: height, two rows of three groups and one row of tools`,`(()=>{const at=${at},f=at('footer'),g=[...document.querySelectorAll('.ds-footer__group:not(.ds-footer__tools)')].map(at),t=[...document.querySelectorAll('.ds-footer__tool-group')].map(at),top=b=>Math.round(b[1]-f[1]);return Math.abs(f[3]-1112)<.1&&g.slice(0,3).every(b=>top(b)===56)&&g.slice(3).every(b=>top(b)===${rtl?400:392})&&t.every(b=>top(b)===${rtl?776:752})&&Math.abs(t[0][0]-80)<.1&&Math.abs(t[2][0]+t[2][2]-1360)<.1})()`);
  await check(`long footer ${lang} 1440: seven 32px tools with 20px drawings in the middle`,`(()=>{const b=[...document.querySelectorAll('.ds-footer__controls .btn')];return b.length===7&&b.every(e=>{const o=e.getBoundingClientRect(),i=e.querySelector('img').getBoundingClientRect();return o.width===32&&o.height===32&&i.width===20&&i.height===20&&Math.abs((i.top+i.bottom-o.top-o.bottom)/2)<.1})})()`);
  await open('home-page-long-footer'+end,430);
  await check(`long footer ${lang} 430: links, tools, logos, then the rights in the middle`,`(()=>{const at=${at},y=s=>at(s)[1],order=['.ds-footer__navigation','.ds-footer__logos','.ds-footer__copyright','.ds-footer__updated','.ds-footer__legal-links','.t-footer__date'].map(y),l=at('.ds-footer__logos'),c=document.querySelector('.ds-footer__copyright');return order.every((v,i)=>!i||v>order[i-1])&&l[0]===16&&l[2]===398&&getComputedStyle(c).textAlign==='center'&&at('.ds-footer__group')[0]===16&&at('.ds-footer__group')[2]===398})()`);
  // First section
  await open(file,1440);
  await evaluate(`document.querySelectorAll('.home-hero .carousel__dot')[2].click()`);await wait(900);
  await check(`${file}: a dot opens its slide`,`(()=>{const s=document.querySelectorAll('.home-hero .carousel__slide')[2].getBoundingClientRect();return Math.abs(s.left)<1&&document.querySelectorAll('.home-hero .carousel__dot')[2].getAttribute('aria-current')==='true'})()`);
  await evaluate(`document.querySelector('.home-hero .carousel__track').focus()`);await key(rtl?'ArrowRight':'ArrowLeft');await wait(700);
  await check(`${file}: an arrow key goes back one slide`,`document.querySelectorAll('.home-hero .carousel__dot')[1].getAttribute('aria-current')==='true'`);
  // Search panel
  await open(file,1440);
  await check(`${file}: the search panel starts closed`,closed);
  await evaluate(`${opener}.click()`);
  await check(`${file}: the search action opens it, looks selected, and the field has the focus`,`${opened}&&document.activeElement===${field}&&${css('[data-home-search-open]','backgroundColor')}==='${GREEN}'&&${css('[data-home-search-open]','color')}==='${WHITE}'&&${css('[data-home-search-open] .nav-header__glyph--white','visibility')}==='visible'&&location.hash===''`);
  await check(`${file}: the panel has the place, size and parts of Figma`,`(()=>{const at=${at},p=at('.home-search'),f=at('.home-search .search-box__field'),b=at('.home-search form>.btn'),c=at('.home-search__close'),h=at('.home-search h2'),k=[...document.querySelectorAll('.home-search .chip')].map(at);return p[1]===144&&p[2]===1440&&Math.abs(p[3]-292)<.1&&${css('.home-search','borderEndEndRadius')}==='16px'&&f[3]===40&&Math.abs(f[0]-80)<.1&&f[1]===248&&b[3]===40&&Math.abs(b[0]+b[2]-1360)<.1&&Math.abs(b[0]-f[0]-f[2]-16)<.1&&c[1]===176&&c[2]===32&&Math.abs(c[0]+c[2]-1360)<.1&&h[1]===328&&k.length===3&&k.every(x=>x[3]===32&&x[1]===372)&&k[1][0]-k[0][0]-k[0][2]===8})()`);
  await key('Escape');
  await check(`${file}: Escape closes it and gives the focus back`,`${closed}&&document.activeElement===${opener}`);
  await key('Enter');
  await check(`${file}: Enter on the action opens it again`,opened);
  await evaluate(`document.querySelector('.home-search__close').click()`);
  await check(`${file}: its button closes it and gives the focus back`,`${closed}&&document.activeElement===${opener}`);
  await evaluate(`${opener}.click();${opener}.click()`);
  await check(`${file}: a second press of the action closes it`,closed);
  await evaluate(`${opener}.click()`);
  for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x:700,y:700,button:'left',clickCount:1});
  await check(`${file}: a click on the page closes it`,closed);
  await evaluate(`${opener}.click();[...document.querySelectorAll('.home-search .chip')].at(-1).focus()`);await key('Tab');await wait(60);
  await check(`${file}: it closes when the focus moves on to the page`,`${closed}&&document.querySelector('main').contains(document.activeElement)`);
  await evaluate(`${opener}.click()`);await send('Input.insertText',{text:rtl?'رخصة':'permit'});
  await check(`${file}: the clear button appears with the text`,`document.querySelector('.home-search .search-box__clear').checkVisibility()`);
  await key('Enter');await wait(300);
  await check(`${file}: the search goes to the search page with its word`,`location.pathname.endsWith('/search-page/pages/search-general${end}')&&new URLSearchParams(location.search).get('q')==='${rtl?'رخصة':'permit'}'&&!!document.querySelector('.sp-search')`);
  await open(file,1440);
  await evaluate(`${opener}.click();document.querySelector('.home-search .chip').click()`);await wait(300);
  await check(`${file}: a suggestion opens the search page with its word`,`location.pathname.endsWith('/search-page/pages/search-general${end}')&&new URLSearchParams(location.search).get('q')==='${rtl?'التدريب':'Training'}'&&!!document.querySelector('.sp-search')`);
  await open(file,1440,'#search');
  await check(`${file}#search: the address opens it`,`${opened}&&document.activeElement===${field}&&scrollY===0`);
  await key('Escape');
  await check(`${file}#search: closing it clears the address`,`${closed}&&location.hash===''`);
  await open(file,430);
  await evaluate(`document.querySelector('.nav-header__toggle').click();${opener}.click()`);
  await check(`${file} 430: the action closes the menu and opens the panel`,`${opened}&&!${opener}.checkVisibility()&&document.activeElement===${field}&&${at}('.home-search')[2]===430&&${at}('.home-search')[1]===${at}('.t-header')[1]+${at}('.t-header')[3]`);
  await key('Escape');
  await check(`${file} 430: closing it gives the focus to the menu button`,`${closed}&&document.activeElement===document.querySelector('.nav-header__toggle')`);
  // Without JavaScript
  await send('Emulation.setScriptExecutionDisabled',{value:true});await open(file,1440);
  await check(`${file}: without JavaScript the panel is closed, and slides, cards and links stay`,`!${panel}.checkVisibility()&&document.querySelectorAll('.home-hero .lj-hero__slide').length===4&&document.querySelector('.home-news .card').checkVisibility()`);
  await open(file,1440,'#search');
  await check(`${file}: without JavaScript the link shows the panel`,`${panel}.checkVisibility()&&!document.querySelector('.home-search__close').checkVisibility()`);
  await send('Emulation.setScriptExecutionDisabled',{value:false});
  // Names
  await open(file,1440);await evaluate(`${opener}.click()`);
  await send('Accessibility.enable');
  const {nodes}=await send('Accessibility.getFullAXTree');
  const named=(role,name)=>nodes.some(n=>!n.ignored&&n.role?.value===role&&n.name?.value===name);
  const names=rtl?[['link','البحث'],['searchbox','بحث'],['button','إغلاق البحث'],['region','القسم الرئيسي'],['region','قسم الخدمات'],['list','الشركاء'],['button','الشركاء التالون'],['link','عام الذكاء الاصطناعي']]:[['link','Search'],['searchbox','Search'],['button','Close search'],['region','Hero Section'],['region','Services Section'],['list','Partners'],['button','Next partners'],['link','Year of Artificial Intelligence']];
  results.push({name:`${file}: actions, sections, lists and logos have their names`,pass:names.every(([role,name])=>named(role,name))});
  await send('Accessibility.disable');
  // Long texts
  await open(file,320);
  await evaluate(`document.querySelectorAll('main :is(h1,h2,h3),.lj-stat span:last-child').forEach(e=>e.append(' ${rtl?'نص طويل يحتاج إلى أكثر من سطر':'a long text that needs more than one line'}'))`);
  await check(`${file}: long texts wrap`,`document.documentElement.scrollWidth<=320`);
  await check(`${file}: the language link opens the same page`,`document.querySelector('.nav-header__action[hreflang]').getAttribute('href')==='home-page${other}'`);
 }
 return results;
}
