#!/usr/bin/env python3
"""Align transcript times for a Listening page that has ONE AUDIO FILE PER PART.
usage: python3 tools/align_perpart.py <N> <audio prefix>   e.g. 101 recent_actual_test_6_academic_listening_test_5_
Uses www/audio/<prefix>1..4.mp3 and rewrites TRANSCRIPTS times (relative to each part's file)."""
import sys,re,json,os
sys.path.insert(0,os.path.dirname(__file__))
import align_transcripts as A
def syl(t):return max(1,len(re.findall(r'[aeiouy]+',t.lower())))
N=int(sys.argv[1]);PRE=sys.argv[2]
f='www/listening/test-%02d.html'%N
s=open(f,encoding='utf-8').read()
m=re.search(r'const TRANSCRIPTS = (\{.*?\});\n',s,re.S);T=json.loads(m.group(1))
for p in ('1','2','3','4'):
    path='www/audio/%s%s.mp3'%(PRE,p)
    if not os.path.exists(path):print('no audio part',p);continue
    db=A.envelope(path);mask,runs=A.speech_mask(db);Tf=0.02
    idx=[i for i,v in enumerate(mask) if v]
    v0,v1=(idx[0]*Tf,idx[-1]*Tf) if idx else (0,len(mask)*Tf)
    L=T[p];tx=[re.sub(r'<[^>]+>','',l['html']) for l in L];w=[syl(t) for t in tx];tot=sum(w);acc=0;est=[]
    for x in w:est.append(round(v0+(v1-v0)*acc/tot,2));acc+=x
    new=A.align_lines(list(zip(est,tx)),db,mask,runs)
    for l,t in zip(L,new):l['t']=t
    d=[abs(a-b) for a,b in zip(est,new)];print('part',p,'lines',len(L),'dur %.0fs voiced %.0f-%.0f'%(len(mask)*Tf,v0,v1),'mean shift vs even-spread %.1fs'%(sum(d)/len(d)))
s=s[:m.start(1)]+json.dumps(T,ensure_ascii=False)+s[m.end(1):]
open(f,'w',encoding='utf-8').write(s)
