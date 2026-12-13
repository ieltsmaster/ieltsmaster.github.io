#!/usr/bin/env python3
"""usage: make_standalone_listening.py <source listening html> <N> -> www/listening/test-NN.html
Standalone Listening practice page: start screen (name, Practice/Exam), audio from ../audio/Test N.mp3,
results -> app (My Results), detailed report with transcript."""
import sys,re
src,N=sys.argv[1],int(sys.argv[2]);NN='%02d'%N
s=open(src,encoding='utf-8').read()
def rep(a,b,count=1):
    global s
    if a not in s: sys.exit('ANCHOR NOT FOUND: '+a[:80])
    s=s.replace(a,b,count)
CSS='''
.audio-load-row label{display:none!important}#audioStatus{font-weight:700}
#mkStartAudio{display:none;margin:6px auto;background:#2563EB;color:#fff;border:0;border-radius:12px;padding:10px 20px;font-size:15px;font-weight:700}
body.exam .audio-row{display:none!important}body.exam .audio-load-row{justify-content:center}
#stOv{position:fixed;inset:0;z-index:2000;background:#F4F7FB;overflow:auto;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#0F172A}
#stOv .w{max-width:560px;margin:0 auto;padding:22px 16px 40px}
#stOv .top{display:flex;align-items:center;gap:10px;margin-bottom:14px}
#stOv .top button{border:0;background:#fff;border-radius:12px;padding:9px 13px;font-weight:700;box-shadow:0 1px 4px rgba(15,23,42,.1);cursor:pointer}
#stOv h1{font-size:23px;margin:4px 0 2px}#stOv .sub{color:#64748B;font-size:14px;margin-bottom:16px}
#stOv .card{background:#fff;border-radius:16px;padding:16px;box-shadow:0 1px 6px rgba(15,23,42,.08);margin-bottom:14px}
#stOv label.l{display:block;font-size:13px;font-weight:700;color:#475569;margin-bottom:6px}
#stOv input.nm{width:100%;box-sizing:border-box;border:1.5px solid #CBD5E1;border-radius:12px;padding:12px 14px;font-size:16px}
#stOv input.nm:focus{outline:none;border-color:#2563EB}
#stOv .modes{display:grid;grid-template-columns:1fr 1fr;gap:10px}
#stOv .mode{border:2px solid #E2E8F0;border-radius:14px;padding:12px;cursor:pointer;background:#fff;text-align:left}
#stOv .mode b{display:block;font-size:15px;margin-bottom:3px}#stOv .mode span{font-size:12.5px;color:#64748B;line-height:1.4;display:block}
#stOv .mode.on{border-color:#2563EB;background:#EFF6FF}
#stOv .qt{display:flex;gap:10px;padding:9px 0;border-top:1px solid #EEF2F7;font-size:14px}#stOv .qt:first-of-type{border-top:0}
#stOv .qt i{font-style:normal;font-weight:800;color:#2563EB;min-width:84px}
#stOv .go{width:100%;border:0;border-radius:14px;background:#2563EB;color:#fff;font-size:17px;font-weight:800;padding:15px;cursor:pointer}
#stOv .note{font-size:12.5px;color:#64748B;margin:8px 2px 0;text-align:center}
@media(min-width:900px){#stOv .w{zoom:1.25}}
'''
rep('</style>',CSS+'\n</style>')
# audio tag / status
s,n=re.subn(r'<span class="audio-status" id="audioStatus">[^<]*</span>','<span class="audio-status" id="audioStatus">Loading audio…</span>',s,count=1)
if not n: sys.exit('audioStatus')
s,n=re.subn(r'<audio id="audio"[^>]*></audio>','<button id="mkStartAudio" type="button">▶ Start audio</button><audio id="audio" preload="metadata"></audio>',s,count=1)
if not n: sys.exit('audio tag')
# exit button + Listening Home -> close viewer
s,n=re.subn(r"onclick=\"if\(confirm\('Exit test\?'\)\)\s*location\.reload\(\)\"","onclick=\"if(confirm('Exit test? Your answers will be lost.'))exitToApp()\"",s,count=1)
if not n: sys.exit('exit anchor')
s,n=re.subn(r'<button class="btn-exit" onclick="location\.reload\(\)">(⌂ )?Listening Home</button>','<button class="btn-exit" onclick="exitToApp()">⌂ Listening Home</button>',s,count=1)
if not n: sys.exit('home anchor')
# start overlay
OV='''<div id="stOv"><div class="w">
 <div class="top"><button type="button" onclick="exitToApp()">← Back</button></div>
 <h1>IELTS Listening · Test %d</h1><div class="sub">40 questions · 4 parts · about 30 minutes of audio</div>
 <div class="card"><label class="l" for="stName">Your name</label><input class="nm" id="stName" type="text" placeholder="Enter your name" autocomplete="name"></div>
 <div class="card"><label class="l">Choose a mode</label><div class="modes">
  <button type="button" class="mode on" id="mdP" onclick="pickMode('practice')"><b>🎧 Practice mode</b><span>No time limit. Audio player on top: play, pause, speed and click the bar to jump.</span></button>
  <button type="button" class="mode" id="mdE" onclick="pickMode('exam')"><b>📝 Exam mode</b><span>32 minutes. Audio plays once, no pause or seek. Submits automatically when time ends.</span></button></div></div>
 <div class="card"><label class="l">Question types in this test</label><div id="stTypes"></div></div>
 <button type="button" class="go" onclick="beginTest()">Start</button>
 <div class="note">Use headphones in a quiet place. Your answers are saved in My Results after you submit.</div>
</div></div>'''%N
rep('<body>','<body>\n'+OV)
JS='''
/* ---- STANDALONE LISTENING ---- */
const AUDIO_BASE='../audio/Test %d';
let testMode='practice',candName='';
function exitToApp(){try{parent.postMessage({imaster:'closeviewer'},'*')}catch(e){}}
function loadAudio(a){
  const exts=['.mp3','.m4a','.wav','.ogg'];let i=0;
  const tryNext=()=>{
    if(i>=exts.length){document.getElementById('audioStatus').textContent='Audio file not found. Please tell the admin.';return}
    a.src=encodeURI(AUDIO_BASE+exts[i++]);a.load();
  };
  a.onerror=()=>{tryNext()};
  tryNext();
}
function typeOf(t){
  t=t.replace(/\\s+/g,' ');
  if(/label the (map|plan)/i.test(t))return 'Map labelling';
  if(/label the diagram/i.test(t))return 'Diagram labelling';
  if(/choose (two|2)/i.test(t))return 'Multiple choice (choose two)';
  if(/from the box|which .* does each|match/i.test(t))return 'Matching';
  if(/A, B or C/i.test(t))return 'Multiple choice';
  if(/table/i.test(t))return 'Table completion';
  if(/form/i.test(t))return 'Form completion';
  if(/flow/i.test(t))return 'Flow-chart completion';
  if(/sentence/i.test(t))return 'Sentence completion';
  if(/complete/i.test(t))return 'Note completion';
  return t.split('.')[0].slice(0,40);
}
function buildTypes(){
  const box=document.getElementById('stTypes');let h='';
  [1,2,3,4].forEach(p=>{
    const pn=document.getElementById('part'+p);if(!pn)return;
    const seen=[];
    pn.querySelectorAll('.section-title').forEach(t=>{
      let ins=t.nextElementSibling;while(ins&&!(ins.classList&&ins.classList.contains('instructions')))ins=ins.nextElementSibling;
      const ty=typeOf(ins?ins.textContent:'');
      h+='<div class="qt"><i>Part '+p+'</i><span><b>'+t.textContent.replace('Questions','Q').trim()+'</b> — '+ty+'</span></div>';
    });
  });
  box.innerHTML=h;
}
function pickMode(m){testMode=m;document.getElementById('mdP').classList.toggle('on',m==='practice');document.getElementById('mdE').classList.toggle('on',m==='exam')}
function beginTest(){
  const nm=document.getElementById('stName').value.trim();
  if(!nm){document.getElementById('stName').focus();alert('Please enter your name');return}
  candName=nm;try{localStorage.setItem('im_lis_name',nm)}catch(e){}
  document.getElementById('stOv').style.display='none';
  startTime=Date.now();
  const a=document.getElementById('audio');
  if(testMode==='exam'){
    document.body.classList.add('exam');
    timeLeft=32*60;document.getElementById('timerText').textContent='32:00';startTimer();
    window.__examAudio=true;
    a.addEventListener('pause',()=>{if(window.__examAudio&&!a.ended&&!window.__subm){a.play().catch(()=>{})}});
    a.addEventListener('ended',()=>{document.getElementById('audioStatus').textContent='Audio finished'});
    document.getElementById('audioStatus').textContent='🔊 Audio is playing';
    a.play().catch(()=>{document.getElementById('audioStatus').textContent='Tap to start the audio';const b=document.getElementById('mkStartAudio');b.style.display='block';b.onclick=()=>{a.play().then(()=>{b.style.display='none';document.getElementById('audioStatus').textContent='🔊 Audio is playing'}).catch(()=>{})}});
    document.getElementById('playBtn').textContent='❚❚';
  }else{
    document.getElementById('timerText').textContent='Practice';
  }
}
window.addEventListener('load',()=>{try{document.getElementById('stName').value=localStorage.getItem('im_lis_name')||''}catch(e){}buildTypes()});
'''%N
if 'let listeningHighlightRanges=[];' in s: rep('let listeningHighlightRanges=[];','let listeningHighlightRanges=[];'+JS)
else: rep('function init()',JS+'\nfunction init()')
# init: no auto timer; audio loader
s,n=re.subn(r"a\.addEventListener\('error',\s*\(\)\s*=>\s*\{\s*document\.getElementById\('audioStatus'\)\.textContent\s*=\s*'[^']*';?\s*\}\);\s*(//[^\n]*\s*a\.src\s*=\s*'[^']*';\s*)?a\.load\(\);\s*startTimer\(\);","loadAudio(a);",s,count=1)
if not n: sys.exit('init anchor')
s,n=re.subn(r"document\.getElementById\('audioStatus'\)\.textContent\s*=\s*'Audio ready ✓';","if(!window.__examAudio)document.getElementById('audioStatus').textContent='Audio ready ✓';",s,count=1)
if not n: sys.exit('ready anchor')
# practice: togglePlay without alert
# submit: post result to app, leave exam lock
s,n=re.subn(r"results\s*=\s*\{\s*total,\s*wrong,\s*skip,(\s*byPart,)?\s*detail\s*\};",lambda m:m.group(0)+"""
  window.__subm=true;window.__examAudio=false;document.body.classList.remove('exam');
  try{const au=document.getElementById('audio');au.pause();document.getElementById('playBtn').textContent='▶'}catch(e){}
  try{parent.postMessage({imaster:'result',mod:'Listening',title:'Listening Test %d',band:getBand(total),correct:total,total:40,wrong:wrong,skip:skip,file:'listening/test-%s.html',mode:testMode,name:candName},'*')}catch(e){}""".replace('%d',str(N)).replace('%s',NN),s,count=1)
if not n: sys.exit('results anchor')
s,n=re.subn(r"document\.getElementById\('resultsSub'\)\.textContent\s*=\s*([^;]*);",lambda m:"document.getElementById('resultsSub').textContent=(candName?candName+' · ':'')+(testMode==='exam'?'Exam mode · ':'Practice mode · ')+("+m.group(1)+");",s,count=1)
if not n: sys.exit('sub anchor')
# hidden confirm for exam auto-submit stays (auto=true)
rep('<title>','<title>') if '<title>' in s else None
open('/home/claude/ielts-mestrr-/www/listening/test-%s.html'%NN,'w',encoding='utf-8').write(s)
print('written listening/test-%s.html'%NN)
