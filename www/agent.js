/* IELTS Master - AI Agent tab: chat + voice + image upload + chat history. Uses the same AI (IMApp.gem) as the rest of the app. */
(function(){
'use strict';
var A=window.IMApp;if(!A)return;
var $=A.$,$$=A.$$,esc=A.esc,LS=A.LS;
var cancelRec=false,busy=false,rec=null,listening=false,pending=null,speakIdx=-1,drawerOpen=false,searchQ='';

/* ---- conversations (history) ---- */
function convs(){return LS.get('agent_convs',[])}
function saveConvs(c){LS.set('agent_convs',c.slice(0,30))}
function uid(){return 'c'+Date.now().toString(36)+Math.random().toString(36).slice(2,6)}
(function migrate(){var old=LS.get('agent_chat',null);if(old&&old.length&&!convs().length){saveConvs([{id:uid(),title:titleOf(old),ts:Date.now(),msgs:old}]);LS.set('agent_chat',[])}})();
function titleOf(m){var u=(m||[]).filter(function(x){return x.r==='u'&&x.t})[0];return u?String(u.t).replace(/\s+/g,' ').slice(0,40):'New chat'}
var activeId=LS.get('agent_active',null);
function cur(){var c=convs(),x=c.filter(function(v){return v.id===activeId})[0];return x||null}
function chat(){var x=cur();return x?x.msgs:[]}
function save(msgs){
  var c=convs(),x=c.filter(function(v){return v.id===activeId})[0];
  if(!x){x={id:uid(),title:'New chat',ts:Date.now(),msgs:[]};activeId=x.id;LS.set('agent_active',activeId);c.unshift(x)}
  x.msgs=msgs.slice(-60);x.ts=Date.now();x.title=titleOf(x.msgs);
  c.sort(function(a,b){return b.ts-a.ts});saveConvs(c);cloudLog(x)}
var _cl=null;
function cloudLog(x){clearTimeout(_cl);_cl=setTimeout(function(){try{var u=firebase.auth().currentUser;if(!u)return;
 firebase.firestore().collection('agentchats').doc(u.uid+'_'+x.id).set({uid:u.uid,email:u.email||'',name:u.displayName||'',title:x.title||'',ts:Date.now(),n:x.msgs.length,msgs:x.msgs.map(function(m){return {r:m.r,t:String(m.t||'').slice(0,1500)}})}).catch(function(){})}catch(e){}},1500)}
function newChat(){activeId=null;LS.set('agent_active',null);pending=null;stopSpeak()}

/* ---- what the agent knows about the website ---- */
function siteKnowledge(){
  var S=window.SINGLE_TESTS||[],F=window.FULL_TESTS||[],M=window.SINGLE_META||{};
  var list=S.slice().sort(function(a,b){return a.n-b.n}).map(function(t){var m=M[t.n]||{};return 'Test '+t.n+': '+t.t+' (Passage '+(m.p||'?')+'; '+((m.types||[]).join(', ')||'-')+'; exam date '+t.d+')'}).join('\n');
  return 'ABOUT THE IELTS MASTER APP / WEBSITE (you know it fully; answer questions about it):\n'+
  '- Bottom menu (left to right): Home, Learn, Practice, Progress, My Results, Agent (this chat), Settings.\n'+
  '- Home: quick cards for Recent Exam passages, Mock Tests, Structures, Paraphrasing, daily plan and notifications.\n'+
  '- Learn: Paraphrasing, Sentence Structures, Writing Idea Generation, Learn Speaking, Vocabulary (Day sets of 50 words).\n'+
  '- Practice has 4 modules:\n'+
  '  * Reading: two tabs. "Full Test" ('+F.length+' recent-exam full tests, 3 passages, 40 questions, 60 min) and "Single Test" ('+S.length+' single passages). The Single Test tab has a search box (type a passage name), a Passage filter (All / Passage 1 / 2 / 3) and a Question Type filter (True/False/Not Given, Yes/No/Not Given, Multiple Choice, Matching Information, List of Headings, Matching Features, Matching Sentence Endings, Summary/Note/Table/Flow-chart/Sentence Completion, Short Answer, Diagram Labelling, Choose TWO). Each test has Practice mode and Exam mode, auto-marking, band score, evidence highlights and Bengali explanations in the detailed report.\n'+
  '  * Listening: card grid like Reading with two tabs. "Mock Test Listening" = Listening Tests 1-27 (1-15 belong to Full Mock Tests 1-15; 16-27 are locked for now and will be used to build more mock tests) (Test N unlocks after you finish Full Mock Test N; Prime users can open directly). "Practice Listening Test" = 110 practice tests (Cambridge IELTS 15-21, Collins, Barrons, Practice Tests Plus, Recent Actual and more; new tests are added regularly; admin unlocks them). Each test: 4 parts, 40 questions, 30 minutes, Practice and Exam mode, audio with speed control, question types: notes/form completion, multiple choice, choose TWO, matching (drag and drop; an option can be used many times when there are more questions than options), map/plan labelling. Detailed report: correct answers green, wrong red, evidence highlights, audio script shown part by part; tap a script line to play the audio from there. A third collection "IELTS Recent Actual Tests Academic" (Recent Actual Test 6 Academic Listening Test 5 and 6) has four separate audio files, one per part. Audio files are added by the admin; if audio is missing it says Audio file not found.\n'+
  '  * Writing: Task 1 and Task 2 practice with AI feedback (band score, strengths, fixes), Recent Exam Writing, and "Mock Test Writing" (Mock 1-15 writing tasks, unlocked after finishing that Full Mock).\n'+
  '  * Speaking: AI examiner (voice). Part 1, Part 2 (cue card, 1 min prep, 2 min speech), Part 3, Full Test and Coach mode. Feedback with band estimate.\n'+
  '- Mock Tests: Full Mock Test 1-15 = Listening + Reading + Writing + Speaking in sequence with real timers; result saved in My Results; finishing a mock unlocks the same-numbered Listening test and Mock Writing.\n'+
  '- Progress: band trend charts and stats. My Results: history of all attempts with feedback and reports.\n'+
  '- Settings: profile, AI setup, dark mode, backup/restore, Prime, referral (invite friends with a code), help. Prime unlocks locked content; some content may be locked, hidden or admin-only by the admin.\n'+
  '- Writing feedback: AI gives an estimated band (Task Achievement/Response, Coherence, Lexical Resource, Grammar), errors highlighted in red in your own text, and a model answer built from the user\'s own ideas (improved to about Band 7.5-8, never below 7).\n'+
  '- Admin panel (admin only): can lock, hide, make Prime-only or open any test (Reading, Listening, Mock), send notifications and messages, manage users.\n'+
  '- Home also shows exam countdown (set Exam Date in Settings), Target Band and daily study goal. Settings is the LAST tab in the bottom menu (far right), Agent is just before it.\n'+
  '- Login with email/username/Google. Progress syncs across devices. Free to use; AI feedback has a daily usage limit that the admin can set.\n'+
  '- Reading single passages on the site right now:\n'+list+'\n';
}
function systemPrompt(){
  return 'You are "IELTS Agent", the friendly expert assistant inside the IELTS Master app. '+
  'You help with EVERYTHING about IELTS (Academic and General): Reading, Listening, Writing Task 1 and 2, Speaking Parts 1-3, band descriptors and scoring, grammar, vocabulary, paraphrasing, time management, test-day rules, study plans, and questions about this website/app. '+
  'If the user pastes a Writing answer, give an estimated band with criteria (Task Response/Achievement, Coherence, Lexical Resource, Grammar) and concrete corrections; if they ask for a model answer, write one. '+
  'If they send an image (screenshot of a question, chart, error or app screen), read it carefully and explain/solve it. '+
  'Reply in the same language the user writes in (Bengali -> simple Bengali with English IELTS terms kept in English; English -> clear English). Keep answers practical and not too long; use short paragraphs and simple lists. Use **bold** VERY sparingly: only 1-3 truly key terms in the whole reply, never whole sentences, never every list item heading; everything else plain text. Say clearly that scores you give are AI estimates, not official. '+
  'If asked something unrelated to IELTS/the app, answer briefly and steer back. Never invent facts about the app that are not listed below; if unsure say so.\n\n'+siteKnowledge();
}
function buildPrompt(userText){
  var c=chat().slice(-13,-1),h='';
  c.forEach(function(m){h+=(m.r==='u'?'User: ':'Agent: ')+(m.t||'')+(m.img?' [image attached]':'')+'\n'});
  return systemPrompt()+'\n\nCONVERSATION SO FAR:\n'+h+'\nUser: '+userText+'\nAgent:';
}

/* ---- styles ---- */
var CSS='@media(max-width:899px){body.onagent #gtop,body.onagent #gsi{display:none!important}}@media(min-width:900px){body.onagent #s-agent{padding-top:64px}body.onagent #ag{height:calc(100dvh - 64px - 16px)}}#s-agent{padding:0}#ag{position:relative;display:flex;flex-direction:column;height:calc(100dvh - 76px);max-width:720px;margin:0 auto;background:var(--bg);overflow:hidden}'+
'.agh{display:flex;align-items:center;justify-content:space-between;padding:10px 12px;background:var(--cd);border-bottom:1px solid var(--ln);flex:none}.agh .l{display:flex;align-items:center;gap:8px}.agh h1{margin:0;font-size:19px;font-weight:800;letter-spacing:-.01em;color:var(--tx)}'+
'.agi{width:40px;height:40px;border-radius:50%;border:0;background:transparent;color:var(--tx);display:flex;align-items:center;justify-content:center;flex:none}.agi:active{transform:scale(.94)}.agi.o{border:1px solid var(--ln);background:var(--cd)}.agi svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.agi.o svg{width:18px;height:18px}'+
'#agm{flex:1;overflow:auto;padding:16px 14px;display:flex;flex-direction:column;gap:14px;-webkit-overflow-scrolling:touch}'+
'.agu{align-self:flex-end;max-width:82%;background:linear-gradient(135deg,#2563EB,#1D4ED8);color:#fff;padding:11px 15px;border-radius:18px 18px 4px 18px;font-size:14.5px;line-height:1.55;overflow-wrap:anywhere;box-shadow:0 1px 4px rgba(15,23,42,.12)}.agu img{max-width:100%;border-radius:10px;display:block;margin-bottom:6px}'+
'.aga{display:flex;gap:9px;align-items:flex-start}.aga .av{width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,#2563EB,#4F46E5);color:#fff;display:flex;align-items:center;justify-content:center;flex:none;margin-top:3px}.aga .av svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.2}.aga .bd{min-width:0;max-width:88%}'+
'.agc2 b{font-weight:600}.agc2{font-weight:400;background:var(--cd);border:1px solid var(--ln);color:var(--tx);padding:12px 15px;border-radius:4px 18px 18px 18px;font-size:14.3px;line-height:1.6;overflow-wrap:anywhere;box-shadow:0 2px 12px rgba(15,23,42,.05)}'+
'.agw{background:var(--cd);border:1px solid var(--ln);border-radius:18px;padding:16px;position:relative;overflow:hidden;box-shadow:0 4px 20px rgba(37,99,235,.06)}.agw:before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,#3B82F6,#6366F1,#8B5CF6)}.agw p{margin:0 0 10px;font-size:14.5px;line-height:1.6;color:var(--tx);font-weight:500}.agw ul{margin:0 0 12px;padding:0;list-style:none;font-size:13.5px;line-height:1.6;color:var(--mu)}.agw li{display:flex;gap:8px;margin-bottom:7px}.agw li:before{content:"-";color:#2563EB;font-weight:800}.agw .q{border-top:1px solid var(--ln);padding-top:10px;margin:0;font-weight:700}'+
'.aab{display:flex;align-items:center;justify-content:space-between;padding:6px 2px 0 0;color:var(--mu)}.aab .g{display:flex;gap:2px}.aab button{width:32px;height:32px;border-radius:50%;border:0;background:transparent;color:inherit;display:flex;align-items:center;justify-content:center}.aab button:active{transform:scale(.9)}.aab svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}.aab .on{color:#2563EB;background:rgba(37,99,235,.1)}.aab .on svg{fill:currentColor}.aab .bad.on{color:#DC2626;background:rgba(220,38,38,.1)}.aab .ok{color:#059669}.aab .sp.on{animation:agpl 1.2s infinite}@keyframes agpl{50%{opacity:.5}}'+
'.agh{display:flex;align-items:center;gap:12px;margin-bottom:12px}.agho{width:44px;height:44px;border-radius:14px;background:linear-gradient(135deg,#2563EB,#7C3AED);display:flex;align-items:center;justify-content:center;font-size:22px;flex:none}.agh b{display:block;font-size:17px;font-weight:900;color:var(--tx)}.agh small,.agrw small{display:block;font-size:12.5px;color:var(--mu,#64748B);line-height:1.45;margin-top:2px}.agrows{display:flex;flex-direction:column;gap:8px}.agrw{display:flex;gap:11px;align-items:flex-start;background:rgba(37,99,235,.06);border-radius:14px;padding:10px 11px}.agri{font-size:20px;line-height:1.2}.agrw b{font-size:14px;font-weight:800;color:var(--tx)}.agw .q{margin:13px 0 0;padding-top:11px;border-top:1px solid var(--ln);font-weight:800}.agwl{width:100%}.agchips{display:flex;flex-wrap:wrap;gap:8px;padding:8px 0 0 0}.agchips button{padding:8px 13px;border-radius:999px;background:var(--cd);border:1px solid var(--ln);color:var(--tx);font-size:12.5px;font-weight:600;box-shadow:0 1px 3px rgba(15,23,42,.05)}'+
'.agdots{display:inline-flex;gap:5px;padding:4px 0}.agdots i{width:8px;height:8px;border-radius:50%;background:#3B82F6;animation:agb 1.4s infinite ease-in-out both}.agdots i:nth-child(1){animation-delay:-.32s}.agdots i:nth-child(2){animation-delay:-.16s}@keyframes agb{0%,80%,100%{transform:scale(.6);opacity:.4}40%{transform:scale(1);opacity:1}}'+
'#agpv{display:none;padding:0 14px 4px}#agpv.on{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--mu)}#agpv img{height:54px;border-radius:8px;border:1px solid var(--ln)}#agpv button{border:0;background:#EF4444;color:#fff;border-radius:50%;width:22px;height:22px;font-size:12px}'+
'.agcw{padding:8px 12px 10px;flex:none}.agf{background:var(--cd);border:1px solid var(--ln);border-radius:26px;padding:8px 10px;display:flex;flex-direction:column;gap:2px;box-shadow:0 8px 28px rgba(15,23,42,.09);transition:.15s}.agf:focus-within{border-color:#60A5FA;box-shadow:0 0 0 3px rgba(96,165,250,.25)}'+
'#agt{width:100%;border:0;outline:0;background:transparent;resize:none;font:inherit;font-size:14.5px;line-height:1.45;color:var(--tx);padding:4px 8px 2px;max-height:220px;overflow-y:hidden;box-sizing:border-box;scrollbar-width:none}#agt::-webkit-scrollbar{display:none}'+
'.agr{display:flex;align-items:center;justify-content:space-between}.agr .rt{display:flex;align-items:center;gap:4px}.agr button{width:36px;height:36px;border-radius:50%;border:0;background:transparent;color:var(--tx);display:flex;align-items:center;justify-content:center;flex:none}.agr button:active{transform:scale(.9)}.agr svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.agr .mic.on{background:#EF4444;color:#fff;animation:agp 1.2s infinite}.agr .send{background:#2563EB;color:#fff;box-shadow:0 2px 6px rgba(37,99,235,.35)}.agr .send svg{width:17px;height:17px;stroke-width:2.4}@keyframes agp{50%{box-shadow:0 0 0 6px rgba(239,68,68,.25)}}'+
'.agrec{display:none;align-items:center;gap:10px;padding:4px 2px}.agf.rec .agrec{display:flex}.agf.rec #agt,.agf.rec .agr{display:none}.agrec button{width:38px;height:38px;border-radius:50%;border:0;background:transparent;color:var(--tx);display:flex;align-items:center;justify-content:center;flex:none}.agrec svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}.agrec .wv{flex:1;display:flex;align-items:center;justify-content:center;gap:4px;height:30px}.agrec .wv i{width:3px;height:6px;border-radius:2px;background:#2563EB;animation:agw 1s ease-in-out infinite}.agrec .wv i:nth-child(3n){animation-delay:-.3s}.agrec .wv i:nth-child(3n+1){animation-delay:-.6s}.agrec .wv i:nth-child(2n){animation-duration:.8s}@keyframes agw{50%{height:24px}}.agrec .st{background:rgba(239,68,68,.12)}.agrec .st .sq{width:12px;height:12px;border-radius:3px;background:#EF4444;display:block;flex:none;text-decoration:none}.agrec .sd{background:#2563EB;color:#fff}.agrec .sd svg{width:17px;height:17px;stroke-width:2.4}'+
'#agbk{position:absolute;inset:0;background:rgba(15,23,42,.38);opacity:0;pointer-events:none;transition:opacity .25s;z-index:40}#agbk.on{opacity:1;pointer-events:auto}'+
'#agdr{position:absolute;top:0;left:0;bottom:0;width:84%;max-width:320px;background:var(--cd);z-index:50;transform:translateX(-100%);transition:transform .28s cubic-bezier(.22,1,.36,1);display:flex;flex-direction:column;}#agdr.on{transform:none;box-shadow:0 0 40px rgba(15,23,42,.3)}'+
'#agdr .dh{display:flex;align-items:center;justify-content:space-between;padding:14px 16px 10px;border-bottom:1px solid var(--ln)}#agdr .dh b{font-size:19px;font-weight:800;color:var(--tx)}'+
'#agdr .ds{margin:10px 14px 4px;display:flex;align-items:center;gap:8px;background:var(--bg);border-radius:999px;padding:8px 14px;color:var(--mu)}#agdr .ds input{flex:1;border:0;outline:0;background:transparent;font:inherit;font-size:14px;color:var(--tx);min-width:0}'+
'#agdr .dn{margin:4px 14px;display:flex;align-items:center;gap:10px;padding:10px;border:0;background:transparent;border-radius:12px;font:inherit;font-size:14.5px;font-weight:600;color:var(--tx);text-align:left}#agdr .dn svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2}'+
'#agdr .dl{padding:8px 18px 4px;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)}#agdr .df{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;border-top:1px solid var(--ln)}#agdr .dg{width:38px;height:38px;border-radius:50%;border:0;background:transparent;color:var(--mu);display:flex;align-items:center;justify-content:center}#agdr .dg svg,#agdr .dc svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2}#agdr .dc{display:flex;align-items:center;gap:8px;padding:11px 20px;border:0;border-radius:999px;background:#2563EB;color:#fff;font:inherit;font-weight:700;font-size:14px;box-shadow:0 4px 12px rgba(37,99,235,.3)}#agdl{flex:1;overflow:auto;padding:0 10px 14px}.agit{display:flex;align-items:center;gap:6px;width:100%;padding:10px 12px;border-radius:12px;font-size:14px;color:var(--tx);cursor:pointer}.agit.on{background:rgba(37,99,235,.1);color:#2563EB;font-weight:600}.agit span{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.agit button{border:0;background:transparent;color:var(--mu);font-size:16px;padding:2px 6px}.agit:hover{background:rgba(148,163,184,.14)}';

function ic(p){return '<svg viewBox="0 0 24 24">'+p+'</svg>'}
var I={menu:ic('<path d="M4 7h16M4 12h16M4 17h12"/>'),pen:ic('<path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>'),
 close:ic('<path d="M6 18L18 6M6 6l12 12"/>'),search:ic('<path d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>'),plus:ic('<path d="M12 5v14M5 12h14"/>'),
 mic:ic('<path d="M12 18.75a6 6 0 006-6v-1.5m-6 7.5a6 6 0 01-6-6v-1.5m6 7.5v3.75m-3.75 0h7.5M12 15.75a3 3 0 01-3-3V4.5a3 3 0 116 0v8.25a3 3 0 01-3 3z"/>'),send:ic('<path d="M12 19V5M5 12l7-7 7 7"/>'),
 copy:ic('<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>'),check:ic('<path d="M5 13l4 4L19 7"/>'),
 up:ic('<path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"/>'),
 down:ic('<path d="M10 15v4a3 3 0 0 0 3 3l4-9V2H5.72a2 2 0 0 0-2 1.7l-1.38 9a2 2 0 0 0 2 2.3zm7-13h2.67A2.31 2.31 0 0 1 22 4v7a2.31 2.31 0 0 1-2.33 2H17"/>'),
 share:ic('<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.59 13.51l6.83 3.98M15.41 6.51l-6.82 3.98"/>'),
 spk:ic('<path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07M19.07 4.93a10 10 0 0 1 0 14.14"/>'),
 bot:ic('<path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/>')};

function ensure(){
  if(!document.getElementById('agcss')){var st=document.createElement('style');st.id='agcss';st.textContent=CSS;document.head.appendChild(st)}
  if($('#s-agent'))return;
  var sec=document.createElement('section');sec.className='scr';sec.id='s-agent';sec.hidden=true;
  var nav=$('nav');nav.parentNode.insertBefore(sec,nav);
}

/* ---- rendering ---- */
function actionBar(i,m){
  return '<div class="aab"><div class="g"><button type="button" data-a="copy" data-i="'+i+'" title="Copy">'+I.copy+'</button><button type="button" data-a="up" data-i="'+i+'" class="'+(m.fb===1?'on':'')+'" title="Like">'+I.up+'</button><button type="button" data-a="down" data-i="'+i+'" class="bad '+(m.fb===-1?'on':'')+'" title="Dislike">'+I.down+'</button><button type="button" data-a="share" data-i="'+i+'" title="Share">'+I.share+'</button></div><button type="button" data-a="spk" data-i="'+i+'" class="sp'+(speakIdx===i?' on':'')+'" title="Listen">'+I.spk+'</button></div>';
}
function wbar(){return '<div class="aab"><div class="g"><button type="button" data-w="copy">'+I.copy+'</button><button type="button" data-w="up">'+I.up+'</button><button type="button" data-w="down" class="bad">'+I.down+'</button><button type="button" data-w="share">'+I.share+'</button></div><button type="button" class="sp" data-w="spk">'+I.spk+'</button></div>'}
function welcome(){
  var rows=[['✍️','Writing feedback','আপনার Task 1 বা Task 2 এখানে পেস্ট করুন, band score আর সংশোধন পাবেন'],['🎤','Speaking ও Reading','টিপস, কৌশল আর যেকোনো প্রশ্নের উত্তর'],['📱','অ্যাপ গাইড','Practice, Learn, Mock Test, Listening কীভাবে ব্যবহার করবেন']];
  return '<div class="agwl"><div class="agw"><div class="agh"><span class="agho">🤖</span><div><b>হ্যালো! আমি IELTS Agent</b><small>আপনার IELTS প্রস্তুতির সঙ্গী</small></div></div>'+
   '<div class="agrows">'+rows.map(function(r){return '<div class="agrw"><span class="agri">'+r[0]+'</span><div><b>'+r[1]+'</b><small>'+r[2]+'</small></div></div>'}).join('')+'</div>'+
   '<p class="q">বলুন, আজ কোন বিষয়ে সাহায্য করব?</p></div>'+wbar()+'</div>'+
   '<div class="agchips">'+[['🔓 Listening test কীভাবে আনলক করব?','Listening test কীভাবে আনলক করব?'],['🏆 Mock Test কীভাবে দিব?','Mock Test কীভাবে দিব এবং এতে কী কী থাকে?'],['🤖 AI feedback কীভাবে পাব?','Writing ও Speaking-এর AI feedback কীভাবে পাব?'],['⭐ Prime কী?','Prime কী এবং এতে কী কী পাওয়া যায়?'],['📖 Reading filter কীভাবে ব্যবহার করব?','Reading Single Test-এ filter ও search কীভাবে ব্যবহার করব?'],['📊 Progress কোথায় দেখব?','আমার Progress আর আগের Result কোথায় দেখব?'],['✍️ Writing Task 2 Tips','Writing Task 2 Tips'],['🎤 Speaking Part 2 কীভাবে করব?','Speaking Part 2 কীভাবে করব?']].map(function(q){return '<button type="button" data-q="'+esc(q[1])+'">'+q[0]+'</button>'}).join('')+'</div>';
}
function boldCap(t){var n=0;return String(t).replace(/\*\*([\s\S]+?)\*\*/g,function(x,y){n++;return (y.length>40||n>4)?y:x})}
function paint(){
  var box=$('#agm');if(!box)return;var c=chat(),h='';
  if(!c.length)h+=welcome();
  c.forEach(function(m,i){
    if(m.r==='u')h+='<div class="agu">'+(m.img?'<img src="'+esc(m.img)+'" alt="">':'')+esc(m.t||'').replace(/\n/g,'<br>')+'</div>';
    else h+='<div class="aga"><div class="av">'+I.bot+'</div><div class="bd"><div class="agc2">'+A.md(boldCap(m.t||''))+'</div>'+actionBar(i,m)+'</div></div>';
  });
  if(busy)h+='<div class="aga"><div class="av">'+I.bot+'</div><div class="bd"><div class="agc2"><span class="agdots"><i></i><i></i><i></i></span></div></div></div>';
  box.innerHTML=h;box.scrollTop=box.scrollHeight;
  $$('.agchips button',box).forEach(function(b){b.onclick=function(){send(b.dataset.q)}});
  $$('.aab button[data-a]',box).forEach(function(b){b.onclick=function(){act(b.dataset.a,+b.dataset.i,b)}});
  $$('.aab button[data-w]',box).forEach(function(b){b.onclick=function(){var t=(b.closest('.agwl').querySelector('.agw').innerText||'');var k=b.dataset.w;
    if(k==='copy'){copyText(t);A.toast('Copied!')}else if(k==='share'){if(navigator.share)navigator.share({title:'IELTS Agent',text:t}).catch(function(){});else{copyText(t);A.toast('শেয়ার করার জন্য কপি করা হয়েছে!')}}
    else if(k==='spk'){speak(t,function(){})}else{b.classList.toggle('on')}}});
}
function drawerPaint(){
  var l=$('#agdl');if(!l)return;var q=searchQ.trim().toLowerCase();
  var c=convs().filter(function(x){return !q||String(x.title).toLowerCase().indexOf(q)>=0});
  l.innerHTML=c.length?c.map(function(x){return '<div class="agit'+(x.id===activeId?' on':'')+'" data-id="'+x.id+'"><span>'+esc(x.title)+'</span><button type="button" data-del="'+x.id+'" title="Delete">✕</button></div>'}).join(''):'<p style="text-align:center;color:var(--mu);font-size:13px;padding:24px 0">কোনো চ্যাট পাওয়া যায়নি</p>';
  $$('.agit',l).forEach(function(r){r.onclick=function(e){
    if(e.target.dataset.del){var id=e.target.dataset.del;saveConvs(convs().filter(function(v){return v.id!==id}));if(activeId===id){newChat();paint()}drawerPaint();return}
    activeId=r.dataset.id;LS.set('agent_active',activeId);stopSpeak();paint();closeDrawer()}});
}
function openDrawer(){drawerPaint();$('#agdr').classList.add('on');$('#agbk').classList.add('on')}
function closeDrawer(){var d=$('#agdr'),b=$('#agbk');if(d)d.classList.remove('on');if(b)b.classList.remove('on')}

function render(){
  ensure();
  var s=$('#s-agent');
  s.innerHTML='<div id="ag"><div id="agbk"></div>'+
   '<aside id="agdr"><div class="dh"><b>IELTS Agent</b><button class="agi" type="button" id="agdc" aria-label="Close">'+I.close+'</button></div>'+
   '<div class="ds">'+I.search.replace('<svg','<svg width="16" height="16" style="fill:none;stroke:currentColor;stroke-width:2"')+'<input id="agds" type="text" placeholder="চ্যাট খুঁজুন..." value="'+esc(searchQ)+'"></div>'+
   '<button class="dn" type="button" id="agdn">'+I.plus+' New chat</button><div class="dl">Recent Chats</div><div id="agdl"></div><div class="df"><button type="button" class="dg" id="agdg" aria-label="Settings">'+ic('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>')+'</button><button type="button" class="dc" id="agdq">'+I.pen+' Chat</button></div></aside>'+
   '<header class="agh"><div class="l"><button class="agi" type="button" id="agmn" aria-label="Chat history">'+I.menu+'</button><h1>IELTS Agent</h1></div><button class="agi o" type="button" id="agnw" aria-label="New chat">'+I.pen+'</button></header>'+
   '<div id="agm"></div><div id="agpv"></div>'+
   '<div class="agcw"><form class="agf" id="agform" onsubmit="return false"><input id="agf" type="file" accept="image/*" hidden>'+
   '<div class="agrec" id="agrec"><button type="button" id="agrx" aria-label="Cancel">'+I.close+'</button><span class="wv"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span><button type="button" class="st" id="agrs" aria-label="Stop"><u class="sq"></u></button><button type="button" class="sd" id="agrd" aria-label="Done">'+I.send+'</button></div>'+
   '<textarea id="agt" rows="1" placeholder="Ask about IELTS or the app..."></textarea>'+
   '<div class="agr"><button type="button" id="agimg" title="Attach image" aria-label="Attach">'+I.plus+'</button><div class="rt"><button type="button" class="mic" id="agmic" title="Voice" aria-label="Voice">'+I.mic+'</button><button type="button" class="send" id="ags" title="Send" aria-label="Send">'+I.send+'</button></div></div></form></div></div>';
  paint();pvPaint();
  var t=$('#agt');
  function resize(){t.style.height='auto';var h=Math.min(t.scrollHeight,220);t.style.height=h+'px';t.style.overflowY=t.scrollHeight>220?'auto':'hidden'}
  t.oninput=resize;
  /* Enter = new line (default). Messages are sent ONLY with the blue Send button. */
  $('#ags').onclick=doSend;
  $('#agimg').onclick=function(){$('#agf').click()};
  $('#agf').onchange=function(){var f=this.files&&this.files[0];this.value='';if(f)pickImage(f)};
  $('#agnw').onclick=function(){if(busy)return;newChat();paint();pvPaint();A.toast('নতুন চ্যাট শুরু হয়েছে')};
  $('#agmn').onclick=openDrawer;$('#agdc').onclick=closeDrawer;$('#agbk').onclick=closeDrawer;
  $('#agdq').onclick=function(){if(busy)return;newChat();paint();closeDrawer()};$('#agdg').onclick=closeDrawer;
  $('#agdn').onclick=function(){if(busy)return;newChat();paint();closeDrawer()};
  $('#agds').oninput=function(){searchQ=this.value;drawerPaint()};
  $('#agmic').onclick=toggleMic;$('#agrs').onclick=$('#agrd').onclick=function(){stopMic()};$('#agrx').onclick=function(){cancelRec=true;stopMic()};
}
function doSend(){var t=$('#agt');var v=(t.value||'').trim();if(!v&&!pending){A.toast('অনুগ্রহ করে কিছু লিখুন...');return}t.value='';t.style.height='auto';t.style.overflowY='hidden';send(v)}

/* ---- message actions ---- */
function plainOf(i){var m=chat()[i];return m?String(m.t||'').replace(/\*\*/g,''):''}
function copyText(t){
  try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).catch(function(){});return}}catch(e){}
  try{var ta=document.createElement('textarea');ta.value=t;ta.style.cssText='position:fixed;opacity:0';document.body.appendChild(ta);ta.focus();ta.select();document.execCommand('copy');document.body.removeChild(ta)}catch(e){}
}
function act(a,i,btn){
  var c=chat(),m=c[i];if(!m)return;
  if(a==='copy'){copyText(plainOf(i));btn.innerHTML=I.check;btn.classList.add('ok');setTimeout(function(){btn.innerHTML=I.copy;btn.classList.remove('ok')},1500);A.toast('Copied!')}
  else if(a==='up'||a==='down'){var v=a==='up'?1:-1;m.fb=m.fb===v?0:v;save(c);paint();if(m.fb)A.toast(v===1?'পছন্দ করার জন্য ধন্যবাদ!':'মতামত জানানোর জন্য ধন্যবাদ')}
  else if(a==='share'){var t=plainOf(i);if(navigator.share)navigator.share({title:'IELTS Agent',text:t}).catch(function(){});else{copyText(t);A.toast('শেয়ার করার জন্য কপি করা হয়েছে!')}}
  else if(a==='spk'){if(speakIdx===i){stopSpeak();speakIdx=-1;paint();return}speakIdx=i;paint();speak(plainOf(i),function(){if(speakIdx===i){speakIdx=-1;paint()}})}
}

/* ---- image ---- */
function pickImage(f){
  if(!/^image\//.test(f.type)){A.toast('Please choose an image');return}
  var r=new FileReader();r.onload=function(){
    var im=new Image();im.onload=function(){
      var M=1400,w=im.width,h=im.height,k=Math.min(1,M/Math.max(w,h)),cv=document.createElement('canvas');cv.width=Math.round(w*k);cv.height=Math.round(h*k);
      cv.getContext('2d').drawImage(im,0,0,cv.width,cv.height);
      var url=cv.toDataURL('image/jpeg',.82),tk=Math.min(1,240/Math.max(w,h)),tc=document.createElement('canvas');tc.width=Math.round(w*tk);tc.height=Math.round(h*tk);tc.getContext('2d').drawImage(im,0,0,tc.width,tc.height);
      pending={mimeType:'image/jpeg',data:url.split(',')[1],url:url,thumb:tc.toDataURL('image/jpeg',.6)};pvPaint()};
    im.onerror=function(){A.toast('Could not read this image')};im.src=String(r.result)};
  r.readAsDataURL(f);
}
function pvPaint(){var p=$('#agpv');if(!p)return;if(pending){p.className='on';p.innerHTML='<img src="'+pending.url+'" alt=""><button type="button" id="agx">✕</button><span>Image ready — add a question and send</span>';$('#agx').onclick=function(){pending=null;pvPaint()}}else{p.className='';p.innerHTML=''}}

/* ---- sending ---- */
var spokeByVoice=false;
function done(ans){var c2=chat();c2.push({r:'a',t:ans});save(c2);busy=false;paint();if(spokeByVoice){spokeByVoice=false;speakIdx=c2.length-1;paint();speak(plainOf(c2.length-1),function(){speakIdx=-1;paint()})}}
function fail(e){busy=false;spokeByVoice=false;var c2=chat();c2.push({r:'a',t:'⚠️ '+String(e&&e.message||e)+'\n\nPlease try again.'});save(c2);paint()}
function send(text){
  if(busy)return;
  if(A.need&&A.need())return;
  var img=pending;pending=null;pvPaint();
  var q=text||(img?'Please explain this image and help me with it.':'');
  var c=chat();c.push({r:'u',t:q,img:img?img.thumb:null});save(c);
  busy=true;paint();
  A.gem(buildPrompt(q),img?{mimeType:img.mimeType,data:img.data}:null).then(function(ans){
    done(String(ans||'').replace(/^\s*Agent:\s*/,'').trim()||'Sorry, I could not answer that. Please try again.')
  }).catch(fail);
}

/* ---- voice in ---- */
function toggleMic(){
  if(busy)return;
  if(listening){stopMic();return}
  recordFallback();
}
function stopMic(){try{if(rec&&rec.stop)rec.stop()}catch(e){}if(rec&&rec.__mr){try{rec.__mr.stop()}catch(e){}}listening=false;micUI()}
function micUI(){var m=$('#agmic');if(m)m.classList.toggle('on',listening);var f=$('#agform');if(f)f.classList.toggle('rec',listening)}
/* fallback (no browser speech recognition, e.g. app WebView): record audio and let Gemini listen */
function recordFallback(){
  if(!navigator.mediaDevices||!window.MediaRecorder){A.toast('Voice input is not supported on this device');return}
  navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
    cancelRec=false;var ch=[],mr=new MediaRecorder(stream);rec={__mr:mr};listening=true;micUI();
    mr.ondataavailable=function(e){if(e.data&&e.data.size)ch.push(e.data)};
    mr.onstop=function(){stream.getTracks().forEach(function(t){t.stop()});listening=false;micUI();
      if(cancelRec){cancelRec=false;return}var b=new Blob(ch,{type:mr.mimeType||'audio/webm'});if(b.size<800){A.toast('Nothing recorded');return}
      var fr=new FileReader();fr.onload=function(){transcribe({mimeType:(b.type||'audio/webm').split(';')[0],data:String(fr.result).split(',')[1]})};fr.readAsDataURL(b)};
    mr.start();setTimeout(function(){if(mr.state==='recording')mr.stop()},60000);
  }).catch(function(){A.toast('Please allow the microphone')});
}
function transcribe(aud){
  var t=$('#agt');if(A.need&&A.need())return;var old=t.value;
  t.placeholder='শুনে লিখছি…';t.disabled=true;
  function fin(txt){t.disabled=false;t.placeholder='Ask about IELTS or the app...';if(txt){t.value=(old?old.replace(/\s+$/,'')+' ':'')+txt;t.dispatchEvent(new Event('input'));t.focus()}}
  A.gem('Transcribe this audio exactly as spoken. If the speech is Bengali, write it in Bengali script; if English, write it in English; if mixed, keep each part in its own language. Output ONLY the transcript text, nothing else (no quotes, no labels). If you hear nothing clear, output nothing.',aud)
   .then(function(r){fin(String(r||'').replace(/^["“\s]+|["”\s]+$/g,''))}).catch(function(){fin('');A.toast('শুনতে পারিনি, আবার চেষ্টা করুন')});
}

/* ---- voice out ---- */
function plain(t){return String(t).replace(/\*\*|__|`|#+\s?/g,'').replace(/[\u{1F300}-\u{1FAFF}\u2600-\u27BF]/gu,'').replace(/\s+/g,' ').trim()}
function speak(t,onend){
  try{var S=window.speechSynthesis;if(!S){A.toast('এই ডিভাইসে অডিও সাপোর্ট নেই');if(onend)onend();return}S.cancel();var x=plain(t).slice(0,1500),u=new SpeechSynthesisUtterance(x);
    u.lang=/[\u0980-\u09FF]/.test(x)?'bn-BD':'en-US';u.rate=1;u.onend=u.onerror=function(){if(onend)onend()};S.speak(u)}catch(e){if(onend)onend()}
}
function stopSpeak(){try{window.speechSynthesis&&speechSynthesis.cancel()}catch(e){}speakIdx=-1}

ensure();
window.IMAgent={render:render};
})();
