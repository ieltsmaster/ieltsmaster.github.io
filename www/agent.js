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
  var sty=LS.get('agent_style','Friendly, natural'),lg=LS.get('agent_lang','Auto');
  return 'You are "IELTS Agent", the AI agent of IELTS Master (this website/app). If asked who or what you are, say you are IELTS Master\'s AI agent. NEVER mention Gemini, Google, an API, a language model, or any AI company or model name; never say what technology you run on. Speaking style: '+sty+'. '+(lg==='Bengali'?'Always reply in simple Bengali (keep IELTS terms in English). ':lg==='English'?'Always reply in clear English. ':'')+
  'You help with EVERYTHING about IELTS (Academic and General): Reading, Listening, Writing Task 1 and 2, Speaking Parts 1-3, band descriptors and scoring, grammar, vocabulary, paraphrasing, time management, test-day rules, study plans, and questions about this website/app. '+
  'If the user pastes a Writing answer, give an estimated band with criteria (Task Response/Achievement, Coherence, Lexical Resource, Grammar) and concrete corrections; if they ask for a model answer, write one. '+
  'If they send an image (screenshot of a question, chart, error or app screen), read it carefully and explain/solve it. '+
  'Reply in the same language the user writes in (Bengali -> simple Bengali with English IELTS terms kept in English; English -> clear English). Keep answers practical and clear; use short paragraphs and simple lists. Use **bold** VERY sparingly: only 1-3 truly key terms in the whole reply, never whole sentences, never every list item heading; everything else plain text. Say clearly that scores you give are AI estimates, not official. '+
  'IN THIS CHAT you ONLY discuss IELTS and this website/app (tests, features, study help, scores, Prime). If the user asks about anything else (general knowledge, coding, news, entertainment, personal chat, etc.), do NOT answer it. Reply in one or two friendly sentences that in chat you can only help with IELTS and the IELTS Master app, and that they can press the Live call button (the round button next to the message box) to talk about any topic. Give complete, informative, well-organised answers on IELTS topics, not thin replies. Never invent facts about the app that are not listed below; if unsure say so.\n\n'+siteKnowledge();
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
'.agu{align-self:flex-end;max-width:82%;background:var(--pl);color:var(--tx);padding:11px 16px;border-radius:22px;font-size:14.5px;line-height:1.55;overflow-wrap:anywhere;box-shadow:0 1px 4px rgba(15,23,42,.12)}.agu img{max-width:100%;border-radius:10px;display:block;margin-bottom:6px}'+
'.aga{display:flex;gap:9px;align-items:flex-start}.aga .av{display:none!important;width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,var(--pr),var(--pr));color:#fff;display:flex;align-items:center;justify-content:center;flex:none;margin-top:3px}.aga .av svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.2}.aga .bd{min-width:0;max-width:100%;flex:1;background:none!important;border:0!important;box-shadow:none!important;padding:0!important;border-radius:0!important}'+
'.agc2 b{font-weight:600}.agc2{font-weight:400;background:transparent;border:0;color:var(--tx);padding:2px 2px;border-radius:0;font-size:14.3px;line-height:1.6;overflow-wrap:anywhere;box-shadow:none}'+
'.agw{background:var(--cd);border:1px solid var(--ln);border-radius:18px;padding:16px;position:relative;overflow:hidden;box-shadow:0 4px 20px rgba(242,106,18,.06)}.agw:before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,var(--pr),var(--pr),var(--pr))}.agw p{margin:0 0 10px;font-size:14.5px;line-height:1.6;color:var(--tx);font-weight:500}.agw ul{margin:0 0 12px;padding:0;list-style:none;font-size:13.5px;line-height:1.6;color:var(--mu)}.agw li{display:flex;gap:8px;margin-bottom:7px}.agw li:before{content:"-";color:var(--pr);font-weight:800}.agw .q{border-top:1px solid var(--ln);padding-top:10px;margin:0;font-weight:700}'+
'.aab{display:flex;align-items:center;justify-content:space-between;padding:6px 2px 0 0;color:var(--mu)}.aab .g{display:flex;gap:2px}.aab button{width:32px;height:32px;border-radius:50%;border:0;background:transparent;color:inherit;display:flex;align-items:center;justify-content:center}.aab button:active{transform:scale(.9)}.aab svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}.aab .on{color:var(--pr);background:rgba(242,106,18,.1)}.aab .on svg{fill:currentColor}.aab .bad.on{color:#DC2626;background:rgba(220,38,38,.1)}.aab .ok{color:#059669}.aab .sp.on{animation:agpl 1.2s infinite}@keyframes agpl{50%{opacity:.5}}'+
'.agh{display:flex;align-items:center;gap:12px;margin-bottom:12px}.agho{width:44px;height:44px;border-radius:14px;background:linear-gradient(135deg,var(--pr),var(--pr));display:flex;align-items:center;justify-content:center;font-size:22px;flex:none}.agh b{display:block;font-size:17px;font-weight:900;color:var(--tx)}.agh small,.agrw small{display:block;font-size:12.5px;color:var(--mu,#64748B);line-height:1.45;margin-top:2px}.agrows{display:flex;flex-direction:column;gap:8px}.agrw{display:flex;gap:11px;align-items:flex-start;background:rgba(242,106,18,.06);border-radius:14px;padding:10px 11px}.agri{font-size:20px;line-height:1.2}.agrw b{font-size:14px;font-weight:800;color:var(--tx)}.agw .q{margin:13px 0 0;padding-top:11px;border-top:1px solid var(--ln);font-weight:800}.agwl{width:100%}.agchips{display:flex;flex-wrap:wrap;gap:8px;padding:8px 0 0 0}.agchips button{padding:8px 13px;border-radius:999px;background:var(--cd);border:1px solid var(--ln);color:var(--tx);font-size:12.5px;font-weight:600;box-shadow:0 1px 3px rgba(15,23,42,.05)}'+
'.agdots{display:inline-flex;gap:5px;padding:4px 0}.agdots i{width:8px;height:8px;border-radius:50%;background:var(--pr);animation:agb 1.4s infinite ease-in-out both}.agdots i:nth-child(1){animation-delay:-.32s}.agdots i:nth-child(2){animation-delay:-.16s}@keyframes agb{0%,80%,100%{transform:scale(.6);opacity:.4}40%{transform:scale(1);opacity:1}}'+
'#agpv{display:none;padding:0 14px 4px}#agpv.on{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--mu)}#agpv img{height:54px;border-radius:8px;border:1px solid var(--ln)}#agpv button{border:0;background:#EF4444;color:#fff;border-radius:50%;width:22px;height:22px;font-size:12px}'+
'.agcw{padding:8px 12px 10px;flex:none}.agf{background:var(--cd);border:1px solid var(--ln);border-radius:26px;padding:8px 10px;display:flex;flex-direction:column;gap:2px;box-shadow:0 8px 28px rgba(15,23,42,.09);transition:.15s}.agf:focus-within{border-color:var(--pr);box-shadow:0 0 0 3px rgba(242,106,18,.25)}'+
'#agt{width:100%;border:0;outline:0;background:transparent;resize:none;font:inherit;font-size:14.5px;line-height:1.45;color:var(--tx);padding:4px 8px 2px;max-height:220px;overflow-y:hidden;box-sizing:border-box;scrollbar-width:none}#agt::-webkit-scrollbar{display:none}'+
'.agr{display:flex;align-items:center;justify-content:space-between}.agr .rt{display:flex;align-items:center;gap:4px}.agr button{width:36px;height:36px;border-radius:50%;border:0;background:transparent;color:var(--tx);display:flex;align-items:center;justify-content:center;flex:none}.agr button:active{transform:scale(.9)}.agr svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.agr .mic.on{background:#EF4444;color:#fff;animation:agp 1.2s infinite}.agr .send{background:var(--pr);color:#fff;box-shadow:0 2px 6px rgba(242,106,18,.35)}.agr .send svg{width:17px;height:17px;stroke-width:2.4}@keyframes agp{50%{box-shadow:0 0 0 6px rgba(239,68,68,.25)}}'+
'.agrec{display:none;align-items:center;gap:10px;padding:4px 2px}.agf.rec .agrec{display:flex}.agf.rec #agt,.agf.rec .agr{display:none}.agrec button{width:38px;height:38px;border-radius:50%;border:0;background:transparent;color:var(--tx);display:flex;align-items:center;justify-content:center;flex:none}.agrec svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}.agrec .wv{flex:1;display:flex;align-items:center;justify-content:center;gap:4px;height:30px}.agrec .wv i{width:3px;height:6px;border-radius:2px;background:var(--pr);animation:agw 1s ease-in-out infinite}.agrec .wv i:nth-child(3n){animation-delay:-.3s}.agrec .wv i:nth-child(3n+1){animation-delay:-.6s}.agrec .wv i:nth-child(2n){animation-duration:.8s}@keyframes agw{50%{height:24px}}.agrec .st{background:rgba(239,68,68,.12)}.agrec .st .sq{width:12px;height:12px;border-radius:3px;background:#EF4444;display:block;flex:none;text-decoration:none}.agrec .sd{background:var(--pr);color:#fff}.agrec .sd svg{width:17px;height:17px;stroke-width:2.4}'+
'#agbk{position:absolute;inset:0;background:rgba(15,23,42,.38);opacity:0;pointer-events:none;transition:opacity .25s;z-index:40}#agbk.on{opacity:1;pointer-events:auto}'+
'#agdr{position:absolute;top:0;left:0;bottom:0;width:84%;max-width:320px;background:var(--cd);z-index:50;transform:translateX(-100%);transition:transform .28s cubic-bezier(.22,1,.36,1);display:flex;flex-direction:column;}#agdr.on{transform:none;box-shadow:0 0 40px rgba(15,23,42,.3)}'+
'#agdr .dh{display:flex;align-items:center;justify-content:space-between;padding:14px 16px 10px;border-bottom:1px solid var(--ln)}#agdr .dh b{font-size:19px;font-weight:800;color:var(--tx)}'+
'#agdr .ds{margin:10px 14px 4px;display:flex;align-items:center;gap:8px;background:var(--bg);border-radius:999px;padding:8px 14px;color:var(--mu)}#agdr .ds input{flex:1;border:0;outline:0;background:transparent;font:inherit;font-size:14px;color:var(--tx);min-width:0}'+
'#agdr .dn{margin:4px 14px;display:flex;align-items:center;gap:10px;padding:10px;border:0;background:transparent;border-radius:12px;font:inherit;font-size:14.5px;font-weight:600;color:var(--tx);text-align:left}#agdr .dn svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2}'+
'#agdr .dl{padding:8px 18px 4px;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--mu)}#agdr .df{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;border-top:1px solid var(--ln)}#agdr .dg{width:38px;height:38px;border-radius:50%;border:0;background:transparent;color:var(--mu);display:flex;align-items:center;justify-content:center}#agdr .dg svg,#agdr .dc svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2}#agdr .dc{display:flex;align-items:center;gap:8px;padding:11px 20px;border:0;border-radius:999px;background:var(--pr);color:#fff;font:inherit;font-weight:700;font-size:14px;box-shadow:0 4px 12px rgba(242,106,18,.3)}#agdl{flex:1;overflow:auto;padding:0 10px 14px}.agit{display:flex;align-items:center;gap:6px;width:100%;padding:10px 12px;border-radius:12px;font-size:14px;color:var(--tx);cursor:pointer}.agit.on{background:rgba(242,106,18,.1);color:var(--pr);font-weight:600}.agit span{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.agit button{border:0;background:transparent;color:var(--mu);font-size:16px;padding:2px 6px}.agit:hover{background:rgba(148,163,184,.14)}';

CSS+='.agh .l img{width:30px;height:30px;object-fit:contain;flex:none}#agl{width:40px;height:40px;border-radius:50%;border:0;background:var(--pr);color:#fff;display:flex;align-items:center;justify-content:center}#agl svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round}'+
'.agset{text-align:left;position:absolute;inset:0;z-index:60;background:var(--bg);overflow-y:auto;-webkit-overflow-scrolling:touch;padding:0 14px 40px}.agset .sh{position:sticky;top:0;background:var(--bg);display:flex;align-items:center;gap:12px;padding:12px 0;z-index:2}.agset .sh b{font-size:18px;color:var(--tx)}'+
'.agset .sc{background:var(--cd);border:1px solid var(--ln);border-radius:18px;padding:14px;margin:0 0 14px}.agset .sc>b{display:block;font-size:15px;color:var(--tx);margin-bottom:10px}.agset .sg{display:flex;background:var(--pl);border-radius:14px;padding:3px;gap:3px}.agset .sg button{flex:1;border:0;background:transparent;border-radius:11px;padding:10px 6px;font:inherit;font-weight:700;font-size:13.5px;color:var(--tx)}.agset .sg button.on{background:var(--cd);color:var(--pr);box-shadow:0 1px 4px rgba(0,0,0,.08)}'+
'.agset .rw{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 0;border:0;border-top:1px solid var(--ln);font-size:14px;color:var(--tx);background:none;width:100%;font-family:inherit;text-align:left}.agset .rw.f{border-top:0}.agset .rw .v{display:flex;align-items:center;gap:8px;font-weight:700;max-width:60%;text-align:right}.agset .rw img{width:30px;height:30px;border-radius:50%;object-fit:cover}'+
'.agset .nt{font-size:12.5px;color:var(--mu);line-height:1.55;margin:8px 0 0}.agset .kr{display:flex;gap:8px;align-items:center;margin-top:8px}.agset .kr input{flex:1;min-width:0;border:1.5px solid var(--ln);border-radius:12px;padding:10px 12px;font:inherit;font-size:14px;background:var(--cd);color:var(--tx)}.agset .kr button{border:0;border-radius:12px;background:var(--pr);color:#fff;font-weight:700;padding:10px 14px;font:inherit;font-size:13.5px}.agset .ki{display:flex;justify-content:space-between;align-items:center;padding:8px 0;font-size:13.5px;color:var(--tx)}.agset .ki button{border:0;background:none;color:#dc2626;font-size:16px}'+
'.agset .tgl{position:relative;width:46px;height:26px;border-radius:99px;background:#cbd5e1;border:0;flex:none}.agset .tgl:after{content:"";position:absolute;left:3px;top:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:.15s}.agset .tgl.on{background:var(--pr)}.agset .tgl.on:after{left:23px}'+
'.aglv{position:fixed;inset:0;z-index:400;background:radial-gradient(120% 70% at 50% 38%,#f97316 0%,#c2410c 55%,#7c2d12 100%);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:calc(18px + env(safe-area-inset-top,0px)) 24px calc(30px + env(safe-area-inset-bottom,0px));text-align:center}'+
'.aglv .top{display:flex;align-items:center;gap:8px;font-weight:700;font-size:13px;letter-spacing:.06em;text-transform:uppercase;opacity:.95}.aglv .top i{width:8px;height:8px;border-radius:50%;background:#fff;display:inline-block;animation:aglb 1.4s ease-in-out infinite}@keyframes aglb{50%{opacity:.25}}'+
'.aglv .mid{flex:1;min-height:0;width:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}'+
'.aglv .orb{position:relative;width:min(58vw,230px);height:min(58vw,230px);border-radius:50%;padding:6px;background:rgba(255,255,255,.28);transition:transform .2s;box-shadow:0 0 0 14px rgba(255,255,255,.10),0 0 0 30px rgba(255,255,255,.05),0 18px 40px rgba(0,0,0,.25)}.aglv .orb img{width:100%;height:100%;border-radius:50%;object-fit:cover;background:#fff}.aglv .orb.sp{animation:aglp 1.1s ease-in-out infinite}.aglv .orb.ls{box-shadow:0 0 0 14px rgba(255,255,255,.22),0 0 0 30px rgba(255,255,255,.08),0 18px 40px rgba(0,0,0,.25)}@keyframes aglp{50%{transform:scale(1.06)}}'+
'.aglv .nm{font-size:24px;font-weight:800;margin-top:10px}.aglv .who{font-size:13px;opacity:.9;margin-top:-8px}'+
'.aglv .st{font-size:15px;font-weight:700;border:0!important;background:none!important;padding:0!important;width:auto!important;height:auto!important;text-decoration:none;opacity:.95}.aglv .cp{min-height:64px;max-height:110px;overflow:hidden;max-width:340px;font-size:14.5px;line-height:1.55;opacity:.95}'+
'.aglv .lvb{flex:none;display:flex;gap:44px;align-items:flex-start;justify-content:center}.aglv .cb{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:12.5px;font-weight:700}.aglv.pre .r,.aglv:not(.pre) .p{display:none}'+
'.aglv .lvb button{width:68px;height:68px;border-radius:50%;border:0;background:rgba(255,255,255,.22);color:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 16px rgba(0,0,0,.22)}.aglv .lvb button.end{background:#dc2626}.aglv .lvb button.call{background:#16a34a}.aglv .lvb svg{width:28px;height:28px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}.aglv .lvb button.off{background:#fff}.aglv .lvb button.off svg{stroke:#dc2626}';

function ic(p){return '<svg viewBox="0 0 24 24">'+p+'</svg>'}
var I={menu:ic('<path d="M4 7h16M4 12h16M4 17h12"/>'),pen:ic('<path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>'),
 close:ic('<path d="M6 18L18 6M6 6l12 12"/>'),search:ic('<path d="M21 21l-4.35-4.35M17 11A6 6 0 1 1 5 11a6 6 0 0 1 12 0z"/>'),plus:ic('<path d="M12 5v14M5 12h14"/>'),
 mic:ic('<path d="M12 18.75a6 6 0 006-6v-1.5m-6 7.5a6 6 0 01-6-6v-1.5m6 7.5v3.75m-3.75 0h7.5M12 15.75a3 3 0 01-3-3V4.5a3 3 0 116 0v8.25a3 3 0 01-3 3z"/>'),send:ic('<path d="M12 19V5M5 12l7-7 7 7"/>'),
 copy:ic('<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>'),check:ic('<path d="M5 13l4 4L19 7"/>'),
 up:ic('<path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"/>'),
 down:ic('<path d="M10 15v4a3 3 0 0 0 3 3l4-9V2H5.72a2 2 0 0 0-2 1.7l-1.38 9a2 2 0 0 0 2 2.3zm7-13h2.67A2.31 2.31 0 0 1 22 4v7a2.31 2.31 0 0 1-2.33 2H17"/>'),
 share:ic('<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.59 13.51l6.83 3.98M15.41 6.51l-6.82 3.98"/>'),
 spk:ic('<path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07M19.07 4.93a10 10 0 0 1 0 14.14"/>'),
 back:ic('<path d="M15 18l-6-6 6-6"/>'),
 wave:ic('<path d="M5 10v4M9 7v10M13 4v16M17 8v8M21 11v2"/>'),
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
  if(busy)h+='<div class="aga"><div class="av">'+I.bot+'</div><div class="bd"><div class="agc2">'+(streamTxt?A.md(boldCap(streamTxt)):'<span class="agdots"><i></i><i></i><i></i></span>')+'</div></div></div>';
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

var openedAt=0;
function render(){
  openedAt=Date.now();ensure();
  var s=$('#s-agent');
  s.innerHTML='<div id="ag"><div id="agbk"></div>'+
   '<aside id="agdr"><div class="dh"><b>IELTS Agent</b><button class="agi" type="button" id="agdc" aria-label="Close">'+I.close+'</button></div>'+
   '<div class="ds">'+I.search.replace('<svg','<svg width="16" height="16" style="fill:none;stroke:currentColor;stroke-width:2"')+'<input id="agds" type="text" placeholder="চ্যাট খুঁজুন..." value="'+esc(searchQ)+'"></div>'+
   '<button class="dn" type="button" id="agdn">'+I.plus+' New chat</button><div class="dl">Recent Chats</div><div id="agdl"></div><div class="df"><button type="button" class="dg" id="agdg" aria-label="Settings">'+ic('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>')+'</button><button type="button" class="dc" id="agdq">'+I.pen+' Chat</button></div></aside>'+
   '<header class="agh"><div class="l"><button class="agi" type="button" id="agmn" aria-label="Chat history">'+I.menu+'</button><img src="icons/duck-card.png" alt=""><h1>IELTS Agent</h1></div><button class="agi o" type="button" id="agnw" aria-label="New chat">'+I.pen+'</button></header>'+
   '<div id="agm"></div><div id="agpv"></div>'+
   '<div class="agcw"><form class="agf" id="agform" onsubmit="return false"><input id="agf" type="file" accept="image/*" hidden>'+
   '<div class="agrec" id="agrec"><button type="button" id="agrx" aria-label="Cancel">'+I.close+'</button><span class="wv"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span><button type="button" class="st" id="agrs" aria-label="Stop"><u class="sq"></u></button><button type="button" class="sd" id="agrd" aria-label="Done">'+I.send+'</button></div>'+
   '<textarea id="agt" rows="1" placeholder="Ask about IELTS or the app..."></textarea>'+
   '<div class="agr"><button type="button" id="agimg" title="Attach image" aria-label="Attach">'+I.plus+'</button><div class="rt"><button type="button" class="mic" id="agmic" title="Voice" aria-label="Voice">'+I.mic+'</button><button type="button" id="agl" title="Live conversation" aria-label="Live conversation">'+I.wave+'</button><button type="button" class="send" id="ags" title="Send" aria-label="Send" style="display:none">'+I.send+'</button></div></div></form></div></div>';
  paint();pvPaint();
  var t=$('#agt');
  function resize(){t.style.height='auto';var h=Math.min(t.scrollHeight,220);t.style.height=h+'px';t.style.overflowY=t.scrollHeight>220?'auto':'hidden'}
  function tg(){var h=!!(t.value||'').trim()||!!pending;$('#ags').style.display=h?'':'none';$('#agl').style.display=h?'none':''}
  t.oninput=function(){resize();tg()};tg();$('#agl').onclick=liveCall;
  /* Enter = new line (default). Messages are sent ONLY with the blue Send button. */
  $('#ags').onclick=doSend;
  $('#agimg').onclick=function(){$('#agf').click()};
  $('#agf').onchange=function(){var f=this.files&&this.files[0];this.value='';if(f)pickImage(f)};
  $('#agnw').onclick=function(){if(busy)return;newChat();paint();pvPaint();A.toast('নতুন চ্যাট শুরু হয়েছে')};
  $('#agmn').onclick=openDrawer;$('#agdc').onclick=closeDrawer;$('#agbk').onclick=closeDrawer;
  $('#agdq').onclick=function(){if(busy)return;newChat();paint();closeDrawer()};$('#agdg').onclick=function(){closeDrawer();settingsPage()};
  $('#agdn').onclick=function(){if(busy)return;newChat();paint();closeDrawer()};
  $('#agds').oninput=function(){searchQ=this.value;drawerPaint()};
  $('#agmic').onclick=toggleMic;$('#agrs').onclick=$('#agrd').onclick=function(){stopMic()};$('#agrx').onclick=function(){cancelRec=true;stopMic()};
}
function doSend(){var t=$('#agt');var v=(t.value||'').trim();if(!v&&!pending){A.toast('অনুগ্রহ করে কিছু লিখুন...');return}t.value='';t.style.height='auto';t.style.overflowY='hidden';send(v);pvPaint()}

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
function pvPaint(){var p=$('#agpv');if(!p)return;var _s=$('#ags'),_l=$('#agl'),_t=$('#agt');if(_s&&_l){var h=!!pending||!!(_t&&_t.value.trim());_s.style.display=h?'':'none';_l.style.display=h?'none':''}if(pending){p.className='on';p.innerHTML='<img src="'+pending.url+'" alt=""><button type="button" id="agx">✕</button><span>Image ready — add a question and send</span>';$('#agx').onclick=function(){pending=null;pvPaint()}}else{p.className='';p.innerHTML=''}}

/* ---- sending ---- */
var spokeByVoice=false;
function done(ans){var c2=chat();c2.push({r:'a',t:ans});save(c2);busy=false;paint();if(spokeByVoice||LS.get('agent_autoread',false)){spokeByVoice=false;speakIdx=c2.length-1;paint();speak(plainOf(c2.length-1),function(){speakIdx=-1;paint()})}}
function fail(e){busy=false;spokeByVoice=false;var c2=chat();c2.push({r:'a',t:'⚠️ '+String(e&&e.message||e)+'\n\nPlease try again.'});save(c2);paint()}
var streamTxt='';
function send(text){
  if(busy)return;
  if(A.need&&A.need())return;
  var img=pending;pending=null;pvPaint();
  var q=text||(img?'Please explain this image and help me with it.':'');
  var c=chat();c.push({r:'u',t:q,img:img?img.thumb:null});save(c);
  busy=true;streamTxt='';paint();
  var prompt=buildPrompt(q),im=img?{mimeType:img.mimeType,data:img.data}:null,raf=0;
  function show(t){streamTxt=t;if(!raf)raf=requestAnimationFrame(function(){raf=0;paint()})}
  function fin(ans){streamTxt='';done(String(ans||'').replace(/^\s*Agent:\s*/,'').trim()||'Sorry, I could not answer that. Please try again.')}
  /* 1) real streaming (text appears while it is written). 2) if streaming is not available: normal answer, typed out quickly */
  var st=window.IMVoice&&IMVoice.stream?IMVoice.stream(prompt,im,show):Promise.reject({nostream:1});
  st.then(fin,function(e){
    if(e&&e.fatal){streamTxt='';fail(e);return}
    A.gem(prompt,im).then(function(ans){
      ans=String(ans||'').replace(/^\s*Agent:\s*/,'').trim();if(!ans){fin('');return}
      var n=ans.length,t0=Date.now(),dur=Math.max(350,Math.min(1600,n*3));
      (function tick(){var k=Math.min(1,(Date.now()-t0)/dur);show(ans.slice(0,Math.ceil(n*k)));if(k<1)setTimeout(tick,30);else setTimeout(function(){fin(ans)},60)})();
    }).catch(function(e2){streamTxt='';fail(e2)});
  });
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
  var x=plain(t).slice(0,1500);
  if(window.IMVoice){IMVoice.speak(x,{kind:'agent'},function(){if(onend)onend()});return}
  try{var S=window.speechSynthesis;if(!S){A.toast('এই ডিভাইসে অডিও সাপোর্ট নেই');if(onend)onend();return}S.cancel();var u=new SpeechSynthesisUtterance(x);
    u.lang=/[\u0980-\u09FF]/.test(x)?'bn-BD':'en-US';u.rate=1;u.onend=u.onerror=function(){if(onend)onend()};S.speak(u)}catch(e){if(onend)onend()}
}
function stopSpeak(){try{window.IMVoice&&IMVoice.stop();window.speechSynthesis&&speechSynthesis.cancel()}catch(e){}speakIdx=-1}


/* ---- agent settings (only the agent's own settings; website settings stay in the Settings tab) ---- */
function rawGet(k){try{return localStorage.getItem(k)}catch(e){return null}}
function rawSet(k,v){try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}}
function ownKeys(){var k=[];try{k=JSON.parse(rawGet('im_gkeys')||'[]')}catch(e){}var o=rawGet('ielts_gkey');if(o&&k.indexOf(o)<0)k.unshift(o);return k}
function saveKeys(k){rawSet('im_gkeys',JSON.stringify(k));rawSet('ielts_gkey',k[0]||null)}
var STY=['Friendly, natural','Short and direct','Detailed teacher','Formal'],LNG=['Auto','Bengali','English'];
function settingsPage(){
  var ag=$('#ag');if(!ag)return;var old=$('.agset',ag);if(old)old.remove();
  var o=document.createElement('div');o.className='agset';ag.appendChild(o);
  function row(l,v,id,first){return '<button type="button" class="rw'+(first?' f':'')+'" id="'+id+'"><span>'+l+'</span><span class="v">'+v+'</span></button>'}
  function paintS(){
    var own=rawGet('im_ai_own')==='1',ks=ownKeys(),vn=window.IMVoice?IMVoice.get('agent'):'',mk=window.IMVoice?IMVoice.MOCK:'';
    var C=window.IMCfg||{},lim='';try{if(C.aiLimit>0&&window.IMSync&&IMSync.aiToday)lim='Free use today: '+IMSync.aiToday()+' / '+C.aiLimit+'. When it ends, add your own key to continue.'}catch(e){}
    o.innerHTML='<div class="sh"><button class="agi o" type="button" id="agsb" aria-label="Back">'+I.back+'</button><b>Agent settings</b></div>'+
    '<div class="sc"><b>Who pays for the AI?</b><div class="sg"><button type="button" data-m="0" class="'+(own?'':'on')+'">IELTS Master AI</button><button type="button" data-m="1" class="'+(own?'on':'')+'">My own key</button></div>'+
     (own?'<div id="agkl">'+(ks.length?ks.map(function(k,i){return '<div class="ki"><span>Key '+(i+1)+' · …'+esc(k.slice(-4))+'</span><button type="button" data-d="'+i+'" aria-label="Remove">✕</button></div>'}).join(''):'')+'</div><div class="kr"><input id="agkn" type="password" placeholder="Paste a key (AIza…)" autocomplete="off"><button type="button" id="agka">Add</button></div><p class="nt">Keys stay only on this device. Add more than one: if a key runs out, the next one is used automatically. Get a free key at aistudio.google.com.</p>':'<p class="nt">'+(lim||'IELTS Master AI is used. If the free limit ends, switch to your own key.')+'</p>')+'</div>'+
    '<div class="sc"><b>Voice and speaking</b>'+row('Agent voice','<img src="'+(vn?IMVoice.photo(vn):'')+'" alt="">'+esc(vn)+' ›','agsv',1)+row('Style',esc(LS.get('agent_style','Friendly, natural'))+' ›','agss')+row('Language',esc(LS.get('agent_lang','Auto'))+' ›','agsl')+
     '<div class="rw"><span>Read answers aloud</span><button type="button" class="tgl'+(LS.get('agent_autoread',false)?' on':'')+'" id="agsa" aria-label="Read answers aloud"></button></div>'+
     '<div class="rw"><span>Mock test examiner (fixed)</span><span class="v"><img src="'+(mk?IMVoice.photo(mk):'')+'" alt="">'+esc(mk)+'</span></div>'+
     '<p class="nt">If a voice model is not available, the app uses the old built-in voice, so nothing stops. Speaking practice lets you pick an examiner before you start.</p></div>';
    $('#agsb').onclick=function(){o.remove()};
    [].forEach.call(o.querySelectorAll('.sg button'),function(b){b.onclick=function(){rawSet('im_ai_own',b.dataset.m==='1'?'1':null);paintS()}});
    [].forEach.call(o.querySelectorAll('[data-d]'),function(b){b.onclick=function(){var k=ownKeys();k.splice(+b.dataset.d,1);saveKeys(k);paintS()}});
    var ka=$('#agka');if(ka)ka.onclick=function(){var v=($('#agkn').value||'').trim();if(v.length<20){A.toast('Please paste a full key');return}var k=ownKeys();if(k.indexOf(v)<0)k.push(v);saveKeys(k);rawSet('im_ai_own','1');paintS();A.toast('Key added')};
    $('#agsv').onclick=function(){IMVoice.pick('agent',{title:'Agent voice',sub:'Choose how your IELTS Agent sounds. Tap ▶ to hear a voice.',onDone:paintS})};
    $('#agss').onclick=function(){var c=LS.get('agent_style','Friendly, natural');LS.set('agent_style',STY[(STY.indexOf(c)+1)%STY.length]);paintS()};
    $('#agsl').onclick=function(){var c=LS.get('agent_lang','Auto');LS.set('agent_lang',LNG[(LNG.indexOf(c)+1)%LNG.length]);paintS()};
    $('#agsa').onclick=function(){LS.set('agent_autoread',!LS.get('agent_autoread',false));paintS()};
  }
  paintS();
}

/* ---- live conversation (voice in -> AI -> chosen voice out, turn by turn) ---- */
function liveStep(){
  if(A.need&&A.need())return;
  if(!navigator.mediaDevices||!window.MediaRecorder){A.toast('Voice is not supported on this device');return}
  var ag=$('#ag');if(!ag||$('.aglv',ag))return;
  var vn=window.IMVoice?IMVoice.get('agent'):'';
  var L=document.createElement('div');L.className='aglv';
  L.innerHTML='<div class="top"><i></i>Live · voice</div><div class="mid"><div class="orb" id="lvo"><img src="'+(vn?IMVoice.photo(vn):'icons/duck-card.png')+'" alt=""></div><div class="nm">'+esc(vn||'IELTS Master')+'</div><div class="who">IELTS Master AI agent</div><div class="st" id="lvs">Starting…</div><div class="cp" id="lvc"></div></div><div class="lvb"><div class="cb r"><button type="button" id="lvm" aria-label="Mute"><svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3"/></svg></button>Mute</div><div class="cb r"><button type="button" class="end" id="lve" aria-label="End call"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>End</div></div>';
  ag.appendChild(L);
  var alive=true,muted=false,stream=null,actx=null,an=null,mr=null,ch=[],talked=false,lastVoice=0,startAt=0,timer=null,turn=0;
  function st(t,cls){var a=$('#lvs',L);if(a)a.textContent=t;var o=$('#lvo',L);if(o)o.className='orb'+(cls?' '+cls:'')}
  function cap(t){var c=$('#lvc',L);if(c)c.textContent=t}
  function end(){alive=false;clearInterval(timer);try{if(mr&&mr.state==='recording'){mr.onstop=null;mr.stop()}}catch(e){}try{stream&&stream.getTracks().forEach(function(t){t.stop()})}catch(e){}try{actx&&actx.close()}catch(e){}stopSpeak();L.remove();paint()}
  $('#lve',L).onclick=end;
  $('#lvm',L).onclick=function(){muted=!muted;this.className=muted?'off':'';if(stream)stream.getAudioTracks().forEach(function(t){t.enabled=!muted});if(!muted&&alive)st('Listening…','ls');else st('Muted')};
  function listen(){
    if(!alive)return;ch=[];talked=false;lastVoice=0;startAt=Date.now();
    st(muted?'Muted':'Listening…',muted?'':'ls');
    try{mr=new MediaRecorder(stream)}catch(e){A.toast('Recording failed');end();return}
    mr.ondataavailable=function(e){if(e.data&&e.data.size)ch.push(e.data)};
    mr.onstop=function(){if(!alive)return;clearInterval(timer);if(!talked){listen();return}
      var b=new Blob(ch,{type:mr.mimeType||'audio/webm'});if(b.size<1500){listen();return}
      var fr=new FileReader();fr.onload=function(){respond({mimeType:(b.type||'audio/webm').split(';')[0],data:String(fr.result).split(',')[1]})};fr.readAsDataURL(b)};
    mr.start();var buf=new Uint8Array(an.fftSize);
    timer=setInterval(function(){if(!alive||muted)return;an.getByteTimeDomainData(buf);var m=0;for(var i=0;i<buf.length;i++){var d=Math.abs(buf[i]-128);if(d>m)m=d}
      var now=Date.now();if(m>14){talked=true;lastVoice=now}
      if(talked&&now-lastVoice>1400||talked&&now-startAt>45000||!talked&&now-startAt>25000){clearInterval(timer);try{mr.stop()}catch(e){}}},120);
  }
  function respond(aud){
    st('Thinking…');var c=chat();
    var h='';c.slice(-10).forEach(function(m){h+=(m.r==='u'?'User: ':'Agent: ')+(m.t||'')+'\n'});
    var pr=systemPrompt()+'\n\nThis is a LIVE VOICE conversation. The attached audio is what the user just said (it may be Bengali or English). Reply as you would speak aloud: natural, warm, at most 3 short sentences, no lists, no markdown, no emojis. Reply in the language the user spoke.\nOutput EXACTLY two lines:\nHEARD: <what the user said, as text>\nREPLY: <your spoken reply>\n\nCONVERSATION SO FAR:\n'+h;
    A.gem(pr,aud).then(function(ans){if(!alive)return;ans=String(ans||'');var m1=/HEARD:\s*([\s\S]*?)\n\s*REPLY:\s*([\s\S]*)/i.exec(ans);var heard=m1?m1[1].trim():'',rep=(m1?m1[2]:ans).replace(/^\s*REPLY:\s*/i,'').trim();
      if(!rep){listen();return}
      var c2=chat();c2.push({r:'u',t:heard||'🎤 (voice)'});c2.push({r:'a',t:rep});save(c2);cap(rep);st('Speaking…','sp');
      var fin=function(){if(alive)listen()};
      if(window.IMVoice)IMVoice.speak(plain(rep),{kind:'agent'},fin);else fin();
    }).catch(function(e){if(!alive)return;var msg=String(e&&e.message||e);cap(msg.slice(0,160));if(/limit|log in|API key|switched off/i.test(msg)){st('Stopped');return}setTimeout(function(){if(alive)listen()},1800)});
  }
  navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}}).then(function(s){
    if(!alive){s.getTracks().forEach(function(t){t.stop()});return}
    stream=s;actx=new (window.AudioContext||window.webkitAudioContext)();an=actx.createAnalyser();an.fftSize=1024;actx.createMediaStreamSource(s).connect(an);
    st('Speaking…','sp');var hello='Hello! I am your IELTS Master AI. How can I help you today?';cap(hello);
    var fin=function(){if(alive)listen()};
    if(window.IMVoice)IMVoice.speak(hello,{kind:'agent'},fin);else fin();
  }).catch(function(){A.toast('Please allow the microphone');end()});
}


/* ---- LIVE conversation: real-time voice both ways (Gemini Live over WebSocket), like a phone call ---- */
function livePrompt(){
  var lg=LS.get('agent_lang','Auto');
  return 'You are the voice of "IELTS Master", speaking live with the user on a phone call. If the user asks who or what you are, say only: "I am the IELTS Master agent." Never mention Google, Gemini, any model, API, company or technology, and never say you are a language model. '+
  'Talk exactly like a real, warm, quick-witted person on a call (like the best voice assistants): natural spoken sentences, usually 1 to 3 short sentences, react to what the user says, ask a short follow-up when it helps, and go longer only when asked to explain. You can talk about ANYTHING the user wants: general knowledge, daily life, science, technology, advice, jokes, stories, studies, careers, languages, and IELTS. '+
  (lg==='Bengali'?'Speak Bengali. ':lg==='English'?'Speak English. ':'Reply in the language the user speaks (Bengali or English) and switch when they switch. ')+
  'When they want IELTS Speaking practice, act as a friendly examiner: ask one question at a time, listen, then give short feedback. Never read out symbols, markdown, lists or emojis; speak plainly. If you do not know something, say so honestly.\n\n'+siteKnowledge();
}
var LIVEWS='wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent';
function liveEndpoints(){
  var out=[],ks=ownKeys(),own=rawGet('im_ai_own')==='1';
  function proxy(){var P=window.IM_AI_PROXY;if(!P||!window.IMAuth||!IMAuth.token)return Promise.resolve([]);return IMAuth.token().then(function(tk){return tk?[{u:P.replace(/^http/,'ws')+'/live?t='+encodeURIComponent(tk),k:'proxy'}]:[]},function(){return[]})}
  var keyed=ks.map(function(k){return {u:LIVEWS+'?key='+encodeURIComponent(k),k:'key'}});
  if(own&&keyed.length)return Promise.resolve(keyed);
  return proxy().then(function(p){return p.concat(keyed)});
}
function liveCall(){
  if(Date.now()-openedAt<900)return;           /* a tap that opened the agent must not start the call */
  if(A.need&&A.need())return;
  if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia||!window.WebSocket){liveStep();return}
  var ag=$('#ag');if(!ag||$('.aglv',ag))return;
  var vn=window.IMVoice?IMVoice.get('agent'):'';
  var L=document.createElement('div');L.className='aglv';
  L.className='aglv pre';L.innerHTML='<div class="top"><i></i>Live · agent</div><div class="mid"><div class="orb" id="lvo"><img src="'+(vn?IMVoice.photo(vn):'icons/duck-card.png')+'" alt=""></div><div class="nm">'+esc(vn||'IELTS Master')+'</div><div class="who">IELTS Master AI agent</div><div class="st" id="lvs">Tap Call to start talking</div><div class="cp" id="lvc"></div></div><div class="lvb"><div class="cb p"><button type="button" class="call" id="lvk" aria-label="Call"><svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg></button>Call</div><div class="cb p"><button type="button" class="end" id="lvx" aria-label="Cancel"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>Cancel</div><div class="cb r"><button type="button" id="lvm" aria-label="Mute"><svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3"/></svg></button>Mute</div><div class="cb r"><button type="button" class="end" id="lve" aria-label="End call"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>End</div></div>';
  ag.appendChild(L);
  var alive=true,muted=false,ws=null,ready=false,mic=null,octx=null,outT=0,srcs=[],uT='',aT='',attempt=0,eps=[],mods=[],tried=0,fellBack=false;
  function st(t,cls){var a=$('#lvs',L);if(a)a.textContent=t;var o=$('#lvo',L);if(o)o.className='orb'+(cls?' '+cls:'')}
  function cap(t){var c=$('#lvc',L);if(c)c.textContent=t}
  function stopOut(){srcs.forEach(function(x){try{x.stop()}catch(e){}});srcs=[];outT=0}
  function play(b64){try{var bin=atob(b64),n=bin.length>>1;if(!n)return;octx=octx||new (window.AudioContext||window.webkitAudioContext)();if(octx.state==='suspended')octx.resume();
    var buf=octx.createBuffer(1,n,24000),ch=buf.getChannelData(0);for(var i=0;i<n;i++){var v=bin.charCodeAt(2*i)|(bin.charCodeAt(2*i+1)<<8);if(v&32768)v-=65536;ch[i]=v/32768}
    var s2=octx.createBufferSource();s2.buffer=buf;s2.connect(octx.destination);var at=Math.max(octx.currentTime+.03,outT);s2.start(at);outT=at+buf.duration;srcs.push(s2);s2.onended=function(){srcs=srcs.filter(function(x){return x!==s2});if(!srcs.length&&alive&&ready)st(muted?'Muted':'Listening…',muted?'':'ls')};st('Speaking…','sp')}catch(e){}}
  function commit(){var c2=chat(),u=uT.trim(),a=aT.trim();uT=aT='';if(u)c2.push({r:'u',t:u});if(a)c2.push({r:'a',t:a});if(u||a)save(c2)}
  function end(){alive=false;try{ws&&(ws.onclose=null,ws.close())}catch(e){}try{mic&&mic.close()}catch(e){}stopOut();try{octx&&octx.close()}catch(e){}commit();L.remove();paint()}
  $('#lve',L).onclick=end;
  $('#lvm',L).onclick=function(){muted=!muted;this.className=muted?'off':'';st(muted?'Muted':'Listening…',muted?'':'ls')};
  function fall(msg){if(fellBack||!alive)return;fellBack=true;alive=false;try{ws&&(ws.onclose=null,ws.close())}catch(e){}try{mic&&mic.close()}catch(e){}stopOut();L.remove();A.toast(msg||'Switching to step-by-step voice');liveStep()}
  function open(){
    if(!alive)return;if(tried>=Math.min(6,eps.length*mods.length)){fall('Direct live is not available now. Using step-by-step voice.');return}
    var e=eps[tried%eps.length],m=mods[Math.floor(tried/eps.length)%mods.length];tried++;ready=false;st('Connecting…');
    var w;try{w=ws=new WebSocket(e.u)}catch(x){open();return}
    w.binaryType='arraybuffer';var to=setTimeout(function(){if(ws===w&&!ready){w.onclose=null;try{w.close()}catch(x){}open()}},11000);
    w.onopen=function(){var setup={model:'models/'+m,generationConfig:{responseModalities:['AUDIO'],speechConfig:{voiceConfig:{prebuiltVoiceConfig:{voiceName:vn||'Sulafat'}}}},
      systemInstruction:{parts:[{text:livePrompt()+(function(){var h='';chat().slice(-10).forEach(function(x){h+=(x.r==='u'?'User: ':'You: ')+String(x.t||'').slice(0,400)+'\n'});return h?'\n\nEarlier chat with this user (continue naturally):\n'+h:''})()}]},
      inputAudioTranscription:{},outputAudioTranscription:{}};w.send(JSON.stringify({setup:setup}))};
    w.onmessage=function(ev){if(ws!==w)return;var d;try{d=JSON.parse(typeof ev.data==='string'?ev.data:new TextDecoder().decode(ev.data))}catch(x){return}
      if(d.setupComplete){clearTimeout(to);ready=true;st(muted?'Muted':'Listening…',muted?'':'ls');try{w.send(JSON.stringify({realtimeInput:{text:'(The user just started a voice call. Greet them with one short friendly sentence in the language they usually use, then wait.)'}}))}catch(x){}return}
      if(d.goAway){commit();ready=false;try{w.onclose=null;w.close()}catch(x){}tried=0;open();return}
      var sc=d.serverContent;if(!sc)return;
      if(sc.interrupted){stopOut();st('Listening…','ls')}
      if(sc.inputTranscription&&sc.inputTranscription.text){uT+=sc.inputTranscription.text;cap(uT)}
      if(sc.outputTranscription&&sc.outputTranscription.text){aT+=sc.outputTranscription.text;cap(aT)}
      ((sc.modelTurn&&sc.modelTurn.parts)||[]).forEach(function(p){if(p.inlineData&&p.inlineData.data)play(p.inlineData.data)});
      if(sc.turnComplete){commit()}};
    w.onclose=function(){clearTimeout(to);if(ws!==w||!alive)return;if(ready){ready=false;commit();tried=0;setTimeout(open,400)}else open()};
    w.onerror=function(){};
  }
  function micOpen(){
    var ctx=new (window.AudioContext||window.webkitAudioContext)();
    return navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:true,noiseSuppression:true,autoGainControl:true}}).then(function(stream){
      return ctx.resume().then(function(){
        var src=ctx.createMediaStreamSource(stream),proc=ctx.createScriptProcessor(4096,1,1),mute=ctx.createGain();mute.gain.value=0;
        proc.onaudioprocess=function(ev){if(!alive||muted||!ready||!ws||ws.readyState!==1)return;var x=ev.inputBuffer.getChannelData(0),ratio=ctx.sampleRate/16000,n=Math.floor(x.length/ratio),out=new Int16Array(n);
          for(var i=0;i<n;i++){var a=Math.floor(i*ratio),b=Math.max(a+1,Math.floor((i+1)*ratio)),sum=0;for(var j=a;j<b&&j<x.length;j++)sum+=x[j];var v=Math.max(-1,Math.min(1,sum/(b-a)));out[i]=v*32767}
          var u8=new Uint8Array(out.buffer),bs='';for(var k=0;k<u8.length;k+=8192)bs+=String.fromCharCode.apply(null,u8.subarray(k,k+8192));
          try{ws.send(JSON.stringify({realtimeInput:{audio:{mimeType:'audio/pcm;rate=16000',data:btoa(bs)}}}))}catch(e){}};
        src.connect(proc);proc.connect(mute);mute.connect(ctx.destination);
        return {close:function(){proc.onaudioprocess=null;try{src.disconnect();proc.disconnect()}catch(e){}stream.getTracks().forEach(function(t){t.stop()});ctx.close().catch(function(){})}}})});
  }
  function startCall(){
  micOpen().then(function(m){if(!alive){m.close();return}mic=m;
    return Promise.all([liveEndpoints(),window.IMVoice?IMVoice.models():Promise.resolve({live:['gemini-2.5-flash-native-audio-preview-12-2025']})]).then(function(r){eps=r[0];mods=(r[1].live&&r[1].live.length?r[1].live:['gemini-2.5-flash-native-audio-preview-12-2025']);if(!eps.length){fall('Add your own key in Agent settings for direct live. Using step-by-step voice.');return}open()})
  }).catch(function(e){if(!alive)return;A.toast(e&&e.name==='NotAllowedError'?'Please allow the microphone':'Microphone could not start');end()});
  }
  $('#lvx',L).onclick=function(){alive=false;L.remove()};
  $('#lvk',L).onclick=function(){L.classList.remove('pre');st('Connecting…');startCall()};
}

ensure();
window.IMAgent={render:render};
})();
