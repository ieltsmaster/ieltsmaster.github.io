#!/usr/bin/env python3
"""Re-time listening transcript lines against the real audio (voice-activity based).
usage: python3 tools/align_transcripts.py N [N ...]   (needs www/audio/Test N.mp3; rewrites www/listening/test-NN.html and www/mock/listening/test-NN.html)"""
import sys,re,json,subprocess,os
import numpy as np
SR=8000;FR=160  # 20 ms frames
def envelope(path):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).astype(np.float32)
    n=len(x)//FR; x=x[:n*FR].reshape(n,FR)
    db=20*np.log10(np.sqrt((x**2).mean(1))+1e-3)
    return db
def speech_mask(db):
    lo=np.percentile(db,10); hi=np.percentile(db,95)
    thr=max(40.0,np.percentile(db,95)-30)
    m=db>thr
    # close gaps shorter than 0.30 s (15 frames), drop blips shorter than 0.08 s
    def runs(mask,val):
        out=[];i=0
        while i<len(mask):
            if mask[i]==val:
                j=i
                while j<len(mask) and mask[j]==val:j+=1
                out.append((i,j));i=j
            else:i+=1
        return out
    for a,b in runs(m,False):
        if b-a<15 and a>0 and b<len(m):m[a:b]=True
    for a,b in runs(m,True):
        if b-a<4:m[a:b]=False
    return m,runs
def align_lines(lines,db,mask,runs,MIN=None):
    if MIN is None:
        for MIN in (6.0,8.0,10.0,12.0,15.0,5.0,4.0):
            r=align_lines(lines,db,mask,runs,MIN)
            if r is not None:return r
        print('  no window count match: keeping old times');return [l[0] for l in lines]
    """lines: list of (t_old, plain_text). returns new t list"""
    T=0.02
    nf=len(mask)
    sil=[(a*T,b*T) for a,b in runs(mask,False) if (b-a)*T>=MIN]
    # speech windows between long silences
    edges=[0.0]+[x for s in sil for x in s]+[nf*T]
    wins=[(edges[i],edges[i+1]) for i in range(0,len(edges),2) if edges[i+1]-edges[i]>1.0]
    PRE=re.compile(r'time to look at|you now have|check your answers|end of part|turn to part|before you (hear|listen)',re.I)
    def wid(t,txt=''):
        for k in range(len(wins)-1):
            if wins[k][1]<t<wins[k+1][0]:   # inside a long silence
                return k if PRE.search(txt) else k+1
        best=None;bd=1e9
        for k,(a,b) in enumerate(wins):
            d=0 if a<=t<=b else min(abs(t-a),abs(t-b))
            if d<bd:bd=d;best=k
        return best
    # chunk transcript lines by pause lines; match chunks to windows 1:1 when counts agree
    chunks=[[]]
    for i,(t,tx) in enumerate(lines):
        chunks[-1].append(i)
        nxt=lines[i+1][1] if i+1<len(lines) else ''
        if PRE.search(tx) and not PRE.search(nxt):chunks.append([])
    if not chunks[-1]:chunks.pop()
    groups={}
    if len(chunks)==len(wins):
        for k,c in enumerate(chunks):
            groups[k]=c
            a,b=wins[k]
            vs=float(mask[int(a/T):min(int(b/T),nf)].sum()*T)
            w=sum(len(lines[i][1].split()) for i in c)
            if vs>0 and w>25 and not (2.0<=w/vs<=6.0):return None
    else:
        return None
    new=[None]*len(lines)
    onsets_all=[a*T for a,b in runs(mask,True)]
    for k,idx in groups.items():
        a,b=wins[k]
        fa,fb=int(a/T),min(int(b/T),nf)
        seg=mask[fa:fb]
        voiced=np.cumsum(seg)*T
        total=float(voiced[-1]) if len(voiced) else 0
        words=[max(1,len(lines[i][1].split())) for i in idx]
        tw=sum(words)
        est=[];c=0
        for w in words:
            target=total*c/tw
            j=int(np.searchsorted(voiced,target));est.append(a+min(j,len(seg)-1)*T);c+=w
        cand=[o for o in onsets_all if a-0.5<=o<=b]
        if not cand or len(idx)==1:
            for i,e in zip(idx,est):new[i]=e
            continue
        cand=np.array(cand)
        n=len(idx);m=len(cand)
        if n>m:
            for i,e in zip(idx,est):new[i]=e
            continue
        # v2: choose strictly increasing onsets so every line's voiced duration matches its syllable count at the window's speaking rate
        syl=[max(1,len(re.findall(r'[aeiouy]+',lines[i][1].lower()))+len(re.findall(r'\d',lines[i][1]))*2) for i in idx]
        rate=total/sum(syl)                      # voiced seconds per syllable
        cv=np.concatenate([[0],np.cumsum(mask[fa:fb])*T])   # voiced time up to frame
        def V(t):
            k=int(round((t-a)/T));return cv[min(max(k,0),len(cv)-1)]
        Vc=np.array([V(x) for x in cand]);Vend=cv[-1]
        INF=1e18
        cost=np.full((n,m),INF);back=np.zeros((n,m),dtype=int)
        # line 0 must start near the window start (first onsets)
        for j in range(m):cost[0,j]=abs(Vc[j])*2
        for i in range(1,n):
            exp=syl[i-1]*rate
            # cost[i,j]=min_k<j cost[i-1,k]+|(Vc[j]-Vc[k])-exp|*(1+0.0)
            for j in range(1,m):
                prev=cost[i-1,:j]+np.abs((Vc[j]-Vc[:j])-exp)
                k=int(np.argmin(prev));cost[i,j]=prev[k];back[i,j]=k
        lastexp=syl[-1]*rate
        fin=cost[n-1]+np.abs((Vend-Vc)-lastexp)
        j=int(np.argmin(fin))
        if fin[j]>=INF:
            for i,e in zip(idx,est):new[i]=e
            continue
        pick=[0]*n
        for i in range(n-1,-1,-1):
            pick[i]=j;j=back[i,j]
        for i,p in zip(idx,pick):new[i]=float(cand[p])
    # fix None and enforce monotone non-decreasing
    last=0
    for i in range(len(new)):
        if new[i] is None:new[i]=lines[i][0]
        new[i]=max(new[i],last);last=new[i]
    return [round(max(0,t-0.12),2) for t in new]
def process(N):
    path='www/audio/Test %d.mp3'%N
    if not os.path.exists(path):print('no audio',N);return
    db=envelope(path);mask,runs=speech_mask(db)
    for f in ('www/listening/test-%02d.html'%N,'www/mock/listening/test-%02d.html'%N):
        if not os.path.exists(f):continue
        s=open(f,encoding='utf-8').read()
        m=re.search(r'const TRANSCRIPTS = (\{.*?\});\n',s,re.S)
        if not m:print('skip',f);continue
        try:T=json.loads(m.group(1))
        except Exception:print('skip (not json)',f);continue
        flat=[(p,i,l) for p in T for i,l in enumerate(T[p])]
        lines=[(l['t'],re.sub(r'<[^>]+>','',l['html'])) for p,i,l in flat]
        new=align_lines(lines,db,mask,runs)
        for (p,i,l),t in zip(flat,new):T[p][i]['t']=t
        s=s[:m.start(1)]+json.dumps(T,ensure_ascii=False)+s[m.end(1):]
        open(f,'w',encoding='utf-8').write(s)
        d=[abs(a[0]-b) for a,b in zip(lines,new)]
        print(f,'lines',len(lines),'mean shift %.1fs max %.1fs'%(sum(d)/len(d),max(d)))
if __name__=='__main__':
    for n in sys.argv[1:]:process(int(n))
