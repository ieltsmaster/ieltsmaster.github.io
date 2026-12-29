/* IELTS Master - AI voices (Gemini speech). 30 voices with photos, picker, say() with fallback to the old built-in voice. */
(function(){
'use strict';
var F="Aoede Kore Leda Zephyr Callirrhoe Autonoe Despina Erinome Laomedeia Achernar Gacrux Pulcherrima Vindemiatrix Sulafat".split(' ');
var M="Puck Charon Fenrir Orus Enceladus Iapetus Umbriel Algieba Algenib Rasalgethi Alnilam Schedar Achird Zubenelgenubi Sadachbia Sadaltager".split(' ');
var T={Aoede:"Breezy",Kore:"Firm",Leda:"Youthful",Zephyr:"Bright",Callirrhoe:"Easy-going",Autonoe:"Bright",Despina:"Smooth",Erinome:"Clear",Laomedeia:"Upbeat",Achernar:"Soft",Gacrux:"Mature",Pulcherrima:"Forward",Vindemiatrix:"Gentle",Sulafat:"Warm",Puck:"Upbeat",Charon:"Informative",Fenrir:"Excitable",Orus:"Firm",Enceladus:"Breathy",Iapetus:"Clear",Umbriel:"Easy-going",Algieba:"Smooth",Algenib:"Deep, gravelly",Rasalgethi:"Informative",Alnilam:"Firm",Schedar:"Even",Achird:"Friendly",Zubenelgenubi:"Casual",Sadachbia:"Lively",Sadaltager:"Knowledgeable"};
var PRAC=["Sulafat","Vindemiatrix","Aoede","Erinome","Charon","Iapetus","Algieba","Algenib"],MOCK="Iapetus";
var DEF={agent:"Sulafat",prac:"Sulafat"};
function lsg(k){try{return localStorage.getItem(k)}catch(e){return null}}
function lss(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function all(){return F.concat(M)}
function valid(n){return all().indexOf(n)>=0}
function get(kind){if(kind==='mock')return MOCK;var v=lsg('im_vc_'+kind);return valid(v)?v:DEF[kind]||'Sulafat'}
function set(kind,n){if(valid(n))lss('im_vc_'+kind,n)}
function gender(n){return F.indexOf(n)>=0?'F':'M'}
function photo(n){return 'v/'+n+'.jpg'}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function enabled(){var C=window.IMCfg||{};if(C.ttsGemini===false)return false;try{return !!((window.IMAI&&IMAI.on&&IMAI.on())||lsg('ielts_gkey'))}catch(e){return false}}

/* ---- speech ---- */
var ctx=null,src=null,tok=0,cache={};
function pcm(b64){var bin=atob(b64),n=bin.length>>1,f=new Float32Array(n);for(var i=0;i<n;i++){var v=bin.charCodeAt(2*i)|(bin.charCodeAt(2*i+1)<<8);if(v&32768)v-=65536;f[i]=v/32768}return f}
function fetchAudio(text,voice,style){
  var key=voice+'|'+style+'|'+text;if(cache[key])return Promise.resolve(cache[key]);
  var body={contents:[{parts:[{text:(style?style+': ':'')+text}]}],generationConfig:{responseModalities:['AUDIO'],speechConfig:{voiceConfig:{prebuiltVoiceConfig:{voiceName:voice}}}}};
  var tmo=new Promise(function(_,rej){setTimeout(function(){rej(new Error('tts timeout'))},12000)});
  return Promise.race([IMAI.fetch('models/gemini-2.5-flash-preview-tts:generateContent',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(body)}),tmo]).then(function(r){return r.json()}).then(function(j){
    var p=(((j.candidates||[])[0]||{}).content||{}).parts||[],d=null;p.forEach(function(x){if(x.inlineData&&!d)d=x.inlineData});
    if(!d||!d.data)throw new Error('no audio');var f=pcm(d.data);var ks=Object.keys(cache);if(ks.length>30)cache={};cache[key]=f;return f});
}
function chunks(t){t=String(t).replace(/\s+/g,' ').trim();var out=[],cur='';t.split(/(?<=[.!?।])\s+/).forEach(function(s){if((cur+' '+s).length>500&&cur){out.push(cur);cur=s}else cur=cur?cur+' '+s:s});if(cur)out.push(cur);return out}
function stop(){tok++;try{if(src){src.onended=null;src.stop()}}catch(e){}src=null}
function play(f){return new Promise(function(res,rej){try{ctx=ctx||new (window.AudioContext||window.webkitAudioContext)();var go=function(){var b=ctx.createBuffer(1,f.length,24000);b.getChannelData(0).set(f);var s=ctx.createBufferSource();s.buffer=b;s.connect(ctx.destination);src=s;s.onended=function(){if(src===s)src=null;res()};s.start()};if(ctx.state==='suspended')ctx.resume().then(go,rej);else go()}catch(e){rej(e)}})}
/* say(text,{voice|kind, style}) -> Promise resolved when finished; rejected if the voice model is unavailable (caller then uses the old voice) */
function say(text,o){o=o||{};if(!enabled()||!text)return Promise.reject(new Error('off'));
  var voice=o.voice||get(o.kind||'agent'),my=++tok;stop();tok=my;var parts=chunks(text).slice(0,6);
  var first=true;
  var run=function(i){if(i>=parts.length||my!==tok)return Promise.resolve();
    return fetchAudio(parts[i],voice,o.style||'').then(function(f){if(my!==tok)return;if(first&&o.onstart){first=false;o.onstart()}return play(f)}).then(function(){return run(i+1)})};
  return run(0);
}
/* old built-in voice */
function oldSpeak(t,done){try{if(window.IELTSNativeTTS){IELTSNativeTTS.speak({text:t,lang:/[\u0980-\u09FF]/.test(t)?'bn-BD':'en-GB',rate:.95}).then(function(){done&&done()},function(){done&&done()});return}}catch(e){}
  try{var S=window.speechSynthesis;S.cancel();var u=new SpeechSynthesisUtterance(t);u.lang=/[\u0980-\u09FF]/.test(t)?'bn-BD':'en-GB';u.rate=.95;u.onend=u.onerror=function(){done&&done()};S.speak(u)}catch(e){done&&done()}}
/* speak(): AI voice first, old voice if it fails */
function speak(text,o,done){if(typeof o==='function'){done=o;o={}}
  say(text,o).then(function(){done&&done()},function(){oldSpeak(text,done)})}
function stopAll(){stop();try{window.speechSynthesis&&speechSynthesis.cancel()}catch(e){}}

/* ---- picker UI ---- */
function css(){if(document.getElementById('imvcss'))return;var s=document.createElement('style');s.id='imvcss';s.textContent=
'.imvp{position:fixed;inset:0;z-index:300;background:var(--bg,#fff7f0);overflow-y:auto;-webkit-overflow-scrolling:touch;padding:0 16px calc(96px + env(safe-area-inset-bottom,0px))}'+
'.imvp .vh{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:12px;padding:calc(12px + env(safe-area-inset-top,0px)) 0 12px;background:var(--bg,#fff7f0)}'+
'.imvp .vh b{font-size:18px;color:var(--tx,#1B2440)}.imvp .vb{width:40px;height:40px;border-radius:50%;border:1px solid var(--bd,#f0d9c6);background:var(--card,#fff);font-size:20px;color:var(--tx,#1B2440);cursor:pointer}'+
'.imvp .vs{font-size:13px;color:var(--mu,#667);margin:0 0 12px;line-height:1.5}.imvp h3{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mu,#667);margin:18px 0 8px}'+
'.imvp .vg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}@media(min-width:560px){.imvp .vg{grid-template-columns:repeat(3,minmax(0,1fr))}}'+
'.imvp .vc{position:relative;border:2px solid var(--bd,#f0d9c6);background:var(--card,#fff);border-radius:18px;padding:12px;text-align:center;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:4px}'+
'.imvp .vc.sel{border-color:var(--pr,#F26A12);box-shadow:0 0 0 3px rgba(242,106,18,.18)}.imvp .vc .ph{width:96px;height:96px;border-radius:50%;object-fit:cover;background:#eee}'+
'.imvp .vc b{font-size:15px;color:var(--tx,#1B2440)}.imvp .vc small{font-size:12px;color:var(--mu,#667)}.imvp .vc .gt{position:absolute;left:10px;top:10px;font-size:10px;font-weight:700;padding:3px 8px;border-radius:99px;background:#fde7f1;color:#be185d}.imvp .vc .gt.m{background:#e0ecff;color:#1d4ed8}'+
'.imvp .vc .ck{position:absolute;right:10px;top:8px;width:22px;height:22px;border-radius:50%;background:var(--pr,#F26A12);color:#fff;font-size:13px;display:none;align-items:center;justify-content:center}.imvp .vc.sel .ck{display:flex}'+
'.imvp .hear{margin-top:6px;border:1.5px solid var(--pr,#F26A12);background:#fff;color:var(--pr,#F26A12);border-radius:99px;font-weight:700;font-size:12.5px;padding:7px 14px;cursor:pointer}.imvp .hear.pl{background:var(--pr,#F26A12);color:#fff}'+
'.imvp .vf{position:fixed;left:0;right:0;bottom:0;padding:12px 16px calc(12px + env(safe-area-inset-bottom,0px));background:var(--bg,#fff7f0);border-top:1px solid var(--bd,#f0d9c6)}.imvp .vf button{width:100%;max-width:520px;display:block;margin:0 auto;border:0;border-radius:14px;background:var(--pr,#F26A12);color:#fff;font-weight:800;font-size:16px;padding:14px;cursor:pointer}';
document.head.appendChild(s)}
/* pick(kind,{title,sub,list,cta,onDone}) kind: 'agent'|'prac' */
function pick(kind,o){o=o||{};css();var sel=get(kind),list=o.list||all();var ov=document.createElement('div');ov.className='imvp';
  function card(n){return '<div class="vc'+(sel===n?' sel':'')+'" data-n="'+n+'"><span class="gt'+(gender(n)==='M'?' m':'')+'">'+(gender(n)==='F'?'Female':'Male')+'</span><span class="ck">✓</span><img class="ph" src="'+photo(n)+'" alt="'+n+'" loading="lazy"><b>'+n+'</b><small>'+esc(T[n]||'')+'</small><button type="button" class="hear">▶ Hear voice</button></div>'}
  var fem=list.filter(function(n){return gender(n)==='F'}),mal=list.filter(function(n){return gender(n)==='M'});
  ov.innerHTML='<div class="vh"><button class="vb" type="button" aria-label="Back">‹</button><b>'+esc(o.title||'Agent voice')+'</b></div><p class="vs">'+esc(o.sub||'Tap a card to choose, tap ▶ to hear it.')+'</p>'+(fem.length?'<h3>Female voices</h3><div class="vg">'+fem.map(card).join('')+'</div>':'')+(mal.length?'<h3>Male voices</h3><div class="vg">'+mal.map(card).join('')+'</div>':'')+'<div class="vf"><button type="button" class="go">'+esc(o.cta||'Use this voice')+'</button></div>';
  document.body.appendChild(ov);
  function close(){stop();ov.remove()}
  ov.querySelector('.vb').onclick=function(){close();o.onCancel&&o.onCancel()};
  ov.querySelector('.go').onclick=function(){set(kind,sel);close();o.onDone&&o.onDone(sel)};
  [].forEach.call(ov.querySelectorAll('.vc'),function(c){var n=c.dataset.n;
    c.onclick=function(e){if(e.target.classList.contains('hear'))return;sel=n;[].forEach.call(ov.querySelectorAll('.vc'),function(x){x.classList.toggle('sel',x===c)})};
    c.querySelector('.hear').onclick=function(e){e.stopPropagation();var b=this;[].forEach.call(ov.querySelectorAll('.hear'),function(x){x.className='hear';x.textContent='▶ Hear voice'});
      if(!enabled()){b.textContent='Voice not available';return}
      b.className='hear pl';b.textContent='Loading…';
      say("Hello, I am "+n+". I will be your IELTS Master voice. Let's practise together.",{voice:n,onstart:function(){b.textContent='Playing…'}}).then(function(){b.className='hear';b.textContent='▶ Hear voice'},function(){b.className='hear';b.textContent='Not available now'})}});
  return ov}
window.IMVoice={F:F,M:M,T:T,PRAC:PRAC,MOCK:MOCK,all:all,get:get,set:set,gender:gender,photo:photo,enabled:enabled,say:say,speak:speak,stop:stopAll,oldSpeak:oldSpeak,pick:pick};
})();
