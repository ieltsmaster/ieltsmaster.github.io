#!/usr/bin/env python3
"""Generic mock-listening builder. usage: make_listening_n.py <N> <config.json> <map.png|-> <raw transcript txt>
config.json: {"title": "...", "panels": [p1,p2,p3,p4 html], "answers": {...}, "groups": [["27-28",27,28],...], "maps": [15..20], "ev": [[q,"regex","bold"]...] | null}
Base = www/mock/listening/test-10.html (generic multi / match / map / mcq code)."""
import sys,re,json,html as H
N=int(sys.argv[1]);cfg=json.load(open(sys.argv[2]));trf=sys.argv[4]
import os
STAND=os.environ.get('STANDALONE')=='1'
s=open('www/listening/test-10.html' if STAND else 'www/mock/listening/test-10.html',encoding='utf-8').read()
def rep(a,b):
    global s
    if a not in s: sys.exit('ANCHOR NOT FOUND: '+a[:80])
    s=s.replace(a,b)
m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>',s,re.S)
if not m: sys.exit('panels anchor')
P=cfg['panels']
panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n\n</div></div>'%tuple(P)
s=s[:m.start()]+panels+s[m.end():]
A=cfg['answers']
ans='const ANSWERS={\n'+',\n'.join('  %s:%s'%(json.dumps(k if not k.isdigit() else int(k)) if False else (k if k.isdigit() else json.dumps(k)),json.dumps(v,ensure_ascii=False)) for k,v in A.items())+'\n};'
m=re.search(r'const ANSWERS=\{.*?\n\};',s,re.S)
s=s[:m.start()]+ans+s[m.end():]
G=cfg['groups']
gmap={}
for g,a,b in G:
    for _q in range(a,b+1): gmap[_q]=g
rep("const GMAP={39:'39-40',40:'39-40'};","const GMAP="+json.dumps({str(k):v for k,v in gmap.items()})+";")
if any(b-a>1 for g,a,b in G):
    s=s.replace("if(skipped)skip+=2; else wrong+=(2-got);","if(skipped)skip+=k.length; else wrong+=(k.length-got);")
    s=s.replace("correct:got===2,key:k,marks:got,skip:skipped};","correct:got===k.length,key:k,marks:got,skip:skipped};")
    s=s.replace("detail[q1]={user:u.join(', ')||'',correct:u.includes(k[0]),key:k,skip:skipped};","for(let qq=q1,ii=0;qq<=q2;qq++,ii++)detail[qq]={user:u.join(', ')||'',correct:u.includes(k[ii]),key:k,skip:skipped};")
    s=s.replace("    detail[q2]={user:u.join(', ')||'',correct:u.includes(k[1]),key:k,skip:skipped};\n","")
    s=s.replace("block.querySelectorAll('.multi-option.selected').length>=2)return","block.querySelectorAll('.multi-option.selected').length>=(+block.dataset.cap||2))return")
rep("[['39-40',39,40]].forEach(","%s.forEach("%json.dumps(G))
rep("[11,12,13,14,15,27,28,29,30].forEach(q=>{","%s.forEach(q=>{"%json.dumps(cfg['maps']))
if STAND:
    rep("../audio/Test 10","../audio/Test %d"%N); s=s.replace('Listening Test 10','Listening Test %d'%N); s=s.replace('Listening · Test 10','Listening · Test %d'%N); s=s.replace('listening/test-10.html','listening/test-%02d.html'%N)
else:
    rep("'Test 10'","'Test %d'"%N)
s=s.replace('October 2026 Test 10',cfg['title'])
# transcript
raw=open(trf,encoding='utf-8').read()
a=raw.index(cfg['trstart']);body=raw[a:]
if cfg.get('trend') and cfg['trend'] in body: body=body[:body.index(cfg['trend'])]
paras=[];cur=''
for ln in body.split('\n'):
    ln=ln.strip().replace('\x0c','').replace('\u200b','')
    if not ln: continue
    if re.match(r'^(PART|Part) \d – ',ln) or ln.startswith(cfg['trstart']):
        if cur: paras.append(cur);cur=''
        paras.append(ln);continue
    cur=(cur+' '+ln).strip()
    if re.search(r'[.?!\]…]$',cur): paras.append(cur);cur=''
if cur: paras.append(cur)
sents=[]
for p in paras:
    if re.match(r'^(PART|Part) \d – ',p) or p.startswith(cfg['trstart']): sents.append(p);continue
    for x in re.split(r'(?<=[.?!])\s+(?=[A-Z\[\'"])',p):
        x=x.strip()
        if x: sents.append(x)
# evidence
ev={}
part_of=[];cp=0
for x in sents:
    mm=re.match(r'^(?:PART|Part) (\d) – ',x)
    if mm: cp=int(mm.group(1))
    part_of.append(cp)
def partq(q): return 1 if q<=10 else 2 if q<=20 else 3 if q<=30 else 4
ptr=0;lastp=0
for q,a_ in cfg.get('evwords',{}).items():
    q=int(q)
    pp=partq(q)
    if pp!=lastp:
        ptr=next((i for i,p in enumerate(part_of) if p==pp),0);lastp=pp
    found=None
    for i in range(ptr,len(sents)):
        if part_of[i]!=pp: continue
        if re.search(a_[0],sents[i],re.I): found=i;break
    if found is None:
        for i in range(len(sents)):
            if part_of[i]==pp and re.search(a_[0],sents[i],re.I): found=i;break
    if found is None: print('NO EVIDENCE for',q,a_);continue
    ev.setdefault(found,[]).append((q,a_[1]));ptr=found
lines=[];t=3.0
for i,sx in enumerate(sents):
    h=H.escape(sx,quote=False)
    if i in ev:
        for q,bw in ev[i]:
            j=h.lower().find(H.escape(bw,quote=False).lower())
            if bw and j>=0 and '<strong>' not in h: h=h[:j]+'<strong>'+h[j:j+len(bw)]+'</strong>'+h[j+len(bw):]
        h="<span class='answer-evidence'>%s</span> "%h+' '.join("<span class='q-evidence-tag'>Q%d</span>"%q for q,_ in ev[i])
    lines.append({'t':int(t),'html':h})
    w=len(sx.split());t+=max(1.2,w/2.6)
    if re.search(r'(look at questions|check your answers)',sx,re.I): t+=25 if 'look at' in sx else 40
# split into parts 1..4 at the 'Part N –' header lines (Detailed Report shows each part's script in its own tab)
pidx={}
for i,sx in enumerate(sents):
    mm=re.match(r'^(?:PART|Part) (\d) – ',sx)
    if mm and int(mm.group(1)) not in pidx: pidx[int(mm.group(1))]=i
assert sorted(pidx)==[1,2,3,4],'transcript needs Part 1..4 headers, found %s'%sorted(pidx)
bnd=[pidx[1],pidx[2],pidx[3],pidx[4],len(lines)]
TRD={str(k):lines[bnd[k-1]:bnd[k]] for k in (1,2,3,4)}
TR='const TRANSCRIPTS = '+json.dumps(TRD,ensure_ascii=False)+';'
m=re.search(r'const TRANSCRIPTS = \{.*?\};\n',s,re.S)
s=s[:m.start()]+TR+'\n'+s[m.end():]
open(('www/listening/test-%02d.html' if STAND else 'www/mock/listening/test-%02d.html')%N,'w',encoding='utf-8').write(s)
print('ok',len(s),'evidence',len(ev))
