/* IELTS Master - AI Agent tab: chat + voice + image upload. Uses the same AI (IMApp.gem) as the rest of the app. */
(function(){
'use strict';
var A=window.IMApp;if(!A)return;
var $=A.$,$$=A.$$,esc=A.esc,LS=A.LS;
var KEY='agent_chat',busy=false,voiceOut=LS.get('agent_voice',false),rec=null,listening=false,pending=null;

function chat(){return LS.get(KEY,[])}
function save(c){LS.set(KEY,c.slice(-40))}

/* ---- what the agent knows about the website ---- */
function siteKnowledge(){
  var S=window.SINGLE_TESTS||[],F=window.FULL_TESTS||[],M=window.SINGLE_META||{};
  var list=S.slice().sort(function(a,b){return a.n-b.n}).map(function(t){var m=M[t.n]||{};return 'Test '+t.n+': '+t.t+' (Passage '+(m.p||'?')+'; '+((m.types||[]).join(', ')||'-')+'; exam date '+t.d+')'}).join('\n');
  return 'ABOUT THE IELTS MASTER APP / WEBSITE (you know it fully; answer questions about it):\n'+
  '- Bottom menu: Home, Learn, Practice, Progress, My Results, Settings, Agent (this chat).\n'+
  '- Home: quick cards for Recent Exam passages, Mock Tests, Structures, Paraphrasing, daily plan and notifications.\n'+
  '- Learn: Paraphrasing, Sentence Structures, Writing Idea Generation, Learn Speaking, Vocabulary (Day sets of 50 words).\n'+
  '- Practice has 4 modules:\n'+
  '  * Reading: two tabs. "Full Test" ('+F.length+' recent-exam full tests, 3 passages, 40 questions, 60 min) and "Single Test" ('+S.length+' single passages). The Single Test tab has a search box (type a passage name), a Passage filter (All / Passage 1 / 2 / 3) and a Question Type filter (True/False/Not Given, Yes/No/Not Given, Multiple Choice, Matching Information, List of Headings, Matching Features, Matching Sentence Endings, Summary/Note/Table/Flow-chart/Sentence Completion, Short Answer, Diagram Labelling, Choose TWO). Each test has Practice mode and Exam mode, auto-marking, band score, evidence highlights and Bengali explanations in the detailed report.\n'+
  '  * Listening: Tests 1-15 (4 parts, 40 questions, audio). Test N unlocks after you finish Full Mock Test N (Prime users can open directly). The detailed review shows a transcript; tap a transcript line to play the audio from there.\n'+
  '  * Writing: Task 1 and Task 2 practice with AI feedback (band score, strengths, fixes), Recent Exam Writing, and "Mock Test Writing" (Mock 1-15 writing tasks, unlocked after finishing that Full Mock).\n'+
  '  * Speaking: AI examiner (voice). Part 1, Part 2 (cue card, 1 min prep, 2 min speech), Part 3, Full Test and Coach mode. Feedback with band estimate.\n'+
  '- Mock Tests: Full Mock Test 1-15 = Listening + Reading + Writing + Speaking in sequence with real timers; result saved in My Results; finishing a mock unlocks the same-numbered Listening test and Mock Writing.\n'+
  '- Progress: band trend charts and stats. My Results: history of all attempts with feedback and reports.\n'+
  '- Settings: profile, AI setup, dark mode, backup/restore, Prime, referral (invite friends with a code), help. Prime unlocks locked content; some content may be locked, hidden or admin-only by the admin.\n'+
  '- Login with email/username/Google. Progress syncs across devices. Free to use; AI feedback has a daily usage limit that the admin can set.\n'+
  '- Reading single passages on the site right now:\n'+list+'\n';
}

function systemPrompt(){
  return 'You are "IELTS Agent", the friendly expert assistant inside the IELTS Master app. '+
  'You help with EVERYTHING about IELTS (Academic and General): Reading, Listening, Writing Task 1 and 2, Speaking Parts 1-3, band descriptors and scoring, grammar, vocabulary, paraphrasing, time management, test-day rules, study plans, and questions about this website/app. '+
  'If the user pastes a Writing answer, give an estimated band with criteria (Task Response/Achievement, Coherence, Lexical Resource, Grammar) and concrete corrections; if they ask for a model answer, write one. '+
  'If they send an image (screenshot of a question, chart, error or app screen), read it carefully and explain/solve it. '+
  'Reply in the same language the user writes in (Bengali -> simple Bengali with English IELTS terms kept in English; English -> clear English). Keep answers practical and not too long; use short paragraphs and simple lists. Say clearly that scores you give are AI estimates, not official. '+
  'If asked something unrelated to IELTS/the app, answer briefly and steer back. Never invent facts about the app that are not listed below; if unsure say so.\n\n'+siteKnowledge();
}

function buildPrompt(userText){
  var c=chat().slice(-12),h='';
  c.forEach(function(m){h+=(m.r==='u'?'User: ':'Agent: ')+(m.t||'')+(m.img?' [image attached]':'')+'\n'});
  return systemPrompt()+'\n\nCONVERSATION SO FAR:\n'+h+'\nUser: '+userText+'\nAgent:';
}

/* ---- UI ---- */
var CSS='#s-agent{padding:64px 0 0}#ag{display:flex;flex-direction:column;height:calc(100dvh - 140px);max-width:720px;margin:0 auto}'+
'.agh{display:flex;align-items:center;gap:10px;padding:14px 16px 10px}.agh .ai{width:40px;height:40px;border-radius:13px;background:linear-gradient(135deg,#2563EB,#7C3AED);display:flex;align-items:center;justify-content:center;font-size:22px;color:#fff}.agh b{display:block;font-size:17px;font-weight:800}.agh small{display:block;font-size:12px;color:var(--mu)}.agh .sp{flex:1}'+
'.agb{border:1px solid var(--ln);background:var(--cd);color:var(--tx);border-radius:10px;height:36px;padding:0 10px;font-size:13px;font-weight:700}.agb.on{background:#2563EB;color:#fff;border-color:#2563EB}'+
'#agm{flex:1;overflow:auto;padding:6px 14px 10px;display:flex;flex-direction:column;gap:10px;-webkit-overflow-scrolling:touch}'+
'.agmsg{max-width:88%;padding:10px 13px;border-radius:16px;font-size:14.5px;line-height:1.55;word-wrap:break-word;overflow-wrap:anywhere}.agmsg.u{align-self:flex-end;background:#2563EB;color:#fff;border-bottom-right-radius:5px}.agmsg.a{align-self:flex-start;background:var(--cd);border:1px solid var(--ln);color:var(--tx);border-bottom-left-radius:5px}.agmsg img{max-width:100%;border-radius:10px;display:block;margin-bottom:6px}.agmsg .sp{display:inline-flex;gap:3px}.agmsg .sp i{width:6px;height:6px;border-radius:50%;background:#94A3B8;animation:agb 1s infinite}.agmsg .sp i:nth-child(2){animation-delay:.15s}.agmsg .sp i:nth-child(3){animation-delay:.3s}@keyframes agb{0%,80%,100%{opacity:.25}40%{opacity:1}}'+
'.agsug{display:flex;flex-wrap:wrap;gap:8px;padding:2px 0}.agsug button{border:1px solid var(--ln);background:var(--cd);color:var(--tx);border-radius:999px;padding:8px 12px;font-size:13px;font-weight:600}'+
'#agpv{display:none;padding:0 14px 6px}#agpv.on{display:flex;align-items:center;gap:8px}#agpv img{height:54px;border-radius:8px;border:1px solid var(--ln)}#agpv button{border:0;background:#EF4444;color:#fff;border-radius:50%;width:22px;height:22px;font-size:12px}'+
'#agc{display:flex;align-items:flex-end;gap:8px;padding:8px 12px 12px;border-top:1px solid var(--ln);background:var(--bg)}#agc textarea{flex:1;min-height:42px;max-height:120px;border:1px solid var(--ln);border-radius:14px;padding:10px 12px;font-size:15px;background:var(--cd);color:var(--tx);resize:none;outline:none;font-family:inherit}#agc .ib2{width:42px;height:42px;border-radius:50%;border:1px solid var(--ln);background:var(--cd);color:var(--tx);font-size:19px;flex:none}#agc .ib2.mic.on{background:#EF4444;color:#fff;border-color:#EF4444;animation:agp 1.2s infinite}#agc .send{width:42px;height:42px;border-radius:50%;border:0;background:#2563EB;color:#fff;font-size:18px;flex:none}@keyframes agp{50%{box-shadow:0 0 0 6px rgba(239,68,68,.25)}}';

function ensure(){
  if($('#s-agent'))return;
  var st=document.createElement('style');st.textContent=CSS;document.head.appendChild(st);
  var sec=document.createElement('section');sec.className='scr';sec.id='s-agent';sec.hidden=true;
  var nav=$('nav');nav.parentNode.insertBefore(sec,nav);
}

function bubble(m){
  return '<div class="agmsg '+(m.r==='u'?'u':'a')+'">'+(m.img?'<img src="'+esc(m.img)+'" alt="">':'')+(m.r==='u'?esc(m.t||'').replace(/\n/g,'<br>'):A.md(m.t||''))+'</div>';
}
function paint(){
  var box=$('#agm');if(!box)return;var c=chat();
  var h='';
  if(!c.length){h+='<div class="agmsg a">👋 Hi! I am your IELTS Agent. Ask me anything about IELTS or this app — by text, voice 🎤 or a screenshot 📎.<br>আপনি বাংলাতেও প্রশ্ন করতে পারেন।</div><div class="agsug">'+
   ['How is Writing Task 2 scored?','Which passages are Passage 3 type?','Give me a Speaking Part 2 tip','এই অ্যাপে কী কী আছে?','How to improve Listening score?'].map(function(q){return '<button type="button" data-q="'+esc(q)+'">'+esc(q)+'</button>'}).join('')+'</div>'}
  c.forEach(function(m){h+=bubble(m)});
  if(busy)h+='<div class="agmsg a"><span class="sp"><i></i><i></i><i></i></span></div>';
  box.innerHTML=h;box.scrollTop=box.scrollHeight;
  $$('.agsug button',box).forEach(function(b){b.onclick=function(){send(b.dataset.q)}});
}

function render(){
  ensure();
  var s=$('#s-agent');
  s.innerHTML='<div id="ag"><div class="agh"><div class="ai">🤖</div><div><b>IELTS Agent</b><small>Ask anything · text, voice or image</small></div><div class="sp"></div><button class="agb'+(voiceOut?' on':'')+'" id="agv" type="button" title="Read answers aloud">🔊</button><button class="agb" id="agn" type="button">New</button></div>'+
   '<div id="agm"></div><div id="agpv"></div>'+
   '<div id="agc"><button class="ib2" id="agimg" type="button" title="Upload image">📎</button><input id="agf" type="file" accept="image/*" hidden><textarea id="agt" rows="1" placeholder="Ask about IELTS or the app…"></textarea><button class="ib2 mic" id="agmic" type="button" title="Voice">🎤</button><button class="send" id="ags" type="button">➤</button></div></div>';
  paint();pvPaint();
  var t=$('#agt');
  t.oninput=function(){t.style.height='auto';t.style.height=Math.min(120,t.scrollHeight)+'px'};
  t.onkeydown=function(e){if(e.key==='Enter'&&!e.shiftKey&&window.innerWidth>700){e.preventDefault();doSend()}};
  $('#ags').onclick=doSend;
  $('#agimg').onclick=function(){$('#agf').click()};
  $('#agf').onchange=function(){var f=this.files&&this.files[0];this.value='';if(f)pickImage(f)};
  $('#agn').onclick=function(){if(busy)return;stopSpeak();save([]);pending=null;paint();pvPaint()};
  $('#agv').onclick=function(){voiceOut=!voiceOut;LS.set('agent_voice',voiceOut);this.classList.toggle('on',voiceOut);if(!voiceOut)stopSpeak();A.toast(voiceOut?'Voice replies on':'Voice replies off')};
  $('#agmic').onclick=toggleMic;
}
function doSend(){var t=$('#agt');var v=(t.value||'').trim();if(!v&&!pending)return;t.value='';t.style.height='auto';send(v)}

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
function pvPaint(){var p=$('#agpv');if(!p)return;if(pending){p.className='on';p.innerHTML='<img src="'+pending.url+'" alt=""><button type="button" id="agx">✕</button><small>Image ready — add a question and send</small>';$('#agx').onclick=function(){pending=null;pvPaint()}}else{p.className='';p.innerHTML=''}}

/* ---- sending ---- */
function send(text){
  if(busy)return;
  if(A.need&&A.need())return;
  var img=pending;pending=null;pvPaint();
  var q=text||(img?'Please explain this image and help me with it.':'');
  var c=chat();c.push({r:'u',t:q,img:img?img.thumb:null});save(c);
  busy=true;paint();
  A.gem(buildPrompt(q),img?{mimeType:img.mimeType,data:img.data}:null).then(function(ans){
    ans=String(ans||'').replace(/^\s*Agent:\s*/,'').trim()||'Sorry, I could not answer that. Please try again.';
    var c2=chat();c2.push({r:'a',t:ans});save(c2);busy=false;paint();if(voiceOut)speak(ans)
  }).catch(function(e){
    busy=false;var c2=chat();c2.push({r:'a',t:'⚠️ '+String(e&&e.message||e)+'\n\nPlease try again.'});save(c2);paint()});
}

/* ---- voice in ---- */
function toggleMic(){
  if(busy)return;
  if(listening){stopMic();return}
  var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(SR){
    try{rec=new SR();rec.lang=/[\u0980-\u09FF]/.test(($('#agt').value||''))?'bn-BD':(LS.get('agent_lang','en-US'));rec.interimResults=true;rec.continuous=false;
      var final='';
      rec.onresult=function(e){var s='';for(var i=0;i<e.results.length;i++){s+=e.results[i][0].transcript;if(e.results[i].isFinal)final=s}$('#agt').value=s};
      rec.onerror=function(){listening=false;micUI()};
      rec.onend=function(){listening=false;micUI();var v=($('#agt').value||'').trim();if(v)doSend()};
      rec.start();listening=true;micUI();return}catch(e){}
  }
  recordFallback();
}
function stopMic(){try{if(rec&&rec.stop)rec.stop()}catch(e){}if(rec&&rec.__mr){try{rec.__mr.stop()}catch(e){}}listening=false;micUI()}
function micUI(){var m=$('#agmic');if(m)m.classList.toggle('on',listening)}
/* fallback (no browser speech recognition, e.g. app WebView): record audio and let Gemini listen */
function recordFallback(){
  if(!navigator.mediaDevices||!window.MediaRecorder){A.toast('Voice input is not supported on this device');return}
  navigator.mediaDevices.getUserMedia({audio:true}).then(function(stream){
    var ch=[],mr=new MediaRecorder(stream);rec={__mr:mr};listening=true;micUI();
    mr.ondataavailable=function(e){if(e.data&&e.data.size)ch.push(e.data)};
    mr.onstop=function(){stream.getTracks().forEach(function(t){t.stop()});listening=false;micUI();
      var b=new Blob(ch,{type:mr.mimeType||'audio/webm'});if(b.size<800){A.toast('Nothing recorded');return}
      var fr=new FileReader();fr.onload=function(){sendAudio({mimeType:(b.type||'audio/webm').split(';')[0],data:String(fr.result).split(',')[1]})};fr.readAsDataURL(b)};
    mr.start();setTimeout(function(){if(mr.state==='recording')mr.stop()},60000);
  }).catch(function(){A.toast('Please allow the microphone')});
}
function sendAudio(aud){
  if(busy)return;if(A.need&&A.need())return;
  var c=chat();c.push({r:'u',t:'🎤 (voice message)'});save(c);busy=true;paint();
  A.gem(systemPrompt()+'\n\nThe user sent a VOICE message (audio attached). Listen to it, then answer it directly in the same language they spoke. Start your reply with one line: 🎤 "<what you heard>".\nAgent:',aud).then(function(ans){
    ans=String(ans||'').trim()||'Sorry, I could not hear that clearly.';var c2=chat();c2.push({r:'a',t:ans});save(c2);busy=false;paint();if(voiceOut)speak(ans)
  }).catch(function(e){busy=false;var c2=chat();c2.push({r:'a',t:'⚠️ '+String(e&&e.message||e)});save(c2);paint()});
}

/* ---- voice out ---- */
function plain(t){return String(t).replace(/\*\*|__|`|#+\s?/g,'').replace(/[\u{1F300}-\u{1FAFF}\u2600-\u27BF]/gu,'').replace(/\s+/g,' ').trim()}
function speak(t){
  try{var S=window.speechSynthesis;if(!S)return;S.cancel();var x=plain(t).slice(0,1200),u=new SpeechSynthesisUtterance(x);
    u.lang=/[\u0980-\u09FF]/.test(x)?'bn-BD':'en-US';u.rate=1;S.speak(u)}catch(e){}
}
function stopSpeak(){try{window.speechSynthesis&&speechSynthesis.cancel()}catch(e){}}

ensure();
window.IMAgent={render:render};
})();
