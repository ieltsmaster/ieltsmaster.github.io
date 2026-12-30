/* IELTS Master - Admin panel (tabs: Dashboard, Users, Content, Inbox, AI, Prime, More). Needs sync.js + app.js */
(function(){
'use strict';
var H,S,db,D={users:null,att:null},tab='dash',CFG={};
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var DAY=864e5;
function esc(t){return H.esc(t==null?'':String(t))}
function css(){if($('#admcss'))return;var c=document.createElement('style');c.id='admcss';c.textContent=
'.adt{display:flex;gap:8px;overflow-x:auto;padding:2px 2px 10px;margin:0 -2px;scrollbar-width:none}.adt::-webkit-scrollbar{display:none}'+
'.adt button{flex:none;border:1.5px solid var(--bd,#E2E8F0);background:var(--cd,#fff);color:var(--tx);border-radius:999px;padding:9px 15px;font-size:13.5px;font-weight:700;font-family:inherit}.adt button.on{background:var(--pr,#2563EB);border-color:var(--pr,#2563EB);color:#fff}'+
'.adk{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}.adk .cd{margin:0;padding:14px}.adk small{display:block;color:var(--mu);font-size:12px;font-weight:700}.adk b{display:block;font-size:26px;font-weight:800;margin-top:3px}.adk em{font-style:normal;font-size:12px;color:var(--mu);font-weight:600}'+
'.adh{font-size:15px;font-weight:800;margin:16px 2px 8px;display:flex;align-items:center;justify-content:space-between}.adh small{font-weight:600;color:var(--mu);font-size:12px}'+
'.adbars{display:flex;align-items:flex-end;gap:4px;height:110px;padding:6px 2px 0}.adbars i{flex:1;background:var(--pr,#2563EB);border-radius:5px 5px 0 0;min-height:2px;opacity:.85;position:relative}.adbars i:hover{opacity:1}'+
'.adbl{display:flex;gap:4px;font-size:10px;color:var(--mu);margin-top:4px}.adbl span{flex:1;text-align:center;overflow:hidden}'+
'.adrow{display:flex;align-items:center;gap:12px;padding:11px 0;border-bottom:1px solid var(--bd,#EEF1F6)}.adrow:last-child{border:0}.adrow .nm{flex:1;min-width:0}.adrow .nm b{display:block;font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.adrow .nm span{display:block;font-size:12px;color:var(--mu);margin-top:1px;overflow:hidden;text-overflow:ellipsis}'+
'.adrow .rt{font-size:15px;font-weight:800;text-align:right}.adrow .rt small{display:block;font-size:11px;color:var(--mu);font-weight:600}'+
'.ada{width:38px;height:38px;border-radius:50%;background:var(--pr,#2563EB);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;flex:none}'+
'.adbg{display:inline-block;font-size:10.5px;font-weight:800;border-radius:6px;padding:2px 6px;margin-left:5px;vertical-align:middle}.adbg.r{background:#FEE2E2;color:#B91C1C}.adbg.g{background:#FEF3C7;color:#92400E}.adbg.b{background:#DBEAFE;color:#1D4ED8}.adbg.k{background:#DCFCE7;color:#166534}'+
'.adq{display:flex;gap:8px;margin-bottom:8px}.adq .ki{margin:0;flex:1}.adsel{border:1.5px solid var(--bd,#D5DBE8);border-radius:12px;background:var(--cd,#fff);color:var(--tx);padding:0 10px;height:44px;font-size:14px;font-family:inherit}'+
'.adg{display:grid;grid-template-columns:1fr 1fr;gap:8px}.adg button,.adbtn{border:1.5px solid var(--bd,#D5DBE8);background:var(--cd,#fff);color:var(--tx);border-radius:12px;padding:12px 8px;font-size:13.5px;font-weight:700;font-family:inherit}.adbtn.r{color:#DC2626;border-color:#FCA5A5}.adbtn.p{background:var(--pr,#2563EB);color:#fff;border-color:var(--pr,#2563EB)}'+
'.adsw{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:6px 0}.adsw b{font-size:14.5px}.adsw small{display:block;color:var(--mu);font-size:12px;margin-top:2px;font-weight:500}.adsw button{width:52px;height:30px;border-radius:999px;border:0;background:#CBD5E1;position:relative;flex:none}.adsw button:after{content:"";position:absolute;top:3px;left:3px;width:24px;height:24px;border-radius:50%;background:#fff;transition:.15s}.adsw button.on{background:#16A34A}.adsw button.on:after{left:25px}'+
'.adta{width:100%;box-sizing:border-box;min-height:90px;border:1.5px solid var(--bd,#D5DBE8);border-radius:12px;padding:10px;font:inherit;font-size:14px;background:var(--cd,#fff);color:var(--tx)}'+
'.adn{font-size:12.5px;color:var(--mu);line-height:1.6}.adc{display:flex;gap:6px;flex-wrap:wrap}.adc span{font-size:12px;background:var(--bg2,#EEF2FF);border-radius:8px;padding:4px 8px;font-weight:600}'+
'.adq input.adsel{min-width:0}@media(min-width:900px){.adk{grid-template-columns:repeat(4,1fr)}.adg{grid-template-columns:repeat(4,1fr)}}';
document.head.appendChild(c)}
function fnum(n,d){return n==null||isNaN(n)?'—':Number(n).toFixed(d==null?1:d)}
function dkey(ts){return new Date(ts).toISOString().slice(0,10)}
function ago(ts){if(!ts)return '—';var m=Math.floor((Date.now()-ts)/6e4);if(m<1)return 'এইমাত্র';if(m<60)return H.bn(m)+' মিনিট আগে';var h=Math.floor(m/60);if(h<24)return H.bn(h)+' ঘণ্টা আগে';return H.bn(Math.floor(h/24))+' দিন আগে'}
function avh(u,st){var ch=esc((u.name||u.email||'?').charAt(0).toUpperCase());return u.photo?'<div class="ada" style="background:url('+u.photo+') center/cover;'+(st||'')+'"></div>':'<div class="ada" style="'+(st||'')+'">'+ch+'</div>'}
function isPrime(u){return u&&u.prime&&u.prime.until>Date.now()}
function log(action){try{db.collection('adminlog').add({ts:Date.now(),by:IMAuth.email(),action:action})}catch(e){}}
function saveCfg(patch,msg){return db.collection('config').doc('app').set(patch,{merge:true}).then(function(){window.IMCfg=Object.assign(window.IMCfg||{},patch);CFG=window.IMCfg;if(msg)H.toast(msg)}).catch(function(e){H.toast('সেভ হয়নি: '+((e&&e.code)||e))})}
function csv(name,rows){var t=rows.map(function(r){return r.map(function(c){c=c==null?'':String(c);return /[",\n]/.test(c)?'"'+c.replace(/"/g,'""')+'"':c}).join(',')}).join('\n');dl(name,'﻿'+t,'text/csv')}
function dl(name,text,type){var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:type||'text/plain'}));a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){a.remove()},500)}
function sk(){return '<div class="sk"></div><div class="sk"></div><div class="sk s2"></div>'}
function load(force){
 if(!force&&D.users&&D.att)return Promise.resolve();
 return Promise.all([db.collection('users').get(),db.collectionGroup('hist').get()]).then(function(r){
  D.users=r[0].docs.map(function(d){var x=d.data();x.uid=d.id;return x});
  var um={};D.users.forEach(function(u){um[u.uid]=u});
  D.att=r[1].docs.map(function(d){var x=d.data();x.uid=d.ref.parent.parent.id;x.user=um[x.uid]||{};return x}).sort(function(a,b){return (b.ts||0)-(a.ts||0)});
  return db.collection('config').doc('app').get().then(function(c){window.IMCfg=Object.assign(window.IMCfg||{},c.exists?c.data():{});CFG=window.IMCfg})
 })}

/* ================= shell ================= */
var TABS=[['dash','📊 ড্যাশবোর্ড'],['users','👥 ইউজার'],['content','📚 কনটেন্ট'],['inbox','📣 ইনবক্স'],['ai','🤖 AI'],['prime','⭐ Premium'],['perm','🛡️ Admin পারমিশন'],['mockt','🎓 Mock Test'],['refer','🎁 রেফারেল'],['more','⚙️ আরও']];
function open(h){
 H=h;S=h.s;db=IMSync.db();CFG=window.IMCfg||{};css();
 S.innerHTML='<div class="in wide">'+H.head('অ্যাডমিন প্যানেল',IMAuth.email())+'<div class="adt" id="adt">'+TABS.map(function(t){return '<button type="button" data-t="'+t[0]+'"'+(t[0]===tab?' class="on"':'')+'>'+t[1]+'</button>'}).join('')+'</div><div id="adb">'+sk()+'</div></div>';
 H.wireBack(S);
 $$('#adt button',S).forEach(function(b){b.onclick=function(){tab=b.dataset.t;$$('#adt button',S).forEach(function(x){x.classList.toggle('on',x===b)});render()}});
 render()}
function render(){
 var b=$('#adb',S);b.innerHTML=sk();
 load().then(function(){var f={dash:rDash,users:rUsers,content:rContent,inbox:rInbox,ai:rAI,prime:rPrime,perm:rPerm,mockt:rMockT,refer:rRefer,more:rMore}[tab];f(b)}).catch(function(e){b.innerHTML='<div class="cd note">লোড হয়নি: '+esc((e&&e.code)||e)+'<br>Firestore চালু ও Rules Publish করা আছে কিনা দেখুন।</div>'})}
function main(){return IMSync.admin()}
function guard(){if(!main()){H.toast('এটা শুধু মূল অ্যাডমিন করতে পারবেন');return false}return true}

/* ================= dashboard ================= */
var dmode='d';
function rDash(b){
 var U=D.users,A=D.att,now=Date.now();
 var act=U.filter(function(u){return now-(u.lastSeen||0)<DAY}).length,newW=U.filter(function(u){return now-(u.createdAt||0)<7*DAY}).length,prime=U.filter(isPrime).length;
 var bands=A.filter(function(a){return a.band}).map(function(a){return a.band}),avg=bands.length?bands.reduce(function(x,y){return x+y},0)/bands.length:null;
 /* usage chart */
 var n=dmode==='d'?14:dmode==='w'?12:12,keys=[],lab=[];
 for(var i=n-1;i>=0;i--){var t=new Date(now-(dmode==='d'?i*DAY:dmode==='w'?i*7*DAY:i*30*DAY));keys.push(dmode==='m'?t.toISOString().slice(0,7):dmode==='w'?'w'+Math.floor((now-t)/(7*DAY)):dkey(t));lab.push(dmode==='m'?(t.getMonth()+1):dmode==='w'?'':t.getDate())}
 var cnt={};A.forEach(function(a){var k;if(dmode==='d')k=dkey(a.ts||0);else if(dmode==='m')k=new Date(a.ts||0).toISOString().slice(0,7);else k='w'+Math.floor((now-(a.ts||0))/(7*DAY));cnt[k]=(cnt[k]||0)+1});
 var vals=keys.map(function(k){return cnt[k]||0}),mx=Math.max.apply(0,vals.concat([1]));
 /* by test */
 var T={};A.forEach(function(a){var k=a.title||a.mod;var t=T[k]||(T[k]={n:k,c:0,corr:0,tot:0,mod:a.mod});t.c++;if(a.total){t.corr+=a.correct||0;t.tot+=a.total}});
 var tl=Object.keys(T).map(function(k){return T[k]}),pop=tl.slice().sort(function(a,b){return b.c-a.c}).slice(0,5),hard=tl.filter(function(t){return t.tot>0&&t.c>=2}).map(function(t){t.acc=t.corr/t.tot;return t}).sort(function(a,b){return a.acc-b.acc}).slice(0,5);
 /* leaderboard */
 var L={};A.forEach(function(a){if(!a.band)return;var l=L[a.uid]||(L[a.uid]={u:a.user,uid:a.uid,s:0,c:0,best:0});l.s+=a.band;l.c++;l.best=Math.max(l.best,a.band)});
 var lb=Object.keys(L).map(function(k){var l=L[k];l.avg=l.s/l.c;return l}).sort(function(a,b){return b.avg-a.avg||b.c-a.c}).slice(0,10);
 var mods={};A.forEach(function(a){mods[a.mod]=(mods[a.mod]||0)+1});
 b.innerHTML='<div class="adk"><div class="cd"><small>মোট ইউজার</small><b>'+H.bn(U.length)+'</b><em>নতুন (৭ দিন): '+H.bn(newW)+'</em></div><div class="cd"><small>আজ সক্রিয়</small><b>'+H.bn(act)+'</b><em>২৪ ঘণ্টায়</em></div><div class="cd"><small>মোট টেস্ট/প্র্যাকটিস</small><b>'+H.bn(A.length)+'</b><em>গড় Band '+fnum(avg)+'</em></div><div class="cd"><small>Prime ইউজার</small><b>'+H.bn(prime)+'</b><em>চালু আছে</em></div></div>'+
 '<div class="cd"><div class="adh" style="margin-top:0">ব্যবহারের গ্রাফ<span><select class="adsel" id="dm" style="height:34px"><option value="d">দিন</option><option value="w">সপ্তাহ</option><option value="m">মাস</option></select></span></div><div class="adbars">'+vals.map(function(v,i){return '<i style="height:'+Math.max(2,v/mx*100)+'%" title="'+v+'"></i>'}).join('')+'</div><div class="adbl">'+lab.map(function(l){return '<span>'+l+'</span>'}).join('')+'</div></div>'+
 '<div class="adh">মডিউল অনুযায়ী</div><div class="adc">'+Object.keys(mods).map(function(k){return '<span>'+esc(k)+': '+H.bn(mods[k])+'</span>'}).join('')+'</div>'+
 '<div class="adh">🔥 সবচেয়ে বেশি দেওয়া টেস্ট</div><div class="cd">'+(pop.length?pop.map(function(t){return '<div class="adrow"><div class="nm"><b>'+esc(t.n)+'</b><span>'+esc(t.mod)+'</span></div><div class="rt">'+H.bn(t.c)+'<small>বার</small></div></div>'}).join(''):'<div class="adn">এখনো তথ্য নেই</div>')+'</div>'+
 '<div class="adh">😓 সবচেয়ে কঠিন টেস্ট <small>(সবচেয়ে কম সঠিক %)</small></div><div class="cd">'+(hard.length?hard.map(function(t){return '<div class="adrow"><div class="nm"><b>'+esc(t.n)+'</b><span>'+H.bn(t.c)+' বার দেওয়া</span></div><div class="rt">'+Math.round(t.acc*100)+'%<small>সঠিক</small></div></div>'}).join(''):'<div class="adn">অন্তত ২ জনের দেওয়া টেস্ট হলে দেখাবে</div>')+'</div>'+
 '<div class="adh">🏆 লিডারবোর্ড <small>(গড় Band)</small></div><div class="cd">'+(lb.length?lb.map(function(l,i){return '<div class="adrow" data-u="'+esc(l.uid)+'" style="cursor:pointer"><div class="ada">'+(i+1)+'</div><div class="nm"><b>'+esc(l.u.name||l.u.email||'—')+'</b><span>'+H.bn(l.c)+'টি টেস্ট · সেরা '+fnum(l.best)+'</span></div><div class="rt">'+fnum(l.avg)+'</div></div>'}).join(''):'<div class="adn">এখনো তথ্য নেই</div>')+'</div>'+
 '<div class="adh">⬇️ ডেটা নামান</div><div class="adg"><button type="button" id="ex1">ইউজার (CSV)</button><button type="button" id="ex2">সব টেস্ট (CSV)</button></div><button class="adbtn" style="width:100%;margin-top:8px" id="rf" type="button">🔄 নতুন ডেটা আনুন</button>';
 $('#dm',b).value=dmode;$('#dm',b).onchange=function(){dmode=this.value;rDash(b)};
 $$('[data-u]',b).forEach(function(r){r.onclick=function(){var u=U.filter(function(x){return x.uid===r.dataset.u})[0];if(u)profile(u)}});
 $('#ex1',b).onclick=function(){csv('users.csv',[['নাম','ইমেইল','টেস্ট','গড় Band','শেষ দেখা','Prime','ব্যান']].concat(U.map(function(u){var s=u.stats||{};return [u.name,u.email,s.tests||0,s.avgBand||'',u.lastSeen?new Date(u.lastSeen).toLocaleString():'',isPrime(u)?'হ্যাঁ':'',u.banned?'হ্যাঁ':'']})))};
 $('#ex2',b).onclick=function(){csv('attempts.csv',[['ইউজার','ইমেইল','মডিউল','টেস্ট','Band','সঠিক','মোট','সময়']].concat(A.map(function(a){return [a.user.name,a.user.email,a.mod,a.title,a.band||'',a.correct==null?'':a.correct,a.total||'',new Date(a.ts||0).toLocaleString()]})))};
 $('#rf',b).onclick=function(){D.users=D.att=null;render()}}

/* ================= users ================= */
var uq='',usort='last',umod='';
function rUsers(b){
 var U=D.users.slice();
 var withMod=null;if(umod){withMod={};D.att.forEach(function(a){if(a.mod===umod)withMod[a.uid]=1})}
 U=U.filter(function(u){if(withMod&&!withMod[u.uid])return false;var t=((u.name||'')+' '+(u.email||'')).toLowerCase();return !uq||t.indexOf(uq.toLowerCase())>=0});
 var key={last:function(a,c){return (c.lastSeen||0)-(a.lastSeen||0)},new:function(a,c){return (c.createdAt||0)-(a.createdAt||0)},tests:function(a,c){return ((c.stats||{}).tests||0)-((a.stats||{}).tests||0)},band:function(a,c){return ((c.stats||{}).avgBand||0)-((a.stats||{}).avgBand||0)}}[usort];
 U.sort(key);
 b.innerHTML='<div class="adq"><input class="ki" id="uq" placeholder="🔍 নাম বা ইমেইল দিয়ে খুঁজুন" value="'+esc(uq)+'"></div><div class="adq"><select class="adsel" id="us" style="flex:1"><option value="last">শেষ দেখা</option><option value="new">নতুন আগে</option><option value="tests">বেশি টেস্ট</option><option value="band">বেশি Band</option></select><select class="adsel" id="um" style="flex:1"><option value="">সব মডিউল</option><option>Reading</option><option>Listening</option><option>Writing</option><option>Speaking</option></select></div><div class="adn" style="margin:0 2px 8px">'+H.bn(U.length)+' জন ইউজার</div><div class="cd" id="ul">'+(U.length?U.map(function(u,i){var s=u.stats||{};return '<div class="adrow" data-i="'+i+'" style="cursor:pointer">'+avh(u)+'<div class="nm"><b>'+esc(u.name||'(নাম নেই)')+(u.banned?'<span class="adbg r">BAN</span>':'')+(isPrime(u)?'<span class="adbg g">PRIME</span>':'')+'</b><span>'+esc(u.email||'')+'</span><span>শেষ দেখা: '+ago(u.lastSeen)+'</span></div><div class="rt">'+H.bn(s.tests||0)+'<small>টেস্ট'+(s.avgBand?' · '+s.avgBand.toFixed(1):'')+'</small></div></div>'}).join(''):'<div class="adn">কেউ নেই</div>')+'</div>';
 $('#us',b).value=usort;$('#um',b).value=umod;
 var q=$('#uq',b);q.oninput=function(){uq=q.value;var p=q.selectionStart;rUsers(b);var n=$('#uq',b);n.focus();try{n.setSelectionRange(p,p)}catch(e){}};
 $('#us',b).onchange=function(){usort=this.value;rUsers(b)};$('#um',b).onchange=function(){umod=this.value;rUsers(b)};
 $$('[data-i]',b).forEach(function(r){r.onclick=function(){profile(U[+r.dataset.i])}})}

function chart(pts){
 if(pts.length<2)return '<div class="adn">অন্তত ২টি Band-এর টেস্ট হলে গ্রাফ দেখাবে</div>';
 var w=320,h=110,p=14,mn=Math.min.apply(0,pts.map(function(x){return x[1]}))-.5,mx=Math.max.apply(0,pts.map(function(x){return x[1]}))+.5;
 var xs=function(i){return p+i*(w-2*p)/(pts.length-1)},ys=function(v){return h-p-(v-mn)/(mx-mn)*(h-2*p)};
 var d=pts.map(function(q,i){return xs(i)+','+ys(q[1])}).join(' ');
 return '<svg viewBox="0 0 '+w+' '+h+'" width="100%" style="display:block"><polyline points="'+d+'" fill="none" stroke="#2563EB" stroke-width="2.5" stroke-linejoin="round"/>'+pts.map(function(q,i){return '<circle cx="'+xs(i)+'" cy="'+ys(q[1])+'" r="3.5" fill="#2563EB"/><text x="'+xs(i)+'" y="'+(ys(q[1])-7)+'" font-size="9" text-anchor="middle" fill="#64748B">'+q[1].toFixed(1)+'</text>'}).join('')+'</svg>'}

var pf={mod:'',from:'',to:'',bmin:'',bmax:''};
function profile(u){
 H.sub(function(){
  var s=H.s;s.innerHTML='<div class="in wide">'+H.head(esc(u.name||u.email),esc(u.email||''))+'<div id="pb">'+sk()+'</div></div>';H.wireBack(s);
  var A=D.att.filter(function(a){return a.uid===u.uid});
  var st=u.stats||{},pr=u.prefs||{};var tgt=null;try{tgt=JSON.parse(pr.im_target)}catch(e){}var goal=null;try{goal=JSON.parse(pr.im_goal)}catch(e){}
  var bands=A.filter(function(a){return a.band}).slice().reverse().map(function(a){return [a.ts,a.band]});
  var ai=u.aiToday&&u.aiToday.d===new Date().toISOString().slice(0,10)?u.aiToday.n:0;
  function paint(){
   var F=A.filter(function(a){var d=dkey(a.ts||0);return (!pf.mod||a.mod===pf.mod)&&(!pf.from||d>=pf.from)&&(!pf.to||d<=pf.to)&&(!pf.bmin||(a.band||0)>=+pf.bmin)&&(!pf.bmax||(a.band||0)<=+pf.bmax)});
   $('#pb',s).innerHTML='<div class="cd" style="display:flex;gap:14px;align-items:center">'+avh(u,'width:56px;height:56px;font-size:24px')+'<div style="min-width:0"><b style="font-size:17px">'+esc(u.name||'(নাম নেই)')+(u.banned?'<span class="adbg r">BAN</span>':'')+(isPrime(u)?'<span class="adbg g">PRIME</span>':'')+'</b><div class="adn">'+esc(u.email||'')+'<br>শুরু: '+(u.createdAt?H.fdate(u.createdAt):'—')+' · শেষ দেখা: '+ago(u.lastSeen)+'</div></div></div>'+(function(){var P=u.profile||{},R=[['ফোন',P.phone],['জন্ম তারিখ',P.dob],['লিঙ্গ',P.gender],['দেশ',P.country],['শহর',P.city],['প্রতিষ্ঠান',P.inst],['উদ্দেশ্য',P.purpose],['টেস্ট ধরন',P.type],['পরিচয়',P.bio]].filter(function(r){return r[1]});return R.length?'<div class="cd" style="font-size:13px;line-height:1.9">'+R.map(function(r){return '<div><span style="color:var(--mu)">'+r[0]+':</span> <b>'+esc(r[1])+'</b></div>'}).join('')+'</div>':''})()+
   '<div class="adk" style="margin-top:12px"><div class="cd"><small>মোট টেস্ট</small><b>'+H.bn(A.length)+'</b></div><div class="cd"><small>গড় Band</small><b>'+fnum(st.avgBand)+'</b><em>টার্গেট '+(tgt?Number(tgt).toFixed(1):'—')+'</em></div><div class="cd"><small>দৈনিক লক্ষ্য</small><b style="font-size:20px">'+(goal?H.bn(Math.floor(goal/60))+'ঘ '+H.bn(goal%60)+'মি':'—')+'</b></div><div class="cd"><small>আজ AI ব্যবহার</small><b>'+H.bn(ai)+'</b><em>মোট '+H.bn(u.aiTotal||0)+'</em></div></div>'+
   '<div class="adh" style="margin-top:4px">📈 অগ্রগতি (Band)</div><div class="cd">'+chart(bands)+'</div>'+
   '<div class="adh">কাজ করুন</div><div class="adg"><button type="button" data-a="msg">✉️ মেসেজ পাঠান</button><button type="button" data-a="prime">⭐ Prime দিন</button><button type="button" data-a="ban" class="'+(u.banned?'':'adbtn r')+'">'+(u.banned?'✅ ব্যান তুলুন':'🚫 ব্যান করুন')+'</button><button type="button" data-a="mail">📧 ইমেইল পাঠান</button><button type="button" data-a="reset">🔑 পাসওয়ার্ড রিসেট</button><button type="button" data-a="del" class="adbtn r" style="grid-column:1/-1">🗑 ইউজারের সব ডেটা মুছুন</button></div>'+
   '<div class="adh">টেস্টের তালিকা <small>'+H.bn(F.length)+'/'+H.bn(A.length)+'</small></div>'+
   '<div class="adq"><select class="adsel" id="fm" style="flex:1"><option value="">সব মডিউল</option><option>Reading</option><option>Listening</option><option>Writing</option><option>Speaking</option></select><input class="adsel" id="ff" type="date" style="flex:1" value="'+pf.from+'"><input class="adsel" id="ft" type="date" style="flex:1" value="'+pf.to+'"></div><div class="adq"><input class="adsel" id="fb1" type="number" step="0.5" min="0" max="9" placeholder="Band থেকে" style="flex:1" value="'+pf.bmin+'"><input class="adsel" id="fb2" type="number" step="0.5" min="0" max="9" placeholder="Band পর্যন্ত" style="flex:1" value="'+pf.bmax+'"></div>'+
   '<div class="cd" id="al">'+(F.length?F.map(function(a,i){return '<div class="adrow" data-i="'+i+'" style="cursor:pointer"><div class="nm"><b>'+esc(a.title||a.mod)+'</b><span>'+esc(a.mod)+' · '+H.fdate(a.ts)+' '+H.ftime(a.ts)+(a.total!=null?' · সঠিক '+H.bn(a.correct)+'/'+H.bn(a.total):'')+(a.teacher?' · ✍️ মন্তব্য দেওয়া':'')+'</span></div><div class="rt">'+(a.band?Number(a.band).toFixed(1):'—')+'<small style="color:var(--pr)">রিপোর্ট ›</small></div></div>'}).join(''):'<div class="adn">কোনো টেস্ট নেই</div>')+'</div>';
   $('#fm',s).value=pf.mod;
   ['fm:mod','ff:from','ft:to','fb1:bmin','fb2:bmax'].forEach(function(x){var p=x.split(':'),e=$('#'+p[0],s);e.onchange=function(){pf[p[1]]=e.value;paint()}});
   $$('#al [data-i]',s).forEach(function(r){r.onclick=function(){var a=F[+r.dataset.i];H.sub(function(){H.detail(a.id,a,true);var d=$('#s-sub');if(a.mod==='Writing'&&main()){var bt=document.createElement('button');bt.className='btn f';bt.type='button';bt.textContent='✍️ শিক্ষকের মন্তব্য ও নম্বর দিন';bt.onclick=function(){teacher(u,a)};var inn=$('.in',d);inn.insertBefore(bt,inn.children[1]||null)}},5)}});
   $$('[data-a]',s).forEach(function(bt){bt.onclick=function(){act(u,bt.dataset.a)}})}
  paint()},5)}

function teacher(u,a){if(!guard())return;
 var o=H.dlg('<b>শিক্ষকের মন্তব্য</b><input class="ki" id="tb" type="number" step="0.5" min="0" max="9" placeholder="Band (যেমন 6.5)" value="'+((a.teacher&&a.teacher.band)||'')+'"><textarea class="adta" id="tc" placeholder="মন্তব্য লিখুন...">'+esc((a.teacher&&a.teacher.comment)||'')+'</textarea>',function(o){
  var t={band:$('#tb',o).value?+$('#tb',o).value:null,comment:$('#tc',o).value.trim(),ts:Date.now()};
  db.collection('users').doc(u.uid).collection('hist').doc(String(a.id)).set({teacher:t},{merge:true}).then(function(){a.teacher=t;log('teacher comment '+u.email+' '+a.id);H.toast('মন্তব্য সেভ হয়েছে')}).catch(function(e){H.toast('সেভ হয়নি: '+((e&&e.code)||e))})},'পাঠান')}

function act(u,k){
 if(!guard())return;
 var ref=db.collection('users').doc(u.uid);
 if(k==='mail'){compose([u]);return}
 if(k==='msg'){H.dlg('<b>'+esc(u.name||u.email)+' কে মেসেজ</b><textarea class="adta" id="mt" placeholder="মেসেজ লিখুন..."></textarea>',function(o){var t=$('#mt',o).value.trim();if(!t){H.toast('মেসেজ লিখুন');return false}ref.collection('inbox').add({text:t,ts:Date.now(),read:false,from:'admin'}).then(function(){log('message '+u.email);H.toast('মেসেজ পাঠানো হয়েছে')}).catch(function(e){H.toast('হয়নি: '+((e&&e.code)||e))})},'পাঠান')}
 if(k==='prime'){H.dlg('<b>Prime — '+esc(u.name||u.email)+'</b><div class="adn">কত দিনের জন্য? (০ দিলে Prime বন্ধ হবে)</div><input class="ki" id="pd" type="number" min="0" value="'+(CFG.primeDays||180)+'">',function(o){var d=+$('#pd',o).value||0;var base=isPrime(u)?u.prime.until:Date.now();var p=d>0?{until:base+d*DAY,by:'admin'}:null;ref.set({prime:p},{merge:true}).then(function(){u.prime=p;log('prime '+d+'d '+u.email);H.toast(d>0?'Prime চালু':'Prime বন্ধ');profile(u)})},'নিশ্চিত')}
 if(k==='ban'){var nb=!u.banned;if(!confirm(nb?'এই ইউজারকে ব্যান করবেন? সে আর ঢুকতে পারবে না।':'ব্যান তুলে নেবেন?'))return;ref.set({banned:nb},{merge:true}).then(function(){u.banned=nb;log((nb?'ban ':'unban ')+u.email);H.toast(nb?'ব্যান হয়েছে':'ব্যান উঠেছে');profile(u)})}
 if(k==='reset'){if(!u.email){H.toast('ইমেইল নেই');return}firebase.auth().sendPasswordResetEmail(u.email).then(function(){log('reset '+u.email);H.toast('রিসেট লিংক পাঠানো হয়েছে')}).catch(function(e){H.toast('হয়নি: '+((e&&e.code)||e))})}
 if(k==='del'){if(!confirm('এই ইউজারের সব টেস্ট ও ডেটা মুছে যাবে। ফেরত আসবে না। নিশ্চিত?'))return;
  Promise.all([ref.collection('hist').get(),ref.collection('inbox').get()]).then(function(r){return Promise.all(r[0].docs.concat(r[1].docs).map(function(d){return d.ref.delete()}))}).then(function(){return ref.delete()}).then(function(){log('delete data '+u.email);D.users=D.att=null;H.toast('ডেটা মুছে গেছে');H.back()}).catch(function(e){H.toast('হয়নি: '+((e&&e.code)||e))})}}

/* ================= content ================= */
var CK=[['w1','Writing Task 1',['n','ty','ti','q'],['নাম (যেমন Cambridge 21 Test 1)','ধরন (Bar chart…)','বিষয়','প্রশ্ন']],['w2','Writing Task 2',['n','ty','ti','q'],['নাম','ধরন (Opinion…)','বিষয়','প্রশ্ন']],['vocab','Vocabulary',['w','p','m','e'],['শব্দ','উচ্চারণ (বাংলায়)','অর্থ','উদাহরণ বাক্য']]];
var ckind='tests';
var GK=[['g_feat','⚙️ Features'],['g_para','Paraphrasing'],['g_rw','Recent Writing'],['g_r26','2026 Recent Writing'],['g_wt','Writing টেস্ট'],['g_st','Structures'],['g_ig','Idea Generation'],['g_lis','Listening টেস্ট'],['g_mw','Mock Writing']];
var FEAT=[['f:recent','📝 Recent Exam Writing'],['f:recent26','📝 2026 Recent Writing Test'],['f:para','🔁 Paraphrasing (পুরো অংশ)'],['f:idea','💡 Writing Idea Generation (পুরো অংশ)'],['f:speaking','🎤 Speaking Practice'],['f:learnspeaking','🎓 Learn Speaking'],['f:struct','🧩 Sentence Structures (পুরো অংশ)'],['f:agent','🤖 AI Agent (চ্যাট/ভয়েস/ছবি)']];
function cGate(cb,kind){
 var NOTE={g_ig:'প্রতিটা স্টেজ আলাদা করে ফ্রি / Prime / লুকান। যেমন প্রথম ৩টা স্টেজ ফ্রি, বাকি Prime। চাইলে নিচে স্টেজের ভেতরের প্রতিটা পার্টও আলাদা করা যায়।',g_feat:'পুরো ফিচার Prime বা লুকানো করুন। প্রতিটা প্রশ্ন/লেসন আলাদা করতে উপরের ট্যাব (Paraphrasing, Recent Writing, Writing টেস্ট, Structures) ব্যবহার করুন। Vocabulary ও Spelling সবসময় ফ্রি।',g_para:'প্রতিটা Paraphrasing লেসন আলাদা করে ফ্রি / Prime / লুকানো করুন। যেমন প্রথম কয়েকটা ফ্রি রেখে বাকি Prime।',g_rw:'প্রতিটা Recent Exam Writing প্রশ্ন আলাদা করে ফ্রি / Prime / লুকানো করুন।',g_wt:'প্রতিটা Writing টেস্ট (Cambridge) আলাদা করে ফ্রি / Prime / লুকানো করুন।',g_st:'Sentence Structures-এর প্রতিটা লেসন আলাদা করে ফ্রি / Prime / লুকানো করুন।'};
 function go(groups){cKeys(cb,NOTE[kind],groups,kind!=='g_feat')}
 if(kind==='g_feat')return go([{h:'ফিচার',items:FEAT.map(function(x){return {f:x[0],t:x[1],s:x[0]}})}]);
 if(kind==='g_para')return loadData('para').then(function(D){go([{h:'Paraphrasing লেসন',items:D.map(function(x,i){return {f:'para:'+i,t:(i+1)+'. '+x.t,s:'para:'+i}})}])});
 if(kind==='g_ig')return loadData('ig').then(function(D){var S=(D&&D.stages)||[];var g=[{h:'সব স্টেজ (এখানে "প্রথম N টা ফ্রি" কাজ করে)',main:1,items:S.map(function(x,i){return {f:'ig:'+i,t:(i+1)+'. '+x.t,s:'পুরো স্টেজ'}})}];S.forEach(function(x,i){g.push({h:(i+1)+'. '+x.t+' — পার্টগুলো',items:x.p.map(function(p,j){return {f:'ig:'+i+':'+j,t:'Part '+(j+1)+' · '+p.t,s:''}})})});go(g)});
 if(kind==='g_mock')return mockAdmin(cb);
 if(kind==='g_perm')return permAdmin(cb);
 if(kind==='g_ls')return lsAdmin(cb);
 if(kind==='g_lis')return lisAdmin(cb);
 if(kind==='g_mw')return lisAdmin(cb,'wm:','Mock Writing');
 if(kind==='g_r26')return loadData('rw26').then(function(D){go([{h:'2026 Recent Writing (তারিখ অনুযায়ী)',items:D.map(function(x){return {f:'r26:'+x.k,t:x.k.slice(8)+'/'+x.k.slice(5,7)+'/2026 · Part 1 ('+x.p1.length+') + Part 2 ('+x.p2.length+')',s:'r26:'+x.k}})}])});
 if(kind==='g_rw')return loadData('wr').then(function(D){go([{h:'Recent Exam Writing',items:D.map(function(x){return {f:'rw:'+x.n,t:x.n+'. '+x.t,s:'rw:'+x.n}})}])});
 if(kind==='g_st')return Promise.all([loadData('s100'),loadData('b50'),loadData('ws')]).then(function(r){
  function tt(x,i){if(typeof x==='string'){var m=x.match(/\*\*([^*]+)\*\*/);return (i+1)+'. '+(m?m[1].replace(/^\d+\.\s*/,'').slice(0,70):'Lesson')}return (x.n?x.n+'. ':'')+(x.t||'Lesson '+(i+1))}
  go([['s100','Sentence Structures (100)'],['b50','Band 7–9 Formulas'],['ws','Writing Structures']].map(function(g,j){return {h:g[1],items:r[j].map(function(x,i){return {f:g[0]+':'+i,t:tt(x,i),s:g[0]+':'+i}})}}))});
 Promise.all([loadData('w1'),loadData('w2')]).then(function(r){var seen={},L=[];r[0].concat(r[1]).forEach(function(x){var n=x.n;if(n&&!seen[n]){seen[n]=1;L.push({f:'wt:'+n,t:n,s:'Writing'})}});go([{h:'Writing টেস্ট',items:L}])})}


function mockRows(c){
 var C=window.IMCfg||{};
 var paid=C.mockPaid||[2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27],price=Object.assign({},C.mockPrice||{}),hid=(C.hidden||[]).slice(),ao=(C.adminOnly||[]).slice();
 function draw(){
  c.innerHTML='<div class="cd">'+[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27].map(function(n){var pd=paid.indexOf(n)>=0,hd=hid.indexOf('mock:'+n)>=0;
   return '<div class="adrow" style="gap:8px;flex-wrap:wrap"><div class="nm" style="min-width:90px"><b>Mock Test '+(n<10?'0':'')+n+'</b></div><button type="button" class="adbtn '+(pd?'r':'p')+'" data-pd="'+n+'" style="padding:7px 10px">'+(pd?'💰 পেইড':'✅ ফ্রি')+'</button>'+(pd?'<input class="ki" data-pr="'+n+'" type="number" min="0" style="width:90px" value="'+(price[n]!=null?price[n]:200)+'"><span class="adn" style="margin:0">৳</span>':'')+'<button type="button" class="adbtn '+(hd?'g':'p')+'" data-hd="'+n+'" style="padding:7px 10px">'+(hd?'🙈 লুকানো':'👁 দেখা যাচ্ছে')+'</button><button type="button" class="adbtn '+(ao.indexOf('mock:'+n)>=0?'r':'p')+'" data-ad="'+n+'" style="padding:7px 10px">'+(ao.indexOf('mock:'+n)>=0?'🛡️ Admin পারমিশন ON':'🛡️ Admin পারমিশন OFF')+'</button></div>'}).join('')+
   '</div><div style="display:flex;gap:8px;flex-wrap:wrap;margin:8px 0"><button type="button" class="adbtn p" id="mfa">সব ফ্রি</button><button type="button" class="adbtn r" id="mpa">সব পেইড (১ম ফ্রি)</button><button type="button" class="adbtn p" id="msh">সব দেখান</button><button type="button" class="adbtn g" id="mhd">সব লুকান</button></div><button type="button" class="adbtn p" id="mvs" style="width:100%">সেভ করুন</button>';
  $$('[data-pd]',c).forEach(function(b){b.onclick=function(){var n=+b.dataset.pd,i=paid.indexOf(n);if(i>=0)paid.splice(i,1);else paid.push(n);draw()}});
  $$('[data-hd]',c).forEach(function(b){b.onclick=function(){var k='mock:'+b.dataset.hd,i=hid.indexOf(k);if(i>=0)hid.splice(i,1);else hid.push(k);draw()}});
  $$('[data-ad]',c).forEach(function(b){b.onclick=function(){var k='mock:'+b.dataset.ad,i=ao.indexOf(k);if(i>=0)ao.splice(i,1);else ao.push(k);draw()}});
  $$('[data-pr]',c).forEach(function(b){b.oninput=function(){price[+b.dataset.pr]=Math.max(0,+b.value||0)}});
  $('#mfa',c).onclick=function(){paid=[];draw()};$('#mpa',c).onclick=function(){paid=[2,3,4,5,6,7,8,9,10];draw()};
  $('#msh',c).onclick=function(){hid=hid.filter(function(k){return k.indexOf('mock:')!==0});draw()};
  $('#mhd',c).onclick=function(){hid=hid.filter(function(k){return k.indexOf('mock:')!==0}).concat([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27].map(function(n){return 'mock:'+n}));draw()};
  $('#mvs',c).onclick=function(){if(!guard())return;saveCfg({mockPaid:paid,mockPrice:price,hidden:hid,adminOnly:ao},'সেভ হয়েছে');log('mock pricing')}}
 draw()}
function mockAdmin(cb){
 var E=(window.IMCfg||{}).emailjs||{};
 cb.innerHTML='<div class="adn" style="margin:0 2px 8px">প্রতিটা মক টেস্ট আলাদাভাবে ফ্রি বা পেইড (দাম নিজে ঠিক করুন) বা লুকানো করুন। পেইড মক Prime দিয়ে খোলে না — আলাদা কিনতে হয়। কেউ কিনলে “Prime” ট্যাবের পেমেন্ট তালিকায় অনুরোধ আসবে, অনুমোদন দিলেই সেই মক আনলক। একবার দিলে মক লক হয়, আবার দিতে নিচের “আনলক” ব্যবহার করুন।</div><div id="mkg"></div>'+
 '<div class="adh">🔑 ইমেইল দিয়ে একটা মক আনলক / বাতিল</div><div class="cd"><div class="adn" style="margin:0 0 6px">ইউজারের ইমেইল দিয়ে খুঁজুন, তারপর যেকোনো একটা মক তাকে দিন (কিনেছে বা অনুমতি দিয়েছেন)। দরকার হলে বাতিল করা যাবে।</div><input class="ki" id="mge" placeholder="ইউজারের ইমেইল"><button type="button" class="adbtn p" id="mgs" style="margin-top:8px;width:100%">খুঁজুন</button><div id="mgr" style="margin-top:10px"></div></div><div class="adh">🔓 মক টেস্ট আনলক (ইউজার অনুযায়ী)</div><div class="cd"><input class="ki" id="mue" placeholder="ইউজারের ইমেইল"><button type="button" class="adbtn p" id="mus" style="margin-top:8px;width:100%">খুঁজুন</button><div id="mur" style="margin-top:10px"></div></div>'+
 '<div class="adh">📧 রেজাল্ট ইমেইল (EmailJS — ফ্রি)</div><div class="cd" style="display:flex;flex-direction:column;gap:8px"><div class="adn" style="margin:0">emailjs.com এ ফ্রি অ্যাকাউন্ট খুলে Gmail সার্ভিস যোগ করুন, একটা টেমপ্লেট বানান (docs/EMAIL_SETUP-bn.md দেখুন), তারপর নিচের ৩টা ঘর পূরণ করুন। এগুলো পাবলিক কী — গোপন নয়।</div><input class="ki" id="ej1" placeholder="Public Key" value="'+esc(E.pub||'')+'"><input class="ki" id="ej2" placeholder="Service ID" value="'+esc(E.service||'')+'"><input class="ki" id="ej3" placeholder="Template ID" value="'+esc(E.template||'')+'"><button type="button" class="adbtn p" id="ejs">সেভ করুন</button></div>';
 mockRows($('#mkg',cb));
 $('#ejs',cb).onclick=function(){if(!guard())return;saveCfg({emailjs:{pub:$('#ej1',cb).value.trim(),service:$('#ej2',cb).value.trim(),template:$('#ej3',cb).value.trim()}},'সেভ হয়েছে')};

 $('#mgs',cb).onclick=function(){var em=$('#mge',cb).value.trim().toLowerCase(),box=$('#mgr',cb);if(!em)return;box.textContent='খুঁজছি…';
  db.collection('users').where('email','==',em).get().then(function(q){if(q.empty){box.textContent='এই ইমেইলে কোনো ইউজার নেই';return}
   var u=q.docs[0],ref=u.ref.collection('mockbuy');
   function draw(){return ref.get().then(function(m){var own={};m.docs.forEach(function(d){own[d.id]=d.data()||{}});
    box.innerHTML='<div class="adn" style="margin:0 0 6px"><b>'+esc(u.data().name||em)+'</b> ('+esc(em)+')</div>'+[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27].map(function(n){var o=own[n];return '<div class="adrow"><div class="nm"><b>Mock Test '+(n<10?'0':'')+n+'</b><span>'+(o?'✅ আনলক আছে'+(o.via==='admin'?' (আপনি দিয়েছেন)':''):'🔒 আনলক নেই')+'</span></div><button type="button" class="adbtn '+(o?'r':'p')+'" data-mg="'+n+'">'+(o?'বাতিল':'আনলক দিন')+'</button></div>'}).join('');
    $$('[data-mg]',box).forEach(function(bt){bt.onclick=function(){if(!guard())return;var n=+bt.dataset.mg,d=ref.doc(String(n));bt.disabled=true;(own[n]?d.delete():d.set({n:n,ts:Date.now(),via:'admin'})).then(function(){log((own[n]?'mock revoke ':'mock grant ')+em+' #'+n);H.toast(own[n]?'বাতিল হয়েছে':'আনলক হয়েছে');draw()}).catch(function(e){bt.disabled=false;H.toast(e.message)})}})})}
   return draw()}).catch(function(e){box.textContent='ত্রুটি: '+e.message})};
 $('#mus',cb).onclick=function(){var em=$('#mue',cb).value.trim().toLowerCase(),box=$('#mur',cb);if(!em)return;box.textContent='খুঁজছি…';
  db.collection('users').where('email','==',em).get().then(function(q){if(q.empty){box.textContent='এই ইমেইলে কোনো ইউজার নেই';return}
   var u=q.docs[0];return u.ref.collection('mocklock').get().then(function(m){
    if(m.empty){box.textContent=(u.data().name||em)+' — কোনো মক টেস্ট ব্যবহার করেনি';return}
    box.innerHTML='<div class="adn" style="margin:0 0 6px"><b>'+esc(u.data().name||em)+'</b> এর ব্যবহার করা মক টেস্ট:</div>'+m.docs.map(function(d){return '<div class="adrow"><div class="nm"><b>Mock Test '+esc(d.id)+'</b><span>'+new Date((d.data()||{}).ts||0).toLocaleString()+'</span></div><button type="button" class="adbtn p" data-u="'+esc(d.id)+'">আনলক করুন</button></div>'}).join('');
    $$('[data-u]',box).forEach(function(bt){bt.onclick=function(){if(!guard())return;m.docs.filter(function(d){return d.id===bt.dataset.u})[0].ref.delete().then(function(){bt.textContent='✓ আনলক হয়েছে';bt.disabled=true;log('mock unlock '+em+' #'+bt.dataset.u);H.toast('আনলক হয়েছে')}).catch(function(e){H.toast(e.message)})}})})}).catch(function(e){box.textContent='ত্রুটি: '+e.message})}}
function lisAdmin(cb,PRE,LBL){PRE=PRE||'lis:';LBL=LBL||'Listening Test';
 var N=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27].concat(window.RAT_NS||[101,102]).concat(window.VOL_NS||[]).concat((function(){var o=[];for(var i=201;i<=310;i++)o.push(i);return o})()),hid=(CFG.hidden||[]).slice(),po=(CFG.primeOnly||[]).slice(),op=(CFG.lisOpen||[]).slice(),timer=null;
 function k(n){return PRE+n}
 function has(a,x){return a.indexOf(x)>=0}
 function put(a,x,on){var i=a.indexOf(x);if(on&&i<0)a.push(x);if(!on&&i>=0)a.splice(i,1)}
 function persist(){window.IMCfg.hidden=hid.slice();window.IMCfg.primeOnly=po.slice();window.IMCfg.lisOpen=op.slice();CFG=window.IMCfg;clearTimeout(timer);timer=setTimeout(function(){saveCfg({hidden:hid.slice(),primeOnly:po.slice(),lisOpen:op.slice()},'সেভ হয়েছে');log('listening access')},400)}
 function st(n){var x=k(n);return has(hid,x)?'<span class="adbg r">লুকানো</span>':has(op,x)?'<span class="adbg g">🔓 সবার জন্য খোলা</span>':has(po,x)?'<span class="adbg g">⭐ PRIME</span>':'<span class="adbg">🔒 মক শেষ করলে আনলক</span>'}
 function row(n){var x=k(n);return '<div class="adrow"><div class="nm"><b>'+(n>400?(window.volName?volName(n):'Vol '+n):n>200?'Practice Test '+(n-200)+' · '+(window.actName?actName(n):''):n>100?(window.ratName?ratName(n):'Recent Actual '+n):LBL+' '+n)+st(n)+'</b><span>'+(n>400?'Recent Exam Tests':n>200?'Practice Listening Test':n>100?'Recent Actual Tests (Academic)':'Mock Test '+n+' শেষ করলে ইউজারের জন্য খোলে')+'</span></div><button type="button" class="adbtn" data-h="'+n+'" style="padding:8px 10px">'+(has(hid,x)?'দেখান':'লুকান')+'</button><button type="button" class="adbtn" data-p="'+n+'" style="padding:8px 10px">'+(has(po,x)?'Prime বন্ধ':'⭐ Prime')+'</button><button type="button" class="adbtn" data-o="'+n+'" style="padding:8px 10px">'+(has(op,x)?'🔒 লক করুন':'🔓 খুলুন')+'</button></div>'}
 function draw(){
  cb.innerHTML='<div class="adn" style="margin:0 2px 8px">Listening Test N শুরুতে লক থাকে। ইউজার Mock Test N কিনে শেষ করলে (বা Prime থাকলে, যদি ⭐ Prime দেন) টেস্টটা খোলে। এখান থেকে প্রতিটা টেস্ট সবার জন্য খুলে দিতে, আবার লক করতে, Prime করতে বা লুকাতে পারবেন।</div>'+
  '<div class="adh" style="margin-top:0">⚡ একসাথে সব</div><div class="cd"><div class="adg"><button type="button" data-b="oall">🔓 সব খুলুন</button><button type="button" data-b="lall">🔒 সব লক করুন</button><button type="button" data-b="pall">⭐ সব Prime</button><button type="button" data-b="fall">Prime বন্ধ (সব)</button><button type="button" data-b="hall">🙈 সব লুকান</button><button type="button" data-b="sall">👁️ সব দেখান</button></div></div>'+
  '<div class="adh">Listening টেস্ট <small>'+H.bn(N.length)+'</small></div><div class="cd">'+N.map(row).join('')+'</div>';
  $$('[data-h]',cb).forEach(function(b){b.onclick=function(){if(!guard())return;var x=k(b.dataset.h);put(hid,x,!has(hid,x));persist();draw()}});
  $$('[data-p]',cb).forEach(function(b){b.onclick=function(){if(!guard())return;var x=k(b.dataset.p);put(po,x,!has(po,x));persist();draw()}});
  $$('[data-o]',cb).forEach(function(b){b.onclick=function(){if(!guard())return;var x=k(b.dataset.o);put(op,x,!has(op,x));persist();draw()}});
  $$('[data-b]',cb).forEach(function(b){b.onclick=function(){if(!guard())return;var m=b.dataset.b;N.forEach(function(n){var x=k(n);if(m==='oall')put(op,x,true);else if(m==='lall')put(op,x,false);else if(m==='pall')put(po,x,true);else if(m==='fall')put(po,x,false);else if(m==='hall')put(hid,x,true);else if(m==='sall')put(hid,x,false)});persist();draw();H.toast('হয়ে গেছে')}});
 }
 draw()}
var PM='hide';
var MN={prime:'এখানে শুধু <b>⭐ Premium</b> ঠিক করুন। ON করলে ইউজার কার্ডে/বাটনে <b>🔒 PRIME</b> দেখবে, ক্লিক করলে Prime কেনার পেজ (দাম সহ) খুলবে। Prime কিনলে বা আপনি Prime দিলে আনলক হবে। OFF = সবার জন্য ফ্রি।',admin:'এখানে শুধু <b>🛡️ Admin পারমিশন</b> ঠিক করুন। ON করলে কন্টেন্টটা ইউজারদের জন্য <b>লক</b> থাকবে ও বাটনে <b>🛡️ ADMIN PERMISSION</b> দেখাবে। ইউজার ক্লিক করলে আপনার কাছে অনুরোধ পাঠাবে, আপনি ইনবক্স থেকে “✅ পারমিশন দিন” চাপলে শুধু তার জন্য খুলবে। (আপনি অ্যাডমিন, তাই আপনার কাছে সবসময় খোলা থাকে।)',hide:'এখানে শুধু <b>🙈 লুকানো / 👁️ দেখানো</b> ঠিক করুন। লুকালে ইউজার সেটা একেবারেই দেখবে না।'};
function mbtn(f,h,p,a){var q=esc(f);
 if(PM==='prime')return '<button type="button" class="adbtn '+(p?'g':'p')+'" data-p="'+q+'" style="padding:8px 12px;min-width:118px">'+(p?'⭐ Premium ON':'⭐ Premium OFF')+'</button>';
 if(PM==='admin')return '<button type="button" class="adbtn '+(a?'r':'p')+'" data-a="'+q+'" style="padding:8px 12px;min-width:118px">'+(a?'🛡️ Admin ON':'🛡️ Admin OFF')+'</button>';
 return '<button type="button" class="adbtn" data-h="'+q+'" style="padding:8px 12px;min-width:90px">'+(h?'👁️ দেখান':'🙈 লুকান')+'</button>'}
function cKeys(cb,note,groups,withRest){
 var hid=((window.IMCfg||{}).hidden||[]).slice(),po=((window.IMCfg||{}).primeOnly||[]).slice(),ao=((window.IMCfg||{}).adminOnly||[]).slice(),all=[],timer=null,nfree=5,pm=PM;
 groups.forEach(function(g){all=all.concat(g.items)});
 function has(a,k){return a.indexOf(k)>=0}
 function put(a,k,on){var i=a.indexOf(k);if(on&&i<0)a.push(k);if(!on&&i>=0)a.splice(i,1)}
 function setP(k,on){put(po,k,on);if(on)put(ao,k,false)}
 function setA(k,on){put(ao,k,on);if(on)put(po,k,false)}
 function persist(){window.IMCfg.hidden=hid.slice();window.IMCfg.primeOnly=po.slice();window.IMCfg.adminOnly=ao.slice();CFG=window.IMCfg;clearTimeout(timer);timer=setTimeout(function(){saveCfg({hidden:hid.slice(),primeOnly:po.slice(),adminOnly:ao.slice()},'সেভ হয়েছে');log('gate '+pm)},400)}
 function row(x){var h=has(hid,x.f),p=has(po,x.f),a=has(ao,x.f);return '<div class="adrow" style="flex-wrap:wrap"><div class="nm"><b>'+esc(x.t)+(pm==='hide'&&h?'<span class="adbg r">লুকানো</span>':'')+(pm==='prime'&&p?'<span class="adbg g">PRIME</span>':'')+(pm==='admin'&&a?'<span class="adbg r">ADMIN</span>':'')+'</b><span>'+esc(x.s||'')+'</span></div>'+mbtn(x.f,h,p,a)+'</div>'}
 function cnt(f){return H.bn(all.filter(function(x){return has(f,x.f)}).length)}
 var BT={prime:[['pall','⭐ সব Premium ON'],['poff','সব Premium OFF']],admin:[['aall','🛡️ সব Admin ON'],['nall','সব Admin OFF']],hide:[['hall','🙈 সব লুকান'],['sall','👁️ সব দেখান']]}[pm];
 var GB={prime:[['p','সব Premium ON'],['f','সব OFF']],admin:[['a','সব Admin ON'],['n','সব OFF']],hide:[['h','সব লুকান'],['s','সব দেখান']]}[pm];
 function draw(){
  cb.innerHTML='<div class="adn" style="margin:0 2px 8px">'+(MN[pm]||'')+(note&&pm==='prime'?'<br>'+note:'')+'</div>'+
  '<div class="adh" style="margin-top:0">⚡ একসাথে সব</div><div class="cd"><div class="adg">'+BT.map(function(x){return '<button type="button" data-b="'+x[0]+'">'+x[1]+'</button>'}).join('')+'</div>'+
  (withRest&&pm==='prime'?'<div style="display:flex;gap:8px;align-items:center;margin-top:10px"><span class="adn" style="margin:0">প্রথম</span><input class="ki" id="nfree" type="number" min="0" value="'+nfree+'" style="width:80px;text-align:center"><span class="adn" style="margin:0">টা ফ্রি, বাকি সব Premium</span><button type="button" class="adbtn p" data-b="rest" style="padding:10px 12px">করুন</button></div>':'')+
  '<div class="adn" style="margin-top:8px">এখন: '+(pm==='prime'?'Premium '+cnt(po):pm==='admin'?'Admin পারমিশন '+cnt(ao):'লুকানো '+cnt(hid))+'টি · মোট '+H.bn(all.length)+'টি</div></div>'+
  groups.map(function(g,gi){return '<div class="adh">'+esc(g.h)+' <small>'+H.bn(g.items.length)+'</small></div>'+(g.items.length>2?'<div style="display:flex;gap:6px;flex-wrap:wrap;margin:0 2px 6px">'+GB.map(function(x){return '<button type="button" class="adbtn" data-gp="'+gi+':'+x[0]+'" style="padding:6px 9px">এই গ্রুপ '+x[1]+'</button>'}).join('')+'</div>':'')+'<div class="cd">'+g.items.map(row).join('')+'</div>'}).join('');
  $$('[data-h]',cb).forEach(function(bt){bt.onclick=function(){if(!guard())return;var k=bt.dataset.h;put(hid,k,!has(hid,k));persist();draw()}});
  $$('[data-p]',cb).forEach(function(bt){bt.onclick=function(){if(!guard())return;var k=bt.dataset.p;setP(k,!has(po,k));persist();draw()}});
  $$('[data-a]',cb).forEach(function(bt){bt.onclick=function(){if(!guard())return;var k=bt.dataset.a;setA(k,!has(ao,k));persist();draw()}});
  $$('[data-gp]',cb).forEach(function(bt){bt.onclick=function(){if(!guard())return;var p=bt.dataset.gp.split(':'),L=groups[+p[0]].items,m=p[1];L.forEach(function(x){if(m==='p')setP(x.f,true);else if(m==='f')put(po,x.f,false);else if(m==='a')setA(x.f,true);else if(m==='n')put(ao,x.f,false);else if(m==='h')put(hid,x.f,true);else put(hid,x.f,false)});persist();draw();H.toast('হয়ে গেছে')}});
  $$('[data-b]',cb).forEach(function(bt){bt.onclick=function(){if(!guard())return;var m=bt.dataset.b;
   if(m==='aall')all.forEach(function(x){setA(x.f,true)});else if(m==='nall')all.forEach(function(x){put(ao,x.f,false)});else if(m==='pall')all.forEach(function(x){setP(x.f,true)});
   else if(m==='poff')all.forEach(function(x){put(po,x.f,false)});
   else if(m==='hall')all.forEach(function(x){put(hid,x.f,true)});
   else if(m==='sall')all.forEach(function(x){put(hid,x.f,false)});
   else if(m==='rest'){var n=Math.max(0,parseInt(($('#nfree',cb)||{}).value,10)||0);nfree=n;var mg=groups.filter(function(g){return g.main})[0],L=mg?mg.items:all;L.forEach(function(x,i){if(i>=n)setP(x.f,true);else put(po,x.f,false)})}
   persist();draw();H.toast('হয়ে গেছে')}});
 }
 draw()}

function rPerm(b){
 PM='admin';b.innerHTML='<div id="pa"></div><div class="adh">👤 ইউজারের পারমিশন (ইমেইল দিয়ে)</div><div class="cd"><div class="adn" style="margin:0 0 6px">ইউজারের ইমেইল দিয়ে খুঁজুন। তার কোন কন্টেন্টের পারমিশন আছে দেখুন, নতুন পারমিশন দিন বা বাতিল করুন। (ইউজার অনুরোধ পাঠালে ইনবক্স থেকেও দিতে পারেন।)</div><input class="ki" id="pue" placeholder="ইউজারের ইমেইল"><button type="button" class="adbtn p" id="pus" style="margin-top:8px;width:100%">খুঁজুন</button><div id="pur" style="margin-top:10px"></div></div>';
 permAdmin($('#pa',b));
 $('#pus',b).onclick=function(){var em=$('#pue',b).value.trim().toLowerCase(),box=$('#pur',b);if(!em)return;box.textContent='খুঁজছি…';
  db.collection('users').where('email','==',em).get().then(function(q){if(q.empty){box.textContent='এই ইমেইলে কোনো ইউজার নেই';return}
   var ref=q.docs[0].ref,nm=q.docs[0].data().name||em;
   function draw(){return ref.get().then(function(d){var P=(d.data()||{}).perms||[],K=((window.IMCfg||{}).adminOnly||[]).filter(function(k){return P.indexOf(k)<0});
    box.innerHTML='<div class="adn" style="margin:0 0 6px"><b>'+esc(nm)+'</b> ('+esc(em)+')</div>'+(P.length?P.map(function(k){return '<div class="adrow"><div class="nm"><b>'+esc(k)+'</b><span>✅ পারমিশন আছে</span></div><button type="button" class="adbtn r" data-x="'+esc(k)+'">বাতিল</button></div>'}).join(''):'<div class="adn">কোনো পারমিশন দেওয়া নেই</div>')+
     (K.length?'<div class="adq" style="margin-top:8px"><select class="ki" id="pka">'+K.map(function(k){return '<option value="'+esc(k)+'">'+esc(k)+'</option>'}).join('')+'</select><button type="button" class="adbtn p" id="pkg">পারমিশন দিন</button></div>':'');
    function set(k,on){if(!guard())return;ref.update({perms:on?firebase.firestore.FieldValue.arrayUnion(k):firebase.firestore.FieldValue.arrayRemove(k)}).then(function(){log('perm '+(on?'grant ':'revoke ')+em+' '+k);H.toast(on?'পারমিশন দেওয়া হয়েছে':'বাতিল হয়েছে');draw()}).catch(function(e){H.toast(e.message)})}
    $$('[data-x]',box).forEach(function(x){x.onclick=function(){set(x.dataset.x,false)}});
    var g=$('#pkg',box);if(g)g.onclick=function(){set($('#pka',box).value,true)}})}
   return draw()}).catch(function(e){box.textContent='ত্রুটি: '+e.message})}}
function rMockT(b){mockAdmin(b)}
var PERM_SEL='rfull';
function permAdmin(cb){
 var T=[['rfull','📖 Reading Full Passage'],['rsingle','📄 Reading Single Passage'],['g_rw','📝 Writing Recent Exam'],['g_r26','📝 2026 Recent Writing'],['g_wt','✍️ Writing Mock/Test'],['g_para','🔁 Paraphrasing'],['g_ig','💡 Idea Generation'],['g_st','🧩 Structures'],['g_ls','🎓 Learn Speaking'],['g_lis','🎧 Listening টেস্ট'],['g_feat','⚙️ পুরো Feature']];
 cb.innerHTML='<div class="adt" id="pk" style="flex-wrap:wrap">'+T.map(function(x){return '<button type="button" data-q="'+x[0]+'"'+(PERM_SEL===x[0]?' class="on"':'')+'>'+x[1]+'</button>'}).join('')+'</div><div id="pb"></div>';
 var pb=$('#pb',cb);
 function show(){var k=PERM_SEL;pb.innerHTML='<div class="adn">লোড হচ্ছে…</div>';
  if(k==='rfull')return cTests(pb,'full');if(k==='rsingle')return cTests(pb,'single');
  if(k==='g_mw'&&PM!=='prime'){var L2=[];for(var n2=1;n2<=27;n2++)L2.push({f:'wm:'+n2,t:'Mock Writing '+n2,s:'wm:'+n2});return cKeys(pb,'',[{h:'Mock Writing',items:L2}],false)}
  if(k==='g_lis'&&PM!=='prime'){var L=[];for(var n=1;n<=27;n++)L.push({f:'lis:'+n,t:'Listening Test '+n,s:'lis:'+n});(window.RAT_NS||[101,102]).forEach(function(n){L.push({f:'lis:'+n,t:(window.ratName?ratName(n):'Recent Actual '+n),s:'lis:'+n})});(window.VOL_NS||[]).forEach(function(n){L.push({f:'lis:'+n,t:(window.volName?volName(n):'Vol '+n),s:'lis:'+n})});for(var n=201;n<=310;n++)L.push({f:'lis:'+n,t:'Practice Test '+(n-200)+' · '+(window.actName?actName(n):''),s:'lis:'+n});return cKeys(pb,'',[{h:'Listening টেস্ট',items:L}],false)}
  return cGate(pb,k)}
 $$('#pk button',cb).forEach(function(b){b.onclick=function(){PERM_SEL=b.dataset.q;permAdmin(cb)}});
 show()}
function lsAdmin(cb){
 fetch('data/hub.html').then(function(r){return r.text()}).then(function(t){
  var i=t.indexOf('const P23='),j=t.indexOf('\n',i),P=JSON.parse(t.slice(i+10,j).replace(/;\s*$/,''));
  var i2=t.indexOf('const TOPICS='),j2=t.indexOf('\n',i2),TP=JSON.parse(t.slice(i2+13,j2).replace(/;\s*$/,''));
  var G=[];
  G.push({h:'পুরো Part (ভেতরের সবকিছু একসাথে)',items:[{f:'ls:p1',t:'Part 1 — পুরোটা',s:'ls:p1'},{f:'ls:p2',t:'Part 2 — সব Cue Card',s:'ls:p2'},{f:'ls:p3',t:'Part 3 — পুরোটা',s:'ls:p3'},{f:'ls:ft',t:'Full Test — পুরোটা',s:'ls:ft'}]});
  G.push({h:'Part 1 — টপিক',items:TP.map(function(x){return {f:'ls:p1:t'+x.n,t:x.n+'. '+x.title,s:'ls:p1:t'+x.n}})});
  [2,3].forEach(function(p){
   G.push({h:'Part '+p+' — সাবজেক্ট (পুরো সাবজেক্ট একসাথে)',items:P.cats.map(function(c){return {f:'ls:p'+p+':'+c.k,t:c.n,s:'ls:p'+p+':'+c.k}})});
   P.cats.forEach(function(c){var cs=P.cards.filter(function(d){return d.cat===c.k&&(p===2||d.p3.length)});if(!cs.length)return;
    G.push({h:'Part '+p+' — '+c.n+' (প্রতিটা '+(p===2?'Cue Card':'প্রশ্ন সেট')+')',items:cs.map(function(d,i){return {f:'ls:p'+p+':c'+d.id,t:(i+1)+'. '+d.title,s:'ls:p'+p+':c'+d.id}})})})});
  var ft=P.cards.filter(function(c){return c.p3.length});
  G.push({h:'Full Test (প্রতিটা)',items:ft.map(function(c,i){return {f:'ls:ft:'+(i+1),t:'Full Test '+(i+1)+' — '+String(c.title).slice(0,40),s:'ls:ft:'+(i+1)}})});
  cKeys(cb,'Learn Speaking এর যেকোনো অংশ লক/লুকান/Admin করুন: পুরো Part, একটা সাবজেক্ট, বা আলাদা আলাদা Cue Card। যেমন Part 2 এর সব Cue Card লক করতে "Part 2 — সব Cue Card" এ ⭐ Prime চাপুন; আর কিছু কার্ড ফ্রি রাখতে নিচে সেই কার্ডগুলো ফ্রি রাখুন (পুরো Part লক না করে শুধু নির্দিষ্ট সাবজেক্ট/কার্ড লক করুন)।',G,false)
 }).catch(function(){cb.innerHTML='<div class="adn">Learn Speaking এর ডেটা লোড হয়নি। ইন্টারনেট দেখে আবার চেষ্টা করুন।</div>'})}

function loadData(n){return new Promise(function(res){if(window['D_'+n])return res(window['D_'+n]);var s=document.createElement('script');s.src='data/'+n+'.js';s.onload=function(){res(window['D_'+n]||[])};s.onerror=function(){res([])};document.head.appendChild(s)})}
function rContent(b){
 PM='hide';
 b.innerHTML='<div class="adt" id="ck"><button type="button" data-k="tests"'+(ckind==='tests'?' class="on"':'')+'>Reading টেস্ট</button>'+GK.map(function(c){return '<button type="button" data-k="'+c[0]+'"'+(ckind===c[0]?' class="on"':'')+'>'+c[1]+'</button>'}).join('')+CK.map(function(c){return '<button type="button" data-k="'+c[0]+'"'+(ckind===c[0]?' class="on"':'')+'>'+c[1]+'</button>'}).join('')+'</div><div id="cb">'+sk()+'</div>';
 $$('#ck button',b).forEach(function(x){x.onclick=function(){ckind=x.dataset.k;rContent(b)}});
 var cb=$('#cb',b);if(ckind==='tests')return cTests(cb);
 if(ckind.indexOf('g_')===0)return cGate(cb,ckind);
 var c=CK.filter(function(z){return z[0]===ckind})[0];
 Promise.all([loadData(c[0]),db.collection('content').doc(c[0]).get()]).then(function(r){
  var base=r[0],doc=r[1].exists?r[1].data():{},add=doc.add||[],hide=doc.hide||[];
  var id=function(x){return x[c[2][0]]};
  function save(){return db.collection('content').doc(c[0]).set({add:add,hide:hide}).then(function(){log('content '+c[0]);H.toast('সেভ হয়েছে (ইউজার পরের বার খুললে দেখবে)');rContent(b)}).catch(function(e){H.toast('হয়নি: '+((e&&e.code)||e))})}
  var items=add.map(function(x,i){return {x:x,a:i}}).concat(base.map(function(x){return {x:x}}));
  cb.innerHTML='<div class="adn" style="margin:0 2px 8px">মোট '+H.bn(base.length+add.length)+'টি · লুকানো '+H.bn(hide.length)+'টি</div><button class="adbtn p" id="cadd" type="button" style="width:100%;margin-bottom:10px">＋ নতুন যোগ করুন</button><div class="adq"><input class="ki" id="cq" placeholder="🔍 খুঁজুন"></div><div class="cd" id="cl"></div>';
  function paint(){var q=($('#cq',cb).value||'').toLowerCase();var L=items.filter(function(it){return !q||JSON.stringify(it.x).toLowerCase().indexOf(q)>=0}).slice(0,80);
   $('#cl',cb).innerHTML=L.map(function(it,i){var hid=hide.indexOf(id(it.x))>=0;return '<div class="adrow"><div class="nm"><b>'+esc(it.x[c[2][0]])+(it.a!=null?'<span class="adbg b">নতুন</span>':'')+(hid?'<span class="adbg r">লুকানো</span>':'')+'</b><span>'+esc(it.x[c[2][2]]||it.x[c[2][1]]||'')+'</span></div><button class="adbtn" data-i="'+i+'" style="padding:8px 10px">'+(it.a!=null?'🗑 মুছুন':hid?'দেখান':'লুকান')+'</button></div>'}).join('')||'<div class="adn">কিছু নেই</div>';
   $$('#cl [data-i]',cb).forEach(function(bt){bt.onclick=function(){if(!guard())return;var it=L[+bt.dataset.i];if(it.a!=null){add.splice(it.a,1)}else{var k=id(it.x),p=hide.indexOf(k);if(p>=0)hide.splice(p,1);else hide.push(k)}save()}})}
  paint();$('#cq',cb).oninput=paint;
  $('#cadd',cb).onclick=function(){if(!guard())return;H.dlg('<b>নতুন '+c[1]+'</b>'+c[2].map(function(f,i){return (f==='q'||f==='e'||f==='m')?'<textarea class="adta" data-f="'+f+'" placeholder="'+c[3][i]+'"></textarea>':'<input class="ki" data-f="'+f+'" placeholder="'+c[3][i]+'">'}).join(''),function(o){var x={};$$('[data-f]',o).forEach(function(e){x[e.dataset.f]=e.value.trim()});if(!x[c[2][0]]||!(x[c[2][3]]||x[c[2][2]])){H.toast('সব ঘর পূরণ করুন');return false}add.unshift(x);save()},'যোগ করুন')}
 }).catch(function(e){cb.innerHTML='<div class="cd note">লোড হয়নি: '+esc((e&&e.code)||e)+'</div>'})}
function cTests(cb,only){
 var F=(window.FULL_TESTS||[]).map(function(t){return {f:'full-test-'+String(t.n).padStart(2,'0')+'.html',t:'Full Test '+t.n,s:'full-test-'+String(t.n).padStart(2,'0')+'.html'}}),Sg=(window.SINGLE_TESTS||[]).map(function(t){return {f:'test-'+String(t.n).padStart(2,'0')+'.html',t:'Single Test '+t.n+' — '+(t.t||''),s:'test-'+String(t.n).padStart(2,'0')+'.html'}});
 var G=[];if(only!=='single')G.push({h:'Full Test',items:F});if(only!=='full')G.push({h:'Single Test',items:Sg});
 cKeys(cb,'',G,false)}


/* ================= email composer ================= */
function pickUsers(group){var U=D.users,now=Date.now();
 return U.filter(function(u){if(!u.email)return false;if(group==='all')return true;if(group==='prime')return isPrime(u);if(group==='active')return now-(u.lastSeen||0)<7*DAY;if(group==='inactive')return now-(u.lastSeen||0)>14*DAY;if(group==='none')return !(u.stats&&u.stats.tests);return false})}
function compose(preset){
 var sel=preset?preset.slice():[];
 var o=H.dlg('<b>✉️ ইমেইল পাঠান</b><div class="adn">কাকে পাঠাবেন?</div><select class="adsel" id="ecg" style="width:100%"><option value="pick">বেছে নেব</option><option value="all">সব ইউজার</option><option value="prime">Prime ইউজার</option><option value="active">গত ৭ দিনে সক্রিয়</option><option value="inactive">১৪ দিনের বেশি আসেনি</option><option value="none">এখনো কোনো টেস্ট দেয়নি</option></select><div class="adq" style="margin-top:8px"><input class="ki" id="ecq" placeholder="🔍 ইউজার খুঁজুন"></div><div id="ecl" style="max-height:140px;overflow:auto;border:1px solid var(--bd,#E2E8F0);border-radius:12px;padding:4px 10px"></div><div class="adn" id="ecn" style="margin:6px 0"></div><input class="ki" id="ecs" placeholder="বিষয় (Subject)"><textarea class="adta" id="ecb" placeholder="আপনার বার্তা লিখুন..."></textarea><label class="adn" style="display:flex;gap:8px;align-items:center;margin-top:6px"><input type="checkbox" id="eci" checked> অ্যাপের ভেতরেও নোটিফিকেশন পাঠান</label><div class="adg" style="margin-top:10px"><button type="button" id="ecg1" class="adbtn p">Gmail-এ খুলুন</button><button type="button" id="ecm">মেইল অ্যাপে খুলুন</button><button type="button" id="ecc" style="grid-column:1/-1">ঠিকানাগুলো কপি করুন</button></div>',function(){return false},'বন্ধ করুন');
 var ok=o.querySelector('[data-ok]');if(ok)ok.style.display='none';o.firstChild.style.maxHeight='92vh';o.firstChild.style.overflow='auto';
 function emails(){var g=$('#ecg',o).value;return g==='pick'?sel.filter(function(u){return u.email}):pickUsers(g)}
 function paint(){var g=$('#ecg',o).value,q=($('#ecq',o).value||'').toLowerCase();
  $('#ecq',o).parentNode.style.display=g==='pick'?'':'none';$('#ecl',o).style.display=g==='pick'?'':'none';
  if(g==='pick'){var L=D.users.filter(function(u){return u.email&&(!q||((u.name||'')+u.email).toLowerCase().indexOf(q)>=0)});
   $('#ecl',o).innerHTML=L.map(function(u,i){return '<label class="adrow" style="padding:7px 0;cursor:pointer"><input type="checkbox" data-i="'+i+'"'+(sel.indexOf(u)>=0?' checked':'')+'><div class="nm"><b>'+esc(u.name||'(নাম নেই)')+'</b><span>'+esc(u.email)+'</span></div></label>'}).join('');
   $$('#ecl input',o).forEach(function(c){c.onchange=function(){var u=L[+c.dataset.i],p=sel.indexOf(u);if(c.checked&&p<0)sel.push(u);if(!c.checked&&p>=0)sel.splice(p,1);paint2()}})}
  paint2()}
 function paint2(){$('#ecn',o).textContent=H.bn(emails().length)+' জনকে যাবে'}
 $('#ecg',o).onchange=paint;$('#ecq',o).oninput=paint;paint();
 function data(){var L=emails();if(!L.length){H.toast('কাউকে বেছে নিন');return null}var su=$('#ecs',o).value.trim(),bd=$('#ecb',o).value.trim();if(!su||!bd){H.toast('বিষয় ও বার্তা লিখুন');return null}return {L:L,su:su,bd:bd}}
 function inapp(d){if($('#eci',o).checked){d.L.forEach(function(u){db.collection('users').doc(u.uid).collection('inbox').add({text:d.su+' — '+d.bd,ts:Date.now(),read:false,from:'admin'}).catch(function(){})})}log('email '+d.L.length+' users: '+d.su)}
 $('#ecg1',o).onclick=function(){if(!guard())return;var d=data();if(!d)return;var to=d.L.map(function(u){return u.email}).join(',');window.open('https://mail.google.com/mail/?view=cm&fs=1&bcc='+encodeURIComponent(to)+'&su='+encodeURIComponent(d.su)+'&body='+encodeURIComponent(d.bd),'_blank');inapp(d)};
 $('#ecm',o).onclick=function(){if(!guard())return;var d=data();if(!d)return;location.href='mailto:?bcc='+encodeURIComponent(d.L.map(function(u){return u.email}).join(','))+'&subject='+encodeURIComponent(d.su)+'&body='+encodeURIComponent(d.bd);inapp(d)};
 $('#ecc',o).onclick=function(){var L=emails();if(!L.length){H.toast('কাউকে বেছে নিন');return}var t=L.map(function(u){return u.email}).join(', ');(navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(t):Promise.reject()).then(function(){H.toast('কপি হয়েছে')}).catch(function(){prompt('কপি করুন:',t)})}}

/* ================= inbox ================= */
function sw(id,t,sub,on){return '<div class="adsw"><div><b>'+t+'</b><small>'+sub+'</small></div><button type="button" id="'+id+'" class="'+(on?'on':'')+'"></button></div>'}


function rRefer(b){
 Promise.all([db.collection('referrals').get(),db.collection('users').get(),db.collectionGroup('mockbuy').get()]).then(function(r){
  var R=r[0].docs.map(function(d){return d.data()}).sort(function(a,c){return (c.ts||0)-(a.ts||0)});
  var U={};r[1].docs.forEach(function(d){var x=d.data();U[d.id]=x});
  var spent={},coinBuys=[];r[2].docs.forEach(function(d){var x=d.data(),u=d.ref.parent.parent.id;if(x.via==='coins'){spent[u]=(spent[u]||0)+(x.coins||100);coinBuys.push({u:u,n:x.n||d.id,ts:x.ts,c:x.coins||100})}});
  var by={};R.forEach(function(x){(by[x.referrerUid]=by[x.referrerUid]||[]).push(x)});
  var earnedBy={};R.forEach(function(x){earnedBy[x.referrerUid]=(earnedBy[x.referrerUid]||0)+(x.coins||10)});
  var sus=Object.keys(spent).filter(function(u){return spent[u]>(earnedBy[u]||0)});
  var nm=function(u){var x=U[u]||{};return esc(x.name||x.email||u)};
  var allU=Object.keys(by).concat(Object.keys(spent).filter(function(u){return !by[u]}));
  var rows=Object.keys(by).sort(function(a,c){return by[c].length-by[a].length}).map(function(u){var e=by[u].reduce(function(a,x){return a+(x.coins||10)},0),sp=spent[u]||0;return '<div class="adrow" style="align-items:flex-start'+(spent[u]>e?';background:#FEE2E2;border-radius:10px;padding:6px':'')+'"><div class="nm" style="white-space:normal"><b style="white-space:normal">'+nm(u)+(spent[u]>e?' <span class="adbg r" style="background:#DC2626;color:#fff">⚠️ সন্দেহজনক</span>':'')+'</b><span style="white-space:normal">'+esc((U[u]||{}).email||'')+'</span><span style="white-space:normal">বন্ধু: '+by[u].map(function(x){return esc(x.newName||x.newEmail||'?')}).join(', ')+'</span></div><div style="text-align:right;font-size:13px"><b>'+by[u].length+' জন</b><br>'+e+' কয়েন<br><span style="opacity:.7">খরচ '+sp+'</span></div></div>'}).join('');
  var tc=0,ts=0;R.forEach(function(x){tc+=(x.coins||10)});Object.keys(spent).forEach(function(u){ts+=spent[u]});
  var susHtml=sus.length?'<div class="adh" style="color:#DC2626">⚠️ সন্দেহজনক ('+sus.length+' জন) — আয়ের চেয়ে বেশি কয়েন খরচ</div><div class="cd" style="border:2px solid #DC2626">'+sus.map(function(u){return '<div class="adrow"><div class="nm"><b>'+nm(u)+'</b><span>'+esc((U[u]||{}).email||'')+' · আয় '+(earnedBy[u]||0)+' · খরচ '+spent[u]+'</span></div><b style="color:#DC2626">+'+(spent[u]-(earnedBy[u]||0))+'</b></div>'}).join('')+'<div class="adn">কাউকে আটকাতে চাইলে ইউজার প্রোফাইল থেকে তাকে ব্যান করুন।</div></div>':'';
  b.innerHTML=susHtml+'<div class="adh">⚙️ সেটিং</div><div class="cd"><div class="adn">একজন রেফার করলে কত কয়েন পাবে</div><input class="adta" id="rfr" type="number" min="1" style="height:44px" value="'+(+CFG.refReward>0?+CFG.refReward:10)+'"><div class="adn">একটা মক টেস্ট কিনতে কত কয়েন লাগবে</div><input class="adta" id="rfm" type="number" min="1" style="height:44px" value="'+(+CFG.mockCoins>0?+CFG.mockCoins:100)+'"><button class="adbtn p" id="rfs" type="button" style="width:100%;margin-top:10px">সেভ করুন</button><div class="adn">নতুন সংখ্যা শুধু পরের রেফারেল/কেনায় প্রযোজ্য। আগের কয়েন বদলায় না।</div></div><div class="adh">🎁 রেফারেল সারাংশ</div><div class="cd"><div class="adrow"><div class="nm"><b>মোট রেফারেল</b></div><b>'+R.length+'</b></div><div class="adrow"><div class="nm"><b>মোট কয়েন দেওয়া হয়েছে</b></div><b>'+tc+'</b></div><div class="adrow"><div class="nm"><b>কয়েন খরচ (মক কেনা)</b></div><b>'+ts+'</b></div><div class="adrow"><div class="nm"><b>রেফার করেছে এমন ইউজার</b></div><b>'+Object.keys(by).length+'</b></div></div>'+
  '<div class="adh">👥 কে কাকে রেফার করেছে</div><div class="cd">'+(rows||'<div class="adn">এখনো কোনো রেফারেল নেই</div>')+'</div>'+
  '<div class="adh">🕒 সাম্প্রতিক রেফারেল</div><div class="cd">'+(R.slice(0,30).map(function(x){return '<div class="adrow"><div class="nm"><b>'+esc(x.newName||x.newEmail||'?')+'</b><span>রেফার করেছে: '+nm(x.referrerUid)+' · '+H.fdate(x.ts)+'</span></div></div>'}).join('')||'<div class="adn">—</div>')+'</div>'+
  '<div class="adh">🎓 কয়েন দিয়ে মক আনলক</div><div class="cd">'+(coinBuys.sort(function(a,c){return (c.ts||0)-(a.ts||0)}).map(function(x){return '<div class="adrow"><div class="nm"><b>'+nm(x.u)+'</b><span>Mock '+x.n+' · '+H.fdate(x.ts)+'</span></div><b>'+(x.c||100)+' 🪙</b></div>'}).join('')||'<div class="adn">এখনো কেউ কয়েন খরচ করেনি</div>')+'</div>'
 var sv=$('#rfs',b);if(sv)sv.onclick=function(){if(!guard())return;var r1=Math.round(+$('#rfr',b).value),m1=Math.round(+$('#rfm',b).value);if(!(r1>0&&m1>0)){H.toast('সঠিক সংখ্যা দিন');return}saveCfg({refReward:r1,mockCoins:m1},'সেভ হয়েছে');log('referral settings')}
 }).catch(function(e){b.innerHTML='<div class="cd note">লোড হয়নি: '+esc((e&&e.code)||e)+' — Firestore rules আবার Publish করুন</div>'})}
var NTY={offer:'🎁 অফার',mock:'🎓 নতুন মক টেস্ট',exam:'📝 নতুন রিসেন্ট এক্সাম',update:'🚀 আপডেট',general:'📣 সাধারণ নোটিশ'};
var NAC={none:'কিছু না (শুধু বন্ধ হবে)',prime:'Premium পেজ খুলবে',mocks:'Full Mock Test লিস্ট খুলবে',recent:'Recent Exam Writing খুলবে',link:'লিঙ্ক খুলবে'};
function ntList(b){
 var L=(CFG.notices||[]).slice();var box=$('#ntl',b);if(!box)return;
 box.innerHTML=(L.length?L.map(function(n,i){return '<div class="adrow" style="align-items:center"><div class="nm" style="white-space:normal"><b style="white-space:normal">'+esc(n.title||'(শিরোনাম নেই)')+(n.on?'<span class="adbg k">চালু</span>':'<span class="adbg r">বন্ধ</span>')+'</b><span>'+(NTY[n.type]||'')+' · '+esc(NAC[n.action||'none'])+'</span></div><button class="adbtn" data-e="'+i+'" style="padding:8px 10px">এডিট</button></div>'}).join(''):'<div class="adn">কোনো নোটিশ নেই</div>')+'<button class="adbtn p" id="ntn" type="button" style="width:100%;margin-top:10px">➕ নতুন নোটিশ</button>';
 function inp(id,v){return '<input class="adta" id="'+id+'" style="height:44px" value="'+esc(v||'')+'">'}
 function sel(id,M,cur){return '<select class="adta" id="'+id+'" style="height:44px">'+Object.keys(M).map(function(k){return '<option value="'+k+'"'+(cur===k?' selected':'')+'>'+M[k]+'</option>'}).join('')+'</select>'}
 function edit(i){var n=i>=0?Object.assign({},L[i]):{id:'n'+Date.now(),type:'offer',on:true,action:'prime',later:'Later',btn:'Claim Offer'};
  var o=H.dlg('<div style="max-height:68vh;overflow:auto;display:flex;flex-direction:column;gap:8px"><b>'+(i>=0?'নোটিশ এডিট':'নতুন নোটিশ')+'</b>'+
  '<div class="adn">ধরন</div>'+sel('nty',NTY,n.type)+
  '<div class="adn">ছোট লাইন (ঐচ্ছিক) — যেমন: আজকের জন্য বিশেষ নোটিশ!</div>'+inp('nsb',n.sub)+
  '<div class="adn">বড় শিরোনাম</div>'+inp('nti',n.title)+
  '<div class="adn">বিস্তারিত লেখা</div><textarea class="adta" id="nbd">'+esc(n.body||'')+'</textarea>'+
  '<div class="adn">হলুদ ব্যাজ (ঐচ্ছিক) — যেমন: Limited Time Only</div>'+inp('nbg',n.badge)+
  '<div class="adn">ফিতার লেখা (ঐচ্ছিক, ছবির নিচের ফিতা)</div>'+inp('nrb',n.ribbon)+
  '<div class="adn">বাটন চাপলে কী হবে</div>'+sel('nac',NAC,n.action||'none')+
  '<div class="adn">বাটনের লেখা</div>'+inp('nbt',n.btn)+
  '<div class="adn">লিঙ্ক (শুধু "লিঙ্ক খুলবে" হলে)</div>'+inp('nur',n.url)+
  '<div class="adn">"পরে দেখুন" বাটনের লেখা</div>'+inp('nlt',n.later||'Later')+
  '<label style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="non"'+(n.on?' checked':'')+'> চালু</label>'+
  '<label style="display:flex;gap:8px;align-items:center"><input type="checkbox" id="nrp"'+(n.repeat?' checked':'')+'> প্রতিবার অ্যাপ খুললে দেখাবে (না দিলে একবারই)</label>'+
  '<div style="display:flex;gap:8px"><button class="adbtn" id="npv" type="button" style="flex:1">👁 প্রিভিউ</button>'+(i>=0?'<button class="adbtn" id="ndl" type="button" style="flex:1;color:#DC2626">🗑 মুছুন</button>':'')+'</div></div>',
  function(o){
   if(!guard())return false;var t=$('#nti',o).value.trim();if(!t){H.toast('শিরোনাম লিখুন');return false}
   var x={id:n.id,type:$('#nty',o).value,sub:$('#nsb',o).value.trim(),title:t,body:$('#nbd',o).value.trim(),badge:$('#nbg',o).value.trim(),ribbon:$('#nrb',o).value.trim(),action:$('#nac',o).value,btn:$('#nbt',o).value.trim(),url:$('#nur',o).value.trim(),later:$('#nlt',o).value.trim()||'Later',on:$('#non',o).checked,repeat:$('#nrp',o).checked,ts:Date.now()};
   var A=(CFG.notices||[]).slice();if(i>=0)A[i]=x;else A.unshift(x);
   saveCfg({notices:A},'নোটিশ সেভ হয়েছে').then(function(){log('notice');ntList(b)})},'সেভ');
  $('#npv',o).onclick=function(){var g=function(id){return $('#'+id,o).value};window.IMNotice&&IMNotice.show({id:'pv',type:g('nty'),sub:g('nsb'),title:g('nti')||'শিরোনাম',body:g('nbd'),badge:g('nbg'),ribbon:g('nrb'),action:g('nac'),btn:g('nbt'),later:g('nlt')},true)};
  var dl=$('#ndl',o);if(dl)dl.onclick=function(){if(!guard())return;var A=(CFG.notices||[]).slice();A.splice(i,1);saveCfg({notices:A},'মোছা হয়েছে').then(function(){o.remove();ntList(b)})}}
 $('#ntn',box).onclick=function(){edit(-1)};
 $$('[data-e]',box).forEach(function(bt){bt.onclick=function(){edit(+bt.dataset.e)}})}
/* ================= card email (EmailJS, one card to many users) ================= */
var SITE='https://ieltsmaster.github.io';
var CARDS=[
 {id:'welcome',name:'🎁 Welcome bonus — free first Mock Test',ribbon:'WELCOME BONUS',title:'Your first Mock Test is FREE',sub:'A welcome gift for every learner',
  body:'Your first Full Mock Test came free with your account as a welcome bonus.\nTake it now to find out your current level. You get an overall band score, a score for each module and a full report with every answer.\nThe other Mock Tests are paid. You can buy them in the app, or contact the admin from the Help button to get them.\nStart today and see how close you are to your target band.',btn:'Take your free Mock Test',url:SITE+'/?go=mock'},
 {id:'tests',name:'📚 New tests uploaded',ribbon:'NEW TESTS',title:'New tests are live',sub:'Fresh practice for you',
  body:'We have just uploaded new tests to IELTS Master.\nOpen Practice and choose Reading, Listening or Writing to try them. Every test has an instant band score, a detailed report and explanations for your mistakes.\nA little practice every day is the fastest way to a higher band.',btn:'Open the new tests',url:SITE+'/?go=tests'},
 {id:'mock',name:'🎓 New Mock Test available',ribbon:'NEW MOCK TEST',title:'A new Mock Test is ready',sub:'Real exam timing, real exam feel',
  body:'A new Full Mock Test has been added.\nIt covers Listening, Reading, Writing and Speaking under real exam conditions, and ends with your band scores and a result card you can download.\nPick a quiet time, put on your headphones and give it your best.',btn:'Go to Mock Tests',url:SITE+'/?go=mock'},
 {id:'offer',name:'💸 Special offer',ribbon:'SPECIAL OFFER',title:'A special offer for you',sub:'For a limited time',
  body:'We have a special offer on IELTS Master Prime and Mock Tests for a short time.\nPrime unlocks every test and gives you unlimited AI feedback on your Writing and Speaking.\nOpen the app and tap Prime to see the offer, or message the admin from the Help button.',btn:'See the offer',url:SITE},
 {id:'update',name:'🚀 Website updated',ribbon:'WHAT\'S NEW',title:'IELTS Master has a new look',sub:'Faster, cleaner and easier to use',
  body:'We have updated the website and the app with a new design, a new logo and more tests.\nYou can now reply to messages from the admin, and your results, reports and progress are easier to find.\nOpen the app to see what is new.',btn:'Open IELTS Master',url:SITE},
 {id:'custom',name:'✍️ Your own message',ribbon:'IELTS MASTER',title:'',sub:'',body:'',btn:'Open IELTS Master',url:SITE}
];
function cardHtml(c,name){
 var esc2=function(t){return String(t==null?'':t).replace(/[&<>"]/g,function(m){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]})};
 var ps=String(c.body||'').split(/\n+/).filter(Boolean).map(function(t){return '<p style="margin:0 0 12px;font-size:15px;line-height:1.65;color:#334155">'+esc2(t)+'</p>'}).join('');
 return '<div style="background:#FFF3E8;padding:18px 10px;font-family:Arial,Helvetica,sans-serif"><table role="presentation" align="center" style="width:100%;max-width:560px;margin:auto;border-collapse:collapse;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 6px 24px rgba(242,106,18,.18)">'+
 '<tr><td style="background:#F26A12;background-image:linear-gradient(135deg,#F26A12,#FB8C3C);padding:18px 20px 0">'+
 '<table role="presentation" style="width:100%"><tr><td style="vertical-align:middle"><img src="'+SITE+'/icons/logo-mark.png" width="38" alt="" style="vertical-align:middle;border:0"> <span style="font-size:19px;font-weight:800;color:#fff;vertical-align:middle;margin-left:6px">IELTS Master</span></td><td style="text-align:right;vertical-align:middle"><span style="background:#fff;color:#E8590C;font-size:11px;font-weight:800;letter-spacing:1.2px;padding:6px 11px;border-radius:99px">'+esc2(c.ribbon||'IELTS MASTER')+'</span></td></tr></table>'+
 '<table role="presentation" style="width:100%;margin-top:6px"><tr><td style="vertical-align:bottom;padding-bottom:20px"><div style="font-size:26px;line-height:1.2;font-weight:900;color:#fff">'+esc2(c.title||'Hello from IELTS Master')+'</div>'+(c.sub?'<div style="font-size:14px;color:#FFE9D8;margin-top:8px">'+esc2(c.sub)+'</div>':'')+'</td><td style="width:120px;text-align:right;vertical-align:bottom"><img src="'+SITE+'/icons/duck-card.png" width="112" alt="" style="display:block;margin-left:auto;border:0"></td></tr></table></td></tr>'+
 '<tr><td style="padding:22px 22px 8px"><p style="margin:0 0 12px;font-size:15px;color:#0F172A"><b>Hi '+esc2(name||'there')+',</b></p>'+ps+
 (c.btn?'<table role="presentation" style="margin:16px 0 6px"><tr><td style="background:#F26A12;border-radius:12px"><a href="'+esc2(c.url||SITE)+'" style="display:inline-block;padding:13px 24px;font-size:15px;font-weight:800;color:#fff;text-decoration:none">'+esc2(c.btn)+' &rarr;</a></td></tr></table>':'')+
 '</td></tr><tr><td style="padding:14px 22px 20px"><div style="border-top:1px solid #F1E6DC;padding-top:12px;font-size:12px;color:#64748B;line-height:1.6">Need help? Tap the Help button inside the app and the admin will reply.<br>With best wishes, <b style="color:#E8590C">IELTS Master Team</b> &middot; <a href="'+SITE+'" style="color:#E8590C">ieltsmaster.github.io</a></div></td></tr></table></div>'}
function cardMail(){
 if(!guard())return;
 var E=(CFG||{}).emailjs||{},cur=CARDS[0],val={},sel=[];
 function cp(c){return {ribbon:c.ribbon,title:c.title,sub:c.sub,body:c.body,btn:c.btn,url:c.url}}
 val=cp(cur);
 var o=H.dlg('<b>🎴 কার্ড ইমেইল</b>'+(E.pub&&E.service&&E.template?'':'<div class="adn" style="color:#DC2626">⚠️ আগে EmailJS সেট করুন (কনটেন্ট → Mock Tests → রেজাল্ট ইমেইল)। না হলে ইমেইল যাবে না, শুধু অ্যাপের ইনবক্সে যাবে।</div>')+
 '<div class="adn">কার্ডের ধরন</div><select class="adsel" id="cmt" style="width:100%">'+CARDS.map(function(c,i){return '<option value="'+i+'">'+esc(c.name)+'</option>'}).join('')+'</select>'+
 '<div class="adn">ছোট ট্যাগ</div><input class="ki" id="cmr"><div class="adn">শিরোনাম</div><input class="ki" id="cmh"><div class="adn">উপশিরোনাম</div><input class="ki" id="cms"><div class="adn">মেসেজ (প্রতি লাইন = একটা অনুচ্ছেদ)</div><textarea class="adta" id="cmb" style="min-height:150px"></textarea><div class="adn">বাটনের লেখা</div><input class="ki" id="cmx"><div class="adn">বাটনের লিংক</div><input class="ki" id="cmu">'+
 '<div class="adn" style="margin-top:10px">👁 প্রিভিউ</div><div id="cmp" style="max-height:340px;overflow:auto;border:1px solid #E6EAF2;border-radius:12px"></div>'+
 '<div class="adn" style="margin-top:10px">কাকে পাঠাবেন?</div><select class="adsel" id="cmg" style="width:100%"><option value="all">সব ইউজার</option><option value="pick">বেছে নেব</option><option value="prime">Prime ইউজার</option><option value="active">গত ৭ দিনে সক্রিয়</option><option value="inactive">১৪ দিনের বেশি আসেনি</option><option value="none">এখনো কোনো টেস্ট দেয়নি</option></select>'+
 '<div class="adq" style="margin-top:8px"><input class="ki" id="cmq" placeholder="🔍 নাম বা ইমেইল লিখে ছাঁটুন (ফাঁকা রাখলে সবাই দেখাবে)"></div><div id="cmsa" style="display:flex;gap:8px;margin:6px 0"><button type="button" class="adbtn" id="cma" style="flex:1;padding:8px">✅ এই তালিকার সব সিলেক্ট</button><button type="button" class="adbtn" id="cmc" style="flex:1;padding:8px">✖ সব বাদ দিন</button></div><div id="cml" style="max-height:300px;overflow:auto;border:1px solid #E6EAF2;border-radius:12px;padding:2px 10px"></div><div class="adn" id="cmn" style="font-weight:800"></div>'+
 '<label style="display:flex;gap:8px;align-items:center;margin-top:6px"><input type="checkbox" id="cmi" checked> অ্যাপের ইনবক্সেও পাঠান</label><div class="adn">EmailJS ফ্রি প্ল্যানে মাসে ২০০টা ইমেইল যায়। প্রতি ইউজারের জন্য ১টা করে গোনা হয়।</div>'+
 '<div class="adh" style="margin-top:14px">✉️ নিজের Gmail থেকে পাঠান (স্প্যামে কম যায়)</div><div class="adn">নিচের বাটন চাপলেই কার্ড নিজে কপি হবে আর Gmail খুলবে—বিষয় ও প্রাপক (BCC) বসানো থাকবে। শুধু মেসেজ বক্সে একবার Paste করে Send চাপুন। অনেক জন হলে ৪০ জন করে ভাগ হবে।</div><a class="adbtn p" id="cmgm" href="#" style="display:block;text-align:center;text-decoration:none;margin-top:6px">➡️ চালিয়ে যান (Gmail খুলুন)</a><div class="adn" id="cmgo"></div>'+'<button class="adbtn p" id="cms2" type="button" style="width:100%;margin-top:8px">📤 এখনই পাঠান</button><div class="adn" id="cmo"></div>',function(){},'বন্ধ');
 var ok=o.querySelector('[data-ok]');if(ok)ok.style.display='none';o.firstChild.style.maxHeight='92vh';o.firstChild.style.overflow='auto';
 var gi=0,GN=40;function gl(){return users().map(function(u){return u.email})}
 function gm(){read();var L=gl(),n=Math.ceil(L.length/GN);if(gi>=n)gi=0;$('#cmgm',o).textContent=n>1&&gi>0?'➡️ পরের ব্যাচ ('+H.bn(gi+1)+'/'+H.bn(n)+') – Gmail খুলুন':'➡️ চালিয়ে যান (Gmail খুলুন)';$('#cmgo',o).textContent=L.length?H.bn(L.length)+' জন'+(n>1?', '+H.bn(n)+'টি মেইলে ভাগ হবে':''):'কাউকে বেছে নিন।'}
 function copyHtml(html,txt,ok){try{if(navigator.clipboard&&window.ClipboardItem){navigator.clipboard.write([new ClipboardItem({'text/html':new Blob([html],{type:'text/html'}),'text/plain':new Blob([txt],{type:'text/plain'})})]).then(function(){H.toast(ok)},function(){alt()});return}}catch(e){}alt();function alt(){var d=document.createElement('div');d.contentEditable='true';d.style.cssText='position:fixed;left:-9999px;top:0';d.innerHTML=html;document.body.appendChild(d);var r=document.createRange();r.selectNodeContents(d);var sl=getSelection();sl.removeAllRanges();sl.addRange(r);var good=false;try{good=document.execCommand('copy')}catch(e){}sl.removeAllRanges();d.remove();H.toast(good?ok:'কপি হয়নি, আবার চেষ্টা করুন')}}
 $('#cmgm',o).onclick=function(e){e.preventDefault();read();var L=gl();if(!val.title||!val.body){H.toast('শিরোনাম ও মেসেজ লিখুন');return}if(!L.length){H.toast('কাউকে বেছে নিন');return}var n=Math.ceil(L.length/GN),part=L.slice(gi*GN,gi*GN+GN),me=(window.IMAuth&&IMAuth.email&&IMAuth.email())||'';copyHtml(cardHtml(val,'there'),val.title+'\n\n'+val.body,'কার্ড কপি হয়েছে। Gmail-এ Paste করুন');window.open('https://mail.google.com/mail/?authuser='+encodeURIComponent(me)+'&view=cm&fs=1&to='+encodeURIComponent(me)+'&bcc='+encodeURIComponent(part.join(','))+'&su='+encodeURIComponent(val.title),'_blank');gi++;if(gi>=n){gi=0;H.toast('শেষ ব্যাচ খোলা হয়েছে')}gm()};
 function fill(){$('#cmr',o).value=val.ribbon||'';$('#cmh',o).value=val.title||'';$('#cms',o).value=val.sub||'';$('#cmb',o).value=val.body||'';$('#cmx',o).value=val.btn||'';$('#cmu',o).value=val.url||''}
 function read(){val={ribbon:$('#cmr',o).value.trim(),title:$('#cmh',o).value.trim(),sub:$('#cms',o).value.trim(),body:$('#cmb',o).value.trim(),btn:$('#cmx',o).value.trim(),url:$('#cmu',o).value.trim()||SITE}}
 function prev(){read();$('#cmp',o).innerHTML=cardHtml(val,'Student');if($('#cmgm',o))gm()}
 function users(){var g=$('#cmg',o).value;return g==='pick'?sel.filter(function(u){return u.email}):pickUsers(g)}
 function paint(){var g=$('#cmg',o).value,q=($('#cmq',o).value||'').toLowerCase();$('#cmq',o).parentNode.style.display=g==='pick'?'':'none';$('#cml',o).style.display=g==='pick'?'':'none';$('#cmsa',o).style.display=g==='pick'?'flex':'none';
  if(g==='pick'){var L=D.users.filter(function(u){return u.email&&(!q||((u.name||'')+u.email).toLowerCase().indexOf(q)>=0)});
   $('#cml',o).innerHTML=L.map(function(u,i){return '<label class="adrow" style="padding:7px 0;cursor:pointer"><input type="checkbox" data-i="'+i+'"'+(sel.indexOf(u)>=0?' checked':'')+'><div class="nm"><b>'+esc(u.name||'(নাম নেই)')+'</b><span>'+esc(u.email)+'</span></div></label>'}).join('');
   $$('#cml input',o).forEach(function(c){c.onchange=function(){var u=L[+c.dataset.i],p=sel.indexOf(u);if(c.checked&&p<0)sel.push(u);if(!c.checked&&p>=0)sel.splice(p,1);cnt()}})}
  cnt()}
 function curList(){var q=($('#cmq',o).value||'').toLowerCase();return D.users.filter(function(u){return u.email&&(!q||((u.name||'')+u.email).toLowerCase().indexOf(q)>=0)})}
 $('#cma',o).onclick=function(){curList().forEach(function(u){if(sel.indexOf(u)<0)sel.push(u)});paint()};$('#cmc',o).onclick=function(){sel.length=0;paint()};
 function cnt(){if($('#cmgm',o))gm();var g=$('#cmg',o).value;$('#cmn',o).textContent=H.bn(users().length)+' জনকে যাবে'+(g==='pick'?' (মোট অ্যাকাউন্ট '+H.bn(D.users.filter(function(u){return u.email}).length)+')':'')}
 $('#cmt',o).onchange=function(){cur=CARDS[+this.value];val=cp(cur);fill();prev()};
 ['cmr','cmh','cms','cmb','cmx','cmu'].forEach(function(id){$('#'+id,o).oninput=prev});
 $('#cmg',o).onchange=paint;$('#cmq',o).oninput=paint;fill();prev();paint();
 $('#cms2',o).onclick=function(){if(!guard())return;read();if(!val.title||!val.body){H.toast('শিরোনাম ও মেসেজ লিখুন');return}var L=users();if(!L.length){H.toast('কাউকে বেছে নিন');return}
  var useMail=E.pub&&E.service&&E.template;if(!confirm(H.bn(L.length)+' জনকে কার্ড পাঠাবেন?'+(useMail?'':' (EmailJS নেই, শুধু অ্যাপের ইনবক্সে যাবে)')))return;
  var btn=this,done=0,fail=0,i=0,bad='',inb=$('#cmi',o).checked;btn.disabled=true;
  function step(){if(i>=L.length){btn.disabled=false;$('#cmo',o).textContent='শেষ: '+H.bn(done)+' টি গেছে'+(fail?', '+H.bn(fail)+' টি যায়নি — কারণ: '+bad:'');log('card mail '+cur.id+' to '+L.length);H.toast('পাঠানো শেষ');return}
   var u=L[i++];$('#cmo',o).textContent='পাঠানো হচ্ছে… '+H.bn(i)+' / '+H.bn(L.length);
   if(inb)db.collection('users').doc(u.uid).collection('inbox').add({text:(val.title+' — '+val.body.split(/\n+/)[0]).slice(0,400),ts:Date.now(),read:false,from:'admin'}).catch(function(){});
   if(!useMail){done++;return setTimeout(step,60)}
   fetch('https://api.emailjs.com/api/v1.0/email/send',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({service_id:E.service,template_id:E.template,user_id:E.pub,template_params:{to_email:u.email,to_name:u.name||'',subject:val.title,message_html:cardHtml(val,(u.name||'').split(' ')[0])}})}).then(function(r){if(r.ok){done++;return}fail++;return r.text().then(function(t){if(!bad)bad=u.email+': '+String(t).slice(0,160)})}).catch(function(x){fail++;if(!bad)bad=u.email+': '+(x&&x.message||'network')}).then(function(){setTimeout(step,700)})}
  step()}}
function rInbox(b){
 var an=CFG.announcement||{};
 b.innerHTML='<button class="adbtn p" id="cmail" type="button" style="width:100%;margin-bottom:6px">🎴 কার্ড ইমেইল পাঠান (ডিজাইন করা)</button><button class="adbtn" id="mail" type="button" style="width:100%;margin-bottom:6px">✉️ সাধারণ ইমেইল পাঠান</button><div class="adh">🔔 পপআপ নোটিশ (স্ক্রিনের মাঝখানে কার্ড)</div><div class="cd" id="ntl"></div><div class="adh">📣 সবার জন্য ঘোষণা</div><div class="cd">'+sw('anon','ঘোষণা চালু','চালু থাকলে অ্যাপ খুললে সবার ওপরে দেখাবে',an.on)+'<textarea class="adta" id="ant" placeholder="যেমন: নতুন Full Test যোগ হয়েছে!">'+esc(an.text||'')+'</textarea><button class="adbtn p" id="ans" style="width:100%;margin-top:10px" type="button">ঘোষণা সেভ করুন</button></div><div class="adh">💬 ইউজারের প্রশ্ন / অভিযোগ</div><div id="tk">'+sk()+'</div>';
 $('#mail',b).onclick=function(){compose()};$('#cmail',b).onclick=cardMail;ntList(b);
 var on=!!an.on;$('#anon',b).onclick=function(){on=!on;this.classList.toggle('on',on)};
 $('#ans',b).onclick=function(){if(!guard())return;saveCfg({announcement:{on:on,text:$('#ant',b).value.trim(),ts:Date.now()}},'ঘোষণা সেভ হয়েছে');log('announcement')};
 db.collection('tickets').get().then(function(q){var T=q.docs.map(function(d){var x=d.data();x.id=d.id;return x}).sort(function(a,c){return (c.ts||0)-(a.ts||0)});
  $('#tk',b).innerHTML='<div class="cd">'+(T.length?T.map(function(t,i){return '<div class="adrow" style="align-items:flex-start"><div class="nm" style="white-space:normal"><b style="white-space:normal">'+esc(t.name||t.email)+(t.reply?'<span class="adbg k">উত্তর দেওয়া</span>':'<span class="adbg r">নতুন</span>')+'</b><span style="white-space:normal;color:var(--tx);font-size:13.5px;margin:3px 0">'+esc(t.text)+'</span>'+(t.re?'<span style="white-space:normal;opacity:.7;font-size:12.5px">↩ মেসেজের উত্তরে: '+esc(t.re)+'</span>':'')+'<span>'+H.fdate(t.ts)+' · '+esc(t.email)+'</span>'+(t.reply?'<span style="white-space:normal;color:#166534;margin-top:4px">↳ '+esc(t.reply)+'</span>':'')+'</div><button class="adbtn" data-i="'+i+'" style="padding:8px 10px">'+(t.reply?'বদলান':'উত্তর')+'</button>'+(t.perm?(t.status==='granted'?'<span class="adbg k">✅ দেওয়া হয়েছে</span><button class="adbtn r" data-pr="'+i+'" style="padding:8px 10px">🔒 ফিরিয়ে নিন</button>':t.status==='rejected'?'<span class="adbg r">❌ বাতিল</span><button class="adbtn p" data-pg="'+i+'" style="padding:8px 10px">✅ দিন</button>':'<button class="adbtn p" data-pg="'+i+'" style="padding:8px 10px">✅ পারমিশন দিন</button><button class="adbtn r" data-pr="'+i+'" style="padding:8px 10px">❌ বাতিল</button>'):'')+'</div>'}).join(''):'<div class="adn">কোনো প্রশ্ন আসেনি</div>')+'</div>';
  $$('#tk [data-pg],#tk [data-pr]',b).forEach(function(bt){bt.onclick=function(){if(!guard())return;var gr=bt.dataset.pg!=null,t=T[+(gr?bt.dataset.pg:bt.dataset.pr)],FV=firebase.firestore.FieldValue;db.collection('users').doc(t.uid).set({perms:gr?FV.arrayUnion(t.perm):FV.arrayRemove(t.perm)},{merge:true}).then(function(){return db.collection('tickets').doc(t.id).set({reply:gr?'✅ Permission granted. You can use this content now.':'❌ Permission was not given for this content.',replyTs:Date.now(),status:gr?'granted':'rejected'},{merge:true})}).then(function(){H.toast(gr?'পারমিশন দেওয়া হয়েছে':'বাতিল করা হয়েছে');log((gr?'grant ':'revoke ')+t.perm+' '+t.email);rInbox(b)}).catch(function(e){H.toast('হয়নি: '+((e&&e.code)||e))})}});
  $$('#tk [data-i]',b).forEach(function(bt){bt.onclick=function(){if(!guard())return;var t=T[+bt.dataset.i];H.dlg('<b>উত্তর দিন</b><div class="adn">'+esc(t.text)+'</div><textarea class="adta" id="rp">'+esc(t.reply||'')+'</textarea>',function(o){var r=$('#rp',o).value.trim();if(!r)return false;db.collection('tickets').doc(t.id).set({reply:r,replyTs:Date.now(),status:'answered'},{merge:true}).then(function(){log('ticket reply');H.toast('উত্তর পাঠানো হয়েছে');rInbox(b)})},'পাঠান')}})
 }).catch(function(e){$('#tk',b).innerHTML='<div class="cd note">লোড হয়নি: '+esc((e&&e.code)||e)+'</div>'})}

/* ================= AI ================= */
function rAI(b){
 var U=D.users,d=new Date().toISOString().slice(0,10);
 var use=U.map(function(u){return {u:u,t:(u.aiToday&&u.aiToday.d===d)?u.aiToday.n:0,all:u.aiTotal||0}}).filter(function(x){return x.all>0}).sort(function(a,c){return c.all-a.all});
 var on=CFG.aiOn!==false,tot=use.reduce(function(a,x){return a+x.all},0),td=use.reduce(function(a,x){return a+x.t},0);
 b.innerHTML='<div class="adk"><div class="cd"><small>আজ AI ব্যবহার</small><b>'+H.bn(td)+'</b></div><div class="cd"><small>মোট AI ব্যবহার</small><b>'+H.bn(tot)+'</b></div></div><div class="cd">'+sw('aion','AI চালু','বন্ধ করলে Writing/Speaking ফিডব্যাক কেউ পাবে না',on)+'<div class="adh" style="margin-bottom:6px">প্রতি ইউজার দিনে সর্বোচ্চ কতবার? <small>০ = সীমা নেই · Prime ইউজার সীমার বাইরে</small></div><div class="adq"><input class="ki" id="ail" type="number" min="0" value="'+(CFG.aiLimit||0)+'"><button class="adbtn p" id="ais" type="button">সেভ</button></div></div>'+
 '<div class="adn" style="margin:10px 2px">ℹ️ সীমা অ্যাপের ভেতরে গোনা হয়। বাড়তি নিরাপত্তা চাইলে Cloudflare Worker-এও সীমা বসানো যায় (পরের ধাপ)।</div><div class="adh">কে কত AI ব্যবহার করেছে</div><div class="cd">'+(use.length?use.map(function(x){return '<div class="adrow"><div class="nm"><b>'+esc(x.u.name||x.u.email)+'</b><span>'+esc(x.u.email||'')+'</span></div><div class="rt">'+H.bn(x.all)+'<small>আজ '+H.bn(x.t)+'</small></div></div>'}).join(''):'<div class="adn">এখনো কেউ ব্যবহার করেনি (নতুন সংস্করণ থেকে গণনা শুরু)</div>')+'</div>';
 $('#aion',b).onclick=function(){if(!guard())return;on=!on;this.classList.toggle('on',on);saveCfg({aiOn:on},on?'AI চালু':'AI বন্ধ');log('ai '+on)};
 $('#ais',b).onclick=function(){if(!guard())return;saveCfg({aiLimit:Math.max(0,+$('#ail',b).value||0)},'সীমা সেভ হয়েছে');log('ai limit')};agentChats(b)}
function agentChats(b){
 var w=document.createElement('div');w.innerHTML='<div class="adh" style="margin-top:14px">💬 এআই এজেন্টের সাথে ইউজারদের কথোপকথন</div><div class="cd" id="acl">'+(S&&S.sk?'':'লোড হচ্ছে...')+'</div>';b.appendChild(w);
 var box=w.querySelector('#acl');
 db.collection('agentchats').get().then(function(q){
  var L=q.docs.map(function(x){var o=x.data();o.id=x.id;return o}).sort(function(p,c){return (c.ts||0)-(p.ts||0)}).slice(0,100);
  if(!L.length){box.innerHTML='<div class="adn">এখনো কোনো কথোপকথন নেই। ইউজাররা এজেন্টের সাথে কথা বললে এখানে দেখা যাবে।</div>';return}
  box.innerHTML=L.map(function(c,i){return '<div class="adrow" data-i="'+i+'" style="cursor:pointer"><div class="nm"><b>'+esc(c.name||c.email||'ইউজার')+'</b><span>'+esc(c.title||'')+' · '+(c.n||0)+' মেসেজ · '+new Date(c.ts||0).toLocaleString()+'</span></div><span class="adbtn" style="padding:8px 12px">দেখুন</span></div>'}).join('');
  Array.prototype.forEach.call(box.querySelectorAll('[data-i]'),function(r){r.onclick=function(){var c=L[+r.dataset.i];
   H.dlg('<b>'+esc(c.name||c.email||'')+'</b><div class="adn">'+esc(c.email||'')+'</div><div style="max-height:55vh;overflow:auto;margin-top:8px">'+(c.msgs||[]).map(function(m){return '<div style="margin:6px 0;padding:8px 10px;border-radius:10px;background:'+(m.r==='u'?'#DBEAFE':'rgba(100,116,139,.12)')+'"><small style="opacity:.6">'+(m.r==='u'?'ইউজার':'এজেন্ট')+'</small><div style="white-space:pre-wrap;font-size:14px">'+esc(m.t||'')+'</div></div>'}).join('')+'</div>',function(){})}});
 }).catch(function(e){box.innerHTML='<div class="adn">লোড হয়নি: '+esc(e.message||e)+' (Firebase rules আপডেট করতে হবে)</div>'})}


/* ================= Prime ================= */
var PSUB='pay';
function rPrime(b){
 if(PSUB==='lock'){PM='prime';b.innerHTML='<div id="psw"></div><div id="pcw"></div>';psw(b);permAdmin($('#pcw',b));return}
 rPrimePay(b);psw(b,1)}
function psw(b,pre){var h='<div class="adt" id="psb" style="margin-bottom:8px"><button type="button" data-s="pay"'+(PSUB==='pay'?' class="on"':'')+'>💳 পেমেন্ট ও Prime ইউজার</button><button type="button" data-s="lock"'+(PSUB==='lock'?' class="on"':'')+'>🔒 কোন কন্টেন্ট Premium</button></div>';if(pre)b.insertAdjacentHTML('afterbegin',h);else $("#psw",b).innerHTML=h;$$('#psb button',b).forEach(function(x){x.onclick=function(){PSUB=x.dataset.s;rPrime(b)}})}
function rPrimePay(b){
 var U=D.users,pay=CFG.pay||{};
 var P=U.filter(isPrime).sort(function(a,c){return a.prime.until-c.prime.until});
 b.innerHTML='<div class="adh" style="margin-top:0">💳 পেমেন্টের তথ্য (ইউজার দেখবে)</div><div class="cd"><div class="adq"><input class="ki" id="pb1" placeholder="bKash নম্বর" value="'+esc(pay.bkash||'')+'"><input class="ki" id="pn1" placeholder="Nagad নম্বর" value="'+esc(pay.nagad||'')+'"></div><div class="adq"><input class="ki" id="pp1" placeholder="দাম (যেমন ৫০০ টাকা)" value="'+esc(pay.price||'')+'"><input class="ki" id="pd1" type="number" min="1" placeholder="কত দিন" value="'+(CFG.primeDays||30)+'"></div><textarea class="adta" id="pi1" placeholder="নির্দেশনা: যেমন Send Money করে TrxID দিন">'+esc(pay.note||'')+'</textarea><button class="adbtn p" id="pvs" style="width:100%;margin-top:10px" type="button">সেভ করুন</button></div>'+
 '<div class="adh">🧾 পেমেন্টের অনুরোধ</div><div id="pl">'+sk()+'</div><div class="adh">⭐ চালু Prime ইউজার <small>'+H.bn(P.length)+'</small></div><div class="cd">'+(P.length?P.map(function(u){return '<div class="adrow" data-u="'+esc(u.uid)+'" style="cursor:pointer"><div class="nm"><b>'+esc(u.name||u.email)+'</b><span>মেয়াদ শেষ: '+H.fdate(u.prime.until)+' ('+H.bn(Math.ceil((u.prime.until-Date.now())/DAY))+' দিন বাকি)</span></div><div class="rt" style="color:var(--pr);font-size:12px">খুলুন ›</div></div>'}).join(''):'<div class="adn">কেউ নেই। ইউজার তালিকা থেকে যে কাউকে Prime দিতে পারেন।</div>')+'</div>';
 $$('[data-u]',b).forEach(function(r){r.onclick=function(){profile(U.filter(function(x){return x.uid===r.dataset.u})[0])}});
 $('#pvs',b).onclick=function(){if(!guard())return;saveCfg({primeDays:Math.max(1,+$('#pd1',b).value||180),pay:{bkash:$('#pb1',b).value.trim(),nagad:$('#pn1',b).value.trim(),price:$('#pp1',b).value.trim(),note:$('#pi1',b).value.trim()}},'সেভ হয়েছে');log('pay info')};
 db.collection('payments').get().then(function(q){var Y=q.docs.map(function(d){var x=d.data();x.id=d.id;return x}).sort(function(a,c){return (a.status==='pending'?0:1)-(c.status==='pending'?0:1)||(c.ts||0)-(a.ts||0)});
  $('#pl',b).innerHTML='<div class="cd">'+(Y.length?Y.map(function(y,i){return '<div class="adrow" style="align-items:flex-start"><div class="nm" style="white-space:normal"><b style="white-space:normal">'+esc(y.name||y.email)+' — '+esc(y.method)+(y.status==='pending'?'<span class="adbg r">অপেক্ষায়</span>':y.status==='approved'?'<span class="adbg k">অনুমোদিত</span>':'<span class="adbg g">বাতিল</span>')+'</b><span style="white-space:normal">TrxID: '+esc(y.trx)+' · '+esc(y.amount||'')+'</span><span>'+H.fdate(y.ts)+' · '+esc(y.email)+'</span></div>'+(y.status==='pending'?'<div style="display:flex;flex-direction:column;gap:6px"><button class="adbtn p" data-ap="'+i+'" style="padding:7px 10px">✔ অনুমোদন</button><button class="adbtn r" data-rj="'+i+'" style="padding:7px 10px">✖ বাতিল</button></div>':'')+'</div>'}).join(''):'<div class="adn">কোনো অনুরোধ নেই</div>')+'</div>';
  $$('#pl [data-ap]',b).forEach(function(bt){bt.onclick=function(){if(!guard())return;var y=Y[+bt.dataset.ap],days=CFG.primeDays||180,u=U.filter(function(x){return x.uid===y.uid})[0]||{};
   if(y.kind==='mock'&&y.mockN){db.collection('users').doc(y.uid).collection('mockbuy').doc(String(y.mockN)).set({n:y.mockN,ts:Date.now(),trx:y.trx||''}).then(function(){return db.collection('payments').doc(y.id).set({status:'approved',ats:Date.now()},{merge:true})}).then(function(){log('approve mock payment '+y.email+' #'+y.mockN);H.toast('Mock Test '+y.mockN+' আনলক হয়েছে');rPrime(b)}).catch(function(e){H.toast(e.message)});return}
   var base=isPrime(u)?u.prime.until:Date.now();db.collection('users').doc(y.uid).set({prime:{until:base+days*DAY,by:'payment'}},{merge:true}).then(function(){return db.collection('payments').doc(y.id).set({status:'approved',ats:Date.now()},{merge:true})}).then(function(){log('approve payment '+y.email);D.users=null;H.toast('Prime চালু হয়েছে');render()})}});
  $$('#pl [data-rj]',b).forEach(function(bt){bt.onclick=function(){if(!guard())return;var y=Y[+bt.dataset.rj];db.collection('payments').doc(y.id).set({status:'rejected',ats:Date.now()},{merge:true}).then(function(){log('reject payment '+y.email);rPrime(b)})}})
 }).catch(function(e){$('#pl',b).innerHTML='<div class="cd note">লোড হয়নি: '+esc((e&&e.code)||e)+'</div>'})}

/* ================= more ================= */
function rMore(b){
 var ad=(CFG.admins||[]).slice();
 b.innerHTML='<div class="adh" style="margin-top:0">👤 সহকারী অ্যাডমিন <small>(শুধু দেখতে পারবে)</small></div><div class="cd" id="ha"></div><div class="adh">🛡 নিরাপত্তা</div><div class="cd adn">মূল অ্যাডমিন: <b>'+esc(IMAuth.email())+'</b><br>শুধু মূল অ্যাডমিন কিছু বদলাতে পারে। সহকারী অ্যাডমিন সব দেখতে পারে, কিন্তু বদলাতে পারে না। Firestore Rules এটা নিশ্চিত করে।</div><div class="adh">💾 ব্যাকআপ</div><div class="adg"><button type="button" id="bk">সব ডেটা JSON ফাইলে নামান</button><button type="button" id="lg0">অ্যাডমিন লগ দেখুন</button></div><div class="cd adn" style="margin-top:10px">ব্যাকআপ ফাইলে সব ইউজার ও তাদের সব টেস্ট থাকে।</div><div id="lg"></div>';
 function paintAd(){$('#ha',b).innerHTML=(ad.length?ad.map(function(e,i){return '<div class="adrow"><div class="nm"><b>'+esc(e)+'</b></div><button class="adbtn r" data-d="'+i+'" style="padding:7px 10px">সরান</button></div>'}).join(''):'<div class="adn">কেউ নেই</div>')+'<div class="adq" style="margin-top:10px"><input class="ki" id="nae" placeholder="Gmail ঠিকানা"><button class="adbtn p" id="naa" type="button">যোগ</button></div>';
  $$('[data-d]',b).forEach(function(x){x.onclick=function(){if(!guard())return;ad.splice(+x.dataset.d,1);sa()}});
  $('#naa',b).onclick=function(){if(!guard())return;var e=$('#nae',b).value.trim().toLowerCase();if(!/@/.test(e)){H.toast('সঠিক ইমেইল দিন');return}if(ad.indexOf(e)<0)ad.push(e);sa()}}
 function sa(){db.collection('config').doc('admins').set({list:ad}).then(function(){CFG.admins=ad;window.IMCfg.admins=ad;log('admins');H.toast('সেভ হয়েছে');paintAd()}).catch(function(e){H.toast('হয়নি: '+((e&&e.code)||e))})}
 paintAd();
 $('#bk',b).onclick=function(){dl('ielts-master-backup-'+dkey(Date.now())+'.json',JSON.stringify({users:D.users,attempts:D.att.map(function(a){var x=Object.assign({},a);delete x.user;return x}),config:CFG}),'application/json')};
 $('#lg0',b).onclick=function(){$('#lg',b).innerHTML=sk();db.collection('adminlog').get().then(function(q){var L=q.docs.map(function(d){return d.data()}).sort(function(a,c){return c.ts-a.ts}).slice(0,100);$('#lg',b).innerHTML='<div class="adh">অ্যাডমিন লগ <small>শেষ ১০০</small></div><div class="cd">'+(L.length?L.map(function(l){return '<div class="adrow"><div class="nm"><b>'+esc(l.action)+'</b><span>'+esc(l.by)+' · '+H.fdate(l.ts)+' '+H.ftime(l.ts)+'</span></div></div>'}).join(''):'<div class="adn">কিছু নেই</div>')+'</div>'}).catch(function(e){$('#lg',b).innerHTML='<div class="cd note">'+esc((e&&e.code)||e)+'</div>'})}}

window.IMAdmin={open:open,goTab:function(t){tab=t}};
})();
