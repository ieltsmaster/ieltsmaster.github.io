#!/usr/bin/env python3
"""usage: fix_user_evidence.py N  (N=21..27)
Re-reads the user's ORIGINAL html (tools/new_pdfs/user_html/test-N.html): writes a CLEAN plain-text transcript (no html) and
rebuilds the spec 'evidence' from the user's own answer-evidence marks (sentence = highlighted; word answer = key word bold)."""
import sys,re,json,subprocess,html as H
N=int(sys.argv[1]);D='tools/listening_specs/'
raw=open('tools/new_pdfs/user_html/test-%d.html'%N,encoding='utf-8').read()
def js(name):
    i=raw.index('const '+name+' =') if ('const '+name+' =') in raw else raw.index('const '+name+'=')
    j=raw.index('{',i);k=raw.index('\n};',j)+2
    code='const x='+raw[j:k+1]+';console.log(JSON.stringify(x))'
    return json.loads(subprocess.run(['node','-e',code],capture_output=True,text=True,check=True).stdout)
TR=js('TRANSCRIPTS');sp=json.load(open(D+'test-%d.json'%N,encoding='utf-8'));ans=sp['answers']
out=[];ev={}
def plain(h): return re.sub(r'\s+',' ',H.unescape(re.sub(r'<[^>]+>','',h))).strip()
for k in sorted(TR,key=int):
    t=TR[k].strip();t=re.sub(r'^PART\s*\d+\s*','',t,flags=re.I)
    # evidence: for each Q tag take the evidence span(s) just before it
    prev=0;tags=list(re.finditer(r'<span class="q-evidence-tag">Q(\d+)</span>',t))
    class M:
        def __init__(s,g1,q):s.g1=g1;s.q=q
        def group(s,i):return s.g1 if i==1 else s.q
    ms=[]
    for tg in tags:
        seg=t[prev:tg.start()];prev=tg.end()
        sp_=re.findall(r'<span class="answer-evidence">.*?</span>',seg,re.S)
        if sp_:ms.append(M(''.join(sp_),tg.group(1)))
    for m in ms:
        q=m.group(2);spans=[plain(x) for x in re.findall(r'<span class="answer-evidence">(.*?)</span>',m.group(1),re.S)]
        a=ans.get(q,[]);word=None
        if a and not re.fullmatch(r'[A-H]',a[0] or ''):
            for v in sorted(a,key=len,reverse=True):
                if any(v.lower() in x.lower() for x in spans):word=v;break
        base=max(spans,key=len) if spans else ''
        key=max(re.split(r'(?<=[.?!])\s+',base),key=len)[:40].strip()
        if word and len(spans)>=1 and word.lower() in ' '.join(spans).lower():
            # locate sentence by the span that contains the word if it is long enough, else by the word itself
            key=word if len(base)<=len(word)+2 else key
        ev[q]=[r'\s+'.join(re.escape(w) for w in key.split()),word or '']
    t=plain(re.sub(r'(</p>|<br\s*/?>)','\n',t)) if False else None
    # clean text: keep line breaks from original, drop tags
    tt=TR[k].strip();tt=re.sub(r'^PART\s*\d+\s*','',tt,flags=re.I)
    tt=re.sub(r'<span class="q-evidence-tag">.*?</span>','',tt);tt=re.sub(r'<br\s*/?>','\n',tt);tt=re.sub(r'<[^>]+>','',tt);tt=H.unescape(tt)
    out.append('Part %s – Section %s\n%s\n'%(k,k,tt))
if len(TR)<4:
    full=out[0].split('\n',1)[1];parts={1:[]};cur=1;skip=0;lines=full.split('\n')
    W={'one':1,'two':2,'three':3,'1':1,'2':2,'3':3}
    for ln in lines:
        t=ln.strip()
        if re.fullmatch(r'Part \d\.',t):continue
        m=re.fullmatch(r'(?:Section|Part|PART|SECTION)\s*([234])\.?',t)
        if m and int(m.group(1))==cur+1:cur+=1;parts[cur]=[];continue
        if m and int(m.group(1))==cur:continue
        parts[cur].append(ln)
        e=re.match(r'That is the end of (?:section|part) (\w+)',t,re.I)
        if e and W.get(e.group(1).lower())==cur: skip=1;endpend=True;parts[cur].append('') ;pend=cur
        elif skip and re.match(r'You now have',t,re.I): cur+=1;parts[cur]=[];skip=0
    assert len(parts)==4,len(parts)
    out=['Part %d – Section %d\n%s\n'%(i,i,'\n'.join(parts[i])) for i in (1,2,3,4)]
open(D+sp['transcript'],'w',encoding='utf-8').write('\n'.join(out))
sp['evidence']=ev;json.dump(sp,open(D+'test-%d.json'%N,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(N,'evidence',len(ev),'of',len([q for q in ans if '-' not in q]),'(+groups)')
