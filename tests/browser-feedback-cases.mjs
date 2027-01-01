import path from 'node:path';
import {pathToFileURL} from 'node:url';
export async function runFeedback({send,evaluate,wait,root}) {
 const results=[];
 const load=async(file,width=1440,dir='rtl')=>{await send('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:pathToFileURL(path.join(root,file)).href});await evaluate(`document.documentElement.dir=${JSON.stringify(dir)}`);};
 const check=async(name,expression)=>results.push({name,pass:await evaluate(expression)});
 const click=selector=>evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);
 await send('Emulation.setFocusEmulationEnabled',{enabled:true});
 for(const kind of ['page','service'])for(const dir of ['rtl','ltr'])for(const width of [320,430,768,1440]) {
  await load('dist/government/'+(kind==='page'?'about.html':'service-new-request.html'),width,dir);
  await check(`${kind} default ${dir} ${width}`,`document.documentElement.scrollWidth<=innerWidth&&document.querySelectorAll('[data-feedback-component]').length===1&&document.querySelector('[data-feedback-component]').dataset.feedbackComponent==='${kind}'&&[...document.images].every(i=>i.complete&&i.naturalWidth>0)&&document.querySelector('.feedback-form').hidden`);
  await click(kind==='page'?'[data-feedback=no]':'[data-rating-open]');
  await check(`${kind} open ${dir} ${width}`,`!document.querySelector('.feedback-form').hidden&&document.documentElement.scrollWidth<=innerWidth&&document.activeElement.name==='${kind==='page'?'reason':'score'}'&&(()=>{const [a,b]=[...document.querySelector('.feedback-body').children].map(e=>e.getBoundingClientRect());return ${width<768?'b.top>=a.bottom':'a.top===b.top'}})()`);
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await check(`${kind} escape ${dir} ${width}`,`document.querySelector('.feedback-form').hidden&&document.activeElement.matches('[data-feedback], [data-rating-open]')`);
 }
 await load('dist/government/about.html'); await click('[data-feedback=yes]');
 await check('Page reason required',`document.querySelector('.feedback-form').requestSubmit();!document.querySelector('.feedback-error').hidden&&!document.querySelector('.feedback-form').hidden`);
 await check('Several reasons allowed',`[...document.querySelectorAll('[data-reason-group=yes] input')].forEach(i=>i.click());document.querySelectorAll('input[name=reason]:checked').length===4&&document.querySelector('.feedback-error').hidden`);
 await check('Changing choice clears stale reasons',`document.querySelector('[data-feedback=no]').click();document.querySelectorAll('input[name=reason]:checked').length===0&&[...document.querySelectorAll('[data-reason-group=yes] input')].every(i=>i.disabled)&&document.querySelectorAll('[data-reason-group=no]:not([hidden])').length===4`);
 await click('[data-reason-group=no] input');await evaluate(`document.querySelector('.feedback-form').requestSubmit()`);await wait(50);
 await check('Page local completion honest',`document.querySelector('.feedback-form').hidden&&!document.querySelector('.feedback-result').hidden&&document.querySelector('.feedback-status').textContent.includes('لم تُرسل')&&document.activeElement.classList.contains('feedback-result')`);
 await load('dist/government/service-new-request.html');await click('[data-rating-open]');
 await check('Score required before submitting',`document.querySelector('.feedback-form').requestSubmit();!document.querySelector('.feedback-form').hidden&&document.querySelector('input[name=score]').validity.valueMissing`);
 await evaluate(`document.querySelector('input[name=score]').focus()`);
 await send('Input.dispatchKeyEvent',{type:'keyDown',key:'ArrowRight',code:'ArrowRight',windowsVirtualKeyCode:39});
 await check('Native stars keyboard selection',`document.querySelector('input[name=score]:checked')?.value==='2'&&document.activeElement.value==='2'`);
 await click('input[name=score][value="4"]');
 await check('Selected stars fill up to score',`[...document.querySelectorAll('.service-rating-input .rating__star-icon')].filter(i=>i.src.includes('StateSelected')).length===4`);
 await evaluate(`document.querySelector('.feedback-form').requestSubmit()`);await wait(50);
 await check('Service local completion and chosen value',`document.querySelector('.feedback-result-value').textContent.includes('(4.0)')&&[...document.querySelectorAll('.feedback-result .rating__star-icon')].filter(i=>i.src.includes('StateSelected')).length===4&&document.querySelector('.feedback-status').textContent.includes('لم تُرسل')&&document.querySelectorAll('.feedback-result input').length===0`);
 await load('dist/government/service-new-request.html');await click('[data-rating-open]');await click('input[value="5"]');
 await evaluate(`window.adapterCalls=0;PlatformFeedback.setSubmitHandler(document.querySelector('.feedback'),async payload=>{window.adapterCalls++;window.savedPayload=payload;return new Promise(resolve=>window.finishFeedback=resolve)});document.querySelector('textarea').value='تجربة';document.querySelector('form.feedback-form').requestSubmit()`);
 await check('Pending disables controls and prevents duplicate submit',`document.querySelector('.feedback-form').dispatchEvent(new Event('submit',{cancelable:true}));window.adapterCalls===1&&document.querySelector('.feedback-form').getAttribute('aria-busy')==='true'&&document.querySelector('[data-feedback-close]').disabled`);
 await evaluate(`window.finishFeedback(false)`);await wait(50);
 await check('Failure keeps input and permits retry',`!document.querySelector('.feedback-error').hidden&&!document.querySelector('.feedback-form').hidden&&document.querySelector('textarea').value==='تجربة'&&!document.querySelector('[type=submit]').disabled`);
 await evaluate(`PlatformFeedback.setSubmitHandler(document.querySelector('.feedback'),async p=>{window.savedPayload=p;return true});document.querySelector('.feedback-form').requestSubmit()`);await wait(50);
 await check('Confirmed adapter success and subject',`document.querySelector('.feedback-status').textContent==='تم إرسال ردك بنجاح!'&&window.savedPayload.score===5&&window.savedPayload.subject==='new-request'&&window.savedPayload.comment==='تجربة'`);
 for(const name of ['page-feedback','service-rating']) {
  await load('final/s-components/'+name+'/showcases/index.html',430);
  await check(`${name} multiple instances valid`, `[...document.querySelectorAll('[id]')].length===new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size&&document.querySelectorAll('[data-feedback-component]').length===${name==='page-feedback'?19:15}&&[...document.images].every(i=>i.complete&&i.naturalWidth>0)`);
  const opened=await evaluate(`document.querySelectorAll('.feedback-form:not([hidden])').length`);
  await click(name==='page-feedback'?'[data-live] [data-feedback=yes]':'[data-live] [data-rating-open]');
  await check(`${name} instances isolated`,`document.querySelectorAll('.feedback-form:not([hidden])').length===${opened}+1&&!document.querySelector('[data-live] .feedback-form').hidden`);
  await check(`${name} drawn states start correctly`,`[...document.querySelectorAll('[data-feedback-component]')].every(c=>{const s=c.dataset.state;return c.querySelector('.feedback-form').hidden===(s!=='open')&&c.querySelector('.feedback-result').hidden===(s!=='submitted')})`);
  await check(`${name} code tabs`,`(()=>{const codes=[...document.querySelectorAll('.code-pane code')].map(c=>c.textContent);return codes.length===${name==='page-feedback'?19:15}&&codes.every(c=>c.includes('data-feedback-component')&&!c.includes('data-initialized')&&!c.includes('showcase'))})()`);
  await check(`${name} connected note`,name==='page-feedback'?`!document.querySelector('.feedback-note')`:`[...document.querySelectorAll('.feedback-note')].every(n=>!n.textContent.includes('معاينة'))`);
 }
 for(const name of ['page-feedback','service-rating']) {
  const page=name==='page-feedback';
  await load('final/s-components/'+name+'/showcases/index.html',1440);await wait(100);
  await check(`${name} all in one is last`,`(()=>{const last=[...document.querySelectorAll('[data-feedback-component]')].slice(-2),codes=[...document.querySelectorAll('.code-pane')].slice(-2);return last.every((c,i)=>c===document.querySelectorAll('[data-all-in-one] [data-feedback-component]')[i]&&c.lang===['ar','en'][i])&&codes.every(c=>!c.textContent.includes('data-example'))})()`);
  for(const lang of ['ar','en'])for(const width of ['desktop','mobile']) {
   const row=`.showcase__row:has([data-all-in-one] [lang=${lang}]) `,all=row+'[data-all-in-one] ',title=`${name} all in one ${lang}`;
   await click(row+`[data-example-width=${width}]`);await click(row+'[data-example-restart]');
   const state=(value,part)=>`document.querySelector('${all}[data-feedback-component]').dataset.state==='${value}'&&document.querySelector('${all}${part}').offsetHeight>0`;
   await check(`${title} default ${width}`,state('default','.feedback-summary'));
   for(const answer of page?['yes','no']:['']) {
    await click(all+(page?`[data-feedback=${answer}]`:'[data-rating-open]'));
    await check(`${title} open ${answer} ${width}`,state('open','.feedback-form')+`&&(()=>{const [a,b]=[...document.querySelector('${all}.feedback-body').children].map(e=>e.getBoundingClientRect());return ${width==='mobile'?'b.top>=a.bottom':'a.top===b.top'}})()`);
   }
   await click(all+(page?'.feedback-reason:not([hidden]) input':'input[value="4"]'));
   await evaluate(`document.querySelector('${all}form').requestSubmit()`);await wait(50);
   await check(`${title} submitted ${width}`,state('submitted','.feedback-result')+`&&document.querySelector('${all}.feedback-status [role=status]').textContent.includes('${lang==='en'?'Your feedback is submitted!':'تم إرسال ردك بنجاح'}')`);
  }
 }
 await load('final/s-components/page-feedback/showcases/index.html',1440);
 await check('Statistics hide while open',`(()=>{const s=document.querySelector('[data-live] .feedback-summary .feedback-statistics');const before=s.offsetHeight>0;document.querySelector('[data-live] [data-feedback=yes]').click();return before&&s.offsetHeight===0&&document.querySelector('[data-live] .feedback-close').offsetHeight>0})()`);
 await evaluate(`document.querySelector('[data-live] .feedback-reason:not([hidden]) input').click();document.querySelector('[data-live] form').requestSubmit()`);await wait(50);
 await check('Statistics return after submitting',`document.querySelector('[data-live] .feedback-result .feedback-statistics').offsetHeight>0&&document.querySelector('[data-live] .feedback-status [role=status]').textContent==='تم إرسال ردك بنجاح'`);
 for(const [frame,count] of [['desktop-ar-open-yes',2],['mobile-ar-open-yes',3]])await check(`Gender options ${frame}`,`[...document.querySelectorAll('[data-feedback-id=${frame}] .feedback-gender .radio')].filter(e=>e.offsetHeight).length===${count}`);
 await check('English messages',`(()=>{const c=document.querySelector('[data-feedback-id=desktop-en-open-no]');c.querySelector('form').requestSubmit();return c.querySelector('.feedback-error').textContent==='Choose at least one reason.'})()`);
 await send('Emulation.setScriptExecutionDisabled',{value:true});
 await load('dist/government/about.html',320);await check('No JS feedback explains availability',`document.querySelector('[data-feedback=yes]').hidden&&document.querySelector('noscript').textContent.includes('JavaScript')&&document.documentElement.scrollWidth<=innerWidth`);
 await send('Emulation.setScriptExecutionDisabled',{value:false});
 return results;
}
