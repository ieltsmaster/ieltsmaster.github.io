/* IELTS Master - Reading test UI layer (bottom bar, start card, result report). Test logic untouched. */
(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var G=function(c){try{return (0,eval)(c)}catch(e){return null}};
var tv=$('#testView'),qp=$('#questionsPane');if(!tv||!qp)return;
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
/* ---------- test name ---------- */
var m=location.pathname.match(/(full-)?test-0*(\d+)/);
var TN=m?((m[1]?'Full Test ':'Test ')+m[2]):'Reading Test';
var isFull=!!(m&&m[1]);
var ta=$('.top-actions');if(ta){var nm=document.createElement('span');nm.className='im-name';nm.textContent=TN;ta.appendChild(nm)}
/* ---------- bottom bar ---------- */
var pal=document.createElement('div');pal.className='im-pal';pal.id='imPal';pal.innerHTML='<div class="im-pal-parts"></div><div class="im-pal-in"></div><div class="im-pal-act"></div>';document.body.appendChild(pal);
var sub=$('.submit-top');if(sub){sub.textContent='Submit';$('.im-pal-act',pal).appendChild(sub)}
var items=[],parts=null,answeredMap={};
function curId(){return G('current&&current.id')}
function loadStore(){var id=curId();if(!id)return {};try{return JSON.parse(localStorage.getItem('ielts_answers_'+id)||'{}')||{}}catch(e){return {}}}
function groupOf(n){var r=null;$$('#questions .qgroup').forEach(function(g){var h=$('h2',g);var m=h&&h.textContent.match(/(\d+)\D+(\d+)/);if(m&&n>=+m[1]&&n<=+m[2])r={el:g,s:+m[1],e:+m[2]}});return r}
function domAnswered(n){
 var els=$$('#questionsPane [data-q="'+n+'"]');var found=false;
 if(!els.length&&!$$('input[name="q-'+n+'"]').length){var g=groupOf(n);if(!g)return false;var c=0;$$('input,select,textarea',g.el).forEach(function(i){if(i.type==='radio'||i.type==='checkbox'){if(i.checked)c++}else if((i.value||'').trim()!=='')c++});return c>(n-g.s)}
 els.forEach(function(el){var ins=el.matches('input,select,textarea')?[el]:$$('input,select,textarea',el);ins.forEach(function(i){if(i.type==='radio'||i.type==='checkbox'){if(i.checked)found=true}else if((i.value||'').trim()!=='')found=true})});
 $$('input[name="q-'+n+'"]').forEach(function(i){if(i.checked)found=true});
 return found}
function build(){
 var qs=G('current&&current.questions&&current.questions.map(function(q){return q.number})')||[];
 parts=G('current&&current.parts&&current.parts.map(function(p){return [p.start,p.end]})');
 items=qs;
 $('.im-pal-in',pal).innerHTML=qs.map(function(n){return '<button type="button" data-n="'+n+'">'+n+'</button>'}).join('');
 var pp=$('.im-pal-parts',pal);
 pp.innerHTML=parts?parts.map(function(p,i){return '<button type="button" data-p="'+i+'">P'+(i+1)+'</button>'}).join(''):'';
 pp.style.display=parts?'':'none';
 upd()}
function upd(){
 if(!items.length)return;
 var store=loadStore(),ap=G('typeof activePart!=="undefined"?activePart:0')||0,done=0;
 items.forEach(function(n){var a=false;var inPart=!parts||(parts[ap]&&n>=parts[ap][0]&&n<=parts[ap][1]);
  a=inPart?domAnswered(n):!!String(store[n]==null?'':store[n]).trim();
  if(a)done++;var b=$('.im-pal-in [data-n="'+n+'"]',pal);if(b)b.classList.toggle('ok',a)});
 $$('.im-pal-parts button',pal).forEach(function(b){b.classList.toggle('on',+b.getAttribute('data-p')===ap)});
 document.body.style.setProperty('--prog',done/items.length*100);
 var vis=!tv.classList.contains('hidden');pal.style.display=vis?'':'none';document.body.classList.toggle('im-test',vis);
 var rv=$('#resultView');document.body.classList.toggle('im-res',!!rv&&!rv.classList.contains('hidden'))}
function goN(n){
 var pi=-1;if(parts)parts.forEach(function(p,i){if(n>=p[0]&&n<=p[1])pi=i});
 var ap=G('typeof activePart!=="undefined"?activePart:0')||0,delay=0;
 if(parts&&pi>=0&&pi!==ap){var tb=$('.part-tab[data-part="'+pi+'"]');if(tb)tb.click();delay=200}
 setTimeout(function(){var el=$('#questionsPane [data-q="'+n+'"]')||$('input[name="q-'+n+'"]');if(el){var q=el.closest('.question')||el;q.scrollIntoView({behavior:'smooth',block:'start'})}else{var g=groupOf(n);if(g)g.el.scrollIntoView({behavior:'smooth',block:'start'})}},delay)}
pal.onclick=function(e){var b=e.target.closest('button');if(!b||b.classList.contains('submit-top'))return;
 if(b.hasAttribute('data-n'))goN(+b.getAttribute('data-n'));
 else if(b.hasAttribute('data-p')){var tb=$('.part-tab[data-part="'+b.getAttribute('data-p')+'"]');if(tb)tb.click();setTimeout(function(){var pq=$('#passagePane');if(pq)pq.scrollTop=0},150)}};
var io=null;function watch(){if(io)io.disconnect();if(!('IntersectionObserver' in window))return;io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var n=e.target.getAttribute('data-q');$$('.im-pal-in button',pal).forEach(function(b){b.classList.toggle('cur',b.getAttribute('data-n')===n)});var cb=$('.im-pal-in [data-n="'+n+'"]',pal);if(cb)try{var bx=cb.parentNode;bx.scrollLeft=cb.offsetLeft-bx.clientWidth/2+cb.offsetWidth/2}catch(_){}}})},{root:qp,rootMargin:'0px 0px -65% 0px'});$$('#questionsPane [data-q]').forEach(function(el){if(el.matches('.question,[class*=question],input,select')||true)io.observe(el)})}
['input','change','click'].forEach(function(ev){document.addEventListener(ev,function(){setTimeout(upd,40)},true)});
var t0=null;new MutationObserver(function(){clearTimeout(t0);t0=setTimeout(function(){if(!items.length)build();watch();upd()},150)}).observe(qp,{childList:true,subtree:true});
setInterval(function(){if(!items.length&&G('typeof current!=="undefined"&&current&&current.questions'))build();upd()},1200);
/* ---------- start screen (full page, replaces old time modal) ---------- */
var tm=$('#timeModal');
function nameOf(){try{var n=JSON.parse(localStorage.getItem('im_name')||'""');return n||''}catch(e){return ''}}
var QT={true_false_not_given:'True / False / Not Given',tfng:'True / False / Not Given',yes_no_not_given:'Yes / No / Not Given',ynng:'Yes / No / Not Given',mcq:'Multiple Choice',multiple_choice:'Multiple Choice',multiple_choice_multiple:'Multiple Choice (Multiple)'};
function qtypes(){var t=G('TESTS[0]');var seen=[],out=[];if(!t)return out;
 [].concat(t.groups||[],t.questions||[]).forEach(function(x){var k=x&&(x.questionType||x.type);if(k&&seen.indexOf(k)<0){seen.push(k);out.push(QT[k]||pretty(k))}});return out}
window.__imMode='exam';
function buildStart(){
 if($('#imStart'))return;
 var n=nameOf(),mins=isFull?60:20;
 var d=document.createElement('div');d.id='imStart';
 d.innerHTML='<div class="ims-top"><b>IELTS Master</b><button type="button" class="ims-home" aria-label="Home"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg></button></div>'+
 '<div class="ims-body"><div class="ims-hello"><span class="ims-av" id="imsAv"></span><div><small id="imsWel"></small><h1>'+esc(TN)+'</h1><p>IELTS Academic Reading</p></div></div>'+
 '<label class="ims-l" for="imsName">Candidate Name</label><div class="ims-in"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg><input id="imsName" type="text" autocomplete="name" maxlength="40" placeholder="Enter your name"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 013 3L7 19l-4 1 1-4z"/></svg></div><div class="ims-err" id="imsErr">Please write your name first</div>'+
 '<div class="ims-l">Select Mode</div><div class="ims-modes">'+
 '<button type="button" class="ims-m on" data-m="exam"><i class="ck">✓</i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="14" r="7"/><path d="M12 10v4l2 2M9 2h6M12 2v3"/></svg><b>Exam Mode</b><span>'+mins+' Mins • Strict simulation • Live timer</span></button>'+
 '<button type="button" class="ims-m" data-m="practice"><i class="ck">✓</i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 5c3-1 6-1 10 1 4-2 7-2 10-1v14c-3-1-6-1-10 1-4-2-7-2-10-1z"/><path d="M12 6v14"/></svg><b>Practice Mode</b><span>Untimed • Answer explanations</span></button></div>'+
 '<div class="ims-l">Question Types in this Test</div><div class="ims-types">'+qtypes().map(function(t){return '<span>• '+esc(t)+'</span>'}).join('')+'</div>'+
 '<button type="button" class="ims-go" id="imsGo">Start Test <span>→</span></button><button type="button" class="ims-cancel" id="imsCancel">Cancel</button></div>';
 document.body.appendChild(d);
 var inp=$('#imsName',d);inp.value=n;
 function who(){var v=inp.value.trim();$('#imsAv').textContent=(v||'S').charAt(0).toUpperCase();$('#imsWel').textContent=v?'Welcome, '+v:'Welcome'}
 who();inp.oninput=function(){who();$('#imsErr').style.display='none';inp.parentNode.classList.remove('bad')};
 $$('.ims-m',d).forEach(function(b){b.onclick=function(){window.__imMode=b.dataset.m;$$('.ims-m',d).forEach(function(x){x.classList.toggle('on',x===b)})}});
 function home(){var h=$('#topHome');if(h)h.click()}
 $('.ims-home',d).onclick=home;$('#imsCancel',d).onclick=home;
 $('#imsGo',d).onclick=function(){
  var v=inp.value.trim();if(!v){$('#imsErr').style.display='block';inp.parentNode.classList.add('bad');inp.focus();return}
  try{localStorage.setItem('im_name',JSON.stringify(v))}catch(e){}
  window.__imName=v;
  var want=window.__imMode==='exam'?String(mins):'0';
  var opt=$$('.time-option',tm).filter(function(b){return b.dataset.minutes===want})[0]||$$('.time-option',tm).filter(function(b){return b.dataset.minutes==='0'})[0];
  if(!opt)return;
  window.__imGo=true;window.__imT0=Date.now();opt.click();window.__imGo=false;
  document.body.classList.add('im-started');d.remove();
  if(window.__imMode==='practice'){var tt=$('#timer');clearInterval(window.__imTi);window.__imTi=setInterval(function(){var rv=$('#resultView');if(rv&&!rv.classList.contains('hidden')){clearInterval(window.__imTi);return}var s=Math.floor((Date.now()-window.__imT0)/1000);if(tt)tt.textContent=pad(Math.floor(s/60))+':'+pad(s%60)},1000)}
 }}
function pad(n){return (n<10?'0':'')+n}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.time-option');if(!b||window.__imGo)return;e.preventDefault();e.stopImmediatePropagation()},true);
if(tm)new MutationObserver(function(){if(!tm.classList.contains('hidden')&&!document.body.classList.contains('im-started'))buildStart()}).observe(tm,{attributes:true,attributeFilter:['class']});
if(tm&&!tm.classList.contains('hidden'))buildStart();
/* ---------- clear all answers button ---------- */
if(ta){var cb=document.createElement('button');cb.type='button';cb.id='imClear';cb.className='im-clear';cb.textContent='Clear';ta.appendChild(cb);
 cb.onclick=function(){if(!confirm('Clear all answers?'))return;
  var id=curId();if(id)try{localStorage.removeItem('ielts_answers_'+id)}catch(e){}
  $$('#questions input,#questions select,#questions textarea').forEach(function(i){if(i.type==='radio'||i.type==='checkbox')i.checked=false;else i.value='';['input','change'].forEach(function(ev){i.dispatchEvent(new Event(ev,{bubbles:true}))})});
  $$('#questions .selected,#questions .active').forEach(function(x){x.classList.remove('selected');x.classList.remove('active')});
  if(id)try{localStorage.removeItem('ielts_answers_'+id)}catch(e){}
  upd()}}
/* ---------- result report ---------- */
var rv=$('#resultView'),building=false;
function pretty(t){return String(t||'').replace(/_/g,' ').replace(/\b\w/g,function(c){return c.toUpperCase()})}
function ring(b){var p=Math.max(0,Math.min(1,(b-1)/8)),C=2*Math.PI*44;return '<svg viewBox="0 0 100 100" width="104" height="104"><circle cx="50" cy="50" r="44" fill="none" stroke="var(--rl)" stroke-width="7"/><circle cx="50" cy="50" r="44" fill="none" stroke="#2563EB" stroke-width="7" stroke-linecap="round" stroke-dasharray="'+(C*p).toFixed(1)+' '+C.toFixed(1)+'" transform="rotate(-90 50 50)"/></svg>'}
function buildResult(){
 if(building)return;building=true;
 try{
  var rev=$$('#review .review-item');if(!rev.length){building=false;return}
  var rows=rev.map(function(el){var d=$$(':scope>div',el);var st=d[0],ok=st.classList.contains('correct');var num=+(st.textContent.match(/(\d+)/)||[0,0])[1];
   var y=(d[1]?d[1].textContent.replace(/^\s*Your answer:\s*/i,''):'').trim(),c=(d[2]?d[2].textContent.replace(/^\s*Correct answer:\s*/i,''):'').trim();
   return {n:num,ok:ok,skip:/^not answered$/i.test(y),y:y,c:c}});
  var total=rows.length,corr=rows.filter(function(r){return r.ok}).length,skip=rows.filter(function(r){return r.skip}).length,wrong=total-corr-skip;
  var band=((($('#score')||{}).textContent||'').match(/([\d.]+)/)||[0,'—'])[1];
  var groups=G('current&&current.groups&&current.groups.map(function(g){return {s:g.start,e:g.end,t:g.title,q:g.questionType}})')||[{s:1,e:total,t:'Questions',q:''}];
  var pts=G('current&&current.parts&&current.parts.map(function(p){return {s:p.start,e:p.end}})');
  var el=window.__imSavedEl!=null?window.__imSavedEl:(window.__imT0?Math.max(1,Math.round((Date.now()-window.__imT0)/1000)):0);
  var tstr=el?(el>=120?Math.round(el/60)+' min':(el>=60?'1 min '+(el-60)+' sec':el+' sec')):'—';
  var weak=null,wv=0;groups.forEach(function(g){var w=rows.filter(function(r){return r.n>=g.s&&r.n<=g.e&&!r.ok}).length;if(w>wv){wv=w;weak=g}});
  var msg=!wv?'Excellent! Every answer was correct.':pretty(weak.q||weak.t)+' is where most marks slipped.';
  var byP='';if(pts)byP='<div class="im-h">By passage</div><div class="im-pass">'+pts.map(function(p,i){var t=0,c=0;rows.forEach(function(r){if(r.n>=p.s&&r.n<=p.e){t++;if(r.ok)c++}});var f=t?c/t:0;var col=f>=.7?'#16A34A':f>=.45?'#F59E0B':'#2563EB';return '<div class="im-pc"><div>Passage '+(i+1)+'</div><b>'+c+' / '+t+'</b><i><u style="width:'+(f*100)+'%;background:'+col+'"></u></i></div>'}).join('')+'</div>';
  var box=$('#imRes');if(!box){box=document.createElement('div');box.id='imRes';rv.insertBefore(box,rv.firstChild)}
  var oldAct=$('#imAct',box);if(oldAct){var keep=$('#imKeep')||(function(){var k=document.createElement('div');k.id='imKeep';k.style.display='none';rv.appendChild(k);return k})();while(oldAct.firstChild)keep.appendChild(oldAct.firstChild)}
  var mode=(window.__imMode==='practice'?'Practice':'Exam')+(isFull?' \u00b7 Full test':' \u00b7 Single test');
  box.innerHTML='<div class="im-rh"><b>'+esc(TN)+' \u2014 Report</b><div class="im-chips"><span class="c1">Reading</span><span>'+esc(mode)+'</span></div></div>'+
  '<h2 class="im-tc">Test complete</h2><p class="im-msg">'+esc(msg)+'</p>'+
  '<div class="im-top"><div class="im-ringc"><div class="im-ring">'+ring(+band||1)+'<span><b>'+esc(band)+'</b><small>Band score</small></span></div></div><div class="im-st3"><div><small>Correct</small><b>'+corr+'<em> / '+total+'</em></b></div><div><small>Accuracy</small><b>'+Math.round(corr/total*100)+'%</b></div><div><small>Time</small><b>'+esc(tstr)+'</b></div></div></div>'+
  '<div class="im-act" id="imAct"></div>'+byP+
  '<div class="im-h">Answer review</div><div class="im-flt"><button data-f="all" class="on">All <em>'+total+'</em></button><button data-f="ok">Correct <em>'+corr+'</em></button><button data-f="bad">Wrong <em>'+wrong+'</em></button><button data-f="skip">Skipped <em>'+skip+'</em></button></div><div id="imList"></div>';
  var act=$('#imAct',box);var rb=$('#reviewBtn'),hb=$('#resultLibrary');if(rb){rb.innerHTML='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg> Detailed Report';act.appendChild(rb)}if(hb){act.appendChild(hb)}
  function paint(f){var h='';groups.forEach(function(g){var rs=rows.filter(function(r){return r.n>=g.s&&r.n<=g.e&&(f==='all'||(f==='ok'&&r.ok)||(f==='bad'&&!r.ok&&!r.skip)||(f==='skip'&&r.skip))});if(!rs.length)return;var gc=rows.filter(function(r){return r.n>=g.s&&r.n<=g.e&&r.ok}).length,gt=rows.filter(function(r){return r.n>=g.s&&r.n<=g.e}).length;
   h+='<div class="im-g"><div class="im-gh"><div><b>'+esc(g.t||'Questions')+'</b><small>'+esc(pretty(g.q))+'</small></div><span>'+gc+' of '+gt+'</span></div>'+rs.map(function(r){return '<div class="im-r '+(r.ok?'ok':r.skip?'sk':'bad')+'"><div class="im-rt"><b>'+r.n+'</b><span>'+(r.ok?'Correct':r.skip?'Skipped':'Wrong')+'</span></div><div class="im-rb"><div><small>YOUR ANSWER</small><p'+(r.ok?'':' class="x"')+'>'+esc(r.skip?'—':r.y)+'</p></div><div><small>CORRECT ANSWER</small><p>'+esc(r.c)+'</p></div></div></div>'}).join('')+'</div>'});
   $('#imList',box).innerHTML=h||'<div class="im-empty">Nothing here</div>'}
  if(!window.__imRpt){try{parent.postMessage({imaster:'attempt',file:location.pathname.split('/').pop(),sec:el,pm:window.__imMode},'*')}catch(e){}}
  paint('all');$$('.im-flt button',box).forEach(function(b){b.onclick=function(){$$('.im-flt button',box).forEach(function(x){x.classList.toggle('on',x===b)});paint(b.dataset.f)}});
 }catch(e){console.error('report',e)}
 building=false}
if(rv){new MutationObserver(function(){if(!rv.classList.contains('hidden'))setTimeout(buildResult,60);upd()}).observe(rv,{attributes:true,attributeFilter:['class']});
 new MutationObserver(function(){if(!rv.classList.contains('hidden')&&!building)setTimeout(buildResult,60)}).observe($('#review')||rv,{childList:true})}
build();
})();

/* ---------- 💡 explanation bulbs: reads window.EXPLAIN_DATA = {"<q>":{ans,question,explanation,tip}} (optional; no data = no bulbs) ---------- */
(function(){
'use strict';
var P=document.getElementById('passage');if(!P)return;
function D(n){var d=(window.EXPLAIN_DATA||{})[String(n)];return d&&(d.explanation||d.tip)?d:null}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]}).replace(/\n/g,'<br>')}
var st=document.createElement('style');st.textContent='.explain-bulb{display:inline-flex!important;align-items:center;justify-content:center;width:16px;height:16px;margin-left:2px;padding:0;border:none;border-radius:50%;background:#fef3c7;color:#b45309;font-size:10px;line-height:1;cursor:pointer;vertical-align:middle;box-shadow:0 1px 2px rgba(0,0,0,.12)}.explain-bulb:active{transform:scale(.92)}.ex-pop{position:fixed;z-index:9999;width:min(88vw,300px);background:#fff;border-radius:8px;box-shadow:0 4px 16px rgba(0,0,0,.18),0 0 0 1px rgba(0,0,0,.05);overflow:hidden;font-family:system-ui,-apple-system,sans-serif}.ex-pop-head{display:flex;align-items:center;justify-content:space-between;padding:3px 8px;background:#0d3552;color:#fff}.ex-pop-head h3{margin:0;font-size:10px;font-weight:700}.ex-pop-x{background:transparent;border:none;color:#fff;font-size:14px;cursor:pointer;line-height:1;padding:0 2px}.ex-pop-body{padding:4px 6px 5px;overflow:visible}.ex-row{border-radius:4px;padding:2px 6px;margin-bottom:2px}.ex-row.ans{background:#ecfdf5;border:1px solid #a7f3d0}.ex-row.q{background:#eff6ff;border:1px solid #bfdbfe}.ex-row.exp{background:#f5f3ff;border:1px solid #ddd6fe}.ex-row.tip{background:#fffbeb;border:1px solid #fde68a}.ex-row .lab{font-size:9px;font-weight:800;margin-bottom:0;display:inline;margin-right:4px}.ex-row.ans .lab{color:#047857}.ex-row.q .lab{color:#1d4ed8}.ex-row.exp .lab{color:#6d28d9}.ex-row.tip .lab{color:#b45309}.ex-row .txt{font-size:10px;line-height:1.3;color:#1e293b;display:inline}';document.head.appendChild(st);
function bulb(n){return '<button type="button" class="explain-bulb" data-q="'+n+'" title="ব্যাখ্যা">📖</button>'}
var busy=false;
function add(){if(busy)return;busy=true;try{
 Array.prototype.forEach.call(P.querySelectorAll('.ans-hl-badge'),function(b){
  var n=(b.textContent||'').trim(),nx=b.nextElementSibling;
  if(nx&&nx.classList.contains('explain-bulb'))return;if(!D(n))return;b.insertAdjacentHTML('afterend',bulb(n))});
 Array.prototype.forEach.call(P.querySelectorAll('.ng-notes'),function(el){
  if(el.querySelector('.explain-bulb'))return;
  var h0=el.innerHTML,h1=h0.replace(/Question (\d+): NOT GIVEN/g,function(m,n){return D(n)?m+' '+bulb(n):m});if(h1!==h0)el.innerHTML=h1});
}finally{busy=false}}
new MutationObserver(add).observe(P,{childList:true,subtree:true});
var pop=null,anchor=null;
function close(){if(pop){pop.remove();pop=null;anchor=null}}
function place(){if(!pop||!anchor)return;var r=anchor.getBoundingClientRect(),pw=pop.offsetWidth||300,ph=pop.offsetHeight||120,l=r.left,t=r.bottom+4;
 if(t+ph>innerHeight-8&&r.top>ph+8)t=r.top-ph-4;if(l+pw>innerWidth-8)l=innerWidth-pw-8;if(l<8)l=8;if(r.bottom<0)t=8;if(r.top>innerHeight)t=innerHeight-ph-8;pop.style.left=l+'px';pop.style.top=t+'px'}
function open(btn){close();var d=D(btn.getAttribute('data-q'))||{};pop=document.createElement('div');pop.className='ex-pop';
 pop.innerHTML='<div class="ex-pop-head"><h3>📖 Question Explanation</h3><button type="button" class="ex-pop-x">×</button></div><div class="ex-pop-body">'+
 '<div class="ex-row ans"><div class="lab">✓ Ans:</div><div class="txt">'+esc(d.ans||'—')+'</div></div>'+
 '<div class="ex-row q"><div class="lab">❓ প্রশ্ন:</div><div class="txt">'+esc(d.question)+'</div></div>'+
 '<div class="ex-row exp"><div class="lab">📘 ব্যাখ্যা:</div><div class="txt">'+esc(d.explanation)+'</div></div>'+
 '<div class="ex-row tip"><div class="lab">🎯 Tip:</div><div class="txt">'+esc(d.tip)+'</div></div></div>';
 document.body.appendChild(pop);anchor=btn;pop.querySelector('.ex-pop-x').onclick=function(e){e.stopPropagation();close()};pop.addEventListener('click',function(e){e.stopPropagation()});place()}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.explain-bulb');if(b){e.preventDefault();e.stopPropagation();if(pop&&anchor===b){close();return}open(b)}},true);
document.addEventListener('scroll',place,true);addEventListener('resize',place);
})();

/* ---------- review: question palette turns green (correct) / red (wrong) + new explanation popup look ---------- */
(function(){
'use strict';
var st=document.createElement('style');st.textContent=
'.im-pal-in button.rv-ok{background:#16a34a!important;border-color:#15803d!important;color:#fff!important}'+
'.im-pal-in button.rv-bad{background:#dc2626!important;border-color:#b91c1c!important;color:#fff!important}'+
/* popup redesign (same size & content) */
'.ex-pop{border-radius:14px!important;box-shadow:0 10px 30px rgba(30,27,75,.28),0 0 0 1px rgba(99,102,241,.18)!important;background:#fff!important}'+
'.ex-pop-head{background:linear-gradient(135deg,#4f46e5,#7c3aed)!important;padding:5px 10px!important}'+
'.ex-pop-head h3{letter-spacing:.2px}'+
'.ex-pop-x{background:rgba(255,255,255,.22)!important;border-radius:50%!important;width:16px;height:16px;display:inline-flex!important;align-items:center;justify-content:center;font-size:12px!important}'+
'.ex-pop-body{background:#faf9ff;padding:6px 8px 7px!important}'+
'.ex-row{background:#fff!important;border:none!important;border-left:3px solid #c7d2fe!important;border-radius:3px 8px 8px 3px!important;padding:3px 7px!important;margin-bottom:4px!important;box-shadow:0 1px 2px rgba(15,23,42,.06)}'+
'.ex-row.ans{border-left-color:#10b981!important}.ex-row.q{border-left-color:#3b82f6!important}.ex-row.exp{border-left-color:#8b5cf6!important}.ex-row.tip{border-left-color:#f59e0b!important}'+
'.ex-row .lab{display:inline-block!important;padding:0 5px;border-radius:8px;margin-right:5px!important;font-size:9px}'+
'.ex-row.ans .lab{background:#d1fae5}.ex-row.q .lab{background:#dbeafe}.ex-row.exp .lab{background:#ede9fe}.ex-row.tip .lab{background:#fef3c7}';
document.head.appendChild(st);
function paint(){
 var pal=document.getElementById('imPal');if(!pal)return;
 var rv=document.body.classList.contains('reviewing')&&window.reviewData&&window.reviewData.items;
 Array.prototype.forEach.call(pal.querySelectorAll('.im-pal-in button'),function(b){
  var it=rv?window.reviewData.items[b.getAttribute('data-n')]:null;
  b.classList.toggle('rv-ok',!!(it&&it.ok));b.classList.toggle('rv-bad',!!(it&&!it.ok))})}
setInterval(paint,400);
})();

/* ---------- Drag & drop word-bank summaries (works for every test) ---------- */
(function(){
'use strict';
var box=document.getElementById('questions');if(!box)return;
function G(c){try{return (0,eval)(c)}catch(e){return null}}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var sel=null; /* selected chip {key,scope} */
function optOf(scope,v){v=String(v||'').trim().toLowerCase();if(!v)return null;
 for(var i=0;i<scope.opts.length;i++){var o=scope.opts[i];if(String(o.letter).toLowerCase()===v||String(o.text).trim().toLowerCase()===v)return o}return null}
function keyOf(scope,o){return scope.useLetter?String(o.letter):String(o.text)}
function refresh(scope){
 var used={};
 scope.slots.forEach(function(s){
  var o=optOf(scope,s.hid.value);var lock=s.hid.disabled;
  s.el.classList.toggle('filled',!!o);s.el.classList.toggle('locked',lock);
  s.el.setAttribute('aria-disabled',lock?'true':'false');
  var tx=o?o.text:'';if(s.txt.textContent!==tx)s.txt.textContent=tx;s.el.title=o?o.letter+'. '+o.text:'';if(o)used[String(o.letter)]=1
 });
 scope.chips.forEach(function(c){
  var u=!!used[c.letter];c.el.classList.toggle('used',u);
  c.el.classList.toggle('sel',!!(sel&&sel.scope===scope&&sel.letter===c.letter));
  var lock=scope.slots.length&&scope.slots[0].hid.disabled;c.el.classList.toggle('locked',!!lock);
  c.el.draggable=!lock;
 });
}
function setVal(scope,slot,o){
 if(slot.hid.disabled)return;
 if(o){scope.slots.forEach(function(s){if(s!==slot){var x=optOf(scope,s.hid.value);if(x&&x.letter===o.letter){s.hid.value='';fire(s.hid)}}})}
 slot.hid.value=o?keyOf(scope,o):'';if(o&&slot.hid.tagName==='SELECT'&&slot.hid.value!==keyOf(scope,o)){[].forEach.call(slot.hid.options,function(op){if(String(op.value).toLowerCase()===String(o.letter).toLowerCase()||String(op.value).trim().toLowerCase()===String(o.text).trim().toLowerCase())slot.hid.value=op.value})}fire(slot.hid);refresh(scope);
}
function fire(el){try{el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){}
 try{if(typeof window.saveAnswers==='function')window.saveAnswers()}catch(e){}}
function chipByLetter(scope,l){for(var i=0;i<scope.chips.length;i++)if(scope.chips[i].letter===l)return scope.chips[i];return null}
function slotClick(scope,slot){
 if(slot.hid.disabled)return;
 if(sel&&sel.scope===scope){var o=optOf(scope,sel.letter);sel=null;setVal(scope,slot,o);return}
 if(optOf(scope,slot.hid.value))setVal(scope,slot,null);
}
function build(sc){
 var cur=G('current');if(!cur)return;
 var inputs=[].slice.call(sc.querySelectorAll('input.gap-input[data-q], select[data-q]'));
 if(!inputs.length){sc.setAttribute('data-dnd','0');return}
 var n0=+inputs[0].getAttribute('data-q');
 var q0=(cur.questions||[]).filter(function(q){return q.number===n0})[0];
 var g=(cur.groups||[]).filter(function(x){return n0>=x.start&&n0<=x.end})[0];
 var opts=(q0&&q0.options&&q0.options.length>=3)?q0.options:((g&&(g.options||g.list))||[]);
 if(!opts||opts.length<3){sc.setAttribute('data-dnd','0');return}
 /* every answer must be one of the options (letter or text) */
 var useLetter=true,ok=true;
 inputs.forEach(function(inp){
  var q=(cur.questions||[]).filter(function(x){return x.number===+inp.getAttribute('data-q')})[0];if(!q){ok=false;return}
  var a=String(q.answer||'').trim().toLowerCase(),f=false,isL=false;
  opts.forEach(function(o){if(String(o.letter).toLowerCase()===a){f=true;isL=true}else if(String(o.text).trim().toLowerCase()===a)f=true});
  if(!f)ok=false;if(!isL)useLetter=false;
 });
 if(!ok){sc.setAttribute('data-dnd','0');return}
 sc.setAttribute('data-dnd','1');
 var scope={opts:opts,useLetter:useLetter,slots:[],chips:[]};
 [].slice.call(sc.querySelectorAll('.option-bank')).forEach(function(b){b.remove()});
 var bank=document.createElement('div');bank.className='dnd-bank';
 bank.innerHTML='<div class="dnd-bank-t">Drag a word into a box <span>(or tap a word, then tap a box)</span></div><div class="dnd-chips"></div>';
 var cw=bank.querySelector('.dnd-chips');
 opts.forEach(function(o){
  var c=document.createElement('span');c.className='dnd-chip';c.tabIndex=0;c.setAttribute('role','button');
  c.innerHTML='<b>'+esc(o.letter)+'</b>'+esc(o.text);c.draggable=true;
  var ch={el:c,letter:String(o.letter)};scope.chips.push(ch);cw.appendChild(c);
  c.addEventListener('dragstart',function(e){if(c.classList.contains('locked')){e.preventDefault();return}
   try{e.dataTransfer.setData('text/plain',ch.letter);e.dataTransfer.effectAllowed='move'}catch(x){}
   sel={scope:scope,letter:ch.letter};c.classList.add('drag');});
  c.addEventListener('dragend',function(){c.classList.remove('drag');sel=null;refresh(scope);scope.slots.forEach(function(s){s.el.classList.remove('over')})});
  c.addEventListener('click',function(){if(c.classList.contains('locked'))return;
   sel=(sel&&sel.scope===scope&&sel.letter===ch.letter)?null:{scope:scope,letter:ch.letter};refresh(scope)});
  c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();c.click()}});
  /* touch / pen drag */
  c.addEventListener('pointerdown',function(e){
   if(e.pointerType==='mouse'||c.classList.contains('locked'))return;
   var sx=e.clientX,sy=e.clientY,ghost=null,moved=false,id=e.pointerId;
   function mv(ev){if(ev.pointerId!==id)return;
    if(!moved&&Math.abs(ev.clientX-sx)+Math.abs(ev.clientY-sy)<10)return;
    if(!moved){moved=true;ghost=c.cloneNode(true);ghost.className='dnd-chip dnd-ghost';document.body.appendChild(ghost);c.classList.add('drag')}
    ev.preventDefault();ghost.style.left=ev.clientX+'px';ghost.style.top=ev.clientY+'px';
    var t=document.elementFromPoint(ev.clientX,ev.clientY);var sl=t&&t.closest&&t.closest('.dnd-slot');
    scope.slots.forEach(function(s){s.el.classList.toggle('over',s.el===sl)});}
   function up(ev){if(ev.pointerId!==id)return;
    document.removeEventListener('pointermove',mv);document.removeEventListener('pointerup',up);document.removeEventListener('pointercancel',up);
    if(moved){var t=document.elementFromPoint(ev.clientX,ev.clientY);var sl=t&&t.closest&&t.closest('.dnd-slot');
     if(ghost)ghost.remove();c.classList.remove('drag');scope.slots.forEach(function(s){s.el.classList.remove('over')});
     if(sl){scope.slots.forEach(function(s){if(s.el===sl){setVal(scope,s,optOf(scope,ch.letter))}})}
     sel=null;refresh(scope);c.__moved=true;setTimeout(function(){c.__moved=false},50)}}
   document.addEventListener('pointermove',mv,{passive:false});document.addEventListener('pointerup',up);document.addEventListener('pointercancel',up);
  });
  c.addEventListener('click',function(e){if(c.__moved){e.stopImmediatePropagation()}},true);
 });
 inputs.forEach(function(inp){
  var n=inp.getAttribute('data-q');
  var el=document.createElement('span');el.className='dnd-slot';el.tabIndex=0;el.setAttribute('role','button');
  el.setAttribute('aria-label','Answer box for question '+n);
  el.innerHTML='<span class="dnd-ph">Drop here</span><span class="dnd-txt"></span>';
  var hid=inp;if(hid.tagName==='SELECT'){hid.classList.add('dnd-hid-sel')}else{hid.type='hidden';hid.className='dnd-hid'}
  inp.parentNode.insertBefore(el,inp);
  var slot={el:el,hid:hid,txt:el.querySelector('.dnd-txt')};scope.slots.push(slot);
  el.addEventListener('dragover',function(e){if(hid.disabled)return;e.preventDefault();el.classList.add('over')});
  el.addEventListener('dragleave',function(){el.classList.remove('over')});
  el.addEventListener('drop',function(e){e.preventDefault();el.classList.remove('over');
   var l=sel&&sel.scope===scope?sel.letter:null;try{l=l||e.dataTransfer.getData('text/plain')}catch(x){}
   var o=optOf(scope,l);sel=null;if(o)setVal(scope,slot,o);refresh(scope)});
  el.addEventListener('click',function(){slotClick(scope,slot);refresh(scope)});
  el.addEventListener('keydown',function(e){
   if(e.key==='Enter'||e.key===' '){e.preventDefault();slotClick(scope,slot);refresh(scope)}
   else if(e.key==='Backspace'||e.key==='Delete'){e.preventDefault();setVal(scope,slot,null)}});
 });
 sc.parentNode.insertBefore(bank,sc);
 sc.classList.add('dnd-summary');
 sc.__dnd=scope;bank.__dnd=scope;refresh(scope);
}
function run(){
 [].slice.call(box.querySelectorAll('.summary-completion:not(.predator-dnd-summary):not([data-dnd])')).forEach(function(sc){try{build(sc)}catch(e){console.warn('dnd',e)}});
 [].slice.call(box.querySelectorAll('.summary-completion[data-dnd="1"]')).forEach(function(sc){if(sc.__dnd)refresh(sc.__dnd)});
 /* a re-render may leave an orphan bank without its summary */
 [].slice.call(box.querySelectorAll('.dnd-bank')).forEach(function(b){var n=b.nextElementSibling;if(!n||!n.classList.contains('dnd-summary'))b.remove()});
}
var t1=null;new MutationObserver(function(){clearTimeout(t1);t1=setTimeout(run,60)}).observe(box,{childList:true,subtree:true,attributes:true,attributeFilter:['disabled']});
document.addEventListener('click',function(e){if(sel&&!(e.target.closest&&(e.target.closest('.dnd-chip')||e.target.closest('.dnd-slot')))){var s=sel.scope;sel=null;refresh(s)}});
setTimeout(run,300);
})();

/* ---------- report replay (My Results > Report) ---------- */
(function(){var m=location.search.match(/[?&]report=([^&]+)/);if(!m)return;window.__imRpt=1;document.body.classList.add('im-started');
 setTimeout(function(){try{var id=decodeURIComponent(m[1]),h=JSON.parse(localStorage.getItem('im_hist')||'[]').filter(function(x){return x.id===id})[0];
  if(!h||!h.items)return;var tid=(0,eval)('TESTS[0].id'),ans={};Object.keys(h.items).forEach(function(n){ans[n]=h.items[n].yours});
  localStorage.setItem('ielts_answers_'+tid,JSON.stringify(ans));
  window.__imMode=h.pm||'exam';window.__imSavedEl=h.sec||0;
  window.startTest(tid,0);window.submitTest(false);document.body.classList.add('im-started');var st=document.getElementById('imStart');if(st)st.remove();setTimeout(function(){try{parent.postMessage({imaster:'rptready'},'*')}catch(e){}},120);
 }catch(e){console.error('rpt',e)}},20)})();
