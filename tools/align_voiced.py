#!/usr/bin/env python3
"""Fallback aligner: maps each line to the moment where the same share of the VOICED time has passed
(syllable-weighted), then snaps to the nearest pause onset (+-1.5 s). Skips silent gaps (check time) automatically.
usage: python3 tools/align_voiced.py N [N...]  [--dry]"""
import sys,re,json,os
sys.path.insert(0,os.path.dirname(__file__))
import numpy as np
import align_transcripts as A
def syl(t):return max(1,len(re.findall(r'[aeiouy]+',t.lower())))
def run(N,write=True):
    path='www/audio/Test %d.mp3'%N
    db=A.envelope(path);mask,runs=A.speech_mask(db);Tf=0.02
    C=np.cumsum(mask)*Tf;V=C[-1]
    starts=np.array([a for a,b in runs(mask,True)])*Tf
    res={}
    for f in ('www/listening/test-%02d.html'%N,'www/mock/listening/test-%02d.html'%N):
        if not os.path.exists(f):continue
        s=open(f,encoding='utf-8').read();m=re.search(r'const TRANSCRIPTS = (\{.*?\});\n',s,re.S);T=json.loads(m.group(1))
        flat=[l for p in ('1','2','3','4') for l in T[p]]
        txt=[re.sub(r'<[^>]+>','',l['html']) for l in flat]
        w=[syl(t) for t in txt];tot=sum(w)
        # --- anchors: silent gaps (>=14 s) <-> cue lines ("time to look at questions", "check your answers")
        CUE=re.compile(r'(time to look at|look at questions|check your answers|before you hear)',re.I)
        gaps=[(a_*Tf,b_*Tf) for a_,b_ in runs(mask,False) if (b_-a_)*Tf>=14 and a_>0 and b_<len(mask)]
        cues=[i for i,x in enumerate(txt) if CUE.search(x)]
        # estimate of each cue's end by global voiced mapping
        acc=0;est={}
        for i,x in enumerate(w):
            acc+=x
            if i in cues:est[i]=float(np.searchsorted(C,V*acc/tot))*Tf
        INF=1e9;nC=len(cues);nG=len(gaps);SK_C=150.0;SK_G=150.0
        D=[[INF]*(nG+1) for _ in range(nC+1)];P=[[None]*(nG+1) for _ in range(nC+1)];D[0][0]=0
        for i in range(nC+1):
            for j in range(nG+1):
                if D[i][j]>=INF:continue
                if i<nC and D[i][j]+SK_C<D[i+1][j]:D[i+1][j]=D[i][j]+SK_C;P[i+1][j]=(i,j,0)
                if j<nG and D[i][j]+SK_G<D[i][j+1]:D[i][j+1]=D[i][j]+SK_G;P[i][j+1]=(i,j,0)
                if i<nC and j<nG:
                    c=abs(gaps[j][0]-est[cues[i]]);
                    if c<400 and D[i][j]+c<D[i+1][j+1]:D[i+1][j+1]=D[i][j]+c;P[i+1][j+1]=(i,j,1)
        i,j=nC,nG;match=[]
        while (i,j)!=(0,0):
            pi,pj,m_=P[i][j]
            if m_:match.append((cues[pi],gaps[pj]))
            i,j=pi,pj
        match.reverse()
        # segments: [start_voice, end_voice] with line index ranges
        first_on=float(np.argmax(mask))*Tf;last_off=float(len(mask)-np.argmax(mask[::-1]))*Tf
        segs=[];ls=0;ts=first_on
        for ci,(g0,g1) in match:
            if ci>=ls:segs.append((ls,ci,ts,g0));ls=ci+1;ts=g1
        segs.append((ls,len(txt)-1,ts,last_off))
        new=[0.0]*len(txt);last=0
        for (la,lb,ts_,te_) in segs:
            if lb<la:continue
            ws=w[la:lb+1];tw=sum(ws);ka=int(ts_/Tf);kb=int(te_/Tf);base=C[ka-1] if ka>0 else 0;span=C[min(kb,len(C)-1)]-base
            acc=0
            for off,x in enumerate(ws):
                tv=base+span*acc/tw;acc+=x
                t=float(np.searchsorted(C,tv))*Tf
                j2=int(np.argmin(abs(starts-t)))
                if abs(starts[j2]-t)<=1.5 and ts_-0.5<=starts[j2]<=te_:t=float(starts[j2])
                t=max(t-0.12,last);last=t;new.append(round(t,2)) if False else None
                new[la+off]=round(float(t),2)
        print('  anchors matched',len(match),'of',nC,'cues /',nG,'gaps')
        old=[l['t'] for l in flat]
        d=[abs(a-b) for a,b in zip(old,new)];res[f]=(sum(d)/len(d),float(np.median(d)))
        if write:
            for l,t in zip(flat,new):l['t']=t
            open(f,'w',encoding='utf-8').write(s[:m.start(1)]+json.dumps(T,ensure_ascii=False)+s[m.end(1):])
    return res
if __name__=='__main__':
    dry='--dry' in sys.argv
    for n in sys.argv[1:]:
        if n.startswith('--'):continue
        print(n,run(int(n),not dry))
