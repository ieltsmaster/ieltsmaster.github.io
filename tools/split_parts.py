#!/usr/bin/env python3
"""Split TRANSCRIPTS {"1":[all lines]} into 4 parts (keys 1..4) for listening tests. usage: split_parts.py N..."""
import re,json,sys
W={'one':1,'two':2,'three':3,'four':4,'1':1,'2':2,'3':3,'4':4}
def plain(h):return re.sub(r'<[^>]+>','',h).replace('&amp;','&')
def split(L):
    tx=[plain(l['html']) for l in L]
    starts={1:0}
    for k in (2,3,4):
        prev=starts[k-1]
        idx=next((i for i,t in enumerate(tx) if i>prev and re.match(r'^\s*(part|section)\s*%d\b'%k,t,re.I)),None)
        if idx is None:   # use the "end of part/section k-1" line
            idx=next((i+1 for i,t in enumerate(tx) if i>prev and (m:=re.search(r'end of (?:part|section) (\w+)',t,re.I)) and W.get(m.group(1).lower())==k-1),None)
        if idx is None:return None
        starts[k]=idx
    b=[starts[1],starts[2],starts[3],starts[4],len(L)]
    return {str(k):L[b[k-1]:b[k]] for k in (1,2,3,4)}
for n in sys.argv[1:]:
    for f in ('www/listening/test-%02d.html'%int(n),'www/mock/listening/test-%02d.html'%int(n)):
        try:s=open(f,encoding='utf-8').read()
        except FileNotFoundError:continue
        m=re.search(r'const TRANSCRIPTS = (\{.*?\});\n',s,re.S)
        T=json.loads(m.group(1))
        if len(T)>1:print(f,'already split');continue
        R=split(T['1'])
        if not R:print(f,'NO SPLIT');continue
        s=s[:m.start(1)]+json.dumps(R,ensure_ascii=False)+s[m.end(1):]
        open(f,'w',encoding='utf-8').write(s)
        print(f,{k:(len(v),v[0]['t'],v[-1]['t']) for k,v in R.items()})
