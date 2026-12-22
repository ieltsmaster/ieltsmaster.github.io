#!/usr/bin/env python3
"""Build a standalone Listening test page from a JSON spec.
usage (repo root):  python3 tools/build_listening_spec.py tools/listening_specs/<file>.json N
Output: www/listening/test-NN.html   (audio expected at www/audio/Test N.mp3 — uploaded separately)
See docs/LISTENING-TEMPLATE.md and tools/listening_specs/_TEMPLATE.json for the spec format."""
import sys,json,os,re,subprocess,tempfile
sys.path.insert(0,os.path.dirname(__file__))
from listening_helpers import *
spec=json.load(open(sys.argv[1],encoding='utf-8'));N=int(sys.argv[2])
base=os.path.dirname(os.path.abspath(sys.argv[1]))
def ph(t):  # {{n}} or {{n:width}} -> blank input
    return re.sub(r'\{\{(\d+)(?::(\d+))?\}\}',lambda m:blank(int(m.group(1)),int(m.group(2)) if m.group(2) else None),t)
maps=[];groups=[]
def opts(d): return [(k,v) for k,v in d.items()]
def render(b,first):
    t=b['type']
    if t=='title': return title(b['text'],'' if first else ' style="margin-top:24px"')+(BADGE if first else '')
    if t=='instructions': return INS(b['html'])
    if t=='notes':
        h='<div class="notes-card markable">'
        if b.get('heading'): h+='<div class="heading">%s</div>'%b['heading']
        for l in b['lines']:
            if isinstance(l,str): h+=line(ph(l))
            elif l.get('sub'): h+=sub(ph(l['sub']))
            else: h+=line(ph(l['text']))
        return h+'</div>'
    if t=='table':
        h='<div class="notes-card markable" style="overflow-x:auto">'
        if b.get('heading'): h+='<div class="heading">%s</div>'%b['heading']
        h+='<table class="ftable"><thead><tr>'+''.join('<th>%s</th>'%c for c in b['columns'])+'</tr></thead><tbody>'
        for r in b['rows']: h+='<tr>'+''.join('<td>%s</td>'%ph(c) for c in r)+'</tr>'
        return h+'</tbody></table></div>'
    if t=='mcq': return mcq(b['q'],ph(b['text']),opts(b['options']))
    if t=='multi':
        groups.append(['%d-%d'%(b['q1'],b['q2']),b['q1'],b['q2']])  # q2-q1 may be 2 (choose THREE)
        return multi('%d-%d'%(b['q1'],b['q2']),b['q1'],b['q2'],b['text'],opts(b['options']))
    if t=='matching': return matchblock(b['id'],[tuple(r) for r in b['rows']],opts(b['options']))
    if t in('map','letters'):   # rows of letter buttons, optional image above
        h='<div class="notes-card">'
        if b.get('image'):
            h+='<div class="map-wrap"><img src="%s" alt="%s"></div>'%(imgurl(os.path.join(base,b['image'])),b.get('alt','Diagram'))
        for q,l in b['rows']:
            h+=letterrow(q,l,b['letters']);maps.append(q)
        return h+'</div>'
    if t=='html': return b['html']
    sys.exit('unknown block type '+t)
P=[]
for p in spec['parts']:
    P.append(''.join(render(b,i==0) for i,b in enumerate(p)))
assert len(P)==4,'need 4 parts'
tr=os.path.join(base,spec['transcript']);raw=open(tr,encoding='utf-8').read()
cfg={'title':spec['title'],'panels':P,'answers':spec['answers'],'groups':groups,'maps':maps,
     'trstart':'Part 1 –','evwords':spec.get('evidence',{})}
# raw transcript must start at first "Part 1 –" line
if 'Part 1 –' not in raw: sys.exit('transcript must contain a "Part 1 – ..." line')
with tempfile.NamedTemporaryFile('w',suffix='.json',delete=False,encoding='utf-8') as f: json.dump(cfg,f,ensure_ascii=False)
env=dict(os.environ,STANDALONE='1')
r=subprocess.run([sys.executable,'tools/make_listening_n.py',str(N),f.name,'-',tr],env=env)
sys.exit(r.returncode)
