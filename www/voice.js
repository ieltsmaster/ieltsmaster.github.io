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
function pcm(b64){var bin=atob(b64),n=bin.length>>1,f=new Float32Array(n);for(var i=0;i<n;i++){var v=bin.charCodeAt(2*i)|(bin.charCodeAt(2*i+1)<<8);if(v&32768)v-=65536;f[i]=v/32768}
  /* trim near-silent tail, soft fade in/out so there is no click or pop, add 120 ms of silence */
  /* cut the hiss/noise tail: keep up to the last 20 ms window that is louder than ~6% of the loudest window, then fade out over 100 ms */
  var W=480,pk=0,rs=[];for(var w=0;w+W<=n;w+=W){var sq=0;for(var j=0;j<W;j++)sq+=f[w+j]*f[w+j];var r=Math.sqrt(sq/W);rs.push(r);if(r>pk)pk=r}
  var th=Math.max(.004,pk*.06),le=0;for(var k=rs.length-1;k>=0;k--){if(rs[k]>th){le=(k+1)*W;break}}
  var e=Math.min(n,Math.max(2400,le+1200)),o=new Float32Array(e+1440),fi=Math.min(360,e>>1),fo=Math.min(2400,e>>1);
  for(i=0;i<e;i++){var g=1;if(i<fi)g=i/fi;else if(i>e-fo)g=(e-i)/fo;o[i]=f[i]*g}
  return o}
/* ---- model discovery (names change over time: read the list from the server, never hard-code) ---- */
var MK=null;
function verOf(n){var m=/gemini-(\d+(?:\.\d+)?)/.exec(n)||/(\d+(?:\.\d+)?)/.exec(n);return m?parseFloat(m[1]):0}
function rankM(a){return a.sort(function(x,y){return (verOf(y)-verOf(x))||((/lite/.test(y)?1:0)-(/lite/.test(x)?1:0))||((/preview|exp/.test(x)?1:0)-(/preview|exp/.test(y)?1:0))})}
function models(){
  if(MK)return Promise.resolve(MK);
  try{var c=JSON.parse(lsg('im_mdl3')||'null');if(c&&Date.now()-c.t<432e5&&c.tts&&c.tts.length&&c.chat&&c.chat.length){MK=c;return Promise.resolve(c)}}catch(e){}
  var fb={t:Date.now(),tts:['gemini-2.5-flash-preview-tts','gemini-2.5-pro-preview-tts'],live:['gemini-2.5-flash-native-audio-preview-12-2025','gemini-live-2.5-flash-preview'],chat:['gemini-2.5-flash','gemini-2.5-flash-lite']};
  return IMAI.fetch('models?pageSize=1000',{}).then(function(r){return r.json()}).then(function(j){
    var all=(j.models||[]).map(function(x){return {n:String(x.name).replace('models/',''),g:x.supportedGenerationMethods||[]}});
    function has(x,m){return x.g.indexOf(m)>=0}
    var tts=rankM(all.filter(function(x){return has(x,'generateContent')&&/tts/.test(x.n)}).map(function(x){return x.n}));
    var live=rankM(all.filter(function(x){return has(x,'bidiGenerateContent')&&/live|native-audio/.test(x.n)&&!/translate|transcribe|duplex|lyria/.test(x.n)}).map(function(x){return x.n}));
    var chat=all.filter(function(x){return has(x,'generateContent')&&/^gemini-[\d.]+-flash/.test(x.n)&&!/tts|image|live|audio|embed|transcribe|translate|robot|computer|omni|banana|thinking|exp|vision/.test(x.n)}).map(function(x){return x.n});
    chat=rankM(chat);var top=chat[0],lite=chat.filter(function(n){return /lite/.test(n)})[0];if(lite&&top&&verOf(lite)>=verOf(top)-0.5)chat=[lite].concat(chat.filter(function(n){return n!==lite}));
    var o={t:Date.now(),tts:tts.length?tts.slice(0,3):fb.tts,live:live.length?live.slice(0,4):fb.live,chat:chat.length?chat.slice(0,4):fb.chat};
    MK=o;try{localStorage.setItem('im_mdl3',JSON.stringify(o))}catch(e){}return o
  }).catch(function(){MK=fb;return fb});
}
function fetchAudio(text,voice,style){
  var key=voice+'|'+style+'|'+text;if(cache[key])return Promise.resolve(cache[key]);
  var body=JSON.stringify({contents:[{parts:[{text:(style?style+': ':'')+text}]}],generationConfig:{responseModalities:['AUDIO'],speechConfig:{voiceConfig:{prebuiltVoiceConfig:{voiceName:voice}}}}});
  return models().then(function(m){
    var list=m.tts.slice(0,3);
    function one(i){
      if(i>=list.length)throw new Error('no tts');
      var tmo=new Promise(function(_,rej){setTimeout(function(){rej(new Error('tts timeout'))},i?8000:10000)});
      return Promise.race([IMAI.fetch('models/'+list[i]+':generateContent',{method:'POST',headers:{'content-type':'application/json'},body:body}).then(function(r){return r.json().then(function(j){return {r:r,j:j}})}),tmo]).then(function(o){
        var p=(((o.j.candidates||[])[0]||{}).content||{}).parts||[],d=null;p.forEach(function(x){if(x.inlineData&&!d)d=x.inlineData});
        if(!d||!d.data){if(o.r.status===401||o.r.status===403)throw new Error('auth');return one(i+1)}
        var f=pcm(d.data);var ks=Object.keys(cache);if(ks.length>30)cache={};cache[key]=f;return f
      },function(e){if(String(e&&e.message)==='auth')throw e;return one(i+1)});
    }
    return one(0);
  });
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


/* ---- streaming chat: onText(fullTextSoFar) is called while the answer is being written ---- */
function stream(prompt,img,onText){
  return models().then(function(m){
    var list=m.chat.slice(0,3),parts=img?[{inline_data:{mime_type:img.mimeType,data:img.data}},{text:prompt}]:[{text:prompt}],lastErr=null;
    function go(i,lvl){
      if(i>=list.length){var e=new Error('stream failed');e.nostream=1;throw lastErr&&lastErr.fatal?lastErr:e}
      var gc={maxOutputTokens:6000};if(lvl)gc.thinkingConfig={thinkingLevel:lvl};
      return IMAI.fetch('models/'+list[i]+':streamGenerateContent?alt=sse',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({contents:[{role:'user',parts:parts}],generationConfig:gc})}).then(function(r){
        if(!r.ok||!r.body||!r.body.getReader){return r.text().then(function(t){var msg=t.slice(0,200);
          if(r.status===400&&/think|level/i.test(msg)&&lvl)return go(i,lvl==='minimal'?'low':null);
          if(r.status===401||r.status===403&&/API key|login|unauthorized/i.test(msg)){var f=new Error(msg);f.fatal=1;lastErr=f;throw f}
          if(r.status===404&&/not allowed/i.test(msg)){var e=new Error('nostream');e.nostream=1;throw e}
          lastErr=new Error(msg);return go(i+1,'minimal')})}
        var rd=r.body.getReader(),dec=new TextDecoder(),buf='',full='',got=false;
        function pump(){return rd.read().then(function(o){
          if(o.value)buf+=dec.decode(o.value,{stream:true});
          var lines=buf.split('\n');buf=o.done?'':lines.pop();
          lines.forEach(function(ln){ln=ln.trim();if(ln.indexOf('data:')!==0)return;var d=ln.slice(5).trim();if(!d||d==='[DONE]')return;
            try{var j=JSON.parse(d),ps=(((j.candidates||[])[0]||{}).content||{}).parts||[];ps.forEach(function(p){if(p.text&&!p.thought){full+=p.text;got=true}});if(got)onText(full)}catch(e){}});
          if(o.done){if(!full)throw new Error('empty');return full}
          return pump()})}
        return pump();
      },function(e){if(e&&(e.nostream||e.fatal))throw e;lastErr=e;return go(i+1,'minimal')});
    }
    return go(0,'minimal');
  });
}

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
window.IMVoice={stream:stream,models:models,pcm:function(t,v){return fetchAudio(t,v||get('prac'),'')},F:F,M:M,T:T,PRAC:PRAC,MOCK:MOCK,all:all,get:get,set:set,gender:gender,photo:photo,enabled:enabled,say:say,speak:speak,stop:stopAll,oldSpeak:oldSpeak,pick:pick};
})();
