#!/usr/bin/env python3
"""usage: auto_evidence.py N — (re)builds spec 'evidence' for word answers by locating the answer in the right part of the transcript."""
import sys,re,json
N=sys.argv[1];D='tools/listening_specs/'
sp=json.load(open(D+'test-%s.json'%N,encoding='utf-8'))
tr=open(D+sp['transcript'],encoding='utf-8').read()
parts={};cur=0
for ln in tr.split('\n'):
    m=re.match(r'^Part (\d) – ',ln)
    if m: cur=int(m.group(1));parts[cur]=''
    elif cur: parts[cur]+=' '+ln
pof=lambda q:1 if q<=10 else 2 if q<=20 else 3 if q<=30 else 4
ev={}
for q,a in sp['answers'].items():
    if '-' in q or re.fullmatch(r'[A-H]',a[0]): continue
    txt=re.sub(r'\s+',' ',parts.get(pof(int(q)),'').lower())
    for v in sorted(a,key=len,reverse=True):
        if len(v)>=3 and re.search(r'\b'+re.escape(v.lower())+r'\b',txt): ev[q]=[r'\b'+re.escape(v)+r'\b',v];break
sp['evidence']=ev;json.dump(sp,open(D+'test-%s.json'%N,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(N,'evidence',len(ev),'missing',[q for q in sp['answers'] if q not in ev and '-' not in q and not re.fullmatch(r'[A-H]',sp['answers'][q][0])])
