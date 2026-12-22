#!/usr/bin/env python3
"""Idempotent. Makes a Listening page use ONE AUDIO FILE PER PART (4 files):
www/audio/<PREFIX>1.mp3 .. <PREFIX>4.mp3  (e.g. recent_actual_test_6_academic_listening_test_5_1.mp3)
Practice/review: audio switches with the part. Exam: part 1 plays, then 2, 3, 4 automatically.
usage: python3 tools/patch_perpart.py <test number> <prefix>   e.g. 101 recent_actual_test_6_academic_listening_test_5_"""
import sys,re
N=int(sys.argv[1]);PRE=sys.argv[2]
f='www/listening/test-%02d.html'%N
s=open(f,encoding='utf-8').read()
if 'PERPART' in s: print('already');sys.exit()
s=re.sub(r"const AUDIO_BASE='[^']*';","const AUDIO_PREFIX='../audio/%s';/*PERPART*/"%PRE,s,1)
a=s.index('function loadAudio(a){');b=s.index('function typeOf')
s=s[:a]+"""function loadAudio(a,part){
  const exts=['.mp3','.m4a','.wav','.ogg'];let i=0;
  const tryNext=()=>{
    if(i>=exts.length){document.getElementById('audioStatus').textContent='Audio file not found. Please tell the admin.';return}
    a.src=encodeURI(AUDIO_PREFIX+part+exts[i++]);a.load();
  };
  a.onerror=()=>{tryNext()};
  tryNext();
}
"""+s[b:]
s=s.replace("loadAudio(a); goPart(1);","window.__ap=1; loadAudio(a,1); goPart(1);",1)
s=s.replace("a.addEventListener('ended',()=>{document.getElementById('audioStatus').textContent='Audio finished'});",
"""a.addEventListener('ended',()=>{if(window.__subm)return;if(window.__ap<4){const prev=currentPart===window.__ap;window.__ap++;audioReady=false;loadAudio(a,window.__ap);const go=()=>{a.removeEventListener('canplay',go);a.play().catch(()=>{})};a.addEventListener('canplay',go);document.getElementById('audioStatus').textContent='🔊 Audio is playing · Part '+window.__ap;if(prev)window.__goPartOrig(window.__ap)}else document.getElementById('audioStatus').textContent='Audio finished'});""",1)
s=s.replace("</body>","""<script>/*PERPART*/
(function(){window.__goPartOrig=goPart;window.goPart=function(n){window.__goPartOrig(n);if(window.__examAudio)return;
 if(window.__ap!==n){window.__ap=n;const a=document.getElementById('audio');try{a.pause()}catch(e){}audioReady=false;
  document.getElementById('playBtn').textContent='▶';document.getElementById('audioStatus').textContent='Loading audio…';loadAudio(a,n)}}})();
</script></body>""",1) if s.rfind('</body>')>=0 else s
open(f,'w',encoding='utf-8').write(s);print('patched',f)
