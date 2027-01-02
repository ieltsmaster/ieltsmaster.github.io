(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var LS={get:function(k,d){try{var v=localStorage.getItem('im_'+k);return v===null?d:JSON.parse(v)}catch(e){return d}},set:function(k,v){try{localStorage.setItem('im_'+k,JSON.stringify(v))}catch(e){}try{window.IMSync&&IMSync.dirty(k)}catch(e){}}};
function getKey(){try{return localStorage.getItem('ielts_gkey')||''}catch(e){return ''}}
function setKey(v){try{localStorage.setItem('ielts_gkey',v)}catch(e){}}
var MODEL_DEF='gemini-3.8-flash';
var ORDER=['home','learn','practice','progress','history','agent','settings'];
var NOTAB=[];
var cur={id:'home',fn:null,tab:0},stack=[];
(function(){if(document.getElementById('gtop'))return;var g=document.createElement('div');g.id='gtop';g.innerHTML='<div class="gl"><img src="icons/logo-mark.png" alt=""><span>IELTS Master</span></div><div class="gr"></div>';document.body.appendChild(g)})();
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function md(s){return esc(s).replace(/\*\*([\s\S]+?)\*\*/g,'<b>$1</b>').replace(/\n/g,'<br>')}
function toast(m){var t=document.createElement('div');t.textContent=m;t.style.cssText='position:fixed;left:50%;bottom:100px;transform:translateX(-50%);background:#0F172A;color:#fff;padding:10px 16px;border-radius:12px;font:600 13px sans-serif;z-index:60;max-width:80%;text-align:center';document.body.appendChild(t);setTimeout(function(){t.remove()},2600)}
var loaded={};
function applyC(n,D){var c=(window.IMContent||{})[n],key={w1:'n',w2:'n',vocab:'w'}[n];if(!D||!c||!key)return D;var o=window['D0_'+n]=window['D0_'+n]||D.slice();var hide=c.hide||[];var r=o.filter(function(x){return hide.indexOf(x[key])<0}).concat(c.add||[]);window['D_'+n]=r;return r}
var loading={};
function loadJS(n){if(loaded[n])return Promise.resolve(applyC(n,window['D_'+n]));if(loading[n])return loading[n];
 function one(bust){return new Promise(function(res,rej){var s=document.createElement('script');s.src='data/'+n+'.js'+(bust?'?r='+Date.now():'');s.onload=function(){loaded[n]=1;res(applyC(n,window['D_'+n]))};s.onerror=function(){s.remove();rej(new Error('Data failed to load'))};document.head.appendChild(s)})}
 loading[n]=one(0).catch(function(){return new Promise(function(r){setTimeout(r,800)}).then(function(){return one(1)})}).catch(function(e){delete loading[n];throw e});return loading[n]}
setTimeout(function(){['wr','w1','w2'].forEach(function(n){loadJS(n).catch(function(){})})},2500);
function today(){var d=new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
var BN='0123456789';function bn(n){return String(n)}
function fdate(ts){return new Date(ts).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})}
function ftime(ts){return new Date(ts).toLocaleTimeString('en-GB',{hour:'numeric',minute:'2-digit'})}
var BACKSVG='<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>';
function head(t,s){return '<div class="top"><button class="ib" data-back type="button" aria-label="Back">'+BACKSVG+'</button><div class="wl"><b>'+t+'</b>'+(s?'<small>'+s+'</small>':'')+'</div></div>'}
function wireBack(r){$$('[data-back]',r).forEach(function(b){b.onclick=back})}

/* ---------- navigation ---------- */
function show(id,push,fn,tab,keep){
 if(push!==false&&(cur.id!==id||cur.fn!==fn))stack.push(cur);
 var ti=tab!=null?tab:(ORDER.indexOf(id)>=0?ORDER.indexOf(id):cur.tab);
 cur={id:id,fn:fn||null,tab:ti};
 $$('.scr').forEach(function(s){s.hidden=s.id!=='s-'+id});document.body.classList.toggle('onagent',id==='agent');
 $$('nav .tab').forEach(function(t,k){t.classList.toggle('on',k===ti)});
 $('nav').style.display=NOTAB.indexOf(id)>=0?'none':'';var gt=$('#gtop');if(gt)gt.style.display=(NOTAB.indexOf(id)>=0||ORDER.indexOf(id)<0)?'none':'';
 var y=keep?window.scrollY:0;
 if(!keep)window.scrollTo(0,0);
 window.__blk=0;if(fn)fn();else render(id);
 if(window.__blk){window.__blk=0;back();return}try{hideFeats()}catch(e){}
 if(keep){window.scrollTo(0,y);requestAnimationFrame(function(){window.scrollTo(0,y)})}
}
function back(){var p=stack.pop();if(!p)p={id:'home',fn:null,tab:0};show(p.id,false,p.fn,p.tab)}
function sub(fn,tab){show('sub',true,fn,tab)}
/* guest + Prime/hidden gating */
function need(){if(window.IMGuest){window.IMAuth&&IMAuth.login&&IMAuth.login();return true}return false}
function lkt(k){return window.IMGate&&IMGate.isAdminOnly(k)?'🛡️ ADMIN PERMISSION':'🔒 PRIME'}
function feat(k){var G=window.IMGate;if(!G)return false;if(G.hidden(k)){toast('Not available right now');return true}if(G.locked(k)){if(G.deny)G.deny(k);else{toast('This is for Prime users');window.IMExtras&&IMExtras.prime&&IMExtras.prime()}return true}return false}
function gl(keys){if(need()){window.__blk=1;return true}for(var i=0;i<(keys||[]).length;i++)if(feat(keys[i])){window.__blk=1;return true}return false}
function gf(k){if(feat(k)){window.__blk=1;return true}return false}
function ghide(k){return !!(window.IMGate&&IMGate.hidden(k))}
function glock(k){return !!(window.IMGate&&IMGate.locked(k))}
window.addEventListener('imperms',function(){try{lockUI()}catch(e){}});
function lockUI(){function pm(e,k,on,off){if(e)e.textContent=glock(k)?lkt(k):off}
 var pb=$('#s-practice .mod .mr:nth-child(4) .pst');if(pb){pb.textContent=glock('f:speaking')?lkt('f:speaking'):'Start';pb.classList.toggle('pmb',glock('f:speaking'))}
 var lb=$('#s-learn .lhero button');if(lb){lb.textContent=glock('f:learnspeaking')?lkt('f:learnspeaking'):'Get started';lb.classList.toggle('pmb',glock('f:learnspeaking'))}
 var M={'Paraphrasing':'f:para','Sentence Structures':'f:struct','Writing Idea Generation':'f:idea'};$$('#s-learn .lcard').forEach(function(c){var k=M[c.dataset.n];if(!k)return;var b=$('.lbd b',c),m=$('.pm',c);if(glock(k)&&!m){var e=document.createElement('em');e.className='pm';e.textContent=lkt(k);b.appendChild(e)}if(!glock(k)&&m)m.remove()});
 pm($('#hxrc em'),'f:recent','›');pm($('#rcb em'),'f:recent','›')}
function hideFeats(){lockUI();var T=[['#agtab','f:agent'],['#hxrc','f:recent'],['#rcb','f:recent'],['#s-practice .mod .mr:nth-child(4)','f:speaking']];T.forEach(function(x){var e=$(x[0]);if(e)e.style.display=ghide(x[1])?'none':''});
 var M={'Paraphrasing':'f:para','Sentence Structures':'f:struct','Writing Idea Generation':'f:idea'};$$('#s-learn .lcard').forEach(function(c){var k=M[c.dataset.n];if(k)c.style.display=ghide(k)?'none':''});
 var lh=$('#s-learn .lhero');if(lh)lh.style.display=ghide('f:learnspeaking')?'none':'';
 var Q={'Structures':'f:struct','Paraphrasing':'f:para'};$$('#s-home .hxt').forEach(function(c){var k=Q[(c.textContent||'').trim().replace(/^\S+\s*/,'')]||Q[(c.textContent||'').trim()];if(k)c.style.display=ghide(k)?'none':''});
 $$('#s-home .rec>*').forEach(function(c){if(/Learn Speaking/.test(c.textContent))c.style.display=ghide('f:learnspeaking')?'none':''})}
$$('nav .tab').forEach(function(t){if(/History/.test(t.textContent))t.lastChild.textContent='My Results'});
$$('nav .tab').forEach(function(t,k){t.onclick=function(){stack=[];show(ORDER[k],false)}});
function rAgent(){if(gl(['f:agent']))return;if(window.IMAgent)IMAgent.render()}
function render(id){var f={home:rHome,learn:rLearn,progress:rProgress,history:rHistory,settings:rSettings,practice:rPractice,agent:rAgent}[id];if(f)f()}

/* ---------- history ---------- */
function hist(){return LS.get('hist',[]).filter(function(h){return h.ts&&!/শুরু করা হয়েছে/.test(h.sub||'')})}
function addHist(h){try{LV.post(h);if(h.mod==='Writing'&&h.wid)PROG.delWid(h.wid)}catch(e){}h.id=Date.now()+'_'+Math.floor(Math.random()*1000);var a=LS.get('hist',[]);a.unshift(h);LS.set('hist',a.slice(0,300));var d=LS.get('days',[]),t=today();if(d.indexOf(t)<0){d.push(t);LS.set('days',d)}}
function avg(m){var a=hist().filter(function(h){return h.band&&(!m||h.mod===m)}).map(function(h){return h.band});return a.length?Math.round(a.reduce(function(x,y){return x+y},0)/a.length*2)/2:null}
function streak(){var d=LS.get('days',[]),n=0,x=new Date();function s(){return x.getFullYear()+'-'+('0'+(x.getMonth()+1)).slice(-2)+'-'+('0'+x.getDate()).slice(-2)}
 if(d.indexOf(s())<0)x.setDate(x.getDate()-1);while(d.indexOf(s())>=0){n++;x.setDate(x.getDate()-1)}return n}
setInterval(function(){if(document.hidden)return;var m=LS.get('study',{}),t=today();m[t]=(m[t]||0)+0.5;LS.set('study',m);var d=LS.get('days',[]);if(d.indexOf(t)<0&&m[t]>=2){d.push(t);LS.set('days',d)}},30000);
function studyToday(){return Math.floor((LS.get('study',{})[today()]||0))}
function hm(m){m=Math.round(m);var h=Math.floor(m/60),r=m%60;return h?(bn(h)+' h '+(r?bn(r)+' min':'')):bn(r)+' min'}
function histRow(h){return '<div class="rr" data-h="'+h.id+'" style="cursor:pointer"><div class="ct"><b>'+esc(h.title)+'</b><span>'+fdate(h.ts)+' · '+esc(h.sub||'')+'</span></div>'+(h.band?'<div class="bd">'+h.band.toFixed(1)+'</div>':'')+'</div>'}
function wireHist(r){$$('[data-h]',r).forEach(function(e){e.onclick=function(){var id=e.dataset.h;sub(function(){rDetail(id)},4)}})}
function fill(el,rows){el.innerHTML=rows.length?rows.map(histRow).join(''):'<div class="empty">No records yet. Finish a test and it will show up here.</div>';wireHist(el)}

/* ---------- dialogs ---------- */
function dlg(html,onok,okText){var o=document.createElement('div');o.style.cssText='position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:40;display:flex;align-items:flex-end;justify-content:center';
 o.innerHTML='<div class="cd" style="width:100%;max-width:520px;border-radius:24px 24px 0 0;padding:20px;display:flex;flex-direction:column;gap:12px">'+html+'<div style="display:flex;gap:10px"><button class="btn o" type="button" data-x>Cancel</button><button class="btn" type="button" data-ok style="flex:1">'+(okText||'Save')+'</button></div></div>';
 $('#app').appendChild(o);function close(){o.remove()}
 $('[data-x]',o).onclick=close;o.onclick=function(e){if(e.target===o)close()};$('[data-ok]',o).onclick=function(){if(onok(o)!==false)close()};return o}

/* ---------- home ---------- */
function examInfo(){var d=LS.get('exam','');if(!d)return null;var left=Math.ceil((new Date(d+'T00:00:00')-new Date(new Date().toDateString()))/864e5);return {date:d,left:left}}

/* ---------- AI setup wizard ---------- */
function aiWizard(done){
 var o=dlg('<b style="font-size:17px">AI Setup</b><div class="note" style="font-size:13px;line-height:1.7">You need your own free Google AI key for feedback. It takes 1 minute:<br><b>1.</b> Tap the button below. Google AI Studio will open. Sign in with Gmail.<br><b>2.</b> Tap <b>Create API key</b>, then <b>Copy</b> the code that appears.<br><b>3.</b> Come back, paste it in the box below and tap <b>Set up</b>.</div><button class="btn o" type="button" id="aio">Open Google AI Studio ↗</button><input class="ki" id="ain" placeholder="Name your AI (e.g. My IELTS AI)" maxlength="30"><input class="ki" id="aik" placeholder="Paste the copied key here (AIza…)" autocomplete="off"><div class="note" id="aie" style="color:#DC2626;min-height:16px"></div>',function(o){
  var k=$('#aik',o).value.trim(),nm=$('#ain',o).value.trim()||'My IELTS AI',er=$('#aie',o);
  if(!/^AIza[\w-]{20,}$/.test(k)){er.textContent='That does not look like a valid key. Paste the full code that starts with AIza.';return false}
  var b=$('[data-ok]',o);b.disabled=true;er.style.color='';er.textContent='Verifying…';
  fetch('https://generativelanguage.googleapis.com/v1beta/models?pageSize=5',{headers:{'x-goog-api-key':k}}).then(function(r){
   if(r.ok){setKey(k);LS.set('aiName',nm);_cand=null;o.remove();toast('AI setup complete ✓');if(done)done()}
   else{b.disabled=false;er.style.color='#DC2626';er.textContent='This key is not working. Copy it again and retry.'}
  },function(){b.disabled=false;er.style.color='#DC2626';er.textContent='Check your internet connection.'});
  return false},'Set up');
 $('#aio',o).onclick=function(){window.open('https://aistudio.google.com/apikey','_blank')};
}
/* ===== In-progress tests (Continue) ===== */
var PROG={list:function(){var a=LS.get('prog',[]);if(!Array.isArray(a))return [];var seen={};return a.filter(function(e){if(!e||Date.now()-e.ts>=14*864e5)return false;var k=e.kind==='t'?'t|'+e.mod+'|'+String(e.file||e.id).split('?')[0].replace(/^reading\//,'')+'|'+e.title:'w|'+e.id;if(seen[k])return false;seen[k]=1;return true})},
 has:function(f){return PROG.list().filter(function(e){return e.kind==='t'&&String(e.file||'').split('?')[0].replace(/^reading\//,'')===f})[0]||null},
 put:function(e){e.ts=Date.now();var kk=function(z){return z.kind==='t'?z.mod+'|'+String(z.file||z.id).split('?')[0].replace(/^reading\//,''):'w|'+z.id};var a=PROG.list().filter(function(x){return x.id!==e.id&&kk(x)!==kk(e)});a.unshift(e);LS.set('prog',a.slice(0,8))},
 del:function(id){var a=PROG.list(),b=a.filter(function(x){return x.id!==id});if(b.length!==a.length)LS.set('prog',b)},
 delWid:function(w){var a=PROG.list(),b=a.filter(function(x){return x.wid!==w});if(b.length!==a.length)LS.set('prog',b)},
 snap:function(){try{var v=$('#viewer');if(v.hidden||!window.__vfile||!testRunning())return;var f=$('#vf'),w=f.contentWindow,L=/^listening\//.test(window.__vfile),e={id:window.__vfile,file:window.__vfile,title:window.__vtitle,mod:L?'Listening':'Reading',kind:'t'};
   if(L){if(w.updateAnswered)w.updateAnswered();e.ua=JSON.parse(JSON.stringify(w.userAns||{}));e.pm=w.testMode;e.part=w.currentPart;e.sec=Math.max(0,Math.floor((Date.now()-w.startTime)/1000));if(!Object.keys(e.ua).length)return}
   else{e.sec=w.__imT0?Math.round((Date.now()-w.__imT0)/1000):0;var any=0;try{for(var i=0;i<w.localStorage.length;i++){var k=w.localStorage.key(i);if(k.indexOf('ielts_answers_')===0){var o=JSON.parse(w.localStorage.getItem(k)||'{}');for(var q in o){var x=o[q];if(x&&(!Array.isArray(x)||x.length)&&String(x).trim())any=1}}}}catch(er){}if(!any)return}
   PROG.put(e)}catch(er){}},
 discard:function(e){PROG.del(e.id);if(e.kind==='t'&&e.mod==='Reading'){try{var f=$('#vf').contentWindow;[].slice.call(Object.keys(f.localStorage)).forEach(function(k){if(/^ielts_(answers|marks)_/.test(k))f.localStorage.removeItem(k)})}catch(er){}}if(e.kind==='w'){LS.set(e.dk,'')}},
 html:function(){var a=PROG.list();if(!a.length)return '';return a.slice(0,3).map(function(e){var ic={Listening:'🎧',Reading:'📖',Writing:'✍️'}[e.mod]||'📝';return '<div class="cd pgc" data-pg="'+esc(e.id)+'" style="border:1.5px solid #F26A1B"><div class="cont"><div class="ic" style="background:#FFE6D3;font-size:20px">'+ic+'</div><div class="ct"><b>Continue · '+esc(e.title)+'</b><span>You left this unfinished · '+ago(e.ts)+'</span></div><button class="btn" type="button" data-go>Continue</button><button class="ib" type="button" data-x aria-label="Discard" style="width:34px;height:34px;margin-left:6px">✕</button></div></div>'}).join('')},
 wire:function(root,again){$$('[data-pg]',root).forEach(function(c){var e=PROG.list().filter(function(x){return x.id===c.dataset.pg})[0];if(!e)return;$('[data-go]',c).onclick=function(){if(e.kind==='w')sub(function(){rWritingEdit(e.name,e.mode,e.act)},0);else openResume(e)};$('[data-x]',c).onclick=function(ev){ev.stopPropagation();dlg('<b>Discard this unfinished test?</b><div class="note">Your saved answers will be deleted.</div>',function(){PROG.discard(e);again&&again()},'Discard')}})}};
function ago(t){var m=Math.round((Date.now()-t)/60000);return m<2?'just now':m<60?m+' min ago':m<1440?Math.round(m/60)+' h ago':Math.round(m/1440)+' d ago'}
setInterval(function(){PROG.snap()},5000);
/* ===== Live activity card (home): fake + real submissions ===== */
var LV=(function(){
var MOD={Listening:['#F26A1B','#FFE6D3','M3 14v-2a9 9 0 0 1 18 0v2M5 14h3v6H5zM16 14h3v6h-3z','submitted a Listening test'],Reading:['#2563EB','#E6EEFF','M4 5h7a3 3 0 0 1 3 3v12a3 3 0 0 0-3-3H4zM20 5h-6','completed a Reading test'],Writing:['#7C3AED','#F0E8FF','M4 20l4-1 11-11-3-3L5 16z','completed a Writing task'],Speaking:['#E11D48','#FFE7EC','M12 3a3 3 0 0 1 3 3v5a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM6 11a6 6 0 0 0 12 0','finished a Speaking mock']};
var KS=['Listening','Reading','Listening','Reading','Writing','Speaking','Reading','Listening'];
function rnd(a,b){return Math.floor(a+Math.random()*(b-a+1))}
function band(k){return (k==='Reading'||k==='Listening'?rnd(9,17)/2:rnd(9,15)/2).toFixed(1)}
var items=[],cur=0,wob=0,DS=0,DM=1,DP=0,timers=[],last=0;
function dseed(){var d=new Date(),s=d.getFullYear()*372+d.getMonth()*31+d.getDate(),x=Math.sin(s*12.9898)*43758.5453;return x-Math.floor(x)}
function target(){var d=new Date(),h=d.getHours()+d.getMinutes()/60+DP*.5,p=[[0,1000],[3,820],[6,1300],[8,2300],[10,2600],[11.5,2300],[13,1350],[15,1250],[17,1800],[19,2650],[21,2800],[23,2000],[24,1000]];
 for(var i=1;i<p.length;i++)if(h<=p[i][0]){var a=p[i-1],b=p[i],f=(h-a[0])/(b[0]-a[0]);return(a[1]+(b[1]-a[1])*f)*DM}return 1000}
function css(){if(document.getElementById('lvcss'))return;var s=document.createElement('style');s.id='lvcss';s.textContent='#lva{padding:0!important;overflow:hidden;border:0!important;box-shadow:0 12px 30px rgba(22,163,74,.10),0 2px 6px rgba(120,60,10,.06)}#lva .ah{display:flex;align-items:center;gap:11px;padding:12px 14px;background:linear-gradient(120deg,#E7F8EE,#fff 70%)}.dk #lva .ah{background:linear-gradient(120deg,#12301F,transparent 70%)}#lva .dot{position:relative;width:34px;height:34px;flex:none;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 0 0 1px rgba(22,163,74,.25)}.dk #lva .dot{background:#0B1220}#lva .dot b{width:10px;height:10px;border-radius:50%;background:#16A34A;box-shadow:0 0 10px #16A34A}#lva .dot i{position:absolute;inset:0;border-radius:50%;border:2px solid #16A34A;animation:lvp 2s ease-out infinite}#lva .dot i+i{animation-delay:1s}@keyframes lvp{from{transform:scale(.5);opacity:.7}to{transform:scale(1.35);opacity:0}}#lva .col{display:flex;flex-direction:column;flex:1;min-width:0}#lva .n{font:800 20px/1.05 system-ui,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:-.3px}#lva .l{font-size:12px;opacity:.65}#lva .live{font:800 10px system-ui;letter-spacing:.12em;color:#fff;background:#16A34A;padding:4px 9px;border-radius:99px;box-shadow:0 3px 8px rgba(22,163,74,.35)}#lva .bars{display:flex;align-items:flex-end;gap:2px;height:22px}#lva .bars s{width:3px;border-radius:2px;background:#16A34A;opacity:.55;animation:lvb 1.2s ease-in-out infinite}#lva .bars s:nth-child(2){animation-delay:.2s}#lva .bars s:nth-child(3){animation-delay:.4s}#lva .bars s:nth-child(4){animation-delay:.6s}#lva .bars s:nth-child(5){animation-delay:.8s}@keyframes lvb{0%,100%{height:6px}50%{height:20px}}#lva ul{list-style:none;margin:0;padding:4px 14px 8px;position:relative}#lva ul:before{content:"";position:absolute;left:25px;top:12px;bottom:18px;width:2px;background:rgba(120,100,80,.18);border-radius:2px}#lva li{position:relative;display:flex;align-items:center;gap:10px;padding:6px 0;animation:lvi .7s ease}@keyframes lvi{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}#lva .ic{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;flex:none;border:2px solid #fff;z-index:1}.dk #lva .ic{border-color:#1E2535}#lva .ic svg{width:12px;height:12px}#lva .c2{flex:1;min-width:0;display:flex;flex-direction:column}#lva .tx{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:600;font-size:13px}#lva .tm{font-size:11px;opacity:.6}#lva .bd{font:800 11.5px system-ui;padding:3px 8px;border-radius:99px;white-space:nowrap}@media(prefers-reduced-motion:reduce){#lva *{animation:none!important}}';document.head.appendChild(s)}
function fmt(s){return s<45?'just now':s<90?'1 min ago':Math.round(s/60)+' min ago'}
function li(it){var m=MOD[it.k]||MOD.Reading,e=document.createElement('li');e.innerHTML='<span class="ic" style="background:'+m[1]+';color:'+m[0]+'"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="'+m[2]+'"/></svg></span><div class="c2"><span class="tx">A student '+m[3]+'</span><span class="tm"></span></div>'+(it.b?'<span class="bd" style="background:'+m[1]+';color:'+m[0]+'">Band '+it.b+'</span>':'');e.dataset.t=it.t;return e}
function draw(){var u=document.getElementById('lvf');if(!u)return;items.sort(function(a,b){return b.t-a.t});var top=items.slice(0,4);
 if(top.map(function(x){return x.t}).join()!==u.dataset.k){u.innerHTML='';top.forEach(function(x){u.appendChild(li(x))});u.dataset.k=top.map(function(x){return x.t}).join()}
 [].forEach.call(u.children,function(e){e.querySelector('.tm').textContent=fmt((Date.now()-e.dataset.t)/1000)})}
function tick(){wob=Math.max(-80,Math.min(80,wob+rnd(-3,3)));var tg=target()+wob,m=rnd(1,5);cur+=Math.random()<(tg>cur?.62:.38)?m:-m;if(cur>2960)cur-=rnd(3,8);if(cur<820)cur+=rnd(3,8);var c=document.getElementById('lvc');if(c)c.textContent=cur.toLocaleString('en-US')}
function alive(){return !!document.getElementById('lvf')}
function loop(f,a,b){var t=setTimeout(function(){if(!alive())return;f();loop(f,a,b)},rnd(a,b));timers.push(t)}
function pullReal(){try{var d=window.IMSync&&IMSync.db&&IMSync.db();if(!d)return;d.collection('liveAct').orderBy('ts','desc').limit(6).get().then(function(q){q.forEach(function(x){var v=x.data();if(!v||!v.ts||Date.now()-v.ts>3600000)return;if(items.some(function(i){return i.t===v.ts}))return;items.push({k:MOD[v.k]?v.k:'Reading',b:v.b?Number(v.b).toFixed(1):'',t:v.ts})});draw()}).catch(function(){})}catch(e){}}
function post(h){try{if(window.IMGuest||!h||!MOD[h.mod])return;var d=window.IMSync&&IMSync.db&&IMSync.db();if(!d)return;d.collection('liveAct').add({k:h.mod,b:h.band?Math.round(Number(h.band)*2)/2:0,ts:Date.now()}).catch(function(){})}catch(e){}}
function mount(el){css();timers.forEach(clearTimeout);timers=[];DS=dseed();DM=.85+DS*.2;DP=(DS*2-1)*.8;
 el.id='lva';el.className='cd';el.onclick=null;el.style.cursor='default';
 el.innerHTML='<div class="ah"><span class="dot"><i></i><i></i><b></b></span><div class="col"><span class="n" id="lvc"></span><span class="l">Active students</span></div><span class="bars"><s></s><s></s><s></s><s></s><s></s></span><span class="live">LIVE</span></div><ul id="lvf"></ul>';
 if(!cur)cur=Math.round(target()+rnd(-120,120));
 if(items.length<4){items=items.filter(function(x){return x.real});[40,150,260,420].forEach(function(s){items.push({k:KS[rnd(0,7)],b:band('Reading'),t:Date.now()-s*1000-rnd(0,20000)})})}
 document.getElementById('lvc').textContent=cur.toLocaleString('en-US');draw();
 loop(tick,1800,5500);loop(function(){items.push({k:KS[rnd(0,7)],b:band('Reading'),t:Date.now()});if(items.length>14)items=items.slice(-14);draw()},25000,70000);loop(draw,14000,16000);loop(pullReal,60000,90000);setTimeout(pullReal,1500)}
return{mount:mount,post:post}})();

function rHome(){
 var s0=$('#s-home'),in0=$('.in',s0);var ob=$('.brand',s0);if(ob)ob.remove();
 var gb=$('#gbn',s0);if(window.IMGuest){if(!gb){gb=document.createElement('div');gb.id='gbn';gb.innerHTML='<b>Sign in first to use IELTS Master</b><span>You can look around everything. To take tests, practise Writing &amp; Speaking and save your results, please sign in or create a free account.</span><button class="btn" type="button">Sign in / Sign up</button>';in0.insertBefore(gb,in0.firstChild);$('button',gb).onclick=function(){IMAuth.login()}}}else if(gb)gb.remove();
 var pb=$('#pfbn',s0);if(!window.IMGuest&&!(LS.get('profile',{})||{}).ts){if(!pb){pb=document.createElement('div');pb.id='pfbn';pb.className='cd';pb.style.cssText='cursor:pointer;border:1.5px solid #2563EB;background:linear-gradient(135deg,#EEF4FF,#fff)';pb.innerHTML='<div class="cont"><div class="ct"><b>👤 Complete your profile</b><span>Add your name, photo and details — tap here</span></div></div>';pb.onclick=function(){sub(editProfile,3)};in0.insertBefore(pb,in0.firstChild)}}else if(pb)pb.remove();
 var s=$('#s-home'),b=$$('.band .bx b',s),tg=LS.get('target',7);b[0].textContent=tg.toFixed(1);var o=avg();b[1].textContent=o?o.toFixed(1):'—';
 var h=$('.hint',s);if(h)h.style.display='none';
 var g=LS.get('goal',90),sm=$$('.two .sm',s),st=studyToday();$('b',sm[0]).textContent=hm(st)+' / '+hm(g);$('.pb i',sm[0]).style.width=Math.min(100,st/g*100)+'%';
 var sk=streak();$('b',sm[1]).textContent=bn(sk)+' days';$('.pb i',sm[1]).style.width=Math.min(100,sk*14)+'%';
 var ex=$('#exc');if(!ex){ex=document.createElement('div');ex.id='exc';ex.className='cd';ex.style.cursor='pointer';$('.band',s).parentNode.after(ex)}
 var sc=$('#aisu');if(!sc){sc=document.createElement('div');sc.id='aisu';sc.className='cd';sc.style.cursor='pointer';ex.after(sc)}
 if(IMAI.on()||getKey()){sc.style.display='none'}else{sc.style.display='';sc.innerHTML='<div class="cont"><div class="ct"><b>Set up AI for feedback</b><span>Set up in 1 minute to get Writing and Speaking feedback</span></div></div>';sc.onclick=function(){aiWizard(rHome)}}
 var e=examInfo();ex.innerHTML=e?'<div class="cont"><div class="ct"><b>Exam date: '+fdate(e.date)+'</b><span>'+(e.left>0?bn(e.left)+' days left · Target Band '+tg.toFixed(1):(e.left===0?'Exam today! Good luck.':'Exam date has passed'))+'</span></div></div>':'<div class="cont"><div class="ct"><b>Set your exam date</b><span>Settings → Exam Date to see your plan</span></div></div>';
 ex.onclick=function(){show('settings',false)};
 var last=hist()[0],cc=$$('.cd',s).filter(function(c){return $('.cont',c)&&!c.id})[0];
 var lv=$('#lva');if(!lv){lv=document.createElement('div');cc.before(lv)}LV.mount(lv);var pg=$('#pgw');if(!pg){pg=document.createElement('div');pg.id='pgw';lv.before(pg)}pg.innerHTML=PROG.html();PROG.wire(pg,rHome);
 if(last){$('.ct b',cc).textContent='Latest · '+last.title;$('.ct span',cc).textContent=last.sub+(last.band?' · Band '+last.band.toFixed(1):'')}else{$('.ct b',cc).textContent='Get started';$('.ct span',cc).textContent='Pick a test from Practice'}
 cc.style.display='none';var bt=$('.btn',cc);bt.textContent=last?'View':'Start';bt.onclick=function(){last?sub(function(){rDetail(last.id)},0):show('practice')};
 var mods=['Listening','Reading','Writing','Speaking'],MI=[['🎧','#0F766E','#CCFBF1'],['📖','#2563EB','#DBEAFE'],['✍️','#B45309','#FEF3C7'],['🎤','#BE185D','#FCE7F3']],mb=$('.mod,.mcs',s);
 mb.className='mcs';mb.innerHTML=mods.map(function(m,i){var a=avg(m),pc=a?Math.round(a/9*100):0;return '<div class="mcc" data-m="'+m+'" style="--c:'+MI[i][1]+';--bg:'+MI[i][2]+'"><div class="mci">'+MI[i][0]+'</div><b>'+m+'</b><div class="mcb">'+(a?a.toFixed(1):'—')+'<small>Band</small></div><div class="mcp"><i style="width:'+pc+'%"></i></div><span>'+(a?pc+'% of Band 9':'Not started')+'</span></div>'}).join('');
 $$('.mcc',mb).forEach(function(c){c.onclick=function(){goMod(c.dataset.m)}});
 $('.mock .btn',s).onclick=function(){openMocks()};
 fill($('.rl',s),hist().slice(0,3));
 $$('.sec a',s).forEach(function(a){a.onclick=function(e){e.preventDefault();show(/History/.test(a.textContent)?'history':'learn')}});
 var rc=$('.rec',s);rc.className='rec hxr';rc.innerHTML='<div class="hxc2" id="rcs" style="background:linear-gradient(135deg,#BE185D,#F472B6)"><em>🎤</em><b>Learn Speaking</b><span>Part 1, 2, 3 and Full Test</span></div><div class="hxc2" id="rcv" style="background:linear-gradient(135deg,#0F766E,#2DD4BF)"><em>📘</em><b>Vocabulary</b><span>Words, meaning and quiz</span></div>';
 $('#rcs',rc).onclick=openHub;$('#rcv',rc).onclick=function(){sub(rVocab,1)};
 var n=LS.get('name','');$('.wl b',s).textContent=n||'Your name';paintAv($('.av',s),n);
 var hr=new Date().getHours();$('.wl small',s).textContent=(hr<12?'Good morning':hr<18?'Good afternoon':'Good evening')+' 👋';
 homeExtra(s,tg,o);
}
var TIPS=['Read the question first, then scan the passage for keywords - do not read every word.','In Writing Task 2, spend 5 minutes planning. A clear plan lifts Coherence score.','Listen for paraphrases: the audio rarely uses the exact words of the question.','In Speaking, extend every answer: give a reason and a short example.','Always check spelling and singular/plural in Listening answers.','Do not leave any answer blank: there is no negative marking.','Learn 5 new words every day and use each one in a sentence.','Keep 20 minutes for Writing Task 1 and 40 minutes for Task 2.'];
function homeExtra(s,tg,o){
 var a=$('#hxa'),b=$('#hxb'),m=$('.mock',s);
 if(!a){a=document.createElement('div');a.id='hxa';m.after(a);b=document.createElement('div');b.id='hxb';$('.in',s).appendChild(b)}
 if(!$('#hxrc',a)){}
 var Q=[['Structures','🧩','var(--lb)',function(){sub(rStructHome,1)}],['Spelling','✏️','var(--wb)',function(){sub(rSpelling,1)}],['Paraphrasing','🔁','var(--rb)',function(){sub(function(){rLessons('para')},1)}],['Writing','📝','var(--sb)',function(){goMod('Writing')}]];
 a.innerHTML='<div class="sec">Quick Practice</div><div class="hxq">'+Q.map(function(q,i){return '<button type="button" class="hxt" data-i="'+i+'"><i style="background:'+q[2]+'">'+q[1]+'</i><b>'+q[0]+'</b></button>'}).join('')+'</div>';
 $$('.hxt',a).forEach(function(x){x.onclick=Q[x.dataset.i][3]});
 a.innerHTML+='<div class="hxrcard" id="hxrc"><i>📝</i><div><b>Recent Exam Writing</b><span>100 real exam questions · model answers · vocabulary</span></div><em>›</em></div>';
 $$('.hxt',a).forEach(function(x){x.onclick=Q[x.dataset.i][3]});$('#hxrc',a).onclick=function(){sub(rRecentList,2)};
 var rcx=$('.rec',s),hd=rcx&&rcx.previousElementSibling;if(rcx){if(hd&&hd.classList.contains('sec'))hd.style.display='none';rcx.style.marginTop='0';a.after(rcx)}
 var st=LS.get('study',{}),days=[],i,tot=0;for(i=6;i>=0;i--){var d=new Date();d.setDate(d.getDate()-i);var k=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2),v=Math.round(st[k]||0);tot+=v;days.push([d.toLocaleDateString('en-GB',{weekday:'short'}).slice(0,2),v,i===0])}
 var mx=Math.max.apply(0,days.map(function(x){return x[1]}).concat([30])),H=hist(),cnt=H.length,dl=o&&tg>o?(tg-o).toFixed(1):0;
 var tip=TIPS[Math.floor(Date.now()/864e5)%TIPS.length];
 b.innerHTML='<div class="hxs"><div><b>'+cnt+'</b><span>Tests done</span></div><div><b>'+hm(tot)+'</b><span>This week</span></div><div><b>'+(o?(o>=tg?'✓':dl):'—')+'</b><span>'+(o&&o>=tg?'Target reached':'Band to target')+'</span></div></div>'+
 '<div class="sec">This Week</div><div class="cd"><div class="hxc">'+days.map(function(x){return '<div><small>'+(x[1]?x[1]:'')+'</small><i style="height:'+Math.max(4,x[1]/mx*70)+'px'+(x[2]?';background:var(--pr)':'')+'"></i><em>'+x[0]+'</em></div>'}).join('')+'</div></div>';;
 var ab=$('#hxab');if(!ab){ab=document.createElement('div');ab.id='hxab';b.appendChild(ab)}
 ab.innerHTML='<div class="sec">What you get</div><div class="hxf">'+[['🤖','AI feedback','Writing and Speaking marked with a band score and tips'],['📚','102 Reading tests','Full tests and single passages, recent exam style'],['🔤','1,000+ spelling words','Learn, listen and quiz yourself'],['🔁','62 paraphrase lessons','Rewrite sentences like a Band 8 student'],['🧩','166 sentence structures','From simple to complex, with practice'],['☁️','Saved in the cloud','Your results and photo follow you to any device']].map(function(f){return '<div class="cd hxfi"><i>'+f[0]+'</i><div><b>'+f[1]+'</b><span>'+f[2]+'</span></div></div>'}).join('')+'</div>'+
 '<div class="sec">IELTS at a glance</div><div class="cd"><div class="hxg">'+[['🎧','Listening','30 min · 40 Qs'],['📖','Reading','60 min · 40 Qs'],['✍️','Writing','60 min · 2 tasks'],['🎤','Speaking','11-14 min · 3 parts']].map(function(g){return '<div><i>'+g[0]+'</i><b>'+g[1]+'</b><span>'+g[2]+'</span></div>'}).join('')+'</div></div>'+
 '<div class="cd hxh" id="hxhelp"><i>💬</i><div><b>Need help?</b><span>Contact the admin from here</span></div><em>›</em></div>'+
 '<div class="hxab"><b>About IELTS Master</b><span>IELTS Master helps you practise all four IELTS modules in one place: real-style Reading tests, AI-marked Writing and Speaking, and daily vocabulary and spelling practice. Study a little every day and watch your Band grow.</span></div>';
 $('#hxhelp',ab).onclick=function(){if(window.IMExtras&&IMExtras.help)IMExtras.help();else toast('Help is not available right now')};
}
function goMod(m){if(m==='Reading')sub(rReadHome,2);else if(m==='Listening')sub(rListHome,2);else if(m==='Writing')sub(rWriteCards,2);else show('speaking',true,rSpeaking,2)}

/* ---------- practice ---------- */
(function(){var s=$('#s-practice');$$('.mod .mr',s).forEach(function(r,i){if(!$('.pst',r)){var b=document.createElement('button');b.type='button';b.className='btn f pst';b.textContent='Start';r.appendChild(b)}r.onclick=function(){goMod(['Listening','Reading','Writing','Speaking'][i])}});
 $('.mock .btn',s).onclick=function(){openMocks()};$('.mock .btn',s).textContent='View Full Mock Tests';
 var cd=$$('.cd',s).filter(function(c){return /AI partner/.test(c.textContent)})[0];if(cd)cd.onclick=function(){show('speaking',true,rSpeaking,2)};
 $$('.chip',s).forEach(function(c){c.onclick=function(){$$('.chip',s).forEach(function(x){x.classList.remove('on')});c.classList.add('on')}})})();
function rPractice(){
 var s=$('#s-practice'),last=hist().filter(function(h){return h.mod==='Reading'&&h.file})[0],cd=$$('.cd',s).filter(function(c){return /Full Test 11/.test(c.textContent)||c.dataset.cont})[0];
 if(cd){cd.dataset.cont=1;$('.ct b',cd).textContent=last?last.title:'Full Test 11';$('.ct span',cd).textContent=last?'Try again':'Reading · Full Test';var b=$('.btn',cd);if(b)b.onclick=function(){openTest(last?last.file:'full-test-11.html',last?last.title:'Full Test 11')}}
}

/* ---------- viewer (iframe overlay) ---------- */
function openViewer(url,title,key){window.__vfile=key||url.split('?')[0].replace(/^reading\//,'');window.__vtitle=title;if(need())return;$('#viewer').classList.toggle('nb',/^(reading|listening)\//.test(url));$('#vtitle').textContent=title;vfSet(url);$('#viewer').hidden=false}
window.__rptView=false;
/* a fresh iframe each time: re-using one adds history entries and the Back button then steps through them instead of leaving */
function vfSet(url){var f=$('#vf'),n=f.cloneNode(false);n.removeAttribute('src');n.id='vf';f.parentNode.replaceChild(n,f);n.src=url}
function closeViewer(){var _d=$('#rptdel');if(_d)_d.remove();window.__rptView=false;var _c=$('#rptcv');if(_c)_c.remove();$('#viewer').hidden=true;vfSet('about:blank')}
function testRunning(){try{var f=$('#vf');if($('#viewer').hidden||!f)return 0;var w=f.contentWindow,d=w.document,u=w.location.href;if(/report=/.test(u))return 0;if(/\/reading\//.test(u)){if(d.body.classList.contains('reviewing'))return 0;var rv=d.getElementById('resultView');if(rv&&!rv.classList.contains('hidden'))return 0;return d.body.classList.contains('im-started')?1:0}if(/\/listening\//.test(u)){if(w.__subm)return 0;var o=d.getElementById('stOv');return o&&o.style.display==='none'?1:0}}catch(e){}return 0}
$('#vback').onclick=function(){goBack()};
try{new MutationObserver(function(){document.body.classList.toggle('vopen',!$('#viewer').hidden)}).observe($('#viewer'),{attributes:true,attributeFilter:['hidden']})}catch(e){}
function openHub(){sub(rHubScreen,1)}
function rHubScreen(){if(gl(['f:learnspeaking']))return;var s=$('#s-sub');s.innerHTML='<iframe id="hubfs" src="data/hub.html" title="Learn Speaking" allow="autoplay" style="position:fixed;inset:0;width:100%;height:100%;border:0;z-index:300;background:#eef1f7"></iframe>'}
setTimeout(function(){try{fetch('data/hub.html',{cache:'force-cache'})}catch(e){}},4000);
function openReport(file,title,id){var u=(/^listening\//.test(file)?file:'reading/'+file)+'?report='+encodeURIComponent(id);openViewer(u,title);window.__rptView=true;var v=$('#viewer'),c=document.createElement('div');c.id='rptcv';c.style.cssText='position:absolute;inset:0;z-index:5;background:#fff;display:flex;align-items:center;justify-content:center;color:#64748B;font:600 15px system-ui';c.textContent='Loading report…';v.appendChild(c);var db0=document.createElement('div');db0.id='rptdel';db0.style.cssText='flex:none;padding:8px 14px calc(8px + env(safe-area-inset-bottom,0px));background:#fff;border-top:1px solid #E5E7EB;display:flex;justify-content:center';db0.innerHTML='<button type="button" style="background:#FEE2E2;color:#B91C1C;border:0;border-radius:12px;padding:10px 22px;font:700 14px system-ui">🗑 Delete this report</button>';v.appendChild(db0);db0.firstChild.onclick=function(){dlg('<b>Delete this report?</b><div class="note">This cannot be undone.</div>',function(){LS.set('hist',LS.get('hist',[]).filter(function(x){return x.id!==id}));closeViewer();if(cur.id==='history')rHistory()},'Delete')};setTimeout(function(){var x=$('#rptcv');if(x)x.remove()},5000)}
function openTest(file,title){openViewer(/^listening\//.test(file)?file:'reading/'+file,title)}
function openResume(e){openViewer((/^listening\//.test(e.file)?e.file:'reading/'+e.file)+'?resume=1',e.title,e.file)}
window.addEventListener('message',function(e){var d=e.data;if(!d||!d.imaster)return;if(window.__mockRun)return;
 if(d.imaster==='home'){var _go=function(){PROG.snap();closeViewer();stack=[];show('home',false)};if(testRunning()){dlg('<b>Leave this test?</b><div class="note">Your progress is saved. You can continue it later from Home or My Results.</div>',_go,'Leave')}else _go()}
 else if(d.imaster==='closeviewer'){goBack()}
 else if(d.imaster==='hubclose'){back()}
 else if(d.imaster==='speakclose'){if(window.__spkParts)window.__spkParts()}
 else if(d.imaster==='rptready'){var _x=$('#rptcv');if(_x)_x.remove()}
 else if(d.imaster==='attempt'){if(window.__rptView)return;PROG.del(d.file);var a=LS.get('hist',[]),x=a[0];if(x&&x.file===d.file){x.sec=d.sec;x.pm=d.pm;if(d.ua)x.ua=d.ua;LS.set('hist',a)}}
 else if(d.imaster==='result'){if(window.__rptView)return;addHist({mod:d.mod==='Listening'?'Listening':'Reading',title:d.title,sub:d.mod==='Listening'?('Listening · '+(d.mode==='exam'?'Exam':'Practice')):'Reading',band:Number(d.band)||null,correct:d.correct,total:d.total,wrong:d.total-d.correct,file:d.file,items:d.items||null,ts:Date.now()});toast('Result saved: Band '+(Number(d.band)||0).toFixed(1))}
 else if(d.imaster==='speaking'){addHist({mod:'Speaking',title:'Speaking · '+({p1:'Part 1',p2:'Part 2',p3:'Part 3',full:'Full Test',coach:'Coach'}[d.mode]||'Practice'),sub:'AI examiner',band:d.band||null,transcript:d.transcript,text:d.text,ts:Date.now()});toast('Feedback saved to My Results')}});

/* ---------- Mock tests (engine lives in mock.js, loaded on demand) ---------- */
function withMock(cb){if(window.IMMock&&IMMock.ready)return cb();var sc=document.createElement('script');sc.src='mock.js?v=8';sc.onload=function(){IMMock.load().then(cb).catch(function(e){toast('Mock test failed to load: '+e.message)})};sc.onerror=function(){toast('Could not load Mock Tests. Check your internet.')};document.head.appendChild(sc)}
function openMocks(){if(need())return;sub(function(){var s=$('#s-sub');s.innerHTML='<div class="in wide">'+head('Full Mock Tests','')+SKH+'</div>';wireBack(s);withMock(function(){IMMock.list(s)})},2)}
setTimeout(function(){try{fetch('mock.js?v=8');fetch('mock/mocks.js?v=7')}catch(e){}},5000);
window.IMApp={rHome:rHome,openReport:openReport,PROG:PROG,rHistory:rHistory,openAdmin:function(){if(window.IMAdmin&&IMAdmin.goTab)IMAdmin.goTab('inbox');sub(rAdmin,5)},openMocks:openMocks,openRecent:function(){if(need())return;sub(rRecentList,2)},gem:gem,$:$,$$:$$,esc:esc,md:md,bn:bn,head:head,wireBack:wireBack,sub:sub,show:show,toast:toast,LS:LS,addHist:addHist,hist:hist,fbHTML:fbHTML,imgData:imgData,jparse:jparse,SKH:SKH,glock:glock,ghide:ghide,need:need,fdate:fdate,back:back};
/* ---------- Reading ---------- */
var rtab='full';
var RF={q:'',p:'all',ty:'all',st:false};
function stars(){var a=LS.get('stars',[]);return Array.isArray(a)?a:[]}
function isStar(f){return stars().indexOf(f)>=0}
function toggleStar(f){var a=stars(),i=a.indexOf(f);if(i>=0)a.splice(i,1);else a.push(f);LS.set('stars',a);return i<0}
function tbar(){
 var M=window.SINGLE_META||{},T={};Object.keys(M).forEach(function(k){(M[k].types||[]).forEach(function(x){T[x]=1})});
 var types=Object.keys(T).sort();
 function dd(id,label,opts,cur){return '<div class="rdd" id="'+id+'"><button type="button" class="rdb">'+esc(label(cur))+' <span>▾</span></button><div class="rdm" hidden>'+opts.map(function(o){return '<div class="rdo'+(o[0]===cur?' on':'')+'" data-v="'+esc(o[0])+'">'+esc(o[1])+'</div>'}).join('')+'</div></div>'}
 var po=[['all','All Passages'],['1','Passage 1'],['2','Passage 2'],['3','Passage 3']],to=[['all','All Question Types']].concat(types.map(function(x){return [x,x]}));
 return '<div class="rtb"><div class="rsb"><span>🔍</span><input id="rq" type="search" placeholder="Search passage name..." autocomplete="off" value="'+esc(RF.q)+'"></div><div class="rfr">'+dd('rdp',function(c){return c==='all'?'All Passages':'Passage '+c},po,RF.p)+dd('rdt',function(c){return c==='all'?'All Question Types':c},to,RF.ty)+'<button type="button" id="rstf" class="rstf'+(RF.st?' on':'')+'">⭐ Starred ('+stars().length+')</button></div><div class="rmeta" id="rmeta"></div></div>';
}
/* only the Start button opens a test; the star toggles a favourite; tapping elsewhere on the card does nothing */
function wireCards(g){$$('.rcard',g).forEach(function(r){var b=$('.btn',r);if(b)b.onclick=function(e){e.stopPropagation();if(window.IMGate&&IMGate.locked(r.dataset.f)){IMGate.deny(r.dataset.f);return}var pe=PROG.has(r.dataset.f);if(pe){openResume(pe);return}openTest(r.dataset.f,r.dataset.t)};var st=$('.rst',r);if(st)st.onclick=function(e){e.stopPropagation();var on=toggleStar(r.dataset.f);st.classList.toggle('on',on);st.textContent=on?'★':'☆';var c=$('#rstf');if(c){c.textContent='⭐ Starred ('+stars().length+')';if(RF.st&&!on)r.remove()}}})}
function wireFilters(s,base,cardOf){
 var M=window.SINGLE_META||{},g=$('#rgrid',s);
 function apply(){
  var q=RF.q.trim().toLowerCase();
  var L=base.filter(function(t){var m=M[t.n]||{};
   if(q&&((t.t||'')+' test '+t.n).toLowerCase().indexOf(q)<0)return false;
   if(RF.p!=='all'&&String(m.p)!==RF.p)return false;
   if(RF.ty!=='all'&&(m.types||[]).indexOf(RF.ty)<0)return false;
   if(RF.st&&!isStar('test-'+String(t.n).padStart(2,'0')+'.html'))return false;return true});
  g.innerHTML=L.length?L.map(cardOf).join(''):'<div class="empty" style="grid-column:1/-1;text-align:center;padding:26px 10px;opacity:.75">'+(RF.st?'<b>No starred passages yet</b><br>Tap the ☆ on a passage to save it here':'<b>No passage found</b><br>Try another name or clear filters')+'</div>';
  $('#rmeta',s).textContent='Showing '+L.length+' of '+base.length+' passages';
  wireCards(g);
 }
 var inp=$('#rq',s);inp.oninput=function(){RF.q=inp.value;apply()};
 var sb=$('#rstf',s);if(sb)sb.onclick=function(){RF.st=!RF.st;sb.classList.toggle('on',RF.st);apply()};
 function close(){$$('.rdm',s).forEach(function(m){m.hidden=true})}
 [['rdp','p'],['rdt','ty']].forEach(function(x){var box=$('#'+x[0],s),btn=$('.rdb',box),menu=$('.rdm',box);
  btn.onclick=function(e){e.stopPropagation();var h=menu.hidden;close();menu.hidden=!h};
  $$('.rdo',menu).forEach(function(o){o.onclick=function(e){e.stopPropagation();RF[x[1]]=o.dataset.v;$$('.rdo',menu).forEach(function(y){y.classList.toggle('on',y===o)});btn.firstChild.nodeValue=(x[1]==='p'?(o.dataset.v==='all'?'All Passages':'Passage '+o.dataset.v):(o.dataset.v==='all'?'All Question Types':o.dataset.v))+' ';menu.hidden=true;apply()}})});
 s.onclick=function(e){if(!e.target.closest('.rdd'))close()};
 apply();
}
function rReading(){
 var s=$('#s-sub'),F=window.FULL_TESTS||[],S=window.SINGLE_TESTS||[],H=hist().filter(function(h){return h.mod==='Reading'});
 function bestOf(file){var b=H.filter(function(h){return h.file===file&&h.band}).map(function(h){return h.band});return b.length?Math.max.apply(0,b):null}
 var full=rtab==='full';
 var G=window.IMGate||{hidden:function(){return false},locked:function(){return false},isPrimeOnly:function(){return false}};
 var base=(full?F.slice().sort(function(a,b){return a.n-b.n}):S.slice().sort(function(a,b){return a.n-b.n})).filter(function(t){return !G.hidden((full?'full-test-':'test-')+String(t.n).padStart(2,'0')+'.html')});
 function cardOf(t){var nn=String(t.n).padStart(2,'0'),f=(full?'full-test-':'test-')+nn+'.html',bb=bestOf(f),lk=G.locked(f),img='reading/cards/'+(full?'full/full-test-':'single/test-')+nn+'.jpg';
  return '<div class="rcard" data-f="'+f+'" data-t="'+(full?'Full Test '+t.n:'Single Test '+t.n)+'"><div class="rimg" style="background-image:url('+img+')"><span class="rbd">'+(G.isAdminOnly&&G.isAdminOnly(f)?(lk?'🛡️ ADMIN PERMISSION':'🛡️ ADMIN · Unlocked'):G.isPrimeOnly&&G.isPrimeOnly(f)?(lk?'🔒 PRIME':'⭐ PRIME · Unlocked'):'FREE')+'</span>'+(bb?'<span class="rbb">Band '+bb.toFixed(1)+'</span>':'')+(full?'':'<button type="button" class="rst'+(isStar(f)?' on':'')+'" aria-label="Star">'+(isStar(f)?'★':'☆')+'</button>')+'</div><div class="rbody"><h3>'+(full?'Full Test ':'Test ')+nn+'</h3>'+(full?'<span class="rhot">🔥 RECENT EXAM TEST</span><div class="rtm">📖 Academic · Reading · 3 Passages<br>⏱ 60 min · 📅 '+esc(t.d)+'</div>':'<div class="rtt">'+esc(t.t||'')+'</div><div class="rtm">📖 Academic · Reading<br>📅 '+esc(t.d)+'</div>')+'<button class="btn f'+(lk?' pmb':'')+'" type="button">'+(lk?lkt(f):PROG.has(f)?'▶ Continue →':full?'Start Full Test →':'Start Test →')+'</button></div></div>'}
 var cards=base.map(cardOf).join('');
s.innerHTML='<div class="in wide">'+head('Reading',(full?'Full Tests':'Single Tests')+' · '+bn(full?F.length:S.length))+''+(full?'':tbar())+'<div class="rgrid" id="rgrid">'+cards+'</div></div>';
 wireBack(s);
 if(!full)wireFilters(s,base,cardOf);
 if(full)wireCards(s);
}

/* ---------- Listening ---------- */
var ACT=[["Barron's IELTS Practice Exams","Test 1"],["Barron's IELTS Practice Exams","Test 2"],["Barron's IELTS Practice Exams","Test 3"],["Barron's IELTS Practice Exams","Test 4"],["Barron's IELTS Practice Exams","Test 5"],["Barron's IELTS Practice Exams","Test 6"],["Cambridge IELTS 15","Test 1"],["Cambridge IELTS 15","Test 2"],["Cambridge IELTS 15","Test 3"],["Cambridge IELTS 15","Test 4"],["Cambridge IELTS 16","Test 1"],["Cambridge IELTS 16","Test 2"],["Cambridge IELTS 16","Test 3"],["Cambridge IELTS 16","Test 4"],["Cambridge IELTS 17","Test 1"],["Cambridge IELTS 17","Test 2"],["Cambridge IELTS 17","Test 3"],["Cambridge IELTS 17","Test 4"],["Cambridge IELTS 18","Test 1"],["Cambridge IELTS 18","Test 2"],["Cambridge IELTS 18","Test 3"],["Cambridge IELTS 18","Test 4"],["Cambridge IELTS 19","Test 1"],["Cambridge IELTS 19","Test 2"],["Cambridge IELTS 19","Test 3"],["Cambridge IELTS 19","Test 4"],["Cambridge IELTS 20","Test 1"],["Cambridge IELTS 20","Test 2"],["Cambridge IELTS 20","Test 3"],["Cambridge IELTS 20","Test 4"],["Cambridge IELTS 21","Test 1"],["Cambridge IELTS 21","Test 2"],["Cambridge IELTS 21","Test 3"],["Cambridge IELTS 21","Test 4"],["Collins Practice Tests for IELTS 1","Test 1"],["Collins Practice Tests for IELTS 1","Test 2"],["Collins Practice Tests for IELTS 1","Test 3"],["Collins Practice Tests for IELTS 1","Test 4"],["Collins Practice Tests for IELTS 2","Test 1"],["Collins Practice Tests for IELTS 2","Test 2"],["Collins Practice Tests for IELTS 2","Test 3"],["Collins Practice Tests for IELTS 2","Test 4"],["Collins Practice Tests for IELTS 3","Test 1"],["Collins Practice Tests for IELTS 3","Test 2"],["Collins Practice Tests for IELTS 3","Test 3"],["Collins Practice Tests for IELTS 3","Test 4"],["Practice Tests Plus 1","Test 1"],["Practice Tests Plus 1","Test 2"],["Practice Tests Plus 1","Test 3"],["Practice Tests Plus 1","Test 4"],["Practice Tests Plus 1","Test 5"],["Practice Tests Plus 2","Test 1"],["Practice Tests Plus 2","Test 2"],["Practice Tests Plus 2","Test 3"],["Practice Tests Plus 2","Test 4"],["Practice Tests Plus 2","Test 5"],["Practice Tests Plus 2","Test 6"],["Practice Tests Plus 3","Test 1"],["Practice Tests Plus 3","Test 2"],["Practice Tests Plus 3","Test 3"],["Practice Tests Plus 3","Test 4"],["Practice Tests Plus 3","Test 5"],["Practice Tests Plus 3","Test 6"],["Practice Tests Plus 3","Test 7"],["Recent Actual Test 1","Test 1"],["Recent Actual Test 1","Test 2"],["Recent Actual Test 1","Test 3"],["Recent Actual Test 1","Test 4"],["Recent Actual Test 1","Test 5"],["Recent Actual Test 1","Test 6"],["Recent Actual Test 2","Test 1"],["Recent Actual Test 2","Test 2"],["Recent Actual Test 2","Test 3"],["Recent Actual Test 2","Test 4"],["Recent Actual Test 2","Test 5"],["Recent Actual Test 2","Test 6"],["Recent Actual Test 3","Test 1"],["Recent Actual Test 3","Test 2"],["Recent Actual Test 3","Test 3"],["Recent Actual Test 3","Test 4"],["Recent Actual Test 3","Test 5"],["Recent Actual Test 3","Test 6"],["Recent Actual Test 4","Test 1"],["Recent Actual Test 4","Test 2"],["Recent Actual Test 4","Test 3"],["Recent Actual Test 4","Test 4"],["Recent Actual Test 4","Test 5"],["Recent Actual Test 4","Test 6"],["Recent Actual Test 5","Test 1"],["Recent Actual Test 5","Test 2"],["Recent Actual Test 5","Test 3"],["Recent Actual Test 5","Test 4"],["Recent Actual Test 5","Test 5"],["Recent Actual Test 5","Test 6"],["Recent Actual Test 6","Test 1"],["Recent Actual Test 6","Test 2"],["Recent Actual Test 6","Test 3"],["Recent Actual Test 6","Test 4"],["Recent Actual Test 6","Test 5"],["Recent Actual Test 6","Test 6"],["Official Cambridge Guide to IELTS","Test 1"],["Official Cambridge Guide to IELTS","Test 2"],["Official Cambridge Guide to IELTS","Test 3"],["Official Cambridge Guide to IELTS","Test 4"],["Official Cambridge Guide to IELTS","Test 5"],["Official Cambridge Guide to IELTS","Test 6"],["Official Cambridge Guide to IELTS","Test 7"],["Official Cambridge Guide to IELTS","Test 8"],["Road to IELTS","Test 5"],["Road to IELTS","Test 6"]];function actName(n){var a=ACT[n-201];return a?a[0]+' · '+a[1]:'Listening Test'}window.actName=actName;
window.ratInfo=function(n){return n===101?[6,5]:n===102?[6,6]:n<=132?[1+Math.floor((n-103)/6),1+(n-103)%6]:[6,n-132]};
window.ratName=function(n){var i=ratInfo(n);return 'IELTS Recent Actual Test '+i[0]+' Academic Listening Test '+i[1]};
window.LPARTS={"401":["Rental Property Application Form","The Pre-school Family Centre","Foot Injuries in Sports","Different Types of Supermarket Layout"],"402":["Music Alive Agency","Fishing Competition Briefing","End-of-Year Art Exhibition","The Mangrove Regeneration Project"],"403":["Tour Booking Enquiry","Community Centre Tour","Assignment Feedback","Bird Research in Australia"],"404":["Apartments in Arillas","British Ski Resort History","Nursing Course Feedback","Dinner Affects the Environment"],"405":["Winsham Farm Education Centre","Vacation Jobs Survey","Geology Study Syndicates","Health on the Night Shift"],"406":["Wildlife Conservation Society","Moving Office","The Artist Samuel Prout","Water Purification Device"],"407":["Theatre Booking","Singing in a Choir","Tourism Research","Working as a Patent Attorney"],"408":["Manor Farm Job Application","New Sports Centre Facilities","The Value Survey on House Prices","Drama Activities in the Classroom"],"409":["Student Accommodation","Museum Audio Guide","Pacific Tapa Cloth","Learner Persistence Research"],"410":["Winsham Farm Education Centre","Vacation Jobs Survey","Geology Study Syndicates","Health on the Night Shift"],"411":["Theatre Booking","Singing in a Choir","Tourism Research","Working as a Patent Attorney"],"412":["Party Reservation","Vacuum Cleaner Museum","Health Visitors in the Community","The Sense of Smell"],"413":["Film Club Membership","Extrahands Volunteer Organisation","Song-Writing Course Report","Office Design"],"414":["Father's 80th Birthday Party","The Game of Curling","Searching for Leonardo's Lost Mural","Defining Sustainability"],"415":["Holiday on Jackson Island","Arts Centre Tour","Geography Lesson Planning","Biomass Fuel"],"416":["Homecare Cleaning Agency","Museum Tour","Business Analysis Methods","Graduate Employment Survey"],"417":["Rooms to Hire for Parties","Colleen Nature Reserve Map","Willows Company Meeting","Photic Sneezing"],"418":["School Art Competition","Island Day Walks","Music Students' Survey Results","Gastropods: Snails and Slugs"],"419":["Rented Accommodation Request","Fire Warden Information","Types of Pigeon","The Lontar Palm"],"420":["Holiday Rental Cottage","Race Day Volunteer Briefing","Farmers' Attitudes to Technology","Aboriginal Textile Design"],"421":["Post Office Package Delivery","Montana Resort Hotel","Oral History Project","Plant Behaviour"],"422":["Getting a Job with an Airline","Hospitality Industry Scholarships","Education House Building","Textiles with Business Studies"],"423":["Second-hand Cars","Middletown Urban Farming Scheme","Walking and Creativity","Gamification"],"424":["Oz Housesitters Registration","Becoming a Millionaire","Primary School Science Experiments","Office Design"],"425":["Sailing Courses","Stanley Island Visitor Advice","Absence from Work Research","Transhumance"],"426":["Bakewell Travel Booking Request","Annual Running Competition","Choosing Selective Courses","Boar and Red Deer"],"427":["Swimming Lessons","University Campus Directions","Internship Options","Economics and Trust"],"428":["Volunteer Work Application","Strawberry Farm Employees","Water Pumps Dissertation","Salt Marshes in the USA"],"429":["Eco-farm Tour","Muna Island Visitor Guide","Music and Consumer Behaviour","Life on the International Space Station"],"430":["Hot Air Balloon Trip Enquiries","Rivermead School Facilities","Online Courses Debate","Technology and Education"],"431":["Morgan Recruitment Request","Barton House Museum Tour","Student Mentoring Benefits","Introduction to Taxation"],"432":["Residential Workshop Booking","Fruit Farm Accommodation","Stone Point Volcanic Site","Jatropha: A New Biofuel"],"433":["Get Away Tours","Primary School Sports Volunteers","Plastic Buildings in Architecture","Calotype Photography in Britain and France"],"434":["Residence Survey","Colleen Nature Reserve Map","Archaeological Excavation Experience","Crocodile Study"],"435":["Clarence House Wedding","Farmers and Growers Market","Group Project Write-Up","Impact of Cars in Australia"],"436":["Holiday Resort Job","Sponsored Fitness Walk","Energy Consumption Assignment","Public Monument Assignment"],"437":["Superior Home Appliances Complaint","Connections Guest Scheme","Climate Change and Allergies","Saffron"],"438":["London Relocation Services","Holly's Supermarket Job","Picture Books in Early Education","James Bay Field Trip"],"439":["Winsham Farm Education Centre","Vacation Jobs Survey","Study Syndicates in Geology","The African Clawed Frog"],"440":["Home Building Work","Hiking Trail Access","Packaging Environment Project","Science in the Future"],"441":["Student Travel Agency Enquiry","Bibliostack Bookshop","Just-in-Time Supply System","Teaching Students with Dyscalculia"],"442":["Sports Centre Job Application","Becoming a Millionaire","Choosing a Performance Arts Course","Sea Lion Tracking Study"],"443":["Beach Heads Travel","City Cycle Scheme","Renewable Energy Products","Absence from Work"],"444":["AA Property Rentals","Cleaning Up After Storms","Possible Course Change","Perfume Ornaments"],"445":["Arizona Travel Advice","Bookshop Tour for New Staff","Essay Writing Feedback","Inventing a Universal Language"],"446":["Shipping of Personal Belongings","Cooking School Programmes","Building Bricks from Waste","The Archaeological Site of Trimera"],"447":["Travel Agency Quotation","Reynolds Electrical History","Art Student Portfolios","Hospital Gardens"],"448":["Problems with Flat","Brisbane Festival Events","Notes on Presentation and Feedback","Research in Child Psychology"],"449":["Sharing a House","Springdown Junior School","Forensic Linguistics Project","Dormancy in Living Organisms"],"450":["Winsham Farm Residential Centre","Vacation Jobs Survey","Voice Coaching Workshop","Food Safety Standards"],"451":["Weekend Guitar Course Booking","Denford Festival","Action Research Course","Effects of the Digital World"],"452":["Becoming a Tea Taster","Pioneer Historical Village","Disposing of Household Waste","Whale Shark Conservation Field Trip"],"453":["Car Servicing","Future of the Library","Samuel Prout Art Presentation","Chocozine Case Study"],"454":["Renfrew Activity Centre","Beach Clean-Up Day","Research Method: Interviews","The Red Sea Urchin"],"455":["Beechen Festival","Walking Holiday","Peer Assessment","Bislama Language of Vanuatu"],"456":["Riverdale Pre-school","Part-Time Jobs for Students","Public Services Research","Driverless Vehicle Project"],"457":["Gym Membership Form","Spring Festival","Techniques of Writing Module","Seed Banks"],"458":["Renting a House","Fun City Theme Park","Job Applications and Rejection","Organic Farming"],"459":["Washing Machine Warranty","UK Driving Licence Applications","Hotel Internship Essay","The Early History of Salt"],"460":["Sports Photography Course","Heritage Clothes Exhibition","Effect of Music on Eating","Cube Houses"],"461":["Damaged Fridge Report","Tourist Attractions in Scotland","SUV Marketing Presentation","Research Findings on Learner Persistence"],"462":["Doctor Consultation","Activities on Oceanic Islands","Collaborative Food Research","Study of Fossil Park"],"463":["Travel Insurance","Eyesaver Charity","Physics Study Options","Leatherback Turtles"],"464":["International Club Events","Railway Station Facilities","Geography Assessment Rules","Australian Crocodile Research"],"465":["Hotel Renovation Project","Melbourne Zoo in November","Maori Carvings","Living in Suburbs"],"466":["Phoning a Doctor","Campus Orientation Tour","Field Trip Report Draft","Surtsey Island Formation"],"467":["Newspaper Photo Reprint Request","Hospitality Industry Training","Battery-Powered Motorbikes","Development of the Telescope"],"468":["Temporary Patient Record Form","Gisborne Region of New Zealand","Sports Utility Vehicles","Influence of Children on Adult Diet"],"469":["Wildlife Conservation Society","Spring Festival","Archaeology Course","Effects of the Digital World"],"470":["Accommodation Request","Fire Warden Procedures","Types of Pigeon","The Lontar Palm"],"471":["Newspaper Photo Reprint Request","Hospitality Industry Training","Battery-Powered Motorbikes","Development of the Telescope"],"472":["Choosing a Campsite","Starting Your Own Business","New Zealand Dolphins","Recycling Tyres in Australia"],"473":["London Relocation Services","Moving to a New Office","Design Development Presentation","Graphical Symbol Research"],"474":["Sailing Courses","Retail Recruitment Fair","Student Debates","Crisis Communication Theory"],"475":["Coxhead Motorhome Hire","The Citadel Theatre Events","Multinational Companies Assignment","Soundscapes"],"476":["Campsite Reservation Form","Talk to New Hotel Staff","Ife Sculptures Presentation","Urban Living and the Environment"],"477":["Planning a Party","Horse Riding for Disabled People","Geography Lesson Plan","Antikythera Mechanism"],"478":["Library Services","Family Camp Information","Music Students Survey","Ethics in Engineering"],"479":["Places to Visit with Children","School Fair Volunteers","Environmental Science Modules","The Music of Salvatore Sciarrino"],"480":["Homecare Cleaning Agency","Textile Museum Visit","PEST Analysis Methods","Employment Survey on Graduates"],"481":["Horseback Riding Trip","UK Summer Sports Camp","Oral History Project","Improving Local Hospital Services"],"482":["Poppy Reserve","Making an Iron Age Roundhouse","Changing Nature of Jobs","Health on the Night Shift"],"483":["Kiwi Air Customer Complaint Form","Linwood Apartment Complex","Bicycle History Presentation","The Patagon People of South America"],"484":["Call Record Card","Three-Day Outdoor Education Trip","Stone Point Volcanic Cones","Berbers and Rural Development"],"101":["Project Planning Notes","Building Repair Schedule","Textbook Review Table","Rural Exodus Causes"],"102":["Flatmate Comparison","Emergency First Aid","University Waste Research","Carbon Dioxide Removal"],"103":["Moving Company Service Report","Annual Wullaballoo Conference","General Course Details","Choosing Flooring Materials"],"104":["Holiday Booking Notes","Volunteer Work Application","Yucatan Environmental Damage","Bees and Pollination"],"105":["Product Incident Report","Campus Directions","Product Sales Report","History of the Bicycle"],"106":["Environmental Recycling Scheme","CV and Interview Skills Seminar","Choosing Further Study","University Wireless Broadband"],"107":["Apartment Rental Options","Waste Sorting and Disposal","Research Essay Topic","Population and Water Scarcity"],"108":["House Service Information","Airport Services Overview","Library Layout Guide","Crocodile Distribution in Africa"],"109":["Tourism Survey","Melbourne Attractions Map","Research Proposal Feedback","Advertising Effect"],"110":["Phone Interview","Nottingham Campus Crime","English Assignment Requirements","Giving a Speech"],"111":["Registration Form","Business School Project","Hotel Guest Questionnaire","Pleasanton Town Market"],"112":["Plan for Sharing Accommodation","Australia Internship Programme","Group Presentation Assignment","The Gherkin Building"],"113":["Home Insurance Quotation Form","Swimming Pool Design","Research Paper Layout","Overview of Amber Research"],"114":["Hotel Facilities","Durham County Car Show","Choosing University Courses","Role of Sleep"],"115":["Notes on Island Hotel","Online Second-hand Marketplace","Reflective Journal Feedback","Chimpanzee Behaviours"],"116":["Birmingham Exhibition","Healthy Hearing Medical Clinic","University Course Opinions","History of Football Rules"],"117":["City Centre Driving School","Mount Rushmore Carving","Tourism Study Advice","TCP Technologies Grading"],"118":["Job Enquiry","Host Family Language Exchange","Research Methods Focus Groups","Ancient Graphic Symbols"],"119":["Complaint to the Airport","Customer Attitudes to Services","Major Problems of a Company","Climate and Architecture"],"120":["House Rental","Zoo Improvements","Environmental Course Effectiveness","Roberts Company Cameras"],"121":["Brochure Revision Notes","Rainforest National Park","Nursing Program Review","Penguins in Africa"],"122":["Drama Class Information","Skiing Competition Entry","Observational Method","Arguments for and against Urban Migration"],"123":["Hotel Reservation","Town Health and Champions","Energy-saving Innovations","Fish Farming"],"124":["Car Rental Inquiry","Harvesting and Processing Cocoa Beans","Moa and Modern Birds","History of Time-measurement"],"125":["Part-time Job Vacancies","Curling Game Rules","Wind Farm in Australia","Tea Tree Oil History"],"126":["North Residency Questionnaire","Mining Area Visitor Rules","Whale Survey","Transatlantic Steam Mail"],"127":["Destination: Vancouver","Village Tour Arrangements","Pacific Tapa Cloth","Monarch Butterflies"],"128":["Transport from Bayswater","Energy-saving Light Bulbs","Field Assessment Requirements","Birds in New Zealand"],"129":["Incident Report","Treloar Valley Ferry","Designing Crosswords with IT","Time Perspectives"],"130":["Disposing of Possessions","Counselling Service Appointments","Laboratory Experiment Partners","Expertise in Creative Writing"],"131":["Fruit Picking Application","Grace's Creek Activity Camp","Writing a Dissertation","Chain Stores in the UK"],"132":["Temporary Patient Record","Pine Garden Planting Tour","The Secret Garden Novel","Workforce Survey Study"],"133":["School Excursion","Regional Day Tours","University Orientation Program","Public Parks Behaviour"],"134":["Sensible Eating Plan","Stanfield Childcare Centre","Foundation for Essay Writing","Geocentrism and Heliocentrism"],"135":["Client Details","Fitness Centre Membership","Candidate Selection","Formation of Caves"],"136":["Survey Form","Language Centre Library","Note-taking Strategies","Neutrinos Particle Research"],"1":["Film Club Membership","Temporary Staff Recruitment","Ife Sculpture Presentation","Chemical Fumigants and Conservation"],"2":["Toronto Apartment Inspection","Barton House Museum Tour","Archaeology Course Consultation","Hospital Patient Survey"],"3":["Relocation to Brisbane","Bibliostack Bookshop Layout","Building Bricks from Waste","African Clawed Frog"],"4":["Beechen Festival","Community Centre Plan","Child Learning Research","Australian Crocodiles"],"5":["Family Birthday Party","Connections Host Scheme","Chumbe Reserve Science Programme","Reintroducing Beavers to Britain"],"6":["Building Work at Sally's House","Cooking School Tours","Class Debate Planning","Bird Surveying Techniques"],"7":["Campsite Selection","Earn and Learn Programme","Dissertation on Water Pumps","British Music History"],"8":["Motorhome Rental Inquiry","Eyesaver Charity Introduction","New Zealand Dolphins","Prehistoric Cave Art Symbols"],"9":["Film Club Membership","Fire Warden Information Meeting","Human-Elephant Conflict","Children's Humour Research"],"10":["Bicycling Holidays","Fitchton Railway Station","Science Teaching Placements","Chimpanzee Behaviour"],"11":["Holiday Apartments in Greece","Musician and Guitar Maker","Foot Injuries in Sport","Otago Gold Rush"],"12":["Sandy Shores Holiday Jobs","Gym Facilities Tour","Geography Teaching Practice","James Bay Road Field Trip"],"13":["Horseback Riding Trip","Supermarket Staff Induction","Energy Consumption Assignment","History of Bags and Purses"],"14":["House Rental Inquiry","House Purchase Options","Internship Options","History of Paint"],"15":["Home Insurance Claim","Home Improvement Store Tour","Business Founder Survey","Two Centuries of the Bike"],"16":["Cabin Crew Attendant Job","Student Accommodation Options","Biogas Plant Lesson Plans","American Salt Marshes"],"17":["Plane Tickets to Dubai","Afternoon Tea at the Emperor Hotel","Forensic Linguistics Project","Canadian Maple Syrup"],"18":["Fridge Fault Complaint","Race Day Volunteers","Plastic as Building Material","Early History of Salt"],"19":["Foxton Bay Holiday Resort","Charity Art Sale","Climate Change and Allergies","Research on Laughter"],"20":["Hengrave International Weekend","Clifton Bird Park Volunteers","Education House Design","Natural Rubber Production"],"21":["Holiday on Jackson Island","Jackson Island Attractions","Eyewitness Evidence in Trials","Oxytocin and Trust"],"22":["Hot Air Balloon Trip","UK Driving Licence Application","Farmers' Attitudes to Agriculture","Transhumance"],"23":["Trip to Arizona","Family Walking Scheme","Community Centre Project","Formation of Caves"],"24":["Car Club Scheme","Skiing Resort Introduction","Climate Change and Allergies","Aboriginal Textile Design"],"25":["Computer Repair Service","Event Accommodation Guide","Naming Practices Presentation","Evolution of School Building Design"],"26":["Volunteer Centre Enquiry","School Sports Volunteers","Naming Practices Presentation","Courtroom Layout and Trials"],"27":["Po Shan Island Accommodation","Family Camp Orientation","Farming and Environmental Change","Concept of Sustainability"]};/* part names per Listening test: LPARTS[n]=[Part1..Part4] */
window.LDATES={"401":"Oct 2026","402":"Oct 2026","403":"Jun 2026","404":"Jun 2026","405":"Jun 2026","406":"Jun 2026","407":"Aug 2026","408":"May 2026","409":"May 2026","410":"May 2026","411":"Aug 2026","412":"Oct 2026","413":"Oct 2026","414":"Oct 2026","415":"Sep 2026","416":"Oct 2026","417":"Oct 2026","418":"Oct 2026","419":"Oct 2026","420":"Sep 2026","421":"Jul 2026","422":"Oct 2026","423":"May 2026","424":"Aug 2026","425":"Feb 2026","426":"Mar 2026","427":"Oct 2026","428":"Oct 2025","429":"Jun 2026","430":"Sep 2026","431":"Oct 2026","432":"Jul 2026","433":"Sep 2026","434":"Oct 2026","435":"Apr 2026","436":"Oct 2026","437":"Sep 2026","438":"Jul 2026","439":"Jul 2026","440":"Oct 2026","441":"Oct 2026","442":"Aug 2026","443":"Jul 2026","444":"Jul 2026","445":"Aug 2026","446":"Oct 2026","447":"May 2026","448":"May 2026","449":"Sep 2026","450":"Jul 2026","451":"Jul 2026","452":"Jul 2026","453":"Jul 2026","454":"Jul 2026","455":"Oct 2026","456":"Jul 2026","457":"Oct 2026","458":"Jun 2026","459":"Apr 2026","460":"Jun 2026","461":"Jun 2026","462":"Jun 2026","463":"Oct 2026","464":"Oct 2026","465":"Jul 2026","466":"Jun 2026","467":"Jun 2026","468":"May 2026","469":"May 2026","470":"Oct 2026","471":"Oct 2026","472":"Oct 2026","473":"Jul 2026","474":"Jul 2026","475":"Jul 2026","476":"Jul 2026","477":"May 2026","478":"Jul 2026","479":"Jun 2026","480":"Dec 2025","481":"Oct 2026","482":"Oct 2026","483":"Oct 2026","484":"Oct 2026"};/* approximate month a Recent Exam Test appeared (matched by part topics with ieltsactualtests.com; unmatched inherit neighbour) */
window.VOLS=[[1,2],[1,4],[1,6],[2,4],[2,7],[2,8],[2,10],[3,1],[3,4],[3,5],[3,8],[3,9],[3,10],[4,1],[4,2],[4,3],[4,4],[4,5],[4,6],[4,7],[4,8],[4,9],[4,10],[5,2],[5,3],[5,4],[5,5],[5,6],[5,8],[5,9],[5,10],[6,2],[6,3],[6,6],[7,1],[7,2],[7,4],[7,6],[7,8],[7,10],[8,1],[8,2],[8,3],[8,4],[8,5],[8,6],[8,7],[8,8],[9,1],[9,3],[9,4],[9,5],[9,7],[9,9],[1,1],[1,3],[1,5],[1,7],[1,8],[1,9],[1,10],[2,1],[2,2],[2,3],[2,5],[2,6],[2,9],[3,2],[3,3],[3,6],[3,7],[5,1],[5,7],[6,1],[6,4],[6,5],[7,3],[7,5],[7,7],[7,9],[7,11],[9,2],[9,6],[9,8]];window.VOL_NS=(function(){var a=[];for(var n=401;n<=484;n++)a.push(n);return a})();window.volName=function(n){var v=VOLS[n-401]||[0,0];return 'Recent Exam Test '+(n-400)};/* VOLS[n-401]=[IELTS Vol, Academic Listening Test] = original source name of each test */
window.RAT_NS=(function(){var a=[];for(var n=103;n<=136;n++)a.push(n);a.push(101,102);return a})();
function lisState(n){return lisStateK(n,'lis:')}
function lisStateK(n,pre){
 var C=window.IMCfg||{},key=pre+n,G=window.IMGate||{hidden:function(){return false},isPrimeOnly:function(){return false},locked:function(){return false}};
 var done=hist().some(function(h){return h.mod==='Mock'&&Number(h.mockN)===n}),open=(C.lisOpen||[]).indexOf(key)>=0,po=G.isPrimeOnly(key),pr=(po&&!G.locked(key))||!!(window.IMExtras&&IMExtras.isPrime&&IMExtras.isPrime());
 var ad=!!(G.isAdminOnly&&G.isAdminOnly(key)),al=ad&&G.locked(key);return {hidden:G.hidden(key),open:open,prime:po,done:done,adm:al,ok:!al&&(open||done||pr)}}
var ltab=null;
var LDATE=function(n){return n<=15?'October 2026':n<=20?'September 2026':n<=22?'September 2026':n<=26?'August 2026':'July 2026'};
var LGRAD=[['#0F766E','#2DD4BF'],['#1D4ED8','#60A5FA'],['#7C3AED','#A78BFA'],['#BE185D','#F472B6'],['#C2410C','#FB923C'],['#0369A1','#38BDF8']];
var CCI={Listening:'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M10 12.5v3M12 10.5v7M14 12.5v3"/>',Reading:'<path d="M3 5.5C5.5 4 9 4 12 6c3-2 6.5-2 9-.5V19c-2.5-1.5-6-1.5-9 .5-3-2-6.5-2-9-.5z"/><path d="M12 6v13.5"/>',Writing:'<path d="M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10z"/><path d="M13.5 7.5l3 3"/>'};
function catCards(mod,list){var B='#2563EB',ic='<svg width="18" height="18" viewBox="0 0 24 24" fill="'+B+'22" stroke="'+B+'" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'+CCI[mod]+'</svg>';
 return '<div style="display:flex;flex-direction:column;gap:14px;margin-top:12px">'+list.map(function(c,i){var tot=c.tot,d=c.done||0,pc=tot?Math.round(d*100/tot):0;
  return '<div class="lcat" style="background:var(--cd,#fff);border:1px solid var(--ln,#E2E8F0);border-radius:20px;padding:18px;box-shadow:0 2px 10px rgba(15,23,42,.06)">'+
  '<div style="display:flex;justify-content:space-between;align-items:center"><span style="display:inline-flex;align-items:center;gap:7px;padding:6px 12px;border-radius:12px;background:#EFF6FF;border:1px solid #BFDBFE;color:#1D4ED8;font-weight:800;font-size:14px">'+ic+mod+' Test</span>'+(tot!=null?'<span style="font-size:14px;font-weight:700;opacity:.6">'+tot+' tests</span>':'')+'</div>'+
  '<div style="font-size:20px;font-weight:900;line-height:1.25;margin:14px 0 4px">'+c.t+'</div><div style="font-size:13px;opacity:.65;line-height:1.4">'+c.s+'</div>'+
  (tot!=null?'<div style="display:flex;justify-content:space-between;margin:16px 0 8px;font-size:14px;font-weight:700"><span style="opacity:.6">Progress</span><span>'+pc+'%</span></div><div style="height:9px;border-radius:99px;background:#DBEAFE;overflow:hidden"><div style="height:100%;width:'+pc+'%;background:'+B+';border-radius:99px"></div></div><div style="font-size:12.5px;opacity:.6;margin:6px 0 14px">'+d+' / '+tot+' completed</div>':'<div style="height:16px"></div>')+
  '<button class="lopen" data-i="'+i+'" style="width:100%;padding:14px;border:0;border-radius:12px;background:'+B+';color:#fff;font-size:16px;font-weight:800;cursor:pointer">Open</button></div>'}).join('')+'<div style="text-align:center;font-size:13px;opacity:.65;line-height:1.5;padding:6px 10px 2px">✨ New tests are uploaded here regularly.<br>Check back often for fresh practice material.</div></div>'}
function rReadHome(){
 var s=$('#s-sub'),F=window.FULL_TESTS||[],S=window.SINGLE_TESTS||[],H=hist().filter(function(h){return h.mod==='Reading'&&h.file}),df={},ds={};
 H.forEach(function(h){var m=/full-test-(\d+)\.html/.exec(h.file),n=/(?:^|\/)test-(\d+)\.html/.exec(h.file);if(m)df[m[1]]=1;else if(n)ds[n[1]]=1});
 var L=[{t:'Full Tests',s:'Complete 3-passage Reading tests · 60 minutes',tot:F.length,done:Object.keys(df).length,f:'full'},{t:'Single Tests',s:'Practice one passage at a time · filter by passage and question type',tot:S.length,done:Object.keys(ds).length,f:'single'}];
 s.innerHTML='<div class="in wide">'+head('Reading','Choose a collection')+catCards('Reading',L)+'</div>';wireBack(s);
 $$('.lopen',s).forEach(function(b){b.onclick=function(){rtab=L[+b.dataset.i].f;sub(rReading,2)}});
}
function rWriteCards(){
 var s=$('#s-sub'),H=hist().filter(function(h){return h.mod==='Writing'}),u=function(re){var o={};H.forEach(function(h){if(re.test(h.wid||''))o[h.wid]=1});return Object.keys(o).length};
 var ut=function(){var o={};H.forEach(function(h){var m=/^S_(.+)_[12]_(\d+)$/.exec(h.wid||'');if(m)o[m[1]+'_'+m[2]]=1});return Object.keys(o).length},um=function(){var o={};H.forEach(function(h){var m=/^[12]_M(\d+)$/.exec(h.wid||'');if(m)o[m[1]]=1});return Object.keys(o).length};
 var L=[{t:'2026 Recent Writing Test',s:'Real exam Part 1 + Part 2, date by date (December first)',tot:310,done:ut(),fn:rR26List},{t:'Recent Exam Writing',s:'100 real exam questions with model answers and vocabulary',tot:100,done:u(/^R_/),fn:rRecentList},{t:'Mock Test Writing',s:'Task 1 + Task 2 of each Full Mock · unlocks after you finish that mock',tot:(window.MOCKS||[]).length||27,done:um(),fn:rMockWriting},{t:'Practice Writing',s:'Cambridge Task 1 and Task 2 questions with AI feedback',tot:96,done:u(/^[12]_\d+$/),fn:rWritingHome}];
 s.innerHTML='<div class="in wide">'+head('Writing','Choose a collection')+catCards('Writing',L)+'</div>';wireBack(s);
 $$('.lopen',s).forEach(function(b){b.onclick=function(){sub(L[+b.dataset.i].fn,2)}});
}
function rListHome(){
 var s=$('#s-sub'),done={};
 hist().forEach(function(h){if(h.mod==='Listening'&&h.file){var m=/^listening\/test-(\d+)\.html/.exec(h.file),m2=/active\/test-(\d+)\.html/.exec(h.file);if(m)done[+m[1]]=1;if(m2)done[200+ +m2[1]]=1}});
 function cnt(arr){return arr.filter(function(n){return done[n]}).length}
 var R=function(a,b){var o=[];for(var i=a;i<=b;i++)o.push(i);return o};
 var C=[['new','Practice Listening Test','110 tests · Cambridge, Collins, Barron\'s, Recent Actual and more',R(201,310),'#2563EB','#7C3AED','🔥'],['vol','Recent Exam Tests','84 tests · every part has its own audio',VOL_NS,'#7C3AED','#A78BFA','🎓'],['actual','IELTS Recent Actual Tests Academic','Actual-test style · every part has its own audio',RAT_NS,'#C2410C','#F59E0B','📘'],['mock','Mock Test Listening','Listening tests 1–27 · used to build Full Mock Tests',R(1,27),'#0F766E','#14B8A6','🏆']];
 s.innerHTML='<div class="in wide">'+head('Listening','Choose a collection')+'<div style="display:flex;flex-direction:column;gap:14px;margin-top:12px">'+C.map(function(c){var tot=c[3].length,d=cnt(c[3]),pc=tot?Math.round(d*100/tot):0;
  var B='#2563EB',ic='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="'+B+'" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5" fill="'+B+'22"/><rect x="17" y="14" width="4" height="6" rx="1.5" fill="'+B+'22"/><path d="M10 12.5v3M12 10.5v7M14 12.5v3"/></svg>';
  return '<div class="lcat" style="background:var(--cd,#fff);border:1px solid var(--ln,#E2E8F0);border-radius:20px;padding:18px;box-shadow:0 2px 10px rgba(15,23,42,.06)">'+
  '<div style="display:flex;justify-content:space-between;align-items:center"><span style="display:inline-flex;align-items:center;gap:7px;padding:6px 12px;border-radius:12px;background:#EFF6FF;border:1px solid #BFDBFE;color:#1D4ED8;font-weight:800;font-size:14px">'+ic+'Listening Test</span><span style="font-size:14px;font-weight:700;opacity:.6">'+tot+' tests</span></div>'+
  '<div style="font-size:20px;font-weight:900;line-height:1.25;margin:14px 0 4px">'+c[1]+'</div><div style="font-size:13px;opacity:.65;line-height:1.4">'+c[2]+'</div>'+
  '<div style="display:flex;justify-content:space-between;margin:16px 0 8px;font-size:14px;font-weight:700"><span style="opacity:.6">Progress</span><span>'+pc+'%</span></div>'+
  '<div style="height:9px;border-radius:99px;background:#DBEAFE;overflow:hidden"><div style="height:100%;width:'+pc+'%;background:'+B+';border-radius:99px"></div></div>'+
  '<div style="font-size:12.5px;opacity:.6;margin:6px 0 14px">'+d+' / '+tot+' completed</div>'+
  '<button class="lopen" data-t="'+c[0]+'" style="width:100%;padding:14px;border:0;border-radius:12px;background:'+B+';color:#fff;font-size:16px;font-weight:800;cursor:pointer">Open</button></div>'}).join('')+'<div style="text-align:center;font-size:13px;opacity:.65;line-height:1.5;padding:6px 10px 2px">✨ New tests are uploaded here regularly.<br>Check back often for fresh practice material.</div></div></div>';wireBack(s);
 $$('.lopen',s).forEach(function(r){r.onclick=function(){ltab=r.dataset.t;sub(rListening,2)}});
}
function R2(a,b){var o=[];for(var i=a;i<=b;i++)o.push(i);return o}
function rListening(){
 if(!ltab)return rListHome();
 var s=$('#s-sub'),H=hist().filter(function(h){return h.mod==='Listening'&&h.file});
 function best(f){var b=H.filter(function(h){return h.file===f&&h.band}).map(function(h){return h.band});return b.length?Math.max.apply(0,b):null}
 var mk=ltab==='mock',ac=ltab==='actual',vl=ltab==='vol',lo=1,hi=27,cards=[],cnt=0,NS=[];if(vl)NS=VOL_NS.slice().sort(function(a,b){var f=function(d){var m=d.split(' ');return +m[1]*12+['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'].indexOf(m[0])};return f(LDATES[b])-f(LDATES[a])||a-b});else if(ac)NS=RAT_NS.slice();else if(!mk)NS=R2(201,310);else if(mk)for(var q=1;q<=27;q++)NS.push(q);
 var lmo='';NS.forEach(function(n){(function(n){var st=lisState(n);if(st.hidden)return;cnt++;if(vl&&LDATES[n]!==lmo){lmo=LDATES[n];var _mm=lmo.split(' ');cards.push('<div class="lmh" style="grid-column:1/-1;font-weight:800;font-size:15px;margin:10px 4px 0">'+({Jan:'January',Feb:'February',Mar:'March',Apr:'April',May:'May',Jun:'June',Jul:'July',Aug:'August',Sep:'September',Oct:'October',Nov:'November',Dec:'December'}[_mm[0]])+' '+_mm[1]+'</div>')}var f=(n>200&&n<=310)?'listening/active/test-'+String(n-200).padStart(3,'0')+'.html':'listening/test-'+String(n).padStart(2,'0')+'.html',bb=best(f),g=LGRAD[n%6],nn=String(n).padStart(2,'0');
  var bd=st.ok?(st.open?'FREE':st.done?'UNLOCKED':'⭐ PRIME · Unlocked'):(st.adm?'🛡️ ADMIN PERMISSION':st.prime?'🔒 PRIME':'🔒 LOCKED');
  var note=st.ok?'':'<div class="rtt" style="color:#B45309">'+(st.adm?'Admin permission needed':st.prime?(n>27?'Prime only':'Prime only · or finish Mock Test '+n):(n>200?'Locked · opens when admin unlocks':n>15?'Locked for now':'Finish Mock Test '+n+' to unlock'))+'</div>';
  cards.push('<div class="rcard'+(st.ok?'':' lk')+'" data-f="'+f+'" data-n="'+n+'" style="'+(st.ok?'':'opacity:.8')+'"><div class="rimg" style="background-image:url(listening/cards/'+(n>400?'vol-'+n:n>200?'none':n>100?'actual-'+n:'test-'+nn)+'.jpg),linear-gradient(135deg,'+g[0]+','+g[1]+')"><span class="rbd" style="left:auto;bottom:auto;right:8px;top:8px;'+(st.ok?'':'background:#64748B')+'">'+bd+'</span>'+(bb?'<span class="rbb" style="top:auto;bottom:8px">Band '+bb.toFixed(1)+'</span>':'')+'</div><div class="rbody"><h3>'+(n>400?volName(n):n>200?actName(n):n>100?ratName(n):'Listening Test '+nn)+'</h3>'+(LPARTS[n]?'<div class="lpn" style="font-size:11.5px;line-height:1.45;opacity:.72;margin:2px 0 4px">'+LPARTS[n].map(function(x,i){return 'P'+(i+1)+' '+esc(x)}).join(' · ')+'</div>':'')+'<span class="rhot" style="'+(mk?'':'background:linear-gradient(135deg,#2563EB,#7C3AED)')+'">'+(mk?'🏆 MOCK TEST '+n:vl?'🎓 RECENT EXAM TEST':ac?'📘 RECENT ACTUAL TEST':'🔥 PRACTICE TEST '+(n-200))+'</span><div class="rtm">🎧 Listening · 4 Parts · 40 Qs<br>⏱ 30 min · '+(n>400?'📅 '+(LDATES[n]||'')+' · 4 audio parts':n>200?'🎧 4 audio parts':n>100?'🎧 4 audio files':'📅 '+LDATE(n))+'</div>'+note+'<button class="btn f'+(st.ok?'':' pmb')+'" type="button">'+(st.ok?(PROG.has(f)?'▶ Continue →':st.open||st.done?'🔓 Start Test →':'⭐ Start Test →'):(st.adm?'🛡️ Admin permission':st.prime?'🔒 Prime only':'🔒 Locked'))+'</button></div></div>')})(n)})
 var body=cnt?'<div class="rgrid">'+cards.join('')+'</div>':'<div class="empty"><b>'+(ltab==="new"?'No Practice Listening tests are available right now.':'No Listening tests are available right now.')+'</b></div>';
 var nm=hi-lo+1;
 s.innerHTML='<div class="in wide">'+head('Listening',ltab==='mock'?'Mock Test Listening':vl?'Recent Exam Tests':ac?'Recent Actual Tests':'Practice Listening Test')+'<div class="note" style="margin:8px 4px 0;font-size:13px;opacity:.75">'+(vl?'Recent Exam Tests. Each part has its own audio.':mk?'Tests 1–27 belong to Full Mock Tests 1–27 (Test N unlocks after Full Mock Test N).':ac?'IELTS Recent Actual Tests (Academic). Each part has its own audio.':'Practice Listening Tests: 110 tests from Cambridge IELTS 15–21, Collins, Barron\'s, Practice Tests Plus, Recent Actual Tests and more. Open the ones your admin has unlocked.')+'</div>'+'<div class="rtb"><div class="rsb"><span>🔍</span><input id="lq" type="search" placeholder="Search test or part name..." autocomplete="off"></div><div class="rmeta" id="lmeta"></div></div>'+body+'</div>';wireBack(s);(function(){var inp=$('#lq',s),mt=$('#lmeta',s);if(!inp)return;function ap(){var q=inp.value.trim().toLowerCase(),k=0,all=$$('.rcard[data-n]',s);all.forEach(function(r){var n=+r.dataset.n,h=((r.querySelector('h3')||{}).textContent||'')+' '+(window.LPARTS[n]||[]).join(' ');var ok=!q||h.toLowerCase().indexOf(q)>=0;r.style.display=ok?'':'none';if(ok)k++});$$('.lmh',s).forEach(function(h){h.style.display=q?'none':''});if(mt)mt.textContent=q?(k+' of '+all.length+' tests'):''}inp.oninput=ap})();
  $$('.rcard[data-f]',s).forEach(function(r){var _b=$('.btn',r);if(!_b)return;_b.onclick=function(){var n=+r.dataset.n,st=lisState(n);
  if(!st.ok){if(st.adm){IMGate.deny('lis:'+n);return}if(st.prime&&window.IMExtras){toast('Prime users can open this test, or finish Mock Test '+n);IMExtras.prime();return}if(n>27){toast('This test is locked for now');return}toast('Finish Full Mock Test '+n+' to unlock this test');openMocks();return}
  var pe=PROG.has(r.dataset.f);if(pe){openResume(pe);return}
  openTest(r.dataset.f,n>400?volName(n):n>200?actName(n):n>100?ratName(n):'Listening Test '+n)}});
}

/* ---------- Gemini ---------- */
var _cand=null;
function sleep(ms){return new Promise(function(r){setTimeout(r,ms)})}
function friendly(e){var m=String(e&&e.message||e);if(/high demand|overload|UNAVAILABLE|503|busy/i.test(m))return 'The Gemini server is busy right now (temporary). Try again in 1–2 minutes.';if(/API key|invalid|PERMISSION|403|401/i.test(m))return 'API key is invalid or not permitted: '+m.slice(0,120);if(/quota|429|RESOURCE/i.test(m))return 'Usage limit reached (quota). Try again in a while.';if(/Failed to fetch|NetworkError|Load failed/i.test(m))return 'Check your internet connection';return m.slice(0,200)}
function candidates(k){
 if(_cand)return Promise.resolve(_cand);
 return IMAI.fetch('models?pageSize=200',{}).then(function(r){return r.json().then(function(j){
  if(r.status===400||r.status===401||r.status===403){var e=new Error((j.error&&j.error.message)||('HTTP '+r.status));e.fatal=true;throw e}
  var c=(j.models||[]).filter(function(m){return (m.supportedGenerationMethods||[]).indexOf('generateContent')>=0&&/gemini-[\d.]+-flash/.test(m.name)&&!/image|tts|live|audio|embed|robot|computer|thinking|exp|vision/.test(m.name)}).map(function(m){return {n:m.name.replace('models/',''),v:parseFloat((m.name.match(/gemini-([\d.]+)/)||[0,0])[1]),lite:/lite/.test(m.name)?1:0,pre:/preview/.test(m.name)?1:0}});
  c.sort(function(x,y){return (y.v-x.v)||(y.lite-x.lite)||(x.pre-y.pre)});
  var lite=c.filter(function(x){return x.lite})[0],top=c[0],first=(lite&&top&&lite.v>=top.v-0.5)?lite:top,out=[];
  if(first)out.push(first.n);c.forEach(function(x){if(out.indexOf(x.n)<0)out.push(x.n)});
  if(!out.length)out=[MODEL_DEF];_cand=out.slice(0,5);return _cand})}).catch(function(e){if(e.fatal)throw e;_cand=[MODEL_DEF,'gemini-2.5-flash'];return _cand});
}
function gem(prompt,img){
 /* auto-retry: a temporary AI problem is retried quietly (other keys/models are tried by the server too) so the user never has to press the button again */
 var n=0;function go(){return gem1(prompt,img).catch(function(e){var m=String(e&&e.message||e);
  if(n<2&&!/log in|Log in|API key|invalid|not permitted|switched off|daily AI usage|First add/i.test(m)){n++;return sleep(n*2500).then(go)}throw e})}
 return go()}
function gem1(prompt,img){
 var k=getKey();if(!IMAI.on()&&!k)return Promise.reject(new Error('First add your Gemini API key in Settings.'));
 return candidates(k).catch(function(e){throw new Error(friendly(e))}).then(function(list){
  var pm=LS.get('model','');if(pm&&list.indexOf(pm)<0)list=[pm].concat(list);
  var parts=img?[{inline_data:{mime_type:img.mimeType,data:img.data}},{text:prompt}]:[{text:prompt}],last=null;
  function getT(j){return ((j.candidates&&j.candidates[0]&&j.candidates[0].content&&j.candidates[0].content.parts)||[]).filter(function(p){return !p.thought}).map(function(p){return p.text||''}).join('')}
  function attempt(mi,lvs,li,at){
   if(mi>=list.length)return Promise.reject(new Error(friendly(last||new Error('Unknown problem'))));
   var lv=lvs[li],gc={maxOutputTokens:7000};if(lv)gc.thinkingConfig={thinkingLevel:lv};
   return IMAI.fetch('models/'+list[mi]+':generateContent',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({contents:[{role:'user',parts:parts}],generationConfig:gc})}).then(function(r){return r.json().catch(function(){return {}}).then(function(j){
    if(r.ok){var t=getT(j);if(t)return t;last=new Error('Empty response');return attempt(mi+1,lvs,0,0)}
    var msg=(j.error&&j.error.message)||('HTTP '+r.status);last=new Error(msg);
    if(r.status===400&&/think|level/i.test(msg)&&lv)return attempt(mi,lvs,li+1,0);
    if(r.status===401&&IMAI.on())return Promise.reject(new Error('Log in, then try again.'));if(r.status===401||r.status===403||/API key not valid|API_KEY_INVALID/i.test(msg))return Promise.reject(new Error(friendly(last)));
    if((/high demand|overload|unavailable|try again/i.test(msg)||r.status===503||r.status===429)&&at===0)return sleep(2500).then(function(){return attempt(mi,lvs,li,1)});
    return attempt(mi+1,lvs,0,0)})},function(e){last=e;return attempt(mi+1,lvs,0,0)});
  }
  return attempt(0,['low',null],0,0);
 });
}
function jparse(t){var m=t.match(/\{[\s\S]*\}/);return JSON.parse(m[0])}
function imgData(url){return fetch(url).then(function(r){return r.blob()}).then(function(b){return new Promise(function(res){var f=new FileReader();f.onload=function(){res({mimeType:b.type||'image/png',data:String(f.result).split(',')[1]})};f.readAsDataURL(b)})}).catch(function(){return null})}

/* ---------- Writing ---------- */
var wmode='both',wcat='All',wtimer=null;
function wMerge(w1,w2){var M={};w1.forEach(function(x,i){(M[x.n]=M[x.n]||{n:x.n}).a=x;M[x.n].i1=i});w2.forEach(function(x,i){(M[x.n]=M[x.n]||{n:x.n}).b=x;M[x.n].i2=i});
 return Object.keys(M).map(function(k){return M[k]}).sort(function(p,q){var f=function(s){var m=s.match(/(\d+)\D+(\d+)/);return m?(+m[1])*100+(+m[2]):0};return f(p.n)-f(q.n)})}
function rWritingHome(){
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Writing','')+SKH+'</div>';wireBack(s);
 Promise.all([loadJS('w1'),loadJS('w2')]).then(function(R){
  var M=wMerge(R[0],R[1]).filter(function(m){return !ghide('wt:'+m.n)}),H=hist().filter(function(h){return h.mod==='Writing'});
  var T1=[],T2=[];R[0].forEach(function(x){if(T1.indexOf(x.ty)<0)T1.push(x.ty)});R[1].forEach(function(x){if(T2.indexOf(x.ty)<0)T2.push(x.ty)});
  var cats=['All'].concat(wmode==='1'?T1:wmode==='2'?T2:T1.concat(T2));if(cats.indexOf(wcat)<0)wcat='All';
  var L=M.filter(function(m){if(wmode==='1'&&!m.a||wmode==='2'&&!m.b)return false;if(wcat==='All')return true;return wmode==='1'?m.a.ty===wcat:wmode==='2'?m.b.ty===wcat:((m.a&&m.a.ty===wcat)||(m.b&&m.b.ty===wcat))});
  function band(m){var r=H.filter(function(h){return h.band&&(h.wid==='1_'+m.i1||h.wid==='2_'+m.i2)}).map(function(h){return h.band});return r.length?Math.max.apply(0,r):0}
  s.innerHTML='<div class="in">'+head('Writing',bn(L.length)+' tests')+'<div class="chips wseg">'+[['both','Task 1 + Task 2'],['1','Task 1'],['2','Task 2']].map(function(c){return '<div class="chip'+(wmode===c[0]?' on':'')+'" data-m="'+c[0]+'">'+c[1]+'</div>'}).join('')+'</div><div class="chips wcat">'+cats.map(function(c){return '<div class="chip'+(c===wcat?' on':'')+'" data-c="'+esc(c)+'">'+esc(c)+'</div>'}).join('')+'</div><div class="wgrid">'+L.map(function(m){var bd=band(m),nm=m.n.replace('Cambridge ','Cam ').replace(' Test ',' · Test ');var tg=(wmode!=='2'&&m.a?'T1 '+m.a.ty:'')+(wmode==='both'?' · ':'')+(wmode!=='1'&&m.b?'T2 '+m.b.ty:'');return '<div class="wcd" data-n="'+esc(m.n)+'"><i>✍️</i><div><b>'+esc(nm)+'</b><span>'+esc(tg)+'</span></div>'+(bd?'<em>'+bd.toFixed(1)+'</em>':glock('wt:'+m.n)?'<em class="pm">'+lkt('wt:'+m.n)+'</em>':'')+'</div>'}).join('')+'</div></div>';
  wireBack(s);try{hideFeats()}catch(e){}
  $$('.wseg .chip',s).forEach(function(c){c.onclick=function(){wmode=c.dataset.m;wcat='All';rWritingHome()}});
  $$('.wcat .chip',s).forEach(function(c){c.onclick=function(){wcat=c.dataset.c;rWritingHome()}});
  $$('.wcd',s).forEach(function(c){c.onclick=function(){var n=c.dataset.n;sub(function(){rWritingEdit(n,wmode)},2)}});
 }).catch(function(e){toast(e.message)});
}
function rWritingEdit(name,mode,act){
 if(gl(['wt:'+name]))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Writing','')+SKH+'</div>';wireBack(s);
 Promise.all([loadJS('w1'),loadJS('w2')]).then(function(R){
  var m=(window.__wmk&&window.__wmk.n===name)?window.__wmk:wMerge(R[0],R[1]).filter(function(z){return z.n===name})[0];if(!m)return toast('Test not found');
  var ks=mode==='both'?['1','2'].filter(function(k){return k==='1'?m.a:m.b}):[mode];act=act||ks[0];
  var mins=mode==='both'?60:(mode==='1'?20:40),sec=mins*60,run=false;clearInterval(wtimer);
  s.innerHTML='<div class="in wr"><div class="wtop"><button class="ib" data-back type="button" aria-label="Back" style="width:38px;height:38px">'+BACKSVG+'</button><div class="wtn"><b>'+esc(name)+'</b>'+(ks.length>1?'':'<small>Task '+ks[0]+'</small>')+'</div><button class="btn o" id="wtm" type="button">⏱ '+mins+':00</button></div>'+(ks.length>1?'<div class="wtabs">'+ks.map(function(k){return '<span data-k="'+k+'" class="'+(k===act?'on':'')+'">Task '+k+'</span>'}).join('')+'</div>':'')+'<div id="wbody"></div></div>';
  wireBack(s);
  var tb=$('#wtm',s),cur=null;
  function tick(){sec--;if(!$('#wtm')){clearInterval(wtimer);return}tb.textContent='⏱ '+Math.floor(sec/60)+':'+('0'+sec%60).slice(-2);if(sec<=60)tb.classList.add('red');if(sec<=0){clearInterval(wtimer);toast('Time is up! Submitting…');if(cur)cur.submit(true)}}
  function start(){if(run)return;run=true;tb.classList.add('on');wtimer=setInterval(tick,1000)}
  tb.onclick=start;
  function paint(k){
   var D=k==='1'?m.a:m.b,i=k==='1'?m.i1:m.i2,x=D,min=k==='1'?150:250,dk='wd_'+k+'_'+i;
   $('#wbody',s).innerHTML='<div class="wsplit"><div class="cd sel wq"><div class="note" style="font-size:14px;color:var(--tx)">'+esc(x.q)+'</div>'+(x.img?'<img src="'+x.img+'" alt="chart">':'')+'</div><div class="wed"><textarea class="ed" id="wt" placeholder="Write here…">'+esc(LS.get(dk,''))+'</textarea><div class="note wwc">Words: <b id="wc">0</b> / '+min+'+</div><button class="btn f" id="wgo" type="button">Get AI feedback</button><div id="wfb"></div><div class="note">AI estimate, not an official IELTS score.</div></div></div>';
   var tx=$('#wt',s),wc=function(){var n=(tx.value.trim().match(/\S+/g)||[]).length;$('#wc',s).textContent=n;LS.set(dk,tx.value)};tx.oninput=function(){wc();start();if(tx.value.trim().length>10)PROG.put({id:'w:'+name+':'+k,kind:'w',mod:'Writing',title:'Writing · '+name+(ks.length>1||mode==='both'?' · Task '+k:' · Task '+k),name:name,mode:mode,act:k,wid:k+'_'+i,dk:dk})};wc();
   var go=$('#wgo',s);
   function submit(auto){
    var b=go;if((tx.value.match(/\S+/g)||[]).length<30){if(!auto)toast('Write at least 30 words first');return}
    if(b.disabled)return;b.disabled=true;b.textContent='Analysing…';var t=tx;
   var crit1=k==='1'?'Task Achievement':'Task Response';
   (x.img?imgData(x.img):Promise.resolve(null)).then(function(img){
    return gem('You are a strict IELTS Writing Task '+k+' examiner. Question: "'+x.q+'"'+(img?' (the chart/diagram image is attached)':'')+'. Candidate answer:\n"""\n'+t.value+'\n"""\nReturn ONLY JSON: {"overall":number,"criteria":[{"name":"'+crit1+'","band":number,"note":"..."},{"name":"Coherence & Cohesion","band":number,"note":"..."},{"name":"Lexical Resource","band":number,"note":"..."},{"name":"Grammatical Range & Accuracy","band":number,"note":"..."}],"mistakes":[{"type":"Grammar|Spelling|Vocabulary|Punctuation|Cohesion","wrong":"exact words copied from the candidate answer","correct":"the corrected words","why":"one short Bengali sentence explaining the error"}],"strengths":["short Bengali point"],"weaknesses":["short Bengali point"],"model_answer":"the candidate\'s OWN answer rewritten","model_band":number}. List EVERY mistake in the candidate answer (spelling first, then grammar, vocabulary, punctuation, cohesion; up to 40), each as a SHORT span (the wrong word or smallest wrong phrase, 1-6 words) copied exactly, character for character, from the candidate answer; if the same mistake appears several times list each time. MODEL ANSWER RULES: model_answer must be the candidate\'s own essay improved, NOT a new essay: keep the same ideas, examples, arguments, paragraph order and opening/closing position; fix every grammar, spelling, punctuation and cohesion error; upgrade vocabulary and sentence structures; keep a similar length (add at most a little to reach the minimum words). Its quality must be one step above the candidate: model_band = 7.0 if overall <= 5.5, 7.5 if overall is 6.0, 8.0 if overall >= 6.5 (never below 7.0, never above 8.0); write it so a candidate at the given overall could realistically learn from it. Keep paragraphs separated by blank lines. Notes and why: 1-2 short sentences in simple Bengali with English terms kept. Bands in 0.5 steps.',img)}).then(function(r){
    var j=jparse(r);addHist({mod:'Writing',title:'Writing Task '+k+' · '+x.ti,sub:'Writing Task '+k,band:j.overall,wid:k+'_'+i,q:x.q,essay:t.value,fb:j,ts:Date.now()});
    $('#wfb',s).innerHTML=fbHTML(j,t.value);toast('Feedback saved to My Results');
   }).catch(function(e){toast(e.message)}).then(function(){b.disabled=false;b.textContent='Get AI feedback'});

    }
    go.onclick=function(){submit(false)};cur={submit:submit};
   }
  paint(act);
  $$('.wtabs span',s).forEach(function(sp){sp.onclick=function(){act=sp.dataset.k;$$('.wtabs span',s).forEach(function(z){z.classList.toggle('on',z===sp)});paint(act)}});
 }).catch(function(e){toast(e.message)});
}

/* ---------- Mock Test Writing (unlocks after the mock is finished) ---------- */
function mwLoad(){return new Promise(function(res,rej){if(window.MOCKS&&window.MOCK_W1)return res();var sc=document.createElement('script');sc.src='mock/mocks.js?v=7';sc.onload=function(){res()};sc.onerror=function(){rej(new Error('Could not load mock list. Check internet.'))};document.head.appendChild(sc)})}
function mwState(n){var s=lisStateK(n,'wm:');return s}
function rMockWriting(){
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Mock Test Writing','')+SKH+'</div>';wireBack(s);
 Promise.all([mwLoad(),loadJS('wr')]).then(function(R){
  var M=window.MOCKS||[],H=hist().filter(function(h){return h.mod==='Writing'&&/^[12]_M\d+$/.test(h.wid||'')});
  function best(n){var b=H.filter(function(h){return /_M(\d+)$/.test(h.wid)&&+RegExp.$1===n&&h.band}).map(function(h){return h.band});return b.length?Math.max.apply(0,b):null}
  var rows=M.filter(function(m){return !mwState(m.n).hidden}).map(function(m){var st=mwState(m.n),w=window.MOCK_W1[m.t1]||{},bb=best(m.n),sub=st.ok?'Task 1 + Task 2 · 60 min':'🔒 Finish Mock Test '+m.n+' to unlock';
   return '<div class="mr'+(st.ok?'':' lk')+'" data-n="'+m.n+'" style="'+(st.ok?'':'opacity:.72')+'"><div class="ic" style="background:var(--lb);color:var(--lc)"><svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M14 6l4 4"/></svg></div><div class="ct"><b>Mock Test '+m.n+' Writing</b><span>'+esc(sub)+'</span></div><div class="sc">'+(st.ok?(bb?'<b>'+bb.toFixed(1)+'</b>':'<span>›</span>'):'<span>🔒</span>')+'</div></div>'}).join('');
  s.innerHTML='<div class="in">'+head('Mock Test Writing','Writing Task 1 + Task 2')+'<div class="cd mod">'+rows+'</div><div class="note" style="margin:10px 4px;font-size:13px;opacity:.75">Writing of Mock Test N unlocks after you complete Full Mock Test N.</div></div>';wireBack(s);
  $$('.mr[data-n]',s).forEach(function(r){r.onclick=function(){var n=+r.dataset.n,m=M.filter(function(z){return z.n===n})[0],st=mwState(n);
   if(!st.ok){if(st.adm){IMGate.deny('wm:'+n);return}toast('Finish Full Mock Test '+n+' to unlock this writing');openMocks();return}
   var w=window.MOCK_W1[m.t1]||{},e=R[1].filter(function(z){return z.n===m.t2})[0];if(!e)return toast('Writing Task 2 not found');
   var nm='Mock Test '+n+' Writing';
   window.__wmk={n:nm,i1:'M'+n,i2:'M'+n,a:{n:nm,ty:'Mock',ti:w.title||'Writing Task 1',q:w.q||'',img:w.img||''},b:{n:nm,ty:'Mock',ti:e.t,q:e.q}};
   sub(function(){rWritingEdit(nm,'both')},2)}});
 }).catch(function(e){toast(e.message)});
}
var rcat='All';
function rcType(q){q=q.toLowerCase();if(/both views|discuss both/.test(q))return 'Discuss both views';if(/advantages|benefits|drawbacks|disadvantages/.test(q))return 'Advantages / Disadvantages';if(/problem|solution|causes|solve/.test(q))return 'Problem / Solution';if(/agree|extent/.test(q))return 'Agree / Disagree';if(/positive or negative|positive development|negative development/.test(q))return 'Positive / Negative';return 'Two-part / Other'}
function rRecentList(){
 if(gf('f:recent'))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Recent Exam Writing','')+SKH+'</div>';wireBack(s);
 loadJS('wr').then(function(D){
  var H=hist().filter(function(h){return h.mod==='Writing'&&/^R_/.test(h.wid||'')});
  var types=['All'];D.forEach(function(x){var ty=rcType(x.q);if(types.indexOf(ty)<0)types.push(ty)});if(types.indexOf(rcat)<0)rcat='All';
  var L=D.filter(function(x){return !ghide('rw:'+x.n)&&(rcat==='All'||rcType(x.q)===rcat)});
  s.innerHTML='<div class="in">'+head('Recent Exam Writing',bn(L.length)+' real exam questions')+'<div class="chips wcat">'+types.map(function(c){return '<div class="chip'+(c===rcat?' on':'')+'" data-c="'+esc(c)+'">'+esc(c)+'</div>'}).join('')+'</div><div class="wgrid rgrid">'+L.map(function(x){var b=H.filter(function(h){return h.wid==='R_'+x.n&&h.band}).map(function(h){return h.band});var bd=b.length?Math.max.apply(0,b):0;return '<div class="wcd" data-n="'+x.n+'"><i>'+x.n+'</i><div><b>'+esc(x.t)+'</b><span>'+esc(rcType(x.q))+'</span></div>'+(bd?'<em>'+bd.toFixed(1)+'</em>':glock('rw:'+x.n)?'<em class="pm">'+lkt('rw:'+x.n)+'</em>':'')+'</div>'}).join('')+'</div></div>';
  wireBack(s);
  $$('.wcat .chip',s).forEach(function(c){c.onclick=function(){rcat=c.dataset.c;rRecentList()}});
  $$('.wcd',s).forEach(function(c){c.onclick=function(){var n=+c.dataset.n;sub(function(){rRecentEdit(n)},2)}});
 }).catch(function(e){toast(e.message)});
}
function r26css(){if(document.getElementById('r26css'))return;var st=document.createElement('style');st.id='r26css';st.textContent=
'.r26s{position:relative;margin:4px 0 6px;display:flex;align-items:center;background:var(--cd,#fff);border:1.5px solid var(--ln,#F0D9C6);border-radius:16px;padding:0 14px;color:var(--pr,#F26A12)}.r26s input{flex:1;min-width:0;border:0;outline:0;background:none;font:inherit;font-size:15px;padding:13px 10px;color:var(--tx,#1B2440)}.r26fl{margin:14px 2px 6px;font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;opacity:.6}.r26f{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;flex-wrap:nowrap}.r26f .chip{flex:none}'+
'.r26m{display:flex;align-items:center;justify-content:space-between;margin:26px 2px 12px;font-size:17px;font-weight:900}.r26m span{font-size:12px;font-weight:800;padding:4px 10px;border-radius:99px;background:var(--pl,#FFE9D6);color:var(--pr,#F26A12)}'+
'.r26c{position:relative;display:flex;gap:14px;margin:0 0 14px;padding:14px;border-radius:20px;background:var(--cd,#fff);border:1px solid var(--ln,#F0D9C6);box-shadow:0 4px 14px rgba(242,106,18,.08)}'+
'.r26d{flex:none;width:62px;border-radius:16px;background:linear-gradient(160deg,#FB923C,#EA580C);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:8px 0;line-height:1.05}.r26d b{font-size:28px;font-weight:900}.r26d span{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;margin-top:3px}'+
'.r26x{flex:1;min-width:0;display:flex;flex-direction:column;gap:10px}.r26t{display:flex;align-items:center;gap:8px}.r26t b{font-size:16px}.r26t small{font-size:12px;font-weight:800;padding:3px 9px;border-radius:99px;background:var(--pl,#FFE9D6);color:var(--pr,#F26A12)}.r26t em{margin-left:auto;font-style:normal;font-size:11px;font-weight:800;padding:3px 8px;border-radius:99px;background:#FEF3C7;color:#92400E}'+
'.r26b{display:grid;grid-template-columns:1fr 1fr;gap:10px}.r26b button{border:0;border-radius:14px;padding:10px 8px;font:inherit;display:flex;flex-direction:column;align-items:center;gap:2px;cursor:pointer;background:var(--pr,#F26A12);color:#fff;box-shadow:0 3px 8px rgba(242,106,18,.28)}.r26b button.t2{background:#fff;color:var(--pr,#F26A12);border:2px solid var(--pr,#F26A12);box-shadow:none}.r26b button b{font-size:14.5px;font-weight:900}.r26b button i{font-style:normal;font-size:11.5px;font-weight:700;opacity:.85}.r26b button:disabled{background:#F1F5F9;color:#94A3B8;border:0;box-shadow:none;cursor:default}'+
'';document.head.appendChild(st)}
var R26M=['January','February','March','April','May','June','July','August','September','October','November','December'];
function r26date(k){var p=k.split('-');return (+p[2])+' '+R26M[+p[1]-1]+' '+p[0]}
function r26title(k,part,i){return r26date(k)+' · Part '+part+(i?' · Test '+(i+1):'')}
var r26q='',r26f1='All',r26f2='All';
function r26c1(q){q=q.toLowerCase();var t=[];if(/line (graph|chart)|\bline\b|graph/.test(q)&&!/bar/.test(q)||/line graph|line chart/.test(q))t.push('Line');if(/bar (chart|graph)|bar chart|bar graph|bar charts|\bbars?\b/.test(q))t.push('Bar');if(/pie/.test(q))t.push('Pie');if(/\btables?\b/.test(q))t.push('Table');if(t.length>1)return 'Mixed';if(t.length)return t[0];if(/\bmaps?\b|\bplans\b|\bplan\b|layout/.test(q))return 'Map';if(/diagram|process|stages|cycle|how .* (is|are) (made|produced)|steps/.test(q))return 'Process';return 'Other chart'}
var R26T1=['Line','Bar','Pie','Table','Mixed','Map','Process','Other chart'];
function rR26List(){
 if(gf('f:recent26'))return;r26css();
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('2026 Recent Writing','')+SKH+'</div>';wireBack(s);
 loadJS('rw26').then(function(D){
  var H=hist().filter(function(h){return h.mod==='Writing'&&/^S_/.test(h.wid||'')});
  function bd(key,pt,i){var b=H.filter(function(h){return h.wid==='S_'+key+'_'+pt+'_'+i&&h.band}).map(function(h){return h.band});return b.length?Math.max.apply(0,b):0}
  var T2=['Agree / Disagree','Discuss both views','Advantages / Disadvantages','Problem / Solution','Positive / Negative','Two-part / Other'];
  function chips(list,cur,att){return '<div class="chip'+(cur==='All'?' on':'')+'" data-'+att+'="All">All</div>'+list.map(function(c){return '<div class="chip'+(c===cur?' on':'')+'" data-'+att+'="'+esc(c)+'">'+esc(c)+'</div>'}).join('')}
  s.innerHTML='<div class="in">'+head('2026 Recent Writing','<span id="r26n"></span>')+'<div class="r26s"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input id="r26q" type="search" placeholder="Search Task 1 or Task 2 question…" value="'+esc(r26q)+'" autocomplete="off"></div><div class="r26fl">Task 1 · chart type</div><div class="chips r26f" id="r26a">'+chips(R26T1,r26f1,'a')+'</div><div class="r26fl">Task 2 · question type</div><div class="chips r26f" id="r26b2">'+chips(T2,r26f2,'b')+'</div><div id="r26l"></div></div>';wireBack(s);
  function paint(){
   var q=r26q.trim().toLowerCase(),L=D.filter(function(d){return !ghide('r26:'+d.k)}),h='',mon='',cnt={},tot=0,rows=[];
   L.forEach(function(d){var n=Math.max(d.p1.length,d.p2.length);for(var i=0;i<n;i++){var a=d.p1[i],b=d.p2[i];
    if(r26f1!=='All'&&!(a&&r26c1(a.q)===r26f1))continue;if(r26f2!=='All'&&!(b&&rcType(b)===r26f2))continue;
    if(q&&!((a&&a.q.toLowerCase().indexOf(q)>=0)||(b&&b.toLowerCase().indexOf(q)>=0)||d.k.indexOf(q)>=0||(+d.k.slice(8)+' '+R26M[+d.k.slice(5,7)-1]).toLowerCase().indexOf(q)>=0))continue;
    rows.push([d,i,n]);var m=d.k.slice(0,7);cnt[m]=(cnt[m]||0)+1}});
   rows.forEach(function(r){var d=r[0],i=r[1],n=r[2],m=d.k.slice(0,7),lk=glock('r26:'+d.k);tot++;
    if(m!==mon){mon=m;h+='<div class="r26m">'+R26M[+m.slice(5)-1]+' 2026<span>'+cnt[m]+' tests</span></div>'}
    var a=d.p1[i],b=d.p2[i];
    h+='<div class="r26c"><div class="r26d"><b>'+(+d.k.slice(8))+'</b><span>'+R26M[+d.k.slice(5,7)-1].slice(0,3)+'</span></div><div class="r26x"><div class="r26t"><b>'+(+d.k.slice(8))+' '+R26M[+d.k.slice(5,7)-1]+' 2026</b>'+(n>1?'<small>Test '+(i+1)+'</small>':'')+(lk?'<em>'+lkt('r26:'+d.k)+'</em>':'')+'</div><div class="r26b">';
    [['1',a,a?r26c1(a.q)+' · 20 min':''],['2',b,b?rcType(b):'']].forEach(function(p){var bb=p[1]?bd(d.k,p[0],i):0;h+='<button type="button" class="'+(p[0]==='2'?'t2':'')+'" '+(p[1]?'data-k="'+d.k+'" data-p="'+p[0]+'" data-i="'+i+'"':'disabled')+'><b>Part '+p[0]+(bb?' · '+bb.toFixed(1):'')+'</b><i>'+(p[1]?esc(p[2]):'Not available')+'</i></button>'});
    h+='</div></div></div>'});
   $('#r26l',s).innerHTML=h||'<div class="note" style="text-align:center;padding:40px 10px">No test found. Try another word or filter.</div>';
   $('#r26n',s).textContent=tot+' tests · Part 1 + Part 2';
   $$('.r26b button[data-k]',s).forEach(function(b){b.onclick=function(){var k=b.dataset.k,p=b.dataset.p,i=+b.dataset.i;sub(function(){rR26Edit(k,p,i)},2)}});
  }
  $('#r26q',s).oninput=function(){r26q=this.value;paint()};
  $$('#r26a .chip',s).forEach(function(c){c.onclick=function(){r26f1=c.dataset.a;$$('#r26a .chip',s).forEach(function(x){x.classList.toggle('on',x===c)});paint()}});
  $$('#r26b2 .chip',s).forEach(function(c){c.onclick=function(){r26f2=c.dataset.b;$$('#r26b2 .chip',s).forEach(function(x){x.classList.toggle('on',x===c)});paint()}});
  paint();
 }).catch(function(e){toast(e.message)});
}
function rR26Edit(key,part,i){
 if(gl(['f:recent26','r26:'+key]))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('2026 Recent Writing','')+SKH+'</div>';wireBack(s);
 loadJS('rw26').then(function(D){
  var de=D.filter(function(z){return z.k===key})[0],it=de&&(part==='1'?de.p1:de.p2)[i];if(!it)return toast('Not found');
  var k=part,e={q:part==='1'?it.q:it},x={n:key,ti:r26title(key,part,i),q:e.q,img:part==='1'?it.img:'',ty:'Recent'},min=part==='1'?150:250,dk='wd_S_'+key+'_'+part+'_'+i,mins=part==='1'?20:40,sec=mins*60,run=false;clearInterval(wtimer);
  s.innerHTML='<div class="in wr"><div class="wtop"><button class="ib" data-back type="button" aria-label="Back" style="width:38px;height:38px">'+BACKSVG+'</button><div class="wtn"><b>'+esc(r26date(key))+'</b><small>Part '+part+' · '+(part==='1'?'Task 1':'Task 2')+(((part==='1'?de.p1:de.p2).length>1)?' · Test '+(i+1):'')+'</small></div><button class="btn o" id="wtm" type="button">⏱ '+mins+':00</button></div><div class="wsplit"><div class="cd sel wq"><div class="note" style="font-size:14.5px;color:var(--tx);line-height:1.6">'+esc(e.q)+'</div>'+(x.img?'<img src="'+x.img+'" alt="chart" style="width:100%;margin-top:10px;border-radius:10px;background:#fff">':'')+'</div><div class="wed"><textarea class="ed" id="wt" placeholder="Write here…">'+esc(LS.get(dk,''))+'</textarea><div class="note wwc">Words: <b id="wc">0</b> / '+min+'+</div><button class="btn f" id="wgo" type="button">Get AI feedback</button><div id="wfb"></div><div class="note">AI estimate, not an official IELTS score.</div></div></div></div>';
  wireBack(s);
  var tb=$('#wtm',s),tx=$('#wt',s),go=$('#wgo',s);
  var wc=function(){var c=(tx.value.trim().match(/\S+/g)||[]).length;$('#wc',s).textContent=c;LS.set(dk,tx.value)};
  function start(){if(run)return;run=true;tb.classList.add('on');wtimer=setInterval(function(){sec--;if(!$('#wtm')){clearInterval(wtimer);return}tb.textContent='⏱ '+Math.floor(sec/60)+':'+('0'+sec%60).slice(-2);if(sec<=60)tb.classList.add('red');if(sec<=0){clearInterval(wtimer);toast('Time is up! Submitting…');submit(true)}},1000)}
  tb.onclick=start;tx.oninput=function(){wc();start()};wc();
  function submit(auto){
   var b=go,t=tx;if((tx.value.match(/\S+/g)||[]).length<30){if(!auto)toast('Write at least 30 words first');return}
   if(b.disabled)return;b.disabled=true;b.textContent='Analysing…';
   var crit1=k==='1'?'Task Achievement':'Task Response';
   (x.img?imgData(x.img):Promise.resolve(null)).then(function(img){
    return gem('You are a strict IELTS Writing Task '+k+' examiner. Question: "'+x.q+'"'+(img?' (the chart/diagram image is attached)':'')+'. Candidate answer:\n"""\n'+t.value+'\n"""\nReturn ONLY JSON: {"overall":number,"criteria":[{"name":"'+crit1+'","band":number,"note":"..."},{"name":"Coherence & Cohesion","band":number,"note":"..."},{"name":"Lexical Resource","band":number,"note":"..."},{"name":"Grammatical Range & Accuracy","band":number,"note":"..."}],"mistakes":[{"type":"Grammar|Spelling|Vocabulary|Punctuation|Cohesion","wrong":"exact words copied from the candidate answer","correct":"the corrected words","why":"one short Bengali sentence explaining the error"}],"strengths":["short Bengali point"],"weaknesses":["short Bengali point"],"model_answer":"the candidate\'s OWN answer rewritten","model_band":number}. List EVERY mistake in the candidate answer (spelling first, then grammar, vocabulary, punctuation, cohesion; up to 40), each as a SHORT span (the wrong word or smallest wrong phrase, 1-6 words) copied exactly, character for character, from the candidate answer; if the same mistake appears several times list each time. MODEL ANSWER RULES: model_answer must be the candidate\'s own essay improved, NOT a new essay: keep the same ideas, examples, arguments, paragraph order and opening/closing position; fix every grammar, spelling, punctuation and cohesion error; upgrade vocabulary and sentence structures; keep a similar length (add at most a little to reach the minimum words). Its quality must be one step above the candidate: model_band = 7.0 if overall <= 5.5, 7.5 if overall is 6.0, 8.0 if overall >= 6.5 (never below 7.0, never above 8.0); write it so a candidate at the given overall could realistically learn from it. Keep paragraphs separated by blank lines. Notes and why: 1-2 short sentences in simple Bengali with English terms kept. Bands in 0.5 steps.',img)}).then(function(r){
    var j=jparse(r);addHist({mod:'Writing',title:'Writing Task '+k+' · '+x.ti,sub:'Writing Task '+k,band:j.overall,wid:'S_'+key+'_'+part+'_'+i,q:x.q,essay:t.value,fb:j,ts:Date.now()});
    $('#wfb',s).innerHTML=fbHTML(j,t.value);toast('Feedback saved to My Results');
   }).catch(function(e){toast(e.message)}).then(function(){b.disabled=false;b.textContent='Get AI feedback'});
  }
  go.onclick=function(){submit(false)};
 }).catch(function(er){toast(er.message)});
}
function fbHTML(j,essay){
 var TC={Grammar:'#DC2626',Spelling:'#EA580C',Vocabulary:'#7C3AED',Punctuation:'#0891B2',Cohesion:'#2563EB'};
 var h='<div class="sec">AI Feedback</div><div class="cd" style="display:flex;flex-direction:column;gap:14px"><div class="bx t"><small>Estimated Band</small><b>'+Number(j.overall).toFixed(1)+'</b></div>'+j.criteria.map(function(c){return '<div class="crit"><div class="r"><span>'+esc(c.name)+'</span><span>'+Number(c.band).toFixed(1)+'</span></div><div class="pb"><i style="width:'+(c.band/9*100)+'%;background:var(--wc)"></i></div><p>'+esc(c.note)+'</p></div>'}).join('')+'</div>';
 var ms=(j.mistakes||[]).filter(function(m){return m&&m.wrong});
 if(j.strengths&&j.strengths.length||j.weaknesses&&j.weaknesses.length)h+='<div class="cd sel" style="margin-top:12px;display:flex;flex-direction:column;gap:10px"><b>Summary</b>'+(j.strengths||[]).map(function(x){return '<div style="font-size:13.5px;line-height:1.6"><span style="color:#16A34A;font-weight:800">✓ Good:</span> '+esc(x)+'</div>'}).join('')+(j.weaknesses||[]).map(function(x){return '<div style="font-size:13.5px;line-height:1.6"><span style="color:#DC2626;font-weight:800">✗ Needs improvement:</span> '+esc(x)+'</div>'}).join('')+'</div>';
 if(ms.length){
  h+='<div class="sec" style="margin-top:16px">Where the mistakes are ('+ms.length+')</div><div class="cd sel" style="display:flex;flex-direction:column;gap:12px">'+ms.map(function(m,i){var c=TC[m.type]||'#DC2626';return '<div style="border-left:4px solid '+c+';padding:2px 0 2px 11px"><div style="font-size:11px;font-weight:900;letter-spacing:.06em;color:'+c+';text-transform:uppercase">'+bn(i+1)+'. '+esc(m.type||'Mistake')+'</div><div style="margin-top:4px;font-size:14.5px;line-height:1.6"><span style="color:#DC2626;text-decoration:line-through">'+esc(m.wrong)+'</span> <span style="opacity:.5">→</span> <b style="color:#16A34A">'+esc(m.correct||'')+'</b></div>'+(m.why?'<div class="note" style="font-size:13px;margin-top:3px;line-height:1.55">'+esc(m.why)+'</div>':'')+'</div>'}).join('')+'</div>';
  if(essay){var e=esc(essay),R=[];ms.forEach(function(m){var w=esc(String(m.wrong).trim());if(w.length<1)return;var lo=e.toLowerCase(),lw=w.toLowerCase(),k=0;while((k=lo.indexOf(lw,k))>=0){var okb=!/[A-Za-z]/.test(lo[k-1]||' ')||!/[A-Za-z]/.test(lw[0]),oke=!/[A-Za-z]/.test(lo[k+lw.length]||' ')||!/[A-Za-z]/.test(lw[lw.length-1]);if(okb&&oke)R.push([k,k+w.length]);k+=w.length}});
   R.sort(function(x,y){return x[0]-y[0]});var M=[];R.forEach(function(r){var l=M[M.length-1];if(l&&r[0]<=l[1])l[1]=Math.max(l[1],r[1]);else M.push(r.slice())});
   var o='',pos=0;M.forEach(function(r){o+=e.slice(pos,r[0])+'<mark style="background:#FECACA;color:#B91C1C;font-weight:700;border-radius:4px;padding:0 2px;text-decoration:underline wavy #DC2626;text-underline-offset:3px">'+e.slice(r[0],r[1])+'</mark>';pos=r[1]});e=o+e.slice(pos)
   h+='<div class="sec" style="margin-top:16px">Your writing (mistakes marked)</div><div class="cd sel" style="font-size:14.5px;line-height:1.8;white-space:pre-wrap">'+e+'</div>'}
 }
 if(j.model_answer)h+='<div class="sec" style="margin-top:16px">Model Answer · your own writing improved to Band '+(Number(j.model_band)>=7?Number(j.model_band).toFixed(1):'7.0')+'</div><div class="cd sel" style="font-size:14.5px;line-height:1.8;white-space:pre-wrap">'+esc(j.model_answer)+'</div>';
 if(j.improved&&!j.model_answer)h+='<div class="cd" style="margin-top:12px"><div class="crit"><div class="r"><span>Improved version</span></div><p>'+esc(j.improved)+'</p></div></div>';
 return h}

/* ---------- Speaking (AI examiner, old app engine) ---------- */
function rSpeaking(){
 if(gl(['f:speaking']))return;
 var s=$('#s-speaking');
 var hd='<div class="tb"><button class="ib" data-back type="button" aria-label="Back" style="width:38px;height:38px">'+BACKSVG+'</button><b>Speaking · AI examiner</b></div>';
 var PT=[['p1','Part 1','Interview about you, home, work and hobbies','#E3EDFF','#2563EB','Intro','<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>'],['p2','Part 2','Cue card: 1 minute to prepare, then talk','#FDF0D5','#B45309','Long turn','<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>'],['p3','Part 3','Discussion with deeper questions','#DDF5F1','#0F766E','Discussion','<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'],['full','Full test','Part 1, 2 and 3 together','#FCE4F0','#BE185D','All parts','<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'],['coach','Teacher mode','The examiner guides and corrects you','#EDE9FE','#6D28D9','Guided','<path d="M2 8l10-5 10 5-10 5z"/><path d="M6 10.5V16c0 1.5 3 3 6 3s6-1.5 6-3v-5.5"/>']];
 var selM=LS.get('spkPart','p1');
 function cssP(){if(document.getElementById('spcss'))return;var c=document.createElement('style');c.id='spcss';c.textContent='.imvp .vc .pic{width:84px;height:84px;border-radius:50%;display:grid;place-items:center;margin-top:6px}.imvp .vc .pic svg{width:36px;height:36px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.imvp .vc small{min-height:32px}';document.head.appendChild(c)}
 function call(m){s.innerHTML='<iframe id="spf" src="data/speaking.html?mode='+m+'" allow="microphone; autoplay" style="position:fixed;inset:0;width:100%;height:100%;border:0;z-index:300;background:#B83A0A"></iframe>'}
 function vp(){IMVoice.pick('prac',{list:IMVoice.PRAC,title:'Choose your examiner',sub:'Pick the voice of your Speaking examiner. Tap ▶ to hear it, then continue.',cta:'Continue',onDone:parts,onCancel:function(){var b=$('[data-back]',s);if(b)b.click()}})}
 function parts(){
  cssP();var ov=document.createElement('div');ov.className='imvp';
  ov.innerHTML='<div class="vh"><button class="vb" type="button" aria-label="Back">‹</button><b>Choose a part</b></div><p class="vs">The examiner talks only about the part you pick. Every mode ends with feedback, saved in My Results.</p><div class="vg">'+PT.map(function(p){return'<div class="vc" data-m="'+p[0]+'"><span class="gt" style="background:'+p[3]+';color:'+p[4]+'">'+p[5]+'</span><span class="ck">✓</span><div class="pic" style="background:'+p[3]+';color:'+p[4]+'"><svg viewBox="0 0 24 24">'+p[6]+'</svg></div><b>'+p[1]+'</b><small>'+p[2]+'</small></div>'}).join('')+'</div><div class="vf"><button type="button" class="go">Start</button></div>';
  document.body.appendChild(ov);
  function paint(){[].forEach.call(ov.querySelectorAll('.vc'),function(c){c.classList.toggle('sel',c.dataset.m===selM)})}paint();
  [].forEach.call(ov.querySelectorAll('.vc'),function(c){c.onclick=function(){selM=c.dataset.m;paint()}});
  ov.querySelector('.vb').onclick=function(){ov.remove();if(window.IMVoice)vp();else{var b=$('[data-back]',s);if(b)b.click()}};
  ov.querySelector('.go').onclick=function(){LS.set('spkPart',selM);ov.remove();call(selM)}}
 window.__spkParts=function(){s.innerHTML=hd;wireBack(s);parts()};
 s.innerHTML=hd;wireBack(s);
 if(window.IMVoice)vp();else parts();
}

/* ---------- Learn ---------- */
var LEARN=[['Vocabulary Builder',function(){sub(rVocab,1)}],['Spelling Master',function(){sub(rSpelling,1)}],['Paraphrasing',function(){sub(function(){rLessons('para')},1)}],['Sentence Structures',function(){sub(rStructHome,1)}],['Writing Idea Generation',function(){sub(rIG,1)}]];
function rLearn(){
 var s=$('#s-learn');
 var C=[['Vocabulary Builder','📘','linear-gradient(135deg,#0F766E,#2DD4BF)','Words · pronunciation · meaning · examples'],['Spelling Master','🔠','linear-gradient(135deg,#B45309,#FBBF24)','1061 words · Learn & quiz'],['Paraphrasing','🔁','linear-gradient(135deg,#2563EB,#60A5FA)','62 lessons · Learn & practice'],['Sentence Structures','🧩','linear-gradient(135deg,#7C3AED,#A78BFA)','166 structures · Learn & practice'],['Grammar Academy','📐','linear-gradient(135deg,#475569,#94A3B8)','Step-by-step grammar'],['Writing Idea Generation','💡','linear-gradient(135deg,#EA580C,#FDBA74)','8 lenses · idea bank · topic vocabulary'],['Reading Skills','🔍','linear-gradient(135deg,#1D4ED8,#93C5FD)','Skimming, Scanning, T/F/NG'],['Listening Skills','🎧','linear-gradient(135deg,#0E7490,#67E8F9)','Map, MCQ, Note completion']];
 var hero=$('.hero,.lhero',s);hero.className='lhero';hero.style.cssText='';hero.innerHTML='<em>🎤</em><b>Learn Speaking</b><span>Answer building, Part 1-3 preparation, learn pronunciation by listening.</span><button class="btn f" type="button">Get started</button>';hero.onclick=openHub;
 var g=$('.grid2,.lgrid',s);g.className='lgrid';g.innerHTML=C.map(function(c){return '<div class="lcard" data-n="'+c[0]+'"><div class="lim" style="background:'+c[2]+'"><em>'+c[1]+'</em></div><div class="lbd"><b>'+c[0]+'</b><span>'+c[3]+'</span></div></div>'}).join('');
 $$('.lcard',g).forEach(function(t){var f=LEARN.filter(function(l){return l[0]===t.dataset.n})[0];t.onclick=function(){f?f[1]():toast('Content for this section will be added')}});
}


/* ================= Writing Idea Generation ================= */
(function(){if(document.getElementById('igcss'))return;var st=document.createElement('style');st.id='igcss';st.textContent='.igh{font-weight:800;font-size:15px;margin:14px 0 6px;color:var(--tx)}.igi{background:var(--pl);border-radius:12px;padding:10px 12px;margin:6px 0 6px 10px;font-size:14px;line-height:1.65;font-weight:600}.igp{font-size:14.5px;line-height:1.75;margin:6px 0}.igb{font-size:14.5px;line-height:1.7;margin:4px 0 4px 6px;padding-left:2px}.igq{background:linear-gradient(135deg,#FFF7ED,#FFEDD5);border-radius:12px;padding:10px 12px;margin:8px 0;font-size:14.5px;line-height:1.65}@media(prefers-color-scheme:dark){.igq{background:#3a2a1a}}';document.head.appendChild(st)})();
function igSt(){return loadJS('ig').then(function(D){return (D&&D.stages)||D})}
function igIx(S){var o=[];S.forEach(function(s,i){if(!ghide('ig:'+i))o.push(i)});return o}
function rIG(){
 if(gf('f:idea'))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Writing Idea Generation','')+SKH+'</div>';wireBack(s);
 igSt().then(function(S){var done=LS.get('done_ig',{}),ix=igIx(S),nd=Object.keys(done).length;
  s.innerHTML='<div class="in">'+head('Writing Idea Generation',bn(ix.length)+' stages · '+bn(nd)+' parts done')+'<div class="cd mod">'+ix.map(function(i,j){var st=S[i],dn=st.p.filter(function(p,pi){return done[i+'_'+pi]}).length;return '<div class="mr" data-i="'+i+'"><div class="ic" style="background:var(--pl);color:var(--pr);font-weight:800;font-size:14px">'+bn(j+1)+'</div><div class="ct"><b>'+esc(st.t)+'</b><span>'+esc(st.d)+' · '+bn(st.p.length)+' parts'+(dn?' · '+bn(dn)+' done':'')+'</span></div><div class="sc"><span>'+(glock('ig:'+i)?'<em class="pm">'+lkt('ig:'+i)+'</em>':'›')+'</span></div></div>'}).join('')+'</div></div>';
  wireBack(s);$$('.mr',s).forEach(function(r){r.onclick=function(){var i=+r.dataset.i;sub(function(){rIGStage(i)},1)}});
 }).catch(function(e){toast(e.message)});
}
function rIGStage(i){
 if(gl(['f:idea','ig:'+i]))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Idea Generation','')+SKH+'</div>';wireBack(s);
 igSt().then(function(S){var st=S[i],done=LS.get('done_ig',{});
  s.innerHTML='<div class="in">'+head(esc(st.t),bn(st.p.length)+' parts')+'<div class="cd mod">'+st.p.map(function(p,j){if(ghide('ig:'+i+':'+j))return '';return '<div class="mr" data-j="'+j+'"><div class="ic" style="background:var(--pl);color:var(--pr);font-weight:800;font-size:14px">'+bn(j+1)+'</div><div class="ct"><b>Part '+bn(j+1)+'</b><span>'+esc(p.t)+'</span></div><div class="sc"><span>'+(glock('ig:'+i+':'+j)?'<em class="pm">'+lkt('ig:'+i+':'+j)+'</em>':done[i+'_'+j]?'✓':'›')+'</span></div></div>'}).join('')+'</div></div>';
  wireBack(s);$$('.mr',s).forEach(function(r){r.onclick=function(){var j=+r.dataset.j;sub(function(){rIGPart(i,j)},1)}});
 }).catch(function(e){toast(e.message)});
}
function igHTML(B){return B.map(function(b){var k=b[0],l=b[1],t=esc(b[2]);
 if(k==='b'&&l===0)return '<div class="igh">'+t+'</div>';
 if(k==='b')return '<div class="igi">'+t.replace(/^([^:→]{2,60}?)(\s*[:→])/,'<span style="color:var(--pr)">$1</span>$2')+'</div>';
 if(/^•/.test(b[2]))return '<div class="igb">'+t+'</div>';
 if(/^(Example|Weak Approach|Better Approach|Remember|Source reference|Question type|Topic)\b/.test(b[2]))return '<div class="igq">'+t+'</div>';
 return '<div class="igp">'+t+'</div>'}).join('')}
function rIGPart(i,j){
 if(gl(['f:idea','ig:'+i,'ig:'+i+':'+j]))return;
 var s=$('#s-sub');
 igSt().then(function(S){var st=S[i],p=st.p[j],done=LS.get('done_ig',{}),key=i+'_'+j;
  var pv=j>0?[i,j-1]:null,nx=j<st.p.length-1?[i,j+1]:null;
  s.innerHTML='<div class="in">'+head(esc(p.t),esc(st.t)+' · '+bn(j+1)+'/'+bn(st.p.length))+'<div class="cd">'+igHTML(p.b)+'</div>'+
  '<div style="display:flex;gap:10px"><button class="btn o" id="pv" type="button"'+(pv?'':' disabled')+'>‹ Prev</button><button class="btn" id="dn" type="button" style="flex:1">'+(done[key]?'✓ Done':'Mark as done')+'</button><button class="btn o" id="nx" type="button"'+(nx?'':' disabled')+'>Next ›</button></div></div>';
  wireBack(s);
  $('#dn',s).onclick=function(){done[key]=!done[key];if(!done[key])delete done[key];LS.set('done_ig',done);this.textContent=done[key]?'✓ Done':'Mark as done'};
  $('#pv',s).onclick=function(){show('sub',false,function(){rIGPart(pv[0],pv[1])},1)};
  $('#nx',s).onclick=function(){show('sub',false,function(){rIGPart(nx[0],nx[1])},1)};
 }).catch(function(e){toast(e.message)});
}

/* lessons: para / s100 / b50 / ws */
var LCFG={para:{title:'Paraphrasing',data:'para',prompt:'নিজের paraphrase লিখুন (পাঠের উদাহরণ দেখে):',sys:'Check this student\'s paraphrases against the original ideas. Say which are good and fix mistakes.'},
 s100:{title:'Sentence Structures (100)',data:'s100',prompt:'এই structure দিয়ে ২–৩টি বাক্য লিখুন:',sys:'The student is practising IELTS band 7-9 sentence structures. Check grammar and whether the structure is used correctly; give corrected versions.'},
 b50:{title:'Band 7–9 Structures',data:'b50',prompt:'এই formula দিয়ে ২–৩টি বাক্য লিখুন:',sys:'The student is practising IELTS Writing Task 2 sentence formulas. Check grammar and formula use; give corrected versions.'},
 ws:{title:'Writing Structures',data:'ws',prompt:'শেখা structure দিয়ে কিছু বাক্য লিখুন:',sys:'The student is practising English sentence structures. Check correctness and give improved versions.'}};
function rStructHome(){
 if(gf('f:struct'))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Sentence Structures','Learn & practice')+'<div class="cd mod">'+[['s100','Sentence Structures','100 structures'],['b50','Band 7–9 Formulas','48 Writing Task 2 formulas'],['ws','Writing Structures','18 main lessons']].map(function(a){return '<div class="mr" data-k="'+a[0]+'"><div class="ic" style="background:var(--pl);color:var(--pr)"><svg viewBox="0 0 24 24"><path d="M4 6h16M4 12h10M4 18h16"/></svg></div><div class="ct"><b>'+a[1]+'</b><span>'+a[2]+'</span></div><div class="sc"><span>›</span></div></div>'}).join('')+'</div></div>';
 wireBack(s);$$('.mr',s).forEach(function(r){r.onclick=function(){var k=r.dataset.k;sub(function(){rLessons(k)},1)}});
}
function ltitle(x,i){if(typeof x==='string'){var m=x.match(/\*\*([^*]+)\*\*/);return (i+1)+'. '+(m?m[1].replace(/^\d+\.\s*/,'').slice(0,70):'Lesson')}return (x.n?x.n+'. ':'')+(x.t||'Lesson '+(i+1))}
function pgroup(D){var G={},intro=[];D.forEach(function(x,i){if(ghide('para:'+i))return;var m=/^Step (\d) · /.exec(x.t||'');if(m){(G[m[1]]=G[m[1]]||[]).push(i)}else intro.push(i)});return {G:G,intro:intro}}
var STC=['#2563EB','#0F766E','#B45309','#BE185D','#7C3AED','#0891B2','#DC2626','#4F46E5'];
function rLessons(k){
 if(k==='para'&&gf('f:para'))return;
 var c=LCFG[k],s=$('#s-sub');s.innerHTML='<div class="in">'+head(c.title,'')+SKH+'</div>';wireBack(s);
 loadJS(c.data).then(function(D){var done=LS.get('done_'+k,{});
  if(k==='para'){var g=pgroup(D),nd=Object.keys(done).length;
   var rows=g.intro.map(function(i,j){return {n:j+1,t:D[i].t,sub:'',i:i}}).concat(Object.keys(g.G).sort().map(function(n,j){var ix=g.G[n],dn=ix.filter(function(i){return done[i]}).length;return {n:j+3,t:'Step '+n,sub:D[ix[0]].t.replace(/^Step \d · /,'')+' · '+ix.length+' parts'+(dn?' · '+dn+' done':''),g:n}}));
   s.innerHTML='<div class="in">'+head(c.title,'10 lessons · '+bn(nd)+' done')+'<div class="cd mod">'+rows.map(function(r){return '<div class="mr" '+(r.g?'data-g="'+r.g+'"':'data-i="'+r.i+'"')+'><div class="ic" style="background:var(--pl);color:var(--pr);font-weight:800;font-size:14px">'+bn(r.n)+'</div><div class="ct"><b>'+esc(r.t)+'</b>'+(r.sub?'<span>'+esc(r.sub)+'</span>':'')+'</div><div class="sc"><span>'+(r.i!=null&&done[r.i]?'✓':'›')+'</span></div></div>'}).join('')+'</div></div>';
   wireBack(s);$$('.mr',s).forEach(function(r){r.onclick=function(){if(r.dataset.g){var n=r.dataset.g;sub(function(){rParaStep(n)},1)}else{var i=+r.dataset.i;sub(function(){rLesson(k,i)},1)}}});return}
  s.innerHTML='<div class="in">'+head(c.title,bn(D.length)+' lessons · '+bn(Object.keys(done).length)+' done')+'<div class="cd mod">'+D.map(function(x,i){if(ghide(k+':'+i))return '';return '<div class="mr" data-i="'+i+'"><div class="ct"><b>'+esc(ltitle(x,i))+'</b></div><div class="sc"><span>'+(glock(k+':'+i)?'<em class="pm">'+lkt(k+':'+i)+'</em>':done[i]?'✓':'›')+'</span></div></div>'}).join('')+'</div></div>';
  wireBack(s);$$('.mr',s).forEach(function(r){r.onclick=function(){var i=+r.dataset.i;sub(function(){rLesson(k,i)},1)}});
 }).catch(function(e){toast(e.message)});
}
function rParaStep(n){
 if(gf('f:para'))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Step '+n,'')+SKH+'</div>';wireBack(s);
 loadJS('para').then(function(D){var done=LS.get('done_para',{}),ix=pgroup(D).G[n]||[],nm=D[ix[0]].t.replace(/^Step \d · /,'');
  s.innerHTML='<div class="in">'+head('Step '+n+' · '+esc(nm),bn(ix.length)+' parts')+'<div class="cd mod">'+ix.map(function(i,j){var tt=D[i].t.replace(/^Step \d · /,'');if(j===0)tt='Overview – '+tt;if(glock('para:'+i))tt=lkt('para:'+i)+' · '+tt;return '<div class="mr" data-i="'+i+'"><div class="ic" style="background:var(--pl);color:var(--pr);font-weight:800;font-size:14px">'+bn(j+1)+'</div><div class="ct"><b>Part '+bn(j+1)+'</b><span>'+esc(tt)+'</span></div><div class="sc"><span>'+(done[i]?'✓':'›')+'</span></div></div>'}).join('')+'</div></div>';
  wireBack(s);$$('.mr',s).forEach(function(r){r.onclick=function(){var i=+r.dataset.i;sub(function(){rLesson('para',i)},1)}});
 }).catch(function(e){toast(e.message)});
}
function rLesson(k,i){
 if(gl(k==='para'?['f:para','para:'+i]:['f:struct',k+':'+i]))return;
 var c=LCFG[k],s=$('#s-sub');
 loadJS(c.data).then(function(D){var x=D[i],txt=typeof x==='string'?x:x.x,done=LS.get('done_'+k,{}),tab='learn';
  function paint(){
   s.innerHTML='<div class="in">'+head(esc(ltitle(x,i)),c.title+' · '+bn(i+1)+'/'+bn(D.length))+'<div class="chips"><div class="chip'+(tab==='learn'?' on':'')+'" data-t="learn">Learn</div><div class="chip'+(tab==='prac'?' on':'')+'" data-t="prac">Practice</div></div>'+
   (tab==='learn'?'<div class="cd" style="font-size:14.5px;line-height:1.7">'+md(txt)+'</div>':'<div class="cd" style="display:flex;flex-direction:column;gap:10px"><b style="font-size:14px">'+c.prompt+'</b><textarea class="ed" id="pt" style="min-height:140px" placeholder="Write here…"></textarea><button class="btn f" id="pgo" type="button">Check with AI</button><div id="pfb" class="note" style="font-size:14px;color:var(--tx);line-height:1.6"></div></div>')+
   '<div style="display:flex;gap:10px"><button class="btn o" id="pv" type="button"'+(i?'':' disabled')+'>‹ Prev</button><button class="btn" id="dn" type="button" style="flex:1">'+(done[i]?'✓ Mark as done':'Marked done')+'</button><button class="btn o" id="nx" type="button"'+(i<D.length-1?'':' disabled')+'>Next ›</button></div></div>';
   wireBack(s);$$('.chip',s).forEach(function(ch){ch.onclick=function(){tab=ch.dataset.t;paint()}});
   $('#dn',s).onclick=function(){done[i]=!done[i];if(!done[i])delete done[i];LS.set('done_'+k,done);paint()};
   $('#pv',s).onclick=function(){show('sub',false,function(){rLesson(k,i-1)},1)};$('#nx',s).onclick=function(){show('sub',false,function(){rLesson(k,i+1)},1)};
   var g=$('#pgo',s);if(g)g.onclick=function(){var v=$('#pt',s).value.trim();if(!v)return;g.disabled=true;$('#pfb',s).textContent='⏳ Generating feedback…';
    gem(c.sys+'\nLesson topic: '+ltitle(x,i)+'\nReply in simple Bengali with English examples. Plain text.\n\nStudent text:\n'+v).then(function(r){$('#pfb',s).innerHTML=md(r)}).catch(function(e){$('#pfb',s).textContent=e.message}).then(function(){g.disabled=false})};
  }paint();
 });
}

/* ---------- Spelling Master (new design) ---------- */
var SPV={mode:'cards',i:0,filter:'all'};
function speak(t){
 if(window.IMVoice&&IMVoice.enabled()&&String(t).trim().split(/\s+/).length>2){IMVoice.speak(t,{kind:'prac'},function(){});return}
 try{if(window.IELTSNativeTTS){window.IELTSNativeTTS.speak({text:t,lang:'en-GB',rate:.85}).catch(function(){});return}}catch(e){}
 try{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(t);u.lang='en-GB';u.rate=.85;speechSynthesis.speak(u)}catch(e){}
}
function rSpelling(){
 if(gl([]))return;
 var s=$('#s-sub');
 loadJS('spell').then(function(W){
  var m=LS.get('spmast',{}),mc=Object.keys(m).length;
  var pool=W.map(function(w,i){return i}).filter(function(i){return SPV.filter==='all'||(SPV.filter==='todo'?!m[W[i]]:!!m[W[i]])});
  if(SPV.i>=pool.length)SPV.i=0;
  var wi=pool[SPV.i],w=W[wi];
  var top='<div class="in" style="gap:14px">'+head('Spelling Master',bn(mc)+' / '+bn(W.length)+' words remembered')+'<div class="pb"><i style="width:'+(mc/W.length*100)+'%;background:#7C3AED"></i></div><div class="chips"><div class="chip'+(SPV.mode==='cards'?' on':'')+'" data-m="cards">Cards</div><div class="chip'+(SPV.mode==='quiz'?' on':'')+'" data-m="quiz">Quiz</div><div class="chip'+(SPV.filter==='all'?' on':'')+'" data-f="all">All</div><div class="chip'+(SPV.filter==='todo'?' on':'')+'" data-f="todo">To do</div><div class="chip'+(SPV.filter==='done'?' on':'')+'" data-f="done">Known</div></div>';
  if(!pool.length){s.innerHTML=top+'<div class="empty">No words in this filter.</div></div>'}
  else if(SPV.mode==='cards'){
   s.innerHTML=top+'<div class="cd" style="background:linear-gradient(160deg,#4C1D95,#7C3AED);color:#fff;border:0;border-radius:28px;padding:34px 20px;text-align:center;display:flex;flex-direction:column;gap:18px;align-items:center"><div style="font-size:13px;opacity:.8">'+bn(SPV.i+1)+' / '+bn(pool.length)+'</div><div style="font-size:40px;font-weight:800;letter-spacing:.02em;word-break:break-word">'+esc(w)+'</div><div style="display:flex;gap:4px;flex-wrap:wrap;justify-content:center">'+w.split('').map(function(ch){return '<span style="min-width:22px;padding:0 2px;height:32px;line-height:32px;border-radius:8px;font-size:15px;background:rgba(255,255,255,.18);font-weight:700">'+esc(ch.toUpperCase())+'</span>'}).join('')+'</div><button class="btn" id="sp" type="button" style="background:#fff;color:#6D28D9">🔊 Listen</button></div><div style="display:flex;gap:10px"><button class="btn o" id="pv" type="button">‹</button><button class="btn" id="mk" type="button" style="flex:1;background:'+(m[w]?'#16A34A':'var(--pr)')+'">'+(m[w]?'✓ Known':'Known ✓')+'</button><button class="btn o" id="nx" type="button">›</button></div></div>';
   $('#sp',s).onclick=function(){speak(w)};
   $('#mk',s).onclick=function(){if(m[w])delete m[w];else m[w]=1;LS.set('spmast',m);rSpelling()};
   $('#pv',s).onclick=function(){SPV.i=(SPV.i-1+pool.length)%pool.length;rSpelling()};$('#nx',s).onclick=function(){SPV.i=(SPV.i+1)%pool.length;rSpelling()};
  }else{
   var qi=SPV.q!=null&&SPV.q<W.length&&pool.indexOf(SPV.q)>=0?SPV.q:pool[Math.floor(Math.random()*pool.length)];SPV.q=qi;var qw=W[qi];
   s.innerHTML=top+'<div class="cd" style="text-align:center;display:flex;flex-direction:column;gap:14px;align-items:center;padding:26px 16px"><div class="note">Listen to the word, then type the spelling</div><button class="btn" id="sp" type="button" style="background:#7C3AED">🔊 Listen</button><input class="ki" id="ans" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Type the spelling" style="text-align:center;font-size:20px;font-weight:700"><button class="btn f" id="ck" type="button">Check</button><div id="res" style="font-size:16px;font-weight:700;min-height:24px"></div></div></div>';
   speak(qw);$('#sp',s).onclick=function(){speak(qw)};
   var chk=false;$('#ck',s).onclick=function(){
    if(chk){SPV.q=null;rSpelling();return}
    var a=$('#ans',s).value.trim(),ok=a.toLowerCase()===qw.toLowerCase();
    if(ok){m[qw]=1;LS.set('spmast',m)}
    $('#res',s).innerHTML=ok?'<span style="color:#16A34A">✓ Correct!</span>':'<span style="color:#DC2626">✗ Wrong</span> · Correct spelling: <b>'+esc(qw)+'</b>';
    chk=true;$('#ck',s).textContent='Next word ›'};
  }
  wireBack(s);
  $$('.chip[data-m]',s).forEach(function(c){c.onclick=function(){SPV.mode=c.dataset.m;SPV.q=null;rSpelling()}});
  $$('.chip[data-f]',s).forEach(function(c){c.onclick=function(){SPV.filter=c.dataset.f;SPV.i=0;SPV.q=null;rSpelling()}});
 });
}


/* ---------- Vocabulary Builder (design 1: card list, flashcard, quiz) ---------- */
var VF={f:'all',q:'',n:50,s:null},VSZ=50;
function vbase(D){var N=Math.ceil(D.length/VSZ);if(VF.s===null){var m=LS.get('vmast',{}),k=0;for(var i=0;i<N;i++){var a=D.slice(i*VSZ,(i+1)*VSZ);if(a.some(function(x){return !m[x.w]})){k=i+1;break}}VF.s=k||1}if(VF.s>N)VF.s=1;return VF.s>0&&!VF.q.trim()?D.slice((VF.s-1)*VSZ,VF.s*VSZ):D}
var SPSVG='<svg viewBox="0 0 24 24" style="width:%spx;height:%spx;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round"><path d="M11 5L6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.5 5.5a9 9 0 0 1 0 13"/></svg>';
function spkb(sz,solid,attr){return '<button class="ib" type="button" '+attr+' aria-label="Listen" style="width:'+sz+'px;height:'+sz+'px;border-radius:50%;border:0;flex:none;'+(solid?'background:var(--pr);color:var(--pt)':'background:var(--pl);color:var(--pr)')+'">'+SPSVG.replace(/%s/g,Math.round(sz*.5))+'</button>'}
function hlw(e,w){var i=e.toLowerCase().indexOf(w.toLowerCase());if(i<0)return esc(e);return esc(e.slice(0,i))+'<b style="color:var(--pr)">'+esc(e.slice(i,i+w.length))+'</b>'+esc(e.slice(i+w.length))}
function vpool(D){var m=LS.get('vmast',{}),h=LS.get('vhard',{});return vbase(D).filter(function(x){return VF.f==='all'||(VF.f==='new'&&!m[x.w])||(VF.f==='done'&&m[x.w])||(VF.f==='hard'&&h[x.w])}).filter(function(x){var q=VF.q.trim().toLowerCase();return !q||x.w.toLowerCase().indexOf(q)>=0||(x.m||'').indexOf(q)>=0})}
function rVocab(){
 if(gl([]))return;
 var s=$('#s-sub');s.innerHTML='<div class="in">'+head('Vocabulary','')+SKH+'</div>';wireBack(s);
 loadJS('vocab').then(function(D){
  var m=LS.get('vmast',{}),h=LS.get('vhard',{}),mc=D.filter(function(x){return m[x.w]}).length,P=vpool(D),shown=P.slice(0,VF.n);
  var chips=[['all','All'],['new','New'],['done','Learned ✓'],['hard','Hard ★']];
  s.innerHTML='<div class="in">'+head('Vocabulary',window.D_vocab_sample?'Sample words · real words from your PDF':bn(mc)+' / '+bn(D.length)+' learned')+'<div class="pb"><i style="width:'+(D.length?mc/D.length*100:0)+'%;background:var(--lc)"></i></div>'+
  '<div class="cd" style="display:flex;gap:10px;align-items:center;padding:8px 14px"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="var(--mu)" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input class="ki" id="vq" placeholder="শব্দ বা বাংলা অর্থ খুঁজুন" value="'+esc(VF.q)+'" style="border:0;background:transparent;padding:6px 0"></div>'+
  '<div class="chips" id="vsets" style="flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px">'+[0].concat(Array.apply(null,Array(Math.ceil(D.length/VSZ))).map(function(_,i){return i+1})).map(function(k){var a=k?D.slice((k-1)*VSZ,k*VSZ):D,c=a.filter(function(x){return m[x.w]}).length;return '<div class="chip'+(VF.s===k?' on':'')+'" data-set="'+k+'" style="flex:none;white-space:nowrap">'+(k?'Day '+k+' · '+c+'/'+a.length:'All')+'</div>'}).join('')+'</div>'+
  '<div class="chips">'+chips.map(function(c){return '<div class="chip'+(VF.f===c[0]?' on':'')+'" data-f="'+c[0]+'">'+c[1]+'</div>'}).join('')+'</div>'+
  '<div style="display:flex;gap:10px"><button class="btn" id="vfc" type="button" style="flex:1">Flashcards</button><button class="btn o" id="vqz" type="button" style="flex:1">Quiz</button></div>'+
  (shown.length?shown.map(function(x){return '<div class="cd" style="display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:10px"><div style="flex:1;font-size:22px;font-weight:800;word-break:break-word">'+esc(x.w)+'</div>'+(m[x.w]?'<span style="color:var(--lc);font-weight:800">✓</span>':'')+'<button class="ib" type="button" data-star="'+esc(x.w)+'" aria-label="Hard" style="width:38px;height:38px;border-radius:50%;color:'+(h[x.w]?'#F59E0B':'var(--mu)')+'">'+(h[x.w]?'★':'☆')+'</button>'+spkb(42,false,'data-s="'+esc(x.w)+'"')+'</div><div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><span style="background:var(--pl);color:var(--pr);border-radius:99px;padding:4px 12px;font-weight:700;font-size:14px">'+esc(x.p)+'</span><span style="font-size:16px;font-weight:700">'+esc(x.m)+'</span></div><div style="font-size:14px;line-height:1.5;color:var(--mu);border-left:3px solid var(--ln);padding-left:10px;display:flex;gap:8px;align-items:flex-start"><span style="flex:1">'+hlw(x.e,x.w)+'</span>'+spkb(32,false,'data-e="'+esc(x.w)+'"')+'</div></div>'}).join(''):'<div class="empty">No words found.</div>')+
  (P.length>shown.length?'<button class="btn o" id="vmore" type="button">Show more ('+bn(P.length-shown.length)+')</button>':'')+'</div>';
  wireBack(s);
  var byw={};D.forEach(function(x){byw[x.w]=x});
  $$('[data-s]',s).forEach(function(b){b.onclick=function(){speak(b.dataset.s)}});
  $$('[data-e]',s).forEach(function(b){b.onclick=function(){speak(byw[b.dataset.e].e)}});
  $$('[data-star]',s).forEach(function(b){b.onclick=function(){var w=b.dataset.star;if(h[w])delete h[w];else h[w]=1;LS.set('vhard',h);rVocab()}});
  $$('[data-set]',s).forEach(function(c){c.onclick=function(){VF.s=+c.dataset.set;VF.n=50;rVocab()}});var on=$('#vsets .on',s);if(on&&on.scrollIntoView)try{$('#vsets',s).scrollLeft=on.offsetLeft-20}catch(e){}
  $$('.chip[data-f]',s).forEach(function(c){c.onclick=function(){VF.f=c.dataset.f;VF.n=50;rVocab()}});
  var q=$('#vq',s);q.oninput=function(){VF.q=q.value;VF.n=50;clearTimeout(q.t);q.t=setTimeout(function(){rVocab();var n=$('#vq');n.focus();n.setSelectionRange(n.value.length,n.value.length)},350)};
  var mo=$('#vmore',s);if(mo)mo.onclick=function(){VF.n+=50;rVocab()};
  $('#vfc',s).onclick=function(){if(!P.length)return toast('No words');sub(function(){rVCard(0)},1)};
  $('#vqz',s).onclick=function(){if(D.length<4)return toast('At least 4 words are needed for the quiz');sub(function(){rVQuiz(null)},1)};
 }).catch(function(e){toast(e.message)});
}
function rVCard(i){
 var s=$('#s-sub');loadJS('vocab').then(function(D){
  var P=vpool(D);if(!P.length){back();return}if(i>=P.length)i=0;if(i<0)i=P.length-1;var x=P[i],m=LS.get('vmast',{}),h=LS.get('vhard',{});
  s.innerHTML='<div class="in">'+head('Flashcard',bn(i+1)+' / '+bn(P.length))+'<div class="pb"><i style="width:'+((i+1)/P.length*100)+'%"></i></div>'+
  '<div class="cd" style="border-radius:28px;padding:26px 20px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center"><div style="font-size:42px;font-weight:800;word-break:break-word">'+esc(x.w)+'</div>'+spkb(64,true,'id="s1"')+'<div style="background:var(--pl);color:var(--pr);border-radius:99px;padding:6px 16px;font-weight:700;font-size:16px">উচ্চারণ: '+esc(x.p)+'</div><div style="height:1px;background:var(--ln);align-self:stretch"></div><div><div class="note" style="font-weight:700">বাংলা অর্থ</div><div style="font-size:22px;font-weight:800;margin-top:4px">'+esc(x.m)+'</div></div><div style="height:1px;background:var(--ln);align-self:stretch"></div><div style="text-align:left;align-self:stretch"><div class="note" style="font-weight:700;display:flex;align-items:center;justify-content:space-between">English Example '+spkb(34,false,'id="s2"')+'</div><div style="font-size:16.5px;line-height:1.55;margin-top:6px">'+hlw(x.e,x.w)+'</div></div></div>'+
  '<div style="display:flex;gap:10px"><button class="btn o" id="hd" type="button" style="flex:1">'+(h[x.w]?'★ Hard':'Review again')+'</button><button class="btn" id="kn" type="button" style="flex:1;background:'+(m[x.w]?'#16A34A':'var(--pr)')+'">'+(m[x.w]?'✓ I know':'Known ✓')+'</button></div><div style="display:flex;gap:10px"><button class="btn o" id="pv" type="button" style="flex:1">‹ Previous</button><button class="btn o" id="nx" type="button" style="flex:1">Next ›</button></div></div>';
  wireBack(s);function go(k){show('sub',false,function(){rVCard(k)},1)}
  $('#s1',s).onclick=function(){speak(x.w)};$('#s2',s).onclick=function(){speak(x.e)};
  $('#kn',s).onclick=function(){if(m[x.w])delete m[x.w];else{m[x.w]=1;delete h[x.w];LS.set('vhard',h)}LS.set('vmast',m);go(i+1<P.length?i+1:0)};
  $('#hd',s).onclick=function(){h[x.w]=1;delete m[x.w];LS.set('vhard',h);LS.set('vmast',m);go(i+1<P.length?i+1:0)};
  $('#pv',s).onclick=function(){go(i-1)};$('#nx',s).onclick=function(){go(i+1)};
  setTimeout(function(){speak(x.w)},250);
 });
}
var VQ={t:'listen',n:0,ok:0,total:10,log:[]};
function rVQuiz(reset){
 var s=$('#s-sub');if(reset===null){VQ.n=0;VQ.ok=0;VQ.log=[]}
 loadJS('vocab').then(function(D){
  if(VQ.n>=VQ.total){s.innerHTML='<div class="in">'+head('Quiz complete','')+'<div class="cd" style="text-align:center;padding:30px"><div class="note">Your score</div><div style="font-size:44px;font-weight:800;color:var(--pr)">'+bn(VQ.ok)+' / '+bn(VQ.total)+'</div></div><button class="btn f" id="ag" type="button">Play again</button></div>';wireBack(s);$('#ag',s).onclick=function(){show('sub',false,function(){rVQuiz(null)},1)};addHist({mod:'Vocabulary',title:'Vocabulary Quiz',sub:'Vocabulary · '+VQ.ok+'/'+VQ.total,correct:VQ.ok,total:VQ.total,wrong:VQ.total-VQ.ok,qa:VQ.log.slice(),ts:Date.now()});return}
  var QD=vbase(D);if(QD.length<4)QD=D;var x=QD[Math.floor(Math.random()*QD.length)],opts=[x];while(opts.length<4){var y=QD[Math.floor(Math.random()*QD.length)];if(opts.indexOf(y)<0)opts.push(y)}
  opts.sort(function(){return Math.random()-.5});var L=VQ.t==='listen';
  s.innerHTML='<div class="in">'+head('Quiz','Listen, then choose · '+bn(VQ.n+1)+' / '+bn(VQ.total))+'<div class="chips"><div class="chip'+(L?' on':'')+'" data-t="listen">Listen & pick meaning</div><div class="chip'+(L?'':' on')+'" data-t="word">Meaning to word</div></div>'+
  '<div class="cd" style="display:flex;flex-direction:column;align-items:center;gap:12px;padding:24px"><div class="note">'+(L?'Listen to the word':'Which word has this meaning?')+'</div>'+(L?spkb(76,true,'id="qs"'):'<div style="font-size:24px;font-weight:800;text-align:center">'+esc(x.m)+'</div>')+'</div>'+
  '<div style="display:flex;flex-direction:column;gap:10px">'+opts.map(function(o,k){return '<div class="opt" data-k="'+k+'"><u></u>'+esc(L?o.m:o.w)+'</div>'}).join('')+'</div><div id="qr"></div></div>';
  wireBack(s);$$('.chip',s).forEach(function(c){c.onclick=function(){VQ.t=c.dataset.t;VQ.n=0;VQ.ok=0;VQ.log=[];rVQuiz()}});
  if(L){$('#qs',s).onclick=function(){speak(x.w)};setTimeout(function(){speak(x.w)},250)}
  var done=false;$$('.opt',s).forEach(function(o){o.onclick=function(){if(done)return;done=true;var ok=opts[+o.dataset.k]===x;if(ok)VQ.ok++;VQ.log.push({w:x.w,m:x.m,ok:ok,c:VQ.t==='listen'?opts[+o.dataset.k].m:opts[+o.dataset.k].w});
   $$('.opt',s).forEach(function(e){if(opts[+e.dataset.k]===x){e.style.cssText='border-color:#16A34A;background:rgba(22,163,74,.12)';e.insertAdjacentHTML('beforeend','<b style="margin-left:auto;color:#16A34A">✓</b>')}});
   if(!ok)o.style.cssText='border-color:#DC2626;background:rgba(220,38,38,.1)';
   $('#qr',s).innerHTML='<div class="cd"><b style="color:'+(ok?'#16A34A':'#DC2626')+'">'+(ok?'✓ Correct!':'✗ Wrong')+'</b><div class="note" style="margin-top:6px;font-size:13.5px;color:var(--tx)"><b>'+esc(x.w)+'</b> · উচ্চারণ: '+esc(x.p)+' · '+esc(x.m)+'<br>'+hlw(x.e,x.w)+'</div></div><button class="btn f" id="nq" type="button" style="margin-top:10px">Next question ›</button>';
   $('#nq',s).onclick=function(){VQ.n++;rVQuiz()};$('#nq',s).scrollIntoView({block:'nearest'})}});
 });
}

/* ---------- History ---------- */
var SKH='<div class="sk"></div><div class="sk"></div><div class="sk s2"></div>';
var hf='All',hq='',hfrom='',hto='';
function ago(ts){var d=Math.floor((Date.now()-ts)/864e5);return d<=0?'Today':d===1?'Yesterday':bn(d)+' days ago'}
var MIC={Reading:'📖',Listening:'🎧',Writing:'✍️',Speaking:'🎤',Mock:'🏆'};
function rHistory(){
 var s=$('#s-history'),all=hist();
 var bs=all.filter(function(h){return h.band}).map(function(h){return h.band});
 var avg1=bs.length?bs.reduce(function(a,b){return a+b},0)/bs.length:0,best=bs.length?Math.max.apply(0,bs):0;
 var f=all.filter(function(h){if(hf!=='All'&&h.mod!==hf)return false;if(hq&&(h.title+' '+(h.sub||'')).toLowerCase().indexOf(hq.toLowerCase())<0)return false;var d=new Date(h.ts).toISOString().slice(0,10);return (!hfrom||d>=hfrom)&&(!hto||d<=hto)});
 var pills=['All','Mock','Listening','Reading','Writing','Speaking'];
 s.innerHTML='<div class="in mrin"><div class="mrhero"><h1 class="h1">My Results</h1></div>'
 +'<div class="mrcard"><div class="mrc1"><span class="mrpill">★ Best band: '+(best?best.toFixed(1):'—')+' / 9.0</span><span class="mrrr">Reports ready: '+bs.length+' / '+all.length+'</span></div><div class="mrc2"><div><small>Total attempts</small><b>'+all.length+'</b></div><div><small>Average band</small><b>'+(avg1?avg1.toFixed(1):'—')+'<i>/9.0</i></b></div><div><small>Reports ready</small><b>'+bs.length+'<i>/'+all.length+'</i></b></div></div></div>'
 +'<div class="mrbody"><div id="pgw2">'+PROG.html()+'</div><div class="chips">'+pills.map(function(p){return '<div class="chip'+(p===hf?' on':'')+'" data-p="'+p+'">'+p+'</div>'}).join('')+'</div>'
 +'<div class="mrq"><input class="ki" id="hq" placeholder="🔍 Search by test name" value="'+esc(hq)+'"><button class="btn o" id="hfl" type="button">'+((hfrom||hto)?'📅 ✕':'Filters')+'</button></div>'
 +'<div class="note" style="margin:6px 2px 10px">Showing '+f.length+' of '+all.length+' attempts</div><div id="mrl"></div></div></div>';
 PROG.wire($('#pgw2',s),rHistory);
 $$('[data-p]',s).forEach(function(c){c.onclick=function(){hf=c.dataset.p;rHistory()}});
 var q=$('#hq',s);q.oninput=function(){hq=q.value;var pos=q.selectionStart;rHistory();var n=$('#hq',s);n.focus();try{n.setSelectionRange(pos,pos)}catch(e){}};
 $('#hfl',s).onclick=function(){if(hfrom||hto){hfrom=hto='';rHistory();return}dlg('<b>Pick dates</b><label class="note">From</label><input class="ki" type="date" id="df"><label class="note">To</label><input class="ki" type="date" id="dt">',function(o){hfrom=$('#df',o).value;hto=$('#dt',o).value;rHistory()},'View')};
 var box=$('#mrl',s);
 if(!f.length){box.innerHTML='<div class="empty">No results.</div>';return}
 function mring(v){var C=2*Math.PI*26,p=Math.max(0,Math.min(1,v/9));return '<svg viewBox="0 0 64 64" width="64" height="64"><circle cx="32" cy="32" r="26" fill="none" stroke="#E2E8F0" stroke-width="6"/>'+(v?'<circle cx="32" cy="32" r="26" fill="none" stroke="#2563EB" stroke-width="6" stroke-linecap="round" stroke-dasharray="'+(C*p).toFixed(1)+' '+C.toFixed(1)+'" transform="rotate(-90 32 32)"/>':'')+'</svg>'}
 box.innerHTML=f.map(function(h){var sub=h.total?bn(h.correct)+'/'+bn(h.total)+' correct':(h.sub||h.mod);
  return '<div class="cd mra"><div class="mri">'+(MIC[h.mod]||'📝')+'</div><div class="mrt"><b>'+esc(h.title)+'</b><span>'+esc(h.mod)+' · '+esc(sub)+'</span><span>'+fdate(h.ts)+' · '+ago(h.ts)+'</span></div><div class="mrb"><div class="mrg">'+mring(h.band||0)+'<em>'+(h.band?'<b>'+h.band.toFixed(1)+'</b><i>/ 9.0</i>':'<i>—</i>')+'</em></div></div><div class="mrx'+(h.mod==='Mock'?' one':'')+'">'+(h.mod==='Mock'?'':'<button class="btn rt" data-t="'+h.id+'" type="button">Retake</button>')+'<button class="btn rp" data-r="'+h.id+'" type="button">'+(h.mod==='Mock'?'Report Details':'Report')+'</button></div></div>'}).join('');
 $$('[data-r]',box).forEach(function(b){b.onclick=function(){var id=b.dataset.r;var hh=all.filter(function(x){return x.id===id})[0];if(hh&&hh.mod==='Mock'){withMock(function(){IMMock.report(hh)});return}if(hh&&(hh.mod==='Reading'||hh.mod==='Listening')&&hh.file&&(hh.items||hh.ua)){openReport(hh.file,hh.title,hh.id);return}sub(function(){rDetail(id)},4)}});
 $$('[data-t]',box).forEach(function(b){b.onclick=function(){var h=all.filter(function(x){return x.id===b.dataset.t})[0];if(!h)return;
  if((h.mod==='Reading'||h.mod==='Listening')&&h.file)openTest(h.file,h.title);
  else if(h.mod==='Writing'&&h.wid){var p=h.wid.split('_');if(p[0]==='R'){sub(function(){rRecentEdit(+p[1])},2);return}if(p[0]==='S'){sub(function(){rR26Edit(p[1],p[2],+p[3])},2);return}loadJS(p[0]==='1'?'w1':'w2').then(function(D){var nm=D[+p[1]]&&D[+p[1]].n;if(nm)sub(function(){rWritingEdit(nm,p[0])},2)})}
  else if(h.mod==='Speaking')show('practice');else show('learn')}});
}
function rDetail(id,rec,adm){
 var s=$('#s-sub'),h=rec||LS.get('hist',[]).filter(function(x){return x.id===id})[0];
 if(h&&h.mod==='Mock'){withMock(function(){IMMock.report(h,adm)});return}
 if(!h){s.innerHTML='<div class="in">'+head('Record','')+'<div class="empty">Record not found.</div></div>';wireBack(s);return}
 var body='<div class="cd"><div class="band"><div class="bx t"><small>Band</small><b>'+(h.band?h.band.toFixed(1):'—')+'</b></div>'+(h.total?'<div class="bx"><small>Correct / Wrong</small><b style="font-size:28px"><span style="color:#16A34A">'+bn(h.correct)+'</span> / <span style="color:#DC2626">'+bn(h.wrong)+'</span></b><span>Total '+bn(h.total)+' questions</span></div>':'<div class="bx"><small>Module</small><b style="font-size:24px">'+esc(h.mod)+'</b></div>')+'</div></div><div class="cd" style="font-size:13.5px;color:var(--mu)">'+esc(h.title)+'<br>Date: '+fdate(h.ts)+' · Time: '+ftime(h.ts)+'</div>';
 if(!adm&&(h.mod==='Reading'||h.mod==='Listening')&&h.file)body+='<button class="btn f" id="again" type="button">Retake this test</button>';
 if(h.items){var ks=Object.keys(h.items).sort(function(a,b){return a-b}),ct=ks.filter(function(k){return h.items[k].ok}).length;body+='<div class="sec">Question-wise results</div><div class="chips"><div class="chip on" data-q="all">All ('+bn(ks.length)+')</div><div class="chip" data-q="bad">Wrong ('+bn(ks.length-ct)+')</div><div class="chip" data-q="ok">Correct ('+bn(ct)+')</div></div><div class="cd rl" id="qlist">'+ks.map(function(k){var it=h.items[k];return '<div class="rr" data-ok="'+(it.ok?1:0)+'" style="align-items:flex-start"><div class="ic" style="width:36px;height:36px;border-radius:10px;background:'+(it.ok?'rgba(22,163,74,.15)':'rgba(220,38,38,.12)')+';color:'+(it.ok?'#16A34A':'#DC2626')+';font-weight:800;font-size:15px">'+(it.ok?'✓':'✗')+'</div><div class="ct"><b>Q'+k+'</b><span style="display:block;margin-top:2px">Your answer: <b style="color:'+(it.ok?'#16A34A':'#DC2626')+'">'+esc(it.yours||'(not answered)')+'</b></span>'+(it.ok?'':'<span style="display:block">Correct answer: <b style="color:#16A34A">'+esc(it.show)+'</b></span>')+'</div></div>'}).join('')+'</div>'}else if(h.mod==='Reading')body+='<div class="note">This older record has no question-wise details. They will show for new tests.</div>';
 if(h.qa){body+='<div class="sec">Question-wise results</div><div class="cd rl">'+h.qa.map(function(it,i){return '<div class="rr" style="align-items:flex-start"><div class="ic" style="width:36px;height:36px;border-radius:10px;background:'+(it.ok?'rgba(22,163,74,.15)':'rgba(220,38,38,.12)')+';color:'+(it.ok?'#16A34A':'#DC2626')+';font-weight:800">'+(it.ok?'✓':'✗')+'</div><div class="ct"><b>'+esc(it.w)+'</b><span style="display:block">Correct: '+esc(it.m)+'</span>'+(it.ok?'':'<span style="display:block">Your answer: <b style="color:#DC2626">'+esc(it.c)+'</b></span>')+'</div></div>'}).join('')+'</div>'}
 if(h.teacher)body+='<div class="cd" style="border-left:4px solid #16A34A"><b style="font-size:14px">✍️ Teacher comment'+(h.teacher.band?' · Band '+Number(h.teacher.band).toFixed(1):'')+'</b><div class="note" style="margin-top:6px;color:var(--tx);font-size:14px;line-height:1.6">'+md(h.teacher.comment||'')+'</div></div>';
 if(h.mod==='Writing'){body+='<div class="cd"><b style="font-size:14px">Question</b><div class="note" style="margin-top:6px;color:var(--tx);font-size:14px">'+esc(h.q||'')+'</div></div><div class="cd"><b style="font-size:14px">Your answer</b><div class="note" style="margin-top:6px;color:var(--tx);font-size:14px;line-height:1.6">'+md(h.essay||'')+'</div></div>'+(h.fb?fbHTML(h.fb,h.essay):'')}
 if(h.mod==='Speaking'){body+='<div class="cd"><b style="font-size:14px">Feedback</b><div class="note" style="margin-top:6px;color:var(--tx);font-size:14px;line-height:1.6">'+md(h.text||'')+'</div></div><div class="cd"><b style="font-size:14px">What you said (transcript)</b><div class="note" style="margin-top:6px;line-height:1.6">'+md((h.transcript||[]).join('\n'))+'</div></div>'}
 if(!adm)body+='<button class="btn o" id="del" type="button" style="color:#DC2626;border-color:#DC2626">Delete record</button>';
 s.innerHTML='<div class="in">'+head('Record details',esc(h.mod))+body+'</div>';wireBack(s);
 var a=$('#again',s);if(a)a.onclick=function(){openTest(h.file,h.title)};
 $$('[data-q]',s).forEach(function(c){c.onclick=function(){$$('[data-q]',s).forEach(function(x){x.classList.remove('on')});c.classList.add('on');$$('#qlist .rr',s).forEach(function(r){r.style.display=(c.dataset.q==='all'||(c.dataset.q==='ok')===(r.dataset.ok==='1'))?'':'none'})}});
 if($('#del',s))$('#del',s).onclick=function(){if(confirm('Delete this record?')){LS.set('hist',LS.get('hist',[]).filter(function(x){return x.id!==id}));back()}};
}

/* ---------- Progress ---------- */
function rProgress(){
 var s=$('#s-progress'),mods=['Listening','Reading','Writing','Speaking'],h=hist();
 $$('.mod .mr',s).forEach(function(r,i){var a=avg(mods[i]),n=h.filter(function(x){return x.mod===mods[i]}).length;$('.sc span',r).textContent=a?a.toFixed(1):'—';var c=$('.ct',r);c.innerHTML='<b>'+mods[i]+'</b><span>'+bn(n)+' tests</span>'});
 var m=LS.get('study',{}),tot=0;Object.keys(m).forEach(function(k){tot+=m[k]});
 var k=$$('.kp .cd',s);$('small',k[0]).textContent='Total study time';$('b',k[0]).textContent=hm(tot);$('small',k[1]).textContent='Tests done';$('b',k[1]).textContent=bn(h.length);
 var pl=$('polyline',s),b=h.filter(function(x){return x.band}).reverse().slice(-10);
 if(pl){if(b.length>1){pl.setAttribute('points',b.map(function(x,i){return (10+i*(302/(b.length-1)))+','+(125-x.band/9*115)}).join(' '));pl.style.display=''}else pl.style.display='none'}
 var bm=mods.map(function(x){return [x,avg(x)]}).filter(function(x){return x[1]}).sort(function(a,b){return b[1]-a[1]});
 var g=$$('.grid2 .tile span',s);g[0].textContent=bm.length?bm[0][0]+' · '+bm[0][1].toFixed(1):'Shows once data builds up';g[1].textContent=bm.length>1?bm[bm.length-1][0]+' · '+bm[bm.length-1][1].toFixed(1):'Shows once data builds up';
 // last 7 days + exam plan
 var box=$('#pxtra');if(!box){box=document.createElement('div');box.id='pxtra';box.style.cssText='display:flex;flex-direction:column;gap:16px';$('.grid2',s).after(box)}
 var days=[],i;for(i=6;i>=0;i--){var d=new Date();d.setDate(d.getDate()-i);var key=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);days.push([d.toLocaleDateString('en-GB',{weekday:'short'}),Math.round(m[key]||0)])}
 var mx=Math.max.apply(0,days.map(function(x){return x[1]}).concat([30])),best=h.filter(function(x){return x.band}).map(function(x){return x.band}),ex=examInfo(),tg=LS.get('target',7),cu=avg(),plan='';
 plan=(ex&&ex.left>0)?('Until the exam: <b>'+bn(ex.left)+' days</b> left. '+(cu?(cu>=tg?'You are at your target Band, keep it up!':'Current average '+cu.toFixed(1)+', target '+tg.toFixed(1)+' → about '+(((tg-cu)/(ex.left/30))).toFixed(1)+' Band to gain per month.'):'Take a few tests to see your plan.')):'Set an Exam Date in Settings to see your plan here.';
 box.innerHTML='<div class="cd"><b style="font-size:15px">Study time, last 7 days</b><div style="display:flex;align-items:flex-end;gap:8px;height:110px;margin-top:12px">'+days.map(function(x){return '<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;justify-content:flex-end;height:100%"><div style="font-size:10px;color:var(--mu)">'+(x[1]?bn(x[1]):'')+'</div><div style="width:100%;border-radius:6px;background:var(--pr);height:'+Math.max(3,x[1]/mx*80)+'px"></div><div style="font-size:10.5px;color:var(--mu)">'+x[0]+'</div></div>'}).join('')+'</div></div><div class="kp"><div class="cd"><small>Best Band</small><b>'+(best.length?Math.max.apply(0,best).toFixed(1):'—')+'</b></div><div class="cd"><small>Average Band</small><b>'+(cu?cu.toFixed(1):'—')+'</b></div></div><div class="cd"><b style="font-size:15px">Exam plan</b><div class="note" style="margin-top:6px;font-size:13.5px;line-height:1.6">'+plan+'</div></div>';
 var nn=$$('.note',s);nn[nn.length-1].style.display='none';var sb=$('.sub',s);sb.textContent='From all your records';
}


/* ---------- profile picture ---------- */
function avatar(){return LS.get('avatar','')}
function paintAv(el,name){var a=avatar();if(a){el.textContent='';el.style.backgroundImage='url('+a+')';el.style.backgroundSize='cover';el.style.backgroundPosition='center'}else{el.style.backgroundImage='';el.textContent=(name||'S').charAt(0)}}
function pickAvatar(){
 var inp=document.createElement('input');inp.type='file';inp.accept='image/*';
 inp.onchange=function(){var f=inp.files[0];if(!f)return;var fr=new FileReader();fr.onload=function(){var img=new Image();img.onload=function(){cropDlg(img)};img.onerror=function(){toast('Could not open the image')};img.src=fr.result};fr.readAsDataURL(f)};inp.click();
}
function cropDlg(img){
 var S=260,z=1,ox=0,oy=0,base=Math.max(S/img.width,S/img.height);
 var o=dlg('<b>Set profile photo</b><div class="note">Drag the photo with your finger and zoom with the slider</div><div style="display:flex;justify-content:center"><canvas id="cv" width="'+S+'" height="'+S+'" style="width:'+S+'px;height:'+S+'px;border-radius:50%;background:#ddd;touch-action:none;cursor:grab"></canvas></div><input type="range" id="zm" min="1" max="3" step="0.01" value="1" style="width:100%">',function(o){
  var out=document.createElement('canvas');out.width=out.height=256;draw(out.getContext('2d'),256/S);LS.set('avatar_ts',Date.now());LS.set('avatar',out.toDataURL('image/jpeg',.8));if(window.IMSync&&IMSync.flush)IMSync.flush();(window.__afterAv||rSettings)();toast('Profile photo saved')},'Save');
 var cv=$('#cv',o),cx=cv.getContext('2d');
 function lim(){var w=img.width*base*z,h=img.height*base*z;ox=Math.max(-(w-S)/2,Math.min((w-S)/2,ox));oy=Math.max(-(h-S)/2,Math.min((h-S)/2,oy))}
 function draw(c,k){var w=img.width*base*z*k,h=img.height*base*z*k;c.fillStyle='#fff';c.fillRect(0,0,S*k,S*k);c.drawImage(img,(S*k-w)/2+ox*k,(S*k-h)/2+oy*k,w,h)}
 function paint(){lim();draw(cx,1)}paint();
 $('#zm',o).oninput=function(){z=+this.value;paint()};
 var dr=null;cv.onpointerdown=function(e){dr={x:e.clientX,y:e.clientY,ox:ox,oy:oy};cv.setPointerCapture(e.pointerId)};
 cv.onpointermove=function(e){if(!dr)return;ox=dr.ox+(e.clientX-dr.x);oy=dr.oy+(e.clientY-dr.y);paint()};
 cv.onpointerup=function(){dr=null};
}

/* ---------- Settings ---------- */

/* ---------- admin ---------- */
function rAdmin(){var s=$('#s-sub');if(window.IMAdmin)IMAdmin.open({s:s,head:head,wireBack:wireBack,esc:esc,fdate:fdate,ftime:ftime,bn:bn,toast:toast,dlg:dlg,detail:rDetail,sub:sub,back:back});else s.innerHTML='<div class="in">'+head('Admin','')+'<div class="cd note">Failed to load</div></div>'}
function rAdminUser(u){
 show('sub',true,function(){var s=$('#s-sub');s.innerHTML='<div class="in">'+head(esc(u.name||u.email),esc(u.email||''))+'<div id="ad">'+SKH+'</div></div>';wireBack(s);
  IMSync.userHist(u.uid).then(function(a){
   $('#ad',s).outerHTML=a.length?a.map(function(h,i){return '<div class="cd" data-i="'+i+'" style="cursor:pointer"><b>'+esc(h.title||h.mod)+'</b><div class="note" style="font-size:13px;margin-top:4px">'+fdate(h.ts)+' · '+ftime(h.ts)+(h.band?' · Band '+Number(h.band).toFixed(1):'')+(h.total!=null?' · Correct '+bn(h.correct)+'/'+bn(h.total):'')+' · <span style="color:var(--pr,#2563EB);font-weight:700">View report ›</span></div></div>'}).join(''):'<div class="cd note">No records</div>';$$('[data-i]',s).forEach(function(c){c.onclick=function(){var h=a[+c.dataset.i];sub(function(){rDetail(h.id,h,true)},5)}})}).catch(function(e){$('#ad',s).textContent='Failed to load: '+((e&&e.code)||e)})},1)}
function rSettings0(){
 var s=$('#s-settings'),rows=$$('.st',s).filter(function(r){return !r.closest('#sx')});
 function setv(r,v){var sp=$('span',r);if(sp)sp.textContent=v}
 rows.forEach(function(r){var n=$('b',r).textContent.trim();
  if(n==='Exam Type'){r.style.display='none'}
  if(n==='Name'){setv(r,LS.get('name','Your name'));r.onclick=function(){dlg('<b>Your name</b><input class="ki" id="v" value="'+esc(LS.get('name',''))+'">',function(o){LS.set('name',$('#v',o).value.trim());rSettings()})}}
  if(n==='Target Band'){setv(r,LS.get('target',7).toFixed(1));r.onclick=function(){dlg('<b>Target Band</b><select class="ki" id="v">'+[5,5.5,6,6.5,7,7.5,8,8.5,9].map(function(x){return '<option'+(x===LS.get('target',7)?' selected':'')+'>'+x.toFixed(1)+'</option>'}).join('')+'</select>',function(o){LS.set('target',parseFloat($('#v',o).value));rSettings()})}}
  if(n==='Daily Goal'){setv(r,hm(LS.get('goal',90)));r.onclick=function(){var g=LS.get('goal',90);dlg('<b>Daily study goal</b><div style="display:flex;gap:10px;align-items:center"><input class="ki" id="gh" type="number" min="0" max="16" value="'+Math.floor(g/60)+'"><span>hours</span><input class="ki" id="gm" type="number" min="0" max="59" value="'+(g%60)+'"><span>minutes</span></div>',function(o){var v=(+$('#gh',o).value||0)*60+(+$('#gm',o).value||0);if(v<5){toast('Enter at least 5 minutes');return false}LS.set('goal',v);rSettings()})}}
  if(n==='Theme'){setv(r,{light:'Light',dark:'Dark',auto:'Auto'}[LS.get('theme','auto')]);r.onclick=function(){var o=['light','dark','auto'],t=o[(o.indexOf(LS.get('theme','auto'))+1)%3];LS.set('theme',t);theme();rSettings()}}
  if((n==='Gemini API Key'||n==='AI Setup')&&IMAI.on()){r.style.display='none'}
  if((n==='Gemini API Key'||n==='AI Setup')&&!IMAI.on()){$('b',r).textContent='AI Setup';setv(r,getKey()?'✓ On'+(LS.get('aiName','')?' · '+LS.get('aiName',''):''):'Set up');r.onclick=function(){if(!getKey()){aiWizard(rSettings);return}dlg('<b>Gemini API Key</b><input class="ki" id="v" value="'+esc(getKey())+'" placeholder="AIza…"><div class="note">Get it from aistudio.google.com. Stored only on this device.</div>',function(o){setKey($('#v',o).value.trim());rSettings()})}}
  if(n==='Backup'){r.onclick=function(){var d={};Object.keys(localStorage).forEach(function(k){if(k.indexOf('im_')===0||k==='ielts_gkey')d[k]=localStorage[k]});var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(d)],{type:'application/json'}));a.download='ielts-master-backup.json';a.click()}}
  if(n==='Restore'){r.onclick=function(){var i=document.createElement('input');i.type='file';i.accept='.json';i.onchange=function(){var fr=new FileReader();fr.onload=function(){try{var d=JSON.parse(fr.result);Object.keys(d).forEach(function(k){if(k.indexOf('im_')===0||k==='ielts_gkey')localStorage[k]=d[k]});toast('Restored');theme();rSettings()}catch(e){toast('Invalid file')}};fr.readAsText(i.files[0])};i.click()}}
  if(n==='Privacy'){r.onclick=function(){toast('Your test results are saved to the cloud under your ID and the admin can view them. During AI feedback your writing/answers are sent to Gemini.')}}
  if(n==='Language'||n==='Audio'||n==='About'){r.onclick=function(){toast('Soon')}}
  if(/AI feedback on/.test(n)){var tg=$('.tg',r);tg.classList.toggle('off',!LS.get('ai',true));r.onclick=function(){LS.set('ai',!LS.get('ai',true));rSettings()}}
 });
 var pr=$('#avrow');if(!pr){var nr=rows.filter(function(r){return $('b',r).textContent.trim()==='Name'})[0];pr=document.createElement('div');pr.id='avrow';pr.className='st';pr.innerHTML='<div class="av" style="width:44px;height:44px;font-size:17px"></div><b>Profile photo</b><span></span>';nr.before(pr)}
 paintAv($('.av',pr),LS.get('name','')||'S');$('span',pr).textContent=avatar()?'Change':'Upload';pr.onclick=function(){if(avatar()){dlg('<b>Profile photo</b>',function(){pickAvatar()},'New photo');var o=$$('#app > div').pop();var b=document.createElement('button');b.className='btn o';b.type='button';b.textContent='Remove photo';b.style.cssText='color:#DC2626;border-color:#DC2626';b.onclick=function(){LS.set('avatar_ts',Date.now());LS.set('avatar','');o.remove();rSettings()};$('.cd',o).insertBefore(b,$('.cd>div:last-child',o))}else pickAvatar()};
 var ac=$('#acrow');if(!ac){ac=document.createElement('div');ac.id='acrow';ac.className='st';ac.innerHTML='<b>Account</b><span></span>';pr.parentNode.insertBefore(ac,pr)}
 $('span',ac).textContent=(window.IMAuth&&IMAuth.email())||'Logged in';ac.onclick=function(){dlg('<b>Log out?</b><div class="note" style="margin:8px 0">'+esc((window.IMAuth&&IMAuth.email())||'')+'</div>',function(){if(window.IMAuth)IMAuth.logout()},'Log out')};
 var ar=$('#adrow');if(window.IMSync&&IMSync.viewer()){if(!ar){ar=document.createElement('div');ar.id='adrow';ar.className='st';ar.innerHTML='<b>Admin Panel</b><span>Manage users and content</span>';ac.parentNode.insertBefore(ar,ac.nextSibling)}ar.onclick=function(){sub(rAdmin,5)}}
 // Exam date row (after Target Band)
 var er=$('#exrow');if(!er){var tr=rows.filter(function(r){return $('b',r).textContent.trim()==='Target Band'})[0];er=document.createElement('div');er.id='exrow';er.className='st';er.innerHTML='<b>Exam Date</b><span></span>';tr.after(er)}
 var e=examInfo();$('span',er).textContent=e?fdate(e.date)+' · '+(e.left>0?bn(e.left)+' days left':'Passed'):'Set';
 er.onclick=function(){dlg('<b>Exam date</b><input class="ki" type="date" id="v" value="'+esc(LS.get('exam',''))+'">',function(o){LS.set('exam',$('#v',o).value);rSettings()})};
 var pc=$('#explan');if(!pc){pc=document.createElement('div');pc.id='explan';pc.className='cd';er.parentNode.after(pc)}
 var cu=avg(),tg=LS.get('target',7);
 pc.innerHTML=e&&e.left>0?'<b style="font-size:15px">Exam plan</b><div class="note" style="margin-top:6px;font-size:13.5px;line-height:1.65">From today <b>'+bn(e.left)+' days</b> left (about '+bn(Math.ceil(e.left/7))+' weeks).<br>Target Band: <b>'+tg.toFixed(1)+'</b> · Current average: <b>'+(cu?cu.toFixed(1):'—')+'</b><br>'+(cu&&cu<tg?'About <b>'+((tg-cu)/Math.max(1,e.left/7)).toFixed(2)+'</b> Band to gain per week. Daily study of '+hm(LS.get('goal',90))+' is recommended.':' Daily '+hm(LS.get('goal',90))+' of study — keep going.')+'</div>':'<div class="note">Set an Exam Date to see your plan here.</div>';
}

function rSettings(){
 rSettings0();
 var s=$('#s-settings'),inn=$('.in',s);
 var old=$('#sx');var pc0=$('#explan');if(old)old.remove();
 Array.prototype.forEach.call(inn.children,function(c){if(c.id!=='explan')c.style.display='none'});
 var rows=$$('.st',inn);
 function R(n){return rows.filter(function(r){return $('b',r)&&$('b',r).textContent.trim()===n})[0]}
 function V(r){var sp=r&&$('span',r),t=sp?sp.textContent:'';return t==='›'?'':t}
 var x=document.createElement('div');x.id='sx';
 var email=(window.IMAuth&&IMAuth.email())||'',nm=LS.get('name','')||'';
 var prime=window.IMExtras&&IMExtras.isPrime&&IMExtras.isPrime();
 var h='<h1 class="h1">Settings</h1>';
 h+='<div class="sxp"><div class="av sxav" id="sxav"></div><div class="sxn"><b>'+esc(nm||'Your name')+'</b><span>'+esc(email||'Not signed in')+'</span></div><button type="button" class="sxe" data-r="Name">Edit</button></div>';
 if(window.IMSync&&IMSync.viewer()&&$('#adrow'))h+='<div class="sxa" data-r="#adrow"><div class="sxai">🛡️</div><div class="sxat"><b>Admin Panel</b><span>Users · tests · messages · Prime · AI</span></div><i>›</i></div>';
 h+='<div class="sxg" data-r="#refer" style="background:linear-gradient(135deg,#7C3AED,#2563EB)"><div class="sxai">🎁</div><div class="sxat"><b>Refer &amp; Earn</b><span>Invite friends · earn coins · unlock mock tests</span></div><i>›</i></div>';
 h+='<div class="sxg" data-r="#prime"><div class="sxai">⭐</div><div class="sxat"><b>'+(prime?'Prime is active':'Go Prime')+'</b><span>'+(prime?'Thank you for supporting IELTS Master':'Unlock all tests and unlimited AI feedback')+'</span></div><i>›</i></div>';
 function grp(t,items){var b='';items.forEach(function(it){var r=typeof it[2]==='string'&&it[2].charAt(0)==='#'?$(it[2],inn):R(it[2]);if(!r||r.style.display==='none')return;
   var tg=$('.tg',r);b+='<div class="sxr" data-r="'+it[2]+'"><div class="sxi" style="background:'+it[3]+'">'+it[0]+'</div><div class="sxt">'+it[1]+'</div>'+(tg?'<div class="sxs'+(tg.classList.contains('off')?'':' on')+'"></div>':'<span class="sxv">'+esc(V(r))+'</span><i>›</i>')+'</div>'});
  return b?'<div class="sxw"><div class="sxl">'+t+'</div><div class="sxc">'+b+'</div></div>':''}
 h+=grp('Study',[['🎯','Target Band','Target Band','#E3EDFF'],['📅','Exam Date','#exrow','#FDF0D5'],['⏱️','Daily Goal','Daily Goal','#DDF5F1']]);
 h+='<div id="sxplan"></div>';
 h+=grp('App',[['🌓','Theme','Theme','#EDE9FE'],['🌐','Language','Language','#E3EDFF'],['🔊','Audio','Audio','#FCE4F0']]);
 h+=grp('AI',[['🤖','AI Setup','AI Setup','#E3EDFF'],['✨','AI feedback','AI feedback on','#FDF0D5']]);
 h+=grp('Data & privacy',[['💾','Backup','Backup','#DDF5F1'],['♻️','Restore','Restore','#FDF0D5'],['🔒','Privacy','Privacy','#EDE9FE'],['ℹ️','About','About','#F1F5F9']]);
 h+='<button type="button" class="sxo" data-r="#acrow">Log out</button>';
 x.innerHTML=h;inn.appendChild(x);
 var pe=$('#explan');if(pe){$('#sxplan',x).appendChild(pe);pe.style.display=''}
 paintAv($('#sxav',x),nm||'S');
 var _ai=$$('.sxw',x).filter(function(w){var l=$('.sxl',w);return l&&l.textContent==='AI'})[0];
 if(_ai){var _c=$('.sxc',_ai),_rw=document.createElement('div');_rw.className='sxr';_rw.innerHTML='<div class="sxi" style="background:#FDF0D5">🔑</div><div class="sxt">API setup</div><span class="sxv"></span><i>›</i>';_rw.onclick=function(){sub(rApiSetup,5)};_c.appendChild(_rw)}
 $$('[data-r]',x).forEach(function(e){e.onclick=function(){var k=e.dataset.r;if(k==='#prime'){if(window.IMExtras)IMExtras.prime();return}if(k==='#refer'){if(window.IMExtras)IMExtras.refer();return}var r=k.charAt(0)==='#'?$(k,inn):R(k);if(r&&r.onclick)r.onclick()}});
 var ap=$('#sxav',x);ap.onclick=function(ev){ev.stopPropagation()};var eb=$('.sxe',x);eb.onclick=function(ev){ev.stopPropagation();sub(editProfile,3)};
}
/* ---------- Settings: API setup (own Gemini keys, test, token use) ---------- */
function rApiSetup(){
 var s=$('#s-sub'),RS={},busy=false;
 if(!document.getElementById('apicss')){var c=document.createElement('style');c.id='apicss';c.textContent='.apik{display:flex;flex-direction:column;gap:6px}.apik .h{display:flex;justify-content:space-between;align-items:center;gap:8px}.apik .mk{font-family:ui-monospace,monospace;font-size:13px;color:var(--mu)}.apik .rs{font-size:13px;font-weight:700;display:flex;align-items:center;gap:7px}.apik .rs.ok{color:#16a34a}.apik .rs.bad{color:#dc2626}.apik .rs.w{color:var(--mu)}.apik .sp{width:13px;height:13px;border:2px solid #e4d6c8;border-top-color:#F26A12;border-radius:50%;animation:apisp .7s linear infinite}@keyframes apisp{to{transform:rotate(360deg)}}.apik .tk{height:6px;background:#f3e6d8;border-radius:9px;overflow:hidden}.apik .tk i{display:block;height:100%;background:#F26A12}.apik .sm{font-size:12.5px;padding:7px 14px;border-radius:99px;background:#F26A12;color:#fff;border:0;font-weight:700;cursor:pointer}.apg .gs{list-style:none;margin:12px 0;padding:0;display:flex;flex-direction:column;gap:10px}.apg .gs li{display:flex;gap:10px;align-items:flex-start;line-height:1.5;font-size:14px}.apg .gs li>span{flex:none;width:26px;height:26px;border-radius:50%;background:#F26A12;color:#fff;font-weight:800;font-size:13px;display:flex;align-items:center;justify-content:center}.apg a{color:#F26A12;font-weight:700}.apg a.gl{display:block;text-align:center;color:#fff;text-decoration:none;padding:12px;border-radius:14px}.apg a.gl2{display:block;text-align:center;margin-top:10px;font-size:13px}.apik .rm{font-size:12.5px;color:var(--mu);background:none;border:0;padding:6px;cursor:pointer}';document.head.appendChild(c)}
 function keys(){var k=[];try{k=JSON.parse(localStorage.getItem('im_gkeys')||'[]')}catch(e){}var o=localStorage.getItem('ielts_gkey');if(o&&k.indexOf(o)<0)k.unshift(o);return k}
 function save(k){try{localStorage.setItem('im_gkeys',JSON.stringify(k));if(k[0])localStorage.setItem('ielts_gkey',k[0]);else localStorage.removeItem('ielts_gkey');if(k.length)localStorage.setItem('im_ai_own','1');else localStorage.removeItem('im_ai_own')}catch(e){}}
 function tok(){try{return JSON.parse(localStorage.getItem('im_gtok')||'{}')}catch(e){return {}}}
 function test(k){RS[k]='w';paint();return fetch('https://generativelanguage.googleapis.com/v1beta/models?pageSize=1',{headers:{'x-goog-api-key':k}}).then(function(r){RS[k]=r.ok?'ok':(r.status===400||r.status===403||r.status===401)?'bad':'net'}).catch(function(){RS[k]='net'}).then(paint)}
 function paint(){
  var ks=keys(),T=tok(),tot=0;ks.forEach(function(k){tot+=T[k.slice(-6)]||0});
  s.innerHTML='<div class="in">'+head('API setup','Use your own Gemini key')+
  '<div class="cd apg"><b style="font-size:16px">How to get your free key</b><ol class="gs"><li><span>1</span><div>Open <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Google AI Studio</a> and sign in with your Google account.</div></li><li><span>2</span><div>Tap <b>Create API key</b>. Choose any project if asked.</div></li><li><span>3</span><div>Copy the key. It starts with <b>AIza</b>.</div></li><li><span>4</span><div>Come back here, paste it in <b>Add a key</b> below and tap <b>Add</b>.</div></li><li><span>5</span><div>Tap <b>Test</b>. If you see <b>✓ Key works</b>, you are done.</div></li></ol><a class="btn gl" href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Get free key (Google AI Studio)</a><a class="gl2" href="https://ai.google.dev/gemini-api/docs/pricing" target="_blank" rel="noopener">See free limits</a><div class="note" style="margin-top:8px">Only Gemini keys work in this app. Tip: keys from different Google accounts give more free use. Your keys are used first; if all fail, the app continues with the IELTS Master AI key. Keys stay only on this device.</div></div>'+
  '<div class="cd apik"><div class="h"><b>Tokens used by your keys</b><b>'+tot.toLocaleString()+'</b></div><span class="note">Counted on this device from the time you add a key.</span></div>'+
  ks.map(function(k,i){var r=RS[k],t=T[k.slice(-6)]||0;return '<div class="cd apik"><div class="h"><div><b>Key '+(i+1)+'</b><div class="mk">'+esc(k.slice(0,4))+'••••••••'+esc(k.slice(-4))+'</div></div><div><button type="button" class="sm" data-t="'+i+'">Test key</button><button type="button" class="rm" data-d="'+i+'">Remove</button></div></div>'+
   (r==='w'?'<div class="rs w"><span class="sp"></span>Checking…</div>':r==='ok'?'<div class="rs ok">✓ Key works</div>':r==='bad'?'<div class="rs bad">✕ Key is not valid</div>':r==='net'?'<div class="rs bad">✕ Could not check. Check your internet.</div>':'')+
   '<div class="note">Tokens used by this key: <b>'+t.toLocaleString()+'</b></div></div>'}).join('')+
  '<div class="cd"><b>Add a key</b><div class="note" style="margin:4px 0 10px">You can add more than one key.</div><input class="ki" id="apk" type="password" placeholder="Paste key (AIza…)" autocomplete="off"><button type="button" class="btn" id="apa" style="margin-top:10px;width:100%">Add and test</button></div></div>';
  wireBack(s);
  $$('[data-t]',s).forEach(function(b){b.onclick=function(){test(keys()[+b.dataset.t])}});
  $$('[data-d]',s).forEach(function(b){b.onclick=function(){var k=keys();k.splice(+b.dataset.d,1);save(k);paint()}});
  var a=$('#apa',s);if(a)a.onclick=function(){var v=($('#apk',s).value||'').trim();if(v.length<20){toast('Please paste a full key');return}var k=keys();if(k.indexOf(v)<0)k.push(v);save(k);test(v)}}
 paint();
}
function editProfile(){
 var s=$('#s-sub'),P=LS.get('profile',{}),em=(window.IMAuth&&IMAuth.email())||'';
 var nm=(LS.get('name','')||'').split(' ');var fn=P.first!=null?P.first:nm[0]||'',ln=P.last!=null?P.last:nm.slice(1).join(' ');
 function f(id,lab,val,type,ph){return '<label class="pfl">'+lab+'<input class="ki" id="pf_'+id+'" type="'+(type||'text')+'" value="'+esc(val||'')+'" placeholder="'+(ph||'')+'"></label>'}
 function sel(id,lab,val,opts){return '<label class="pfl">'+lab+'<select class="ki" id="pf_'+id+'"><option value="">Select</option>'+opts.map(function(o){return '<option'+(o===val?' selected':'')+'>'+o+'</option>'}).join('')+'</select></label>'}
 s.innerHTML='<div class="in">'+head('Edit Profile','')+
 '<div class="pfa"><div style="position:relative;width:96px;height:96px"><div class="av" id="pfav" style="width:96px;height:96px;font-size:36px"></div><button type="button" id="pfcam" aria-label="Choose photo" style="position:absolute;right:-4px;bottom:-4px;width:34px;height:34px;border-radius:50%;border:2px solid #fff;background:#2563EB;color:#fff;font-size:16px;line-height:1;cursor:pointer;padding:0">📷</button></div><div class="pfb"><button type="button" class="btn" id="pfch">Change photo</button><button type="button" class="btn o" id="pfrm">Remove</button></div></div>'+
 '<div class="cd pfc">'+f('first','First name',fn,'text','First name')+f('last','Last name',ln,'text','Last name')+
 '<label class="pfl">Email<input class="ki" value="'+esc(em)+'" disabled></label>'+
 f('phone','Phone number',P.phone,'tel','+880 1XXXXXXXXX')+f('dob','Date of birth',P.dob,'date')+
 sel('gender','Gender',P.gender,['Male','Female','Other','Prefer not to say'])+
 f('country','Country',P.country,'text','Bangladesh')+f('city','City',P.city,'text','City')+
 f('inst','School / University / Workplace',P.inst,'text','')+
 sel('purpose','Why are you taking IELTS?',P.purpose,['Study abroad','Work','Migration','Other'])+
 sel('type','Test type',P.type,['Academic','General Training'])+
 f('bio','About me (optional)',P.bio,'text','')+'</div>'+
 '<button type="button" class="btn" id="pfsave" style="width:100%">Save changes</button></div>';
 wireBack(s);
 function av(){paintAv($('#pfav',s),(fn||LS.get('name','')||'S'))}av();
 window.__afterAv=function(){window.__afterAv=null;av()};
 $('#pfch',s).onclick=function(){window.__afterAv=function(){window.__afterAv=null;av()};pickAvatar()};
 $('#pfcam',s).onclick=function(){$('#pfch',s).onclick()};
 $('#pfrm',s).onclick=function(){LS.set('avatar_ts',Date.now());LS.set('avatar','');if(window.IMSync&&IMSync.flush)IMSync.flush();av();toast('Photo removed')};
 $('#pfsave',s).onclick=function(){
  function v(i){return $('#pf_'+i,s).value.trim()}
  var o={first:v('first'),last:v('last'),phone:v('phone'),dob:v('dob'),gender:v('gender'),country:v('country'),city:v('city'),inst:v('inst'),purpose:v('purpose'),type:v('type'),bio:v('bio'),ts:Date.now()};
  if(!o.first){toast('Please enter your first name');return}
  o.name=(o.first+' '+o.last).trim();
  LS.set('profile',o);LS.set('name',o.name);if(window.IMSync&&IMSync.flush)IMSync.flush();
  toast('Profile saved');var pb=$('#pfbn');if(pb)pb.remove();back();
 };
}
function theme(){var t=LS.get('theme','auto'),d=t==='dark'||(t==='auto'&&matchMedia('(prefers-color-scheme: dark)').matches);$('#app').classList.toggle('dk',d);document.body.classList.toggle('dk',d);var m=$('meta[name=theme-color]');if(m)m.content=d?'#0B1220':'#2563EB'}
theme();
function goBack(){
 if($('[data-ok]')&&document.querySelector('#app > div[style*="z-index:40"]')){document.querySelector('#app > div[style*="z-index:40"]').remove();return true}
 if($('#mkx')&&$('#mkcl')){dlg('<b>Leave this mock test?</b><div class="note">Your progress is saved so you can continue later.</div>',function(){var b=$('#mkcl');if(b)b.click()},'Leave');return true}
 if(!$('#viewer').hidden){if(testRunning()){dlg('<b>Leave this test?</b><div class="note">Your progress is saved. You can continue it later from Home or My Results.</div>',function(){PROG.snap();closeViewer()},'Leave');return true}closeViewer();return true}
 if(stack.length){back();return true}
 if(cur.id!=='home'){show('home',false);return true}
 return false}
try{history.pushState({im:1},'')}catch(e){}
window.addEventListener('popstate',function(){if(goBack()){try{history.pushState({im:1},'')}catch(e){}}});
document.addEventListener('keydown',function(e){if(e.key==='Escape')goBack()});
document.addEventListener('backbutton',function(){if(!goBack()){if(window.Capacitor&&Capacitor.Plugins&&Capacitor.Plugins.App)Capacitor.Plugins.App.exitApp()}});
if('serviceWorker' in navigator&&location.protocol.indexOf('http')===0)navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(function(r){try{r.update()}catch(e){}}).catch(function(){});
if('serviceWorker' in navigator&&navigator.serviceWorker.controller){var _rl=0,_pd=0;var _busy=function(){var f=document.querySelectorAll('iframe');for(var i=0;i<f.length;i++)if(f[i].offsetWidth>40&&f[i].offsetHeight>40)return true;if(document.getElementById('mkx')||document.getElementById('viewer')&&!document.getElementById('viewer').hidden&&document.getElementById('viewer').offsetHeight>40)return true;var t=document.querySelectorAll('textarea');for(var j=0;j<t.length;j++)if(t[j].value&&t[j].value.length>20)return true;return false};var _go=function(){if(_rl)return;_rl=1;try{window.__imcover&&window.__imcover()}catch(e){}location.reload()};
/* a new service worker alone never needs a reload (pages are always fetched fresh from the network): reload ONLY if this page itself is older than the deployed version */
navigator.serviceWorker.addEventListener('controllerchange',function(){if(_rl)return;fetch('sw.js?'+Date.now(),{cache:'no-store'}).then(function(r){return r.text()}).then(function(t){var m=/var C='([^']+)'/.exec(t);if(!m||!window.IM_V||m[1]===window.IM_V)return;if(_busy()){_pd=1;return}_go()}).catch(function(){})});setInterval(function(){if(_pd&&!_rl&&!document.hidden&&!_busy())_go()},4000)}
/* Resume check: a page left in the background keeps the OLD version in memory. When the app comes back, cover it, look for a newer version and reload before the old design is seen. */
(function(){var V0=null,hid=0,busy=0;
 function ver(){return fetch('sw.js?_='+Date.now(),{cache:'no-store'}).then(function(r){return r.text()}).then(function(t){var m=t.match(/var C='(im-v\d+)'/);return m?m[1]:null})}
 function live(){var f=document.querySelectorAll('iframe');for(var i=0;i<f.length;i++){var c=f[i];if(c.offsetWidth>40&&c.offsetHeight>40)return true}return !!document.getElementById('mkx')}
 function cover(){var d=document.getElementById('imrs');if(d)return d;d=document.createElement('div');d.id='imrs';d.style.cssText='position:fixed;inset:0;z-index:2147483647;background:#FFF8F2;display:flex;align-items:center;justify-content:center';d.innerHTML='<img src="icons/logo-mark.png" alt="" style="width:84px;height:84px;object-fit:contain">';document.body.appendChild(d);return d}
 function uncover(){var d=document.getElementById('imrs');if(d)d.remove()}
 V0=window.IM_V||null;
 function typing(){var t=document.querySelectorAll('textarea');for(var i=0;i<t.length;i++)if(t[i].value&&t[i].value.length>20)return true;return false}
 /* reload with a fresh copy of the page; waits for the network (right after resume the radio may still be off - reloading then would show the OLD cached page) */
 var rl=0;function fresh(n){if(rl&&!n)return;rl=1;n=n||0;fetch(location.pathname,{cache:'reload'}).then(function(r){if(!r.ok)throw 0;location.reload()}).catch(function(){if(n<10)setTimeout(function(){fresh(n+1)},1500);else{var cv=document.getElementById('imrs');if(cv&&!cv.querySelector('button')){var bt=document.createElement('button');bt.textContent='Waiting for internet… tap to continue offline';bt.style.cssText='position:absolute;bottom:90px;left:20px;right:20px;border:0;border-radius:12px;padding:12px;background:#F26A12;color:#fff;font-weight:700;font-size:14px';bt.onclick=function(){rl=-1;uncover();busy=0};cv.appendChild(bt)}if(rl!==-1)setTimeout(function(){fresh(1)},4000);else rl=0}})}
 /* is the running page older than the live site? */
 function swnew(){try{if(!navigator.serviceWorker)return Promise.resolve(false);return navigator.serviceWorker.getRegistration().then(function(r){if(!r)return false;var f=false;try{r.addEventListener('updatefound',function(){f=true},{once:true})}catch(e){}return r.update().then(function(){return f||!!(r.installing||r.waiting)},function(){return false})})}catch(e){return Promise.resolve(false)}}
 function check(cb){Promise.all([ver(),swnew()]).then(function(a){var v=a[0],cur=window.IM_V||V0;if(((v&&cur&&v!==cur)||a[1])&&!live()&&!typing()){fresh();cb&&cb(true)}else cb&&cb(false)}).catch(function(){cb&&cb(null)})}
 window.__imcover=cover;
 function back(){if(busy)return;var away=Date.now()-hid;if(away<15000){uncover();try{navigator.serviceWorker&&navigator.serviceWorker.getRegistration().then(function(r){r&&r.update()})}catch(e){}return}
  if(live()||typing()){uncover();return}busy=1;cover();if(away>=45000){fresh();return}
  var n=0;(function tryv(){check(function(r){if(r===null&&++n<8){setTimeout(tryv,1200);return}if(r!==true){busy=0;uncover()}})})()}
 /* also poll while the app is open and when the network comes back */
 setInterval(function(){if(!document.hidden)check()},60000);var hb=Date.now();setInterval(function(){var n=Date.now(),gap=n-hb;hb=n;if(gap>150000&&!document.hidden&&!live()&&!typing()&&!busy){busy=1;cover();fresh()}},4000);window.addEventListener('online',function(){check()});
 setTimeout(function(){check()},4000);
 /* watchdog: the new design must always be on screen. If Home is visible without the new hero (skin missing / died), re-run it, and if still missing, reload a fresh copy under a cover */
 var wd=0;setInterval(function(){if(document.hidden||busy)return;var h=document.getElementById('s-home');if(!h||h.hidden||document.getElementById('authgate'))return;if(document.querySelector('#skhero')){wd=0;return}try{window.IMSkinRun&&window.IMSkinRun()}catch(e){}if(document.querySelector('#skhero')){wd=0;return}if(++wd>=2&&!live()&&!typing()){wd=0;var c=0,t0=Date.now();try{var z=JSON.parse(sessionStorage.getItem('imwd')||'[]').filter(function(v){return t0-v<300000});c=z.length;z.push(t0);sessionStorage.setItem('imwd',JSON.stringify(z))}catch(e){}if(c>=2)return;busy=1;cover();fresh()}},1500);
 /* cover the page the moment it goes to the background, so the old frame is never what you see on return */
 function away_(){hid=Date.now();if(!busy&&!live()&&!typing())cover()}
 document.addEventListener('visibilitychange',function(){if(document.hidden)away_();else back()});
 window.addEventListener('pagehide',function(){if(!live()&&!typing())cover()});
 document.addEventListener('freeze',function(){hid=hid||Date.now();if(!live()&&!typing())cover()});document.addEventListener('resume',function(){back()});window.addEventListener('focus',function(){if(hid&&Date.now()-hid>=15000)back()});
 window.addEventListener('pageshow',function(e){if(e.persisted){hid=hid||Date.now()-60000;back()}});
 /* Android WebView often sends NO visibility event when the app returns from background. The first animation frame after resume runs before anything is painted, so a big gap between frames = "just came back": cover at once, then refresh/verify. */
 var lf=Date.now();(function raf(){var n=Date.now(),g=n-lf;lf=n;if(g>6000&&!busy&&!live()&&!typing()){hid=n-g;cover();back()}requestAnimationFrame(raf)})();
})();
show('home',false);
window.addEventListener('imauth',function(){if(cur.id==='sub'||document.querySelector('iframe'))return;show('home',false)});window.addEventListener('imsynced',function(){if(cur.id!=='sub'&&!inEdit())show(cur.id,false,cur.fn,cur.tab,true)});window.addEventListener('imcfg',function(){if(cur.fn===rReading||cur.id==='home')show(cur.id,false,cur.fn,cur.tab,true)});
function inEdit(){var a=document.activeElement;return a&&/TEXTAREA|INPUT/.test(a.tagName)}
})();
