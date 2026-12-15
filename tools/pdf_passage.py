#!/usr/bin/env python3
"""usage: pdf_passage.py file.pdf -> prints passage paragraphs (lines ending short = paragraph end) until 'Questions 1'"""
import sys,pdfplumber,re
paras=[];cur=[];done=False
with pdfplumber.open(sys.argv[1]) as p:
    allw=[]
    for pg in p.pages:
        ws=pg.extract_words(x_tolerance=1.5,extra_attrs=['fontname'])
        lines=[]
        for w in sorted(ws,key=lambda w:(round(w['bottom']/4),w['x0'])):
            if lines and abs(lines[-1][0]-w['bottom'])<4:lines[-1][1].append(w)
            else:lines.append([w['bottom'],[w]])
        for _,L in lines:allw.append((' '.join(w['text'] for w in L),max(w['x1'] for w in L),pg.width))
mx=max(x for _,x,_ in allw[:80])
started=False
for t,x,w in allw:
    if re.match(r'^(Questions?\s*\d|READING PASSAGE|You should spend)',t) and started:break
    if 'Dhaka English Lab' in t or t.startswith('A recent exam'):continue
    if not started:
        started=True;title=t;continue
    cur.append(t)
    if x<mx-45:paras.append(' '.join(cur));cur=[]
if cur:paras.append(' '.join(cur))
print(title)
for i,pp in enumerate(paras):print(i,len(pp),pp[:90],'...',pp[-50:])
