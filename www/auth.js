/* IELTS Master - login gate (Firebase Authentication). Email+password, username, Google. */
(function(){
'use strict';
var CFG={apiKey:"AIzaSyC8gIuDmFcTJrm7R8bJmR6_ZlndkuO9LR0",authDomain:"ielts-master-858b2.firebaseapp.com",projectId:"ielts-master-858b2",storageBucket:"ielts-master-858b2.firebasestorage.app",messagingSenderId:"113605510164",appId:"1:113605510164:web:bd41e1ebfd221f52385301",measurementId:"G-CVB9WDFTVP"};
var V='10.12.2',BASE='https://www.gstatic.com/firebasejs/'+V+'/';
var native=!!(window.Capacitor&&(Capacitor.isNativePlatform?Capacitor.isNativePlatform():Capacitor.getPlatform&&Capacitor.getPlatform()!=='web'));
function g(k){try{return localStorage.getItem(k)}catch(e){return null}}
function s(k,v){try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}}
var auth=null,gate=null;
var BRIDGE='https://ieltsmaster.github.io/google-bridge.html';
window.IM_AI_PROXY='https://ielts-ai.sagarpaulsagar07.workers.dev';/* paste the Cloudflare Worker URL here (see worker/README-bn.md) */
window.IMAI={on:function(){return !!window.IM_AI_PROXY},
 fetch:function(path,init){init=init||{};init.headers=init.headers||{};
  /* own-key mode (agent settings): use the user's own Gemini keys directly, with automatic failover; no daily limit */
  var _ks=[];try{_ks=JSON.parse(g('im_gkeys')||'[]')}catch(e){}if(g('ielts_gkey')&&_ks.indexOf(g('ielts_gkey'))<0)_ks.unshift(g('ielts_gkey'));
  var _C0=window.IMCfg||{},_over=_C0.aiLimit>0&&!window.__mockRun&&window.IMSync&&IMSync.aiToday&&IMSync.aiToday()>=_C0.aiLimit&&!(window.IMUser&&IMUser.prime&&IMUser.prime.until>Date.now());
  if(_ks.length&&!init.__noOwn&&(g('im_ai_own')==='1'||_over)){return (function tryK(i){var h={};for(var q in init.headers)h[q]=init.headers[q];h['x-goog-api-key']=_ks[i];delete h.authorization;var ni={};for(var z in init)ni[z]=init[z];ni.headers=h;
   return fetch('https://generativelanguage.googleapis.com/v1beta/'+path,ni).then(function(r){if((r.status===429||r.status===403||r.status===401||r.status===400&&false)&&i+1<_ks.length)return tryK(i+1);
    if(r.ok&&/generateContent/.test(path)&&!/stream/i.test(path)){try{var kk=_ks[i].slice(-6);r.clone().json().then(function(j){var u=j&&j.usageMetadata;if(u&&u.totalTokenCount){var m={};try{m=JSON.parse(g('im_gtok')||'{}')}catch(e){}m[kk]=(m[kk]||0)+u.totalTokenCount;s('im_gtok',JSON.stringify(m))}}).catch(function(){})}catch(e){}}
    /* every own key failed: fall back to the admin (IELTS Master AI) key so practice never stops */
    if(!r.ok&&(r.status===429||r.status===403||r.status===401)&&window.IM_AI_PROXY){var i2={};for(var z2 in init)i2[z2]=init[z2];i2.headers=init.headers;i2.__noOwn=true;return window.IMAI.fetch(path,i2)}
    return r})})(0)}
  var C=window.IMCfg||{};if(C.aiOn===false)return Promise.resolve(new Response(JSON.stringify({error:{message:'AI is switched off right now. Try again later.'}}),{status:503}));
  if(!/tts/.test(path)&&C.aiLimit>0&&!window.__mockRun&&!(window.IMSync&&IMSync.viewer&&IMSync.viewer())&&window.IMSync&&IMSync.aiToday&&IMSync.aiToday()>=C.aiLimit&&!(window.IMUser&&IMUser.prime&&IMUser.prime.until>Date.now()))return Promise.resolve(new Response(JSON.stringify({error:{message:'The daily AI usage limit ('+C.aiLimit+' uses) is over. Try again tomorrow or get Prime.'}}),{status:429}));
  if(/generateContent/.test(path)&&!/tts/.test(path)&&window.IMSync&&IMSync.aiUse)IMSync.aiUse();
  var C=window.IMCfg||{};if(C.aiOn===false)return Promise.resolve(new Response(JSON.stringify({error:{message:'AI is switched off right now. Try again later.'}}),{status:503}));
  if(C.aiLimit>0&&!window.__mockRun&&window.IMSync&&IMSync.aiToday&&IMSync.aiToday()>=C.aiLimit&&!(window.IMUser&&IMUser.prime&&IMUser.prime.until>Date.now()))return Promise.resolve(new Response(JSON.stringify({error:{message:'The daily AI usage limit ('+C.aiLimit+' uses) is over. Try again tomorrow or get Prime.'}}),{status:429}));
  if(/generateContent/.test(path)&&window.IMSync&&IMSync.aiUse)IMSync.aiUse();
  if(window.IM_AI_PROXY){var a=window.IMAuth&&IMAuth.token?IMAuth.token():Promise.resolve(null);
   return a.then(function(tk){if(!tk)return new Response(JSON.stringify({error:{message:'Please log in (unauthorized)'}}),{status:401});init.headers.authorization='Bearer '+tk;return fetch(window.IM_AI_PROXY.replace(/\/$/,'')+'/v1beta/'+path,init)})}
  var k=g('ielts_gkey')||'';init.headers['x-goog-api-key']=k;return fetch('https://generativelanguage.googleapis.com/v1beta/'+path,init)}};
window.IMAuth={login:function(){mode='in';render()},token:function(){var u=auth&&auth.currentUser;return u?u.getIdToken():Promise.resolve(null)},user:function(){return auth&&auth.currentUser||null},email:function(){return g('im_auth_email')||''},logout:function(){var d=function(){s('im_auth_uid',null);s('im_auth_email',null);location.reload()};if(auth)auth.signOut().then(d,d);else d()}};

var css=document.createElement('style');css.textContent='#authgate{position:fixed;inset:0;z-index:999;overflow:hidden;background:#fff;color:#1B2440;font-family:"Plus Jakarta Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-tap-highlight-color:transparent}'+
'#authgate .ac{position:relative;height:100vh;height:100dvh;display:flex;flex-direction:column;overflow:hidden}#authgate .dh{display:none}'+
'#authgate .mn{flex:1;min-height:0;display:flex;flex-direction:column}'+
'#authgate .ah{flex:1 1 auto;min-height:0;background:linear-gradient(160deg,#FF6A1A,#FF8A2B 55%,#FFA23D);color:#fff;border-radius:0 0 34px 34px;display:flex;flex-direction:column;align-items:center;padding:max(14px,env(safe-area-inset-top,0px)) 16px 0;text-align:center;position:relative;overflow:hidden}'+
'#authgate .ah:before{content:"";position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 70%,rgba(255,255,255,.07) 0 6deg,transparent 6deg 16deg)}#authgate .ah>*{position:relative}'+
'#authgate .lgo{display:flex;align-items:center;gap:10px;font-weight:800;font-size:18px}#authgate .lgo img{width:40px;height:40px;border-radius:12px;background:#fff}'+
'#authgate .wl{display:flex;flex-direction:column;gap:1px;margin-top:6px}#authgate .wl b{font-family:"Bricolage Grotesque",inherit;font-size:20px;line-height:1.15;letter-spacing:-.01em}#authgate .wl span{font-size:12.5px;opacity:.92}'+
'#authgate .hw{flex:1;min-height:0;width:100%;display:flex;justify-content:center;align-items:flex-end;margin-top:4px}#authgate .lh2{position:relative;height:100%;max-height:260px;aspect-ratio:1.5}#authgate .bub{display:none}'+
'#authgate .lh2 .lhg{position:absolute;inset:6% 8% 0;border-radius:50%;background:radial-gradient(rgba(255,217,168,.65),transparent 70%)}#authgate .lh2 .lx{position:absolute;height:auto;filter:drop-shadow(0 10px 14px rgba(120,40,0,.22))}'+
'#authgate .lh2 .dk{left:10%;bottom:0;width:36%}#authgate .lh2 .ph{right:10%;top:0;width:34%}#authgate .lh2 .hp{left:0;top:12%;width:15%}#authgate .lh2 .bk{left:0;bottom:24%;width:17%}#authgate .lh2 .pn{left:13%;bottom:4%;width:10%}#authgate .lh2 .ck{right:0;top:26%;width:11%}#authgate .lh2 .tr{right:0;bottom:6%;width:12%}'+
'#authgate .lh2 .st{position:absolute;width:5%}#authgate .lh2 .st svg{width:100%;height:auto;display:block}#authgate .lh2 .s1{left:14%;top:6%}#authgate .lh2 .s2{left:47%;top:2%;width:6%}#authgate .lh2 .s3{right:6%;bottom:36%}'+
'@media(prefers-reduced-motion:no-preference){#authgate .lh2 .dk{animation:imfl 5s ease-in-out infinite}#authgate .lh2 .hp,#authgate .lh2 .bk,#authgate .lh2 .ck,#authgate .lh2 .tr{animation:imfl 4s ease-in-out infinite}@keyframes imfl{50%{transform:translateY(-6px)}}}'+
'#authgate .ab{flex:0 0 auto;padding:14px 18px calc(10px + env(safe-area-inset-bottom,0px));position:relative;text-align:left}#authgate .ab h2{font-family:"Bricolage Grotesque",inherit;font-size:24px;font-weight:800;margin:2px 0 8px;letter-spacing:-.02em;color:#1B2440}#authgate .ds{display:none}'+
'#authgate form{display:flex;flex-direction:column;gap:9px}#authgate label{display:block;font-size:13px;font-weight:700;margin:0 0 5px;color:#1B2440}'+
'#authgate .fi{display:flex;align-items:center;gap:8px;border:1.5px solid #E8DDD2;border-radius:14px;background:#fff;padding:0 12px;height:46px;color:#8A93A8}#authgate .fi:focus-within{border-color:#F26A12;box-shadow:0 0 0 3px #FFE6D2}'+
'#authgate .fi input{flex:1;min-width:0;border:0;outline:0;font-size:16px;background:transparent;color:#1B2440;height:100%;padding:0;font-family:inherit}#authgate .fi button{border:0;background:none;color:#8A93A8;padding:4px;display:flex}'+
'#authgate .fg{text-align:right;margin:0}#authgate .lk{background:none;border:0;color:#F26A12;font-size:13.5px;font-weight:800;padding:2px 0}'+
'#authgate .pb{width:100%;height:50px;border:0;border-radius:14px;background:#F26A12;color:#fff;font-size:16px;font-weight:800;box-shadow:0 8px 18px rgba(242,106,18,.3);display:flex;align-items:center;justify-content:center;gap:8px;font-family:inherit}#authgate .pb:disabled{opacity:.6}'+
'#authgate .or{display:flex;align-items:center;gap:12px;color:#8A93A8;font-size:13px;margin:10px 0}#authgate .or:before,#authgate .or:after{content:"";flex:1;height:1px;background:#EFE5DB}'+
'#authgate .gb{width:100%;height:46px;border:1.5px solid #E8DDD2;border-radius:14px;background:#fff;color:#1B2440;font-size:15.5px;font-weight:800;display:flex;align-items:center;justify-content:center;gap:10px;font-family:inherit}'+
'#authgate #axc{position:absolute;right:14px;top:10px;width:38px;height:38px;border-radius:50%;border:1px solid #EFE5DB;background:#fff;font-size:16px;color:#1B2440;z-index:3}'+
'#authgate .er{color:#DC2626;font-size:13px;margin:0;min-height:2px;line-height:1.45}'+
'#authgate .sw{margin:10px 0 0;font-size:13.5px;color:#4A5570;text-align:center}#authgate .sw button{background:none;border:0;color:#F26A12;font-weight:800;font-size:13.5px;padding:0 0 0 4px}#authgate .ft{display:none}'+
'#authgate .gb{flex-direction:row}#authgate .gb svg{flex:none;display:block}#authgate .ab h2{font-size:20px;margin:0 0 6px}#authgate .fi{height:42px}#authgate .pb{height:46px}#authgate .gb{height:42px}#authgate .or{margin:6px 0}#authgate .sw{margin:6px 0 0}#authgate form{gap:6px}#authgate label{margin:0 0 3px}#authgate .ab{padding-top:10px}'+
'@media(min-width:821px){#authgate .ab h2{font-size:28px;margin:0}#authgate .fi{height:46px}#authgate .pb{height:50px}#authgate .gb{height:46px}#authgate form{gap:9px}#authgate{background:#fff}#authgate .dh{display:flex;justify-content:space-between;align-items:center;padding:14px clamp(20px,5vw,64px);background:#fff;border-bottom:1px solid #EFE5DB;flex:0 0 auto}#authgate .dh .l{display:flex;align-items:center;gap:12px;font-weight:800;font-size:21px}#authgate .dh .l img{width:40px;height:40px;border-radius:12px}#authgate .dh .l i{font-style:normal;color:#F26A12;font-weight:700;font-size:19px;border-left:1.5px solid #EFE5DB;padding-left:12px}#authgate .dh .nv{display:flex;gap:28px}#authgate .dh a{color:#1B2440;font-weight:500;cursor:pointer;text-decoration:none}'+
'#authgate .mn{display:grid;grid-template-columns:minmax(380px,520px) 1fr;gap:clamp(16px,4vw,60px);align-items:center;padding:clamp(16px,4vh,48px) clamp(20px,5vw,64px);background:linear-gradient(135deg,#FF6A1A,#FF8A2B 55%,#FFA23D);position:relative}#authgate .mn:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.08) 0 1px,transparent 1px 48px),repeating-linear-gradient(90deg,rgba(255,255,255,.08) 0 1px,transparent 1px 48px)}#authgate .mn>*{position:relative}'+
'#authgate .ab{order:1;background:#fff;border-radius:28px;padding:clamp(20px,4vh,34px);box-shadow:0 24px 60px rgba(120,40,0,.25);max-height:100%;overflow:auto}#authgate .ab h2{font-size:28px;margin:0}#authgate .ds{display:block;color:#6B7690;margin:4px 0 14px;font-size:15px}#authgate .ah{order:2;background:none;border-radius:0;padding:0;height:100%}#authgate .ah:before{display:none}#authgate .ah .lgo,#authgate .ah .wl{display:none}#authgate .hw{align-items:center;margin:0;position:relative}#authgate .lh2{width:100%;height:auto;max-height:100%;aspect-ratio:1.3}#authgate .lh2 .dk{width:37%;left:16%}#authgate .lh2 .bk{left:3%;bottom:38%;width:15%}#authgate .lh2 .pn{left:12%}'+
'#authgate .bub{display:flex;position:absolute;top:2%;left:30%;gap:8px;background:#fff;color:#1B2440;border-radius:18px;padding:10px 14px;max-width:210px;font-weight:700;font-size:13.5px;box-shadow:0 12px 30px rgba(120,40,0,.25);z-index:2}#authgate #axc{top:76px}}';
document.head.appendChild(css);
if(!document.getElementById('imfont')){var fl=document.createElement('link');fl.id='imfont';fl.rel='stylesheet';fl.href='https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap';document.head.appendChild(fl)}

var mode='in';
function msg(e){var c=(e&&e.code)||'';var m={'auth/invalid-email':'The email is not valid.','auth/user-not-found':'No account with this email. Sign up first.','auth/wrong-password':'Wrong password.','auth/invalid-credential':'Wrong email or password.','auth/invalid-login-credentials':'Wrong email or password.','auth/email-already-in-use':'An account with this email already exists. Sign in.','auth/weak-password':'Password must be at least 6 characters.','auth/network-request-failed':'No or weak internet. Check and try again.','auth/too-many-requests':'Too many attempts. Try again in a while.','auth/popup-closed-by-user':'Google sign-in was cancelled.','auth/cancelled-popup-request':'Google sign-in was cancelled.','auth/unauthorized-domain':'This website address is not authorized in Firebase.','auth/operation-not-allowed':'This sign-in method is not enabled in Firebase.','auth/popup-blocked':'The browser blocked the popup. Allow popups.'}[c];return m||('Something went wrong ('+(c||(e&&e.message)||'unknown')+')')}

function render(){
 if(!gate){gate=document.createElement('div');gate.id='authgate';document.body.appendChild(gate)}
 var up=mode==='up',rs=mode==='reset';
 var MAIL='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',LOCK='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/></svg>',USR='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>',EYE='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',GG='<svg width="22" height="22" viewBox="0 0 48 48"><path fill="#FFC107" d="M43.6 20.1H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 8 3l5.7-5.7C34 6.1 29.3 4 24 4 13 4 4 13 4 24s9 20 20 20 20-9 20-20c0-1.3-.1-2.6-.4-3.9z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 8 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.1H42V20H24v8h11.3c-.8 2.2-2.2 4.1-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.6-.4-3.9z"/></svg>';
 var A=window.IMArt||{},im=function(c,k){return A[k]?'<img class="lx '+c+'" src="'+A[k]+'" alt="">':''},ST='<svg viewBox="0 0 24 24" fill="#FFF3D6"><path d="M12 1l2.6 8.4L23 12l-8.4 2.6L12 23l-2.6-8.4L1 12l8.4-2.6z"/></svg>';
 var ttl=rs?'Reset your password':up?'Welcome to IELTS Master':'Welcome back',sb=rs?'We will send you a reset link':up?'Create your free account and start practising':'Sign in to continue your IELTS journey';
 gate.innerHTML='<div class="ac"><header class="dh"><div class="l"><img src="icons/login-logo.png" alt=""><b>IELTS Master</b><i>Test Prep Platform</i></div><div class="nv"><a href="./" onclick="try{sessionStorage.setItem(\'im_lp_seen\',\'\')}catch(e){}">Visit Website</a></div></header><div class="mn"><div class="ah"><div class="lgo"><img src="icons/login-logo.png" alt="">IELTS Master</div><div class="wl"><b>'+ttl+'</b><span>'+sb+'</span></div><div class="hw"><div class="lh2"><i class="lhg"></i><span class="st s1">'+ST+'</span><span class="st s2">'+ST+'</span><span class="st s3">'+ST+'</span>'+im('hp','hp')+im('bk','bk')+im('pn','pen')+im('ck','ck')+im('tr','tr')+im('ph','phone')+im('dk','duck')+'</div><div class="bub"><span>'+(up?'Welcome! Ready to start your IELTS journey?':'Welcome back! Ready for your IELTS journey?')+'</span></div></div></div><div class="ab"><h2>'+(rs?'Reset password':up?'Create account':'Sign in')+'</h2><p class="ds">'+(rs?'Enter your email and we will send a password reset link':up?'Free to start. No card needed.':'Welcome back! Sign in to continue your IELTS journey.')+'</p>'+
 '<form id="af" novalidate>'+
 (up?'<label for="au">Username</label><div class="fi">'+USR+'<input id="au" placeholder="Your name" autocomplete="username" maxlength="30"></div>':'')+
 '<label for="ae">Email Address</label><div class="fi">'+MAIL+'<input id="ae" type="email" placeholder="example@gmail.com" autocomplete="email"></div>'+
 (rs?'':'<label for="ap">Password</label><div class="fi">'+LOCK+'<input id="ap" type="password" placeholder="At least 6 characters" autocomplete="'+(up?'new-password':'current-password')+'"><button type="button" id="ay" aria-label="Show password">'+EYE+'</button></div>')+
 (rs||up?'':'<div class="fg"><button type="button" class="lk" id="ar">Forgot password?</button></div>')+
 '<div class="er" id="aer"></div><button class="pb" id="ab" type="submit">'+(rs?'Send Reset Link':up?'Create Account':'Sign In')+' <span>→</span></button>'+
 (rs?'':'<div class="or">or continue with</div><button type="button" class="gb" id="ag">'+GG+' Continue with Google</button>')+
 '</form>'+(rs?'<p class="sw"><button type="button" id="al">← Back to Sign In</button></p>':'<p class="sw">'+(up?'Already have an account?':"Don't have an account?")+'<button type="button" id="al">'+(up?'Sign In':'Sign Up')+'</button></p>')+
 '</div></div></div>';
 if(window.IMGuest&&!gate.querySelector('#axc')){var xb=document.createElement('button');xb.type='button';xb.id='axc';xb.textContent='✕';xb.setAttribute('aria-label','Close');xb.onclick=function(){gate.remove();gate=null};gate.querySelector('.ac').appendChild(xb)}
 var er=function(t,ok){var e=gate.querySelector('#aer');e.textContent=t;e.style.color=ok?'#16A34A':'#DC2626'};
 var busy=function(b){gate.querySelector('#ab').disabled=b};
 gate.querySelector('#al').onclick=function(){mode=(mode==='in')?'up':'in';render()};
 var ar=gate.querySelector('#ar');if(ar)ar.onclick=function(){mode='reset';render()};
 var ay=gate.querySelector('#ay');if(ay)ay.onclick=function(){var i=gate.querySelector('#ap');i.type=i.type==='password'?'text':'password'};
 var ag=gate.querySelector('#ag');if(ag)ag.onclick=function(){er('');
  if(native){var B=window.Capacitor&&Capacitor.Plugins&&Capacitor.Plugins.Browser;if(!B){er('Google sign-in is not in this APK. Build and install a new APK.');return}er('Opening Google… you will return to the app after signing in.',1);B.open({url:BRIDGE+'?app=1'});return}
  var ua=navigator.userAgent||'';
  if(/FBAN|FBAV|FB_IAB|Instagram|Messenger|MicroMessenger|Line\/|TikTok|Snapchat|; wv\)|WhatsApp/i.test(ua)){
   er('Google sign-in does not work inside this app\'s built-in browser. Tap ⋮ (menu) → "Open in Chrome" / "Open in browser", then try again. Or use Email and Password below.');
   if(/Android/i.test(ua)&&!gate.querySelector('#aoc')){var ob=document.createElement('button');ob.type='button';ob.id='aoc';ob.className='gb';ob.style.marginTop='10px';ob.textContent='Open in Chrome';ob.onclick=function(){location.href='intent://'+location.host+location.pathname+location.search+'#Intent;scheme=https;package=com.android.chrome;end'};ag.parentNode.insertBefore(ob,ag.nextSibling)}
   return}
  var p=new firebase.auth.GoogleAuthProvider();p.setCustomParameters({prompt:'select_account'});
  auth.signInWithPopup(p).catch(function(e){var c=(e&&e.code)||'';
   if(c==='auth/popup-blocked'||c==='auth/operation-not-supported-in-this-environment'||c==='auth/web-storage-unsupported'||c==='auth/cancelled-popup-request'){er('Opening Google…',1);auth.signInWithRedirect(p).catch(function(e2){er(msg(e2))});return}
   if(c==='auth/popup-closed-by-user'){er('Google window was closed. Tap Continue with Google and finish the sign-in. If it keeps closing, open this site in Chrome.');return}
   er(msg(e)+(c?' ('+c+')':''))})};
 gate.querySelector('#af').onsubmit=function(ev){ev.preventDefault();er('');
  var em=gate.querySelector('#ae').value.trim(),pw=(gate.querySelector('#ap')||{}).value||'',un=(gate.querySelector('#au')||{}).value;
  if(!em){er('Enter your email.');return}
  if(rs){busy(true);auth.sendPasswordResetEmail(em).then(function(){er('Reset link sent. Check your email (including spam).',1);busy(false)},function(e){er(msg(e));busy(false)});return}
  if(up){un=(un||'').trim();if(un.length<3){er('Username must be at least 3 characters.');return}}
  if(pw.length<6){er('Password must be at least 6 characters.');return}
  busy(true);
  var p=up?auth.createUserWithEmailAndPassword(em,pw).then(function(c){s('im_name',JSON.stringify(un));return c.user.updateProfile({displayName:un})}):auth.signInWithEmailAndPassword(em,pw);
  p.catch(function(e){er(msg(e));busy(false)})};
}

function guestOn(){window.IMGuest=true;document.documentElement.classList.add('guest');if(!document.getElementById('gsi')){var b=document.createElement('button');b.id='gsi';b.type='button';b.textContent='Sign in';b.onclick=function(){window.IMAuth.login()};document.body.appendChild(b)}}
function enter(u){window.IMGuest=false;document.documentElement.classList.remove('guest');var gs=document.getElementById('gsi');if(gs)gs.remove();
 s('im_auth_uid',u.uid);s('im_auth_email',u.email||'');
 var last=g('im_auth_last');
 if(last&&last!==u.uid){/* different person on same device: start with clean local data */
  Object.keys(localStorage).forEach(function(k){if(k.indexOf('im_')===0&&k.indexOf('im_auth_')!==0&&k!=='im_ref_pending')localStorage.removeItem(k)});}
 s('im_auth_last',u.uid);
 if(u.displayName)s('im_name',JSON.stringify(u.displayName));
 if(gate){gate.remove();gate=null}
 window.dispatchEvent(new Event('imauth'));
}
function loadSDK(){return new Promise(function(res,rej){var a=document.createElement('script');a.src=BASE+'firebase-app-compat.js';a.onload=function(){var b=document.createElement('script');b.src=BASE+'firebase-auth-compat.js';b.onload=function(){var c=document.createElement('script');c.src=BASE+'firebase-firestore-compat.js';c.onload=res;c.onerror=res;document.head.appendChild(c)};b.onerror=rej;document.head.appendChild(b)};a.onerror=rej;document.head.appendChild(a)})}

window.addEventListener('imdeeplink',function(ev){try{var q=new URL(ev.detail).searchParams,t=q.get('idToken');var B=window.Capacitor&&Capacitor.Plugins&&Capacitor.Plugins.Browser;if(B&&B.close)B.close().catch(function(){});if(!t||!auth)return;auth.signInWithCredential(firebase.auth.GoogleAuthProvider.credential(t)).catch(function(e){var x=gate&&gate.querySelector('#aer');if(x){x.textContent=msg(e)}})}catch(e){}});
function start(){
 var known=g('im_auth_uid');
 if(!known){guestOn()}

 loadSDK().then(function(){
  firebase.initializeApp(CFG);auth=firebase.auth();try{auth.setPersistence(firebase.auth.Auth.Persistence.LOCAL)}catch(e){}auth.getRedirectResult().catch(function(e){var x=gate&&gate.querySelector('#aer');if(x)x.textContent=msg(e)+' ('+((e&&e.code)||'')+')'});
  auth.onAuthStateChanged(function(u){
   if(u){enter(u)}
   else{s('im_auth_uid',null);guestOn()}
  });
 }).catch(function(e){try{console.log('AUTHERR',e&&e.message||e&&e.type||e)}catch(_){}
  if(known){if(gate){gate.remove();gate=null}}/* offline: let a previously logged-in user in */
  else if(gate){gate.innerHTML='<div class="ac"><div class="box" style="text-align:center"><p class="s">Sign-in system failed to load. Turn on internet and retry.</p><button class="pb" onclick="location.reload()">Retry</button></div></div>'}
 });
}
if(document.body)start();else document.addEventListener('DOMContentLoaded',start);
})();
