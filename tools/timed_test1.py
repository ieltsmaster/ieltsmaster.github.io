import sys,re,json,bisect
sys.path.insert(0,'tools')
import numpy as np
import align_transcripts as A
T=0.02
db=A.envelope('www/audio/Test 1.mp3');mask,runs=A.speech_mask(db)
PARTWIN={1:[(65,232)],2:[(336,533),(559,680)],3:[(750,910),(940,1119)],4:[(1216,1480)]}
onsets=[a*T for a,b in runs(mask,True)]
def part_times(wins,wc):
    # voiced cumulative over windows
    segs=[];tot=0
    for a,b in wins:
        fa,fb=int(a/T),int(b/T);v=mask[fa:fb].astype(float)*T
        segs.append((a,fa,np.cumsum(v)+tot));tot+=float(v.sum())
    def at(x):
        for a,fa,c in segs:
            if x<=c[-1]:
                i=int(np.searchsorted(c,x));return a+i*T
        return segs[-1][0]+len(segs[-1][2])*T
    W=sum(wc);cum=0;est=[]
    for w in wc:
        est.append(at(tot*cum/W));cum+=w
    out=[];last=-1
    for e in est:
        c=[o for o in onsets if abs(o-e)<=4 and o>last+0.3]
        t=min(c,key=lambda o:abs(o-e)) if c else max(e,last+0.3)
        out.append(max(t-0.12,last+0.05));last=out[-1]
    return [round(x,2) for x in out]
def build(f):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'const TRANSCRIPTS = \{(.*?)\n\};',s,re.S)
    body="\n"+m.group(1)
    parts=re.split(r'\n\s*(\d):\s*`',body)
    D={}
    for i in range(1,len(parts),2):
        k=int(parts[i]);txt=parts[i+1].rsplit('`',1)[0]
        ls=[l.strip() for l in txt.split('\n') if l.strip()]
        wc=[max(1,len(re.sub('<[^>]+>','',l).split())) for l in ls]
        ts=part_times(PARTWIN[k],wc)
        D[str(k)]=[{'t':t,'html':l} for t,l in zip(ts,ls)]
    new='const TRANSCRIPTS = '+json.dumps(D,ensure_ascii=False)+';'
    s=s[:m.start()]+new+s[m.end():]
    return s,D
if __name__=='__main__':
    f=sys.argv[1];s,D=build(f)
    open(f,'w',encoding='utf-8').write(s)
    for k in D:print(k,[l['t'] for l in D[k]][:6],D[k][-1]['t'])
