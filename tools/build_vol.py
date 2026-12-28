#!/usr/bin/env python3
"""Build site Listening pages test-103.. from the user's 34 wrapper files (DATA JSON).
usage: python3 tools/build_vol.py <dir with "IELTS Vol X Academic Listening Test Y.html"> [first site number=401]
Base = www/listening/test-102.html (already has all site patches, report replay, per-part audio switch).
Panels/answers/groups/transcripts/title/audio URLs are replaced. Prints a validation report."""
import sys,re,json,glob,os,html as H
SRC=sys.argv[1];FIRST=int(sys.argv[2]) if len(sys.argv)>2 else 401
base=open('www/listening/test-102.html',encoding='utf-8').read()
def rep(s,a,b,cnt=1):
    if a not in s: sys.exit('ANCHOR NOT FOUND: '+a[:90])
    return s.replace(a,b,cnt)
def name_of(urls):
    m=set()
    for u in urls:
        x=re.search(r'recent_actual_test_(\d+)_academic_listening_test_(\d+)',u)
        if not x: return None
        m.add(x.groups())
    return m.pop() if len(m)==1 else None
def split_sents(h):
    """split html at depth-0 sentence ends; keep q-evidence-tag attached to its sentence"""
    toks=re.split(r'(<[^>]+>)',h);out=[];cur='';depth=0
    for t in toks:
        if t.startswith('<'):
            if t.startswith('</'): depth-=1
            elif not t.endswith('/>') and not re.match(r'<(br|img|hr)',t): depth+=1
            cur+=t
            if depth==0 and 'q-evidence' not in t and t.startswith('</') and 'Q' and re.search(r'q-evidence-tag[^<]*$',cur[-80:]+''): pass
            continue
        # text node at depth 0: split after sentence punctuation + space
        if depth==0:
            parts=re.split(r'(?<=[.?!])(\s+)(?=[A-Z"“‘\'\[(0-9])',t)
            for i in range(0,len(parts)):
                if i%2==0: cur+=parts[i]
                else:
                    out.append(cur.strip());cur=''
        else: cur+=t
    if cur.strip(): out.append(cur.strip())
    # glue: a Q-tag span at start of a segment belongs to previous segment
    res=[]
    for s in out:
        m=re.match(r"^((?:<span class='q-evidence-tag'>Q\d+</span>\s*)+)(.*)$",s,re.S)
        if m and res: res[-1]+=' '+m.group(1).strip();s=m.group(2).strip()
        if s: res.append(s)
    return res
report=[];summary=[]
def _k(p):
    m=re.search(r'Vol (\d+) Academic Listening Test (\d+)',p);return (int(m.group(1)),int(m.group(2)))
files=sorted(glob.glob(os.path.join(SRC,'IELTS Vol * Academic Listening Test *.html')),key=_k)
for idx,f in enumerate(files):
    N=FIRST+idx
    raw=open(f,encoding='utf-8').read()
    d=json.loads(re.search(r'<script type="application/json" id="DATA">(.*?)</script>',raw,re.S).group(1))
    probs=[];title=d['name']
    assert title==os.path.basename(f)[:-5],(title,f)
    title='Recent Exam Test %d'%(N-401+1) if False else title  # renamed after build: see docs/HANDOFF
    vv=_k(f)
    for u in d['u']:
        if 'vol-%d-academic-listening-test-%d-part'%vv not in u: probs.append('audio url mismatch '+u)
    urls=d['u']
    for k,u in enumerate(urls):
        if not u.endswith('-part-%d.mp3'%(k+1)): probs.append('audio url order? %s'%u)
    A=d['A'];P=d['p'];assert len(P)==4
    # --- validation of answers vs panels
    allp=' '.join(P)
    blanks=set(int(x) for x in re.findall(r'class="blank" data-q="(\d+)"',allp))
    mcq=set(int(x) for x in re.findall(r'class="mcq-block[^"]*" data-q="(\d+)"',allp))
    drops=set(int(x) for x in re.findall(r'class="drop-zone" data-q="(\d+)"',allp))
    groups={m[0]:(int(m[0].split('-')[0]),int(m[0].split('-')[1])) for m in re.findall(r'data-group="(\d+-\d+)"',allp) and [(g,) for g in re.findall(r'data-group="(\d+-\d+)"',allp)]}
    covered=blanks|mcq|drops
    for g,(a,b) in groups.items(): covered|=set(range(a,b+1))
    miss=[q for q in range(1,41) if q not in covered]
    if miss: probs.append('questions with no input in panels: %s'%miss)
    for q in range(1,41):
        if q in covered and str(q) not in A and not any(a<=q<=b and g in A for g,(a,b) in groups.items()): probs.append('no answer for Q%d'%q)
    for q in mcq:
        v=A.get(str(q),[''])[0]
        if not re.search(r'selectMCQ\(this,%d,\'%s\'\)'%(q,re.escape(v)),allp): probs.append('MCQ Q%d answer %r not an option'%(q,v))
    for q in drops:
        v=A.get(str(q),[''])[0]
        blk=re.search(r'data-block="[^"]*">(.*?)<div class="match-area">',allp,re.S)
        if v and not re.search(r"data-val=\"%s\""%re.escape(v),allp): probs.append('match Q%d answer %r not in options'%(q,v))
    for g,(a,b) in groups.items():
        ks=A.get(g,[])
        if len(ks)!=b-a+1: probs.append('group %s needs %d answers, has %s'%(g,b-a+1,ks))
        for c in ks:
            if not re.search(r"toggleMulti\(this,'%s','%s'\)"%(g,c),allp): probs.append('group %s answer %s not an option'%(g,c))
    # evidence present for word answers?
    T=d['T'];evq=set()
    for k in T:
        for L in T[k]: evq|=set(int(x) for x in re.findall(r"q-evidence-tag'>Q(\d+)",L['html']))
    noev=[q for q in range(1,41) if q not in evq and not any(a<=q<=b for g,(a,b) in groups.items() if q in range(a,b+1) and False)]
    if len(noev)>8: probs.append('evidence tags missing for %d questions'%len(noev))
    # --- build
    s=base
    for a,b in [('IELTS Recent Actual Test 6 Academic Listening Test 6',title),('IELTS Listening · Test 102','IELTS Listening · Test %d'%N),("title:'Listening Test 102'","title:'%s'"%title),("file:'listening/test-102.html'","file:'listening/test-%d.html'"%N)]:
        s=rep(s,a,b,99)
    # panels
    pn=[re.sub(r'(<div class="multi-block[^>]*data-group="(\d+)-(\d+)")(?![^>]*data-cap)',lambda m:m.group(1)+' data-cap="%d"'%(int(m.group(3))-int(m.group(2))+1),p) for p in P]
    m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n<div class="part-panel" id="part4">.*?\n</div>\n',s,re.S)
    if not m: sys.exit('panel anchor')
    panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n'%tuple(pn)
    s=s[:m.start()]+panels+s[m.end():]
    ans='const ANSWERS={\n'+',\n'.join('  %s:%s'%(k if k.isdigit() else json.dumps(k),json.dumps(v,ensure_ascii=False)) for k,v in A.items())+'\n};'
    m=re.search(r'const ANSWERS=\{.*?\n\};',s,re.S);s=s[:m.start()]+ans+s[m.end():]
    gm={}
    for g,(a,b) in groups.items():
        for q in range(a,b+1): gm[str(q)]=g
    m=re.search(r'const GMAP=\{.*?\};',s);s=s[:m.start()]+'const GMAP='+json.dumps(gm)+';'+s[m.end():]
    gl=[[g,a,b] for g,(a,b) in groups.items()]
    s=rep(s,'[["18-20", 18, 20]].forEach(','%s.forEach('%json.dumps(gl))
    # transcripts
    TR={}
    for k in '1234':
        lines=[{'t':0,'html':'Part %s'%k}];t=3.0
        for L in T[k]:
            for sx in split_sents(L['html']):
                lines.append({'t':round(t,1),'html':sx})
                w=len(re.sub(r'<[^>]+>','',sx).split());t+=max(1.2,w/2.6)
        TR[k]=lines
    m=re.search(r'const TRANSCRIPTS = \{.*?\};\n',s);s=s[:m.start()]+'const TRANSCRIPTS = '+json.dumps(TR,ensure_ascii=False)+';\n'+s[m.end():]
    # audio: remote URL per part
    a=s.index("const AUDIO_PREFIX=");b=s.index('\n',a)
    s=s[:a]+"const AUDIO_URLS=%s;/*PERPART*//*REMOTEAUDIO*/"%json.dumps(urls)+s[b:]
    a=s.index('function loadAudio(a,part){');b=s.index('function typeOf')
    s=s[:a]+"""function loadAudio(a,part){
  let tries=0;const st=document.getElementById('audioStatus');
  a.onerror=()=>{if(tries++<2){setTimeout(()=>{a.src=AUDIO_URLS[part-1];a.load()},800)}else{st.textContent='Audio could not load. Check your internet and try again.'}};
  a.src=AUDIO_URLS[part-1];a.load();
}
"""+s[b:]
    open('www/listening/test-%d.html'%N,'w',encoding='utf-8').write(s)
    summary.append((N,title,os.path.basename(f),len(blanks),len(mcq),len(drops),len(groups),probs))
for r in summary: print(r[0],r[1],r[2],'blank',r[3],'mcq',r[4],'match',r[5],'multi',r[6],'PROBS' if r[7] else 'ok',r[7])
