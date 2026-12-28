#!/usr/bin/env python3
"""Build www/mock/listening/test-NN.html from the standalone www/listening/test-NN.html by transplanting its content
(panels, ANSWERS, GMAP, group/map lists, TRANSCRIPTS, title) into an existing mock page used as base.
usage: make_mock_from_standalone.py N [base mock number=15] [outfile]"""
import sys,re
N=int(sys.argv[1]);B=int(sys.argv[2]) if len(sys.argv)>2 else 15
out=sys.argv[3] if len(sys.argv)>3 else 'www/mock/listening/test-%02d.html'%N
src=open('www/listening/test-%02d.html'%N,encoding='utf-8').read()
s=open('www/mock/listening/test-%02d.html'%B,encoding='utf-8').read()
def cut(pat,t,flags=re.S):
    m=re.search(pat,t,flags)
    if not m: sys.exit('ANCHOR '+pat[:50])
    return m
def swap(pat,flags=re.S):
    global s
    a=cut(pat,src,flags);b=cut(pat,s,flags)
    s=s[:b.start()]+a.group(0)+s[b.end():]
swap(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>')
swap(r'const ANSWERS=\{.*?\n\};')
swap(r"const GMAP=\{[^;]*\};")
swap(r'const TRANSCRIPTS = \{.*?\};\n')
# group + map lists (the two .forEach( lists)
for pat in (r"\[(?:\[[^\n]*?\])?\]\.forEach\(\(\[g",r"\[[\d,\s]*\]\.forEach\(q=>\{"):
    a=re.findall(pat,src);b=re.findall(pat,s)
    if len(a)<1 or len(b)<1: sys.exit('list anchor '+pat)
    s=s.replace(b[0],a[0],1)
# groups with >2 answers need the generic multi-answer code (base mock has the 2-answer version)
import json
gl=(re.findall(r"\[\[.*?\]\]\.forEach\(",src) or [""])[0]
G=json.loads(gl[:-9]) if False else None
nums=[list(map(int,x)) for x in re.findall(r'\[\s*"[\d-]+"\s*,\s*(\d+)\s*,\s*(\d+)\s*\]',gl)]
if any(b-a>1 for a,b in nums):
    for a_,b_ in [("if(skipped)skip+=2; else wrong+=(2-got);","if(skipped)skip+=k.length; else wrong+=(k.length-got);"),
      ("correct:got===2,key:k,marks:got,skip:skipped};","correct:got===k.length,key:k,marks:got,skip:skipped};"),
      ("detail[q1]={user:u.join(', ')||'',correct:u.includes(k[0]),key:k,skip:skipped};","for(let qq=q1,ii=0;qq<=q2;qq++,ii++)detail[qq]={user:u.join(', ')||'',correct:u.includes(k[ii]),key:k,skip:skipped};"),
      ("    detail[q2]={user:u.join(', ')||'',correct:u.includes(k[1]),key:k,skip:skipped};\n",""),
      ("block.querySelectorAll('.multi-option.selected').length>=2)return","block.querySelectorAll('.multi-option.selected').length>=(+block.dataset.cap||2))return")]:
        if a_ in s: s=s.replace(a_,b_)
# title
ta=re.search(r'<title>(.*?)</title>',src).group(1)
s=re.sub(r'<title>.*?</title>','<title>%s</title>'%ta,s,1)
lab=re.sub(r'^.*?–\s*','',ta);s=s.replace('October 2026 Test %d'%B,lab);s=s.replace("'Test %d'"%B,"'Test %d'"%N)
open(out,'w',encoding='utf-8').write(s)
print('ok',out,len(s))
