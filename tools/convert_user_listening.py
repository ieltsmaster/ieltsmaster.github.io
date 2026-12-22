#!/usr/bin/env python3
"""Convert a user-made listening HTML (other engine) into a spec JSON + transcript for build_listening_spec.py.
usage: convert_user_listening.py <user.html> <N> <title e.g. 'September 2026 Test 6'>"""
import sys,re,json,subprocess,os
from bs4 import BeautifulSoup
src,N,title=sys.argv[1],int(sys.argv[2]),sys.argv[3]
raw=open(src,encoding='utf-8').read();soup=BeautifulSoup(raw,'html.parser')
D='tools/listening_specs/'
def js(name):
    i=raw.index('const '+name);j=raw.index('{',i)
    # find matching brace
    d=0
    for k in range(j,len(raw)):
        if raw[k]=='{':d+=1
        elif raw[k]=='}':
            d-=1
            if d==0:break
    code='const x='+raw[j:k+1]+';console.log(JSON.stringify(x))'
    return json.loads(subprocess.run(['node','-e',code],capture_output=True,text=True,check=True).stdout)
ANS=js('ANSWERS');TR=js('TRANSCRIPTS')
def inner(e): return e.decode_contents().strip()
def blankify(e):
    for inp in e.select('input.blank'):
        q=inp['data-q'];prev=inp.find_previous_sibling('span',class_='q-box')
        if prev and prev.get_text().strip()==q: prev.decompose()
        inp.replace_with('{{%s}}'%q)
    for qb in e.select('span.q-box'):   # q-box stays only with blanks
        qb.decompose()
parts=[];mid=0;placeholders=[]
for p in soup.select('.part-panel'):
    blocks=[];ch=[c for c in p.find_all(recursive=False)];i=0;first=True
    while i<len(ch):
        c=ch[i];cl=c.get('class',[]);i+=1
        if 'section-title' in cl: blocks.append({'type':'title','text':c.get_text().strip()})
        elif 'section-meta' in cl: continue
        elif 'instructions' in cl: blocks.append({'type':'instructions','html':inner(c)})
        elif 'notes-card' in cl:
            mw=c.select_one('.map-wrap')
            if mw:
                img=mw.select_one('img');fn=os.path.basename(img['src']);rows=[];letters=''
                if i<len(ch) and ch[i].name=='table' and 'grid-table' in ch[i].get('class',[]):
                    t=ch[i];i+=1
                    letters=''.join(th.get_text().strip() for th in t.select('thead th') if th.get_text().strip())
                    for tr in t.select('tbody tr'):
                        rn=tr.select_one('.row-num') or tr.select_one('.q-box');q=int(tr.get('data-q') or rn.get_text());rn.decompose()
                        rows.append([q,tr.select_one('.row-label').get_text().strip()])
                local='test-%d-%s'%(N,fn)
                if not os.path.exists(D+local): placeholders.append((local,fn))
                b={'type':'map','image':local,'alt':img.get('alt','Diagram'),'letters':letters,'rows':rows}
                blocks.append(b);continue
            lines=[]
            heading=c.select_one('.heading');hd=inner(heading) if heading else None
            for e in c.find_all(recursive=False):
                if 'heading' in e.get('class',[]): continue
                blankify(e)
                if 'subheading' in e.get('class',[]): lines.append({'sub':inner(e)})
                elif 'note-line' in e.get('class',[]): lines.append(inner(e))
                else: lines.append({'text':str(e)})
            b={'type':'notes','lines':lines}
            if hd: b['heading']=hd
            blocks.append(b)
        elif 'mcq-block' in cl:
            q=int(c['data-q']);t=c.select_one('.mcq-q');qb=t.select_one('.q-box')
            if qb: qb.decompose()
            blocks.append({'type':'mcq','q':q,'text':inner(t),'options':{o.select_one('.letter').get_text().strip():inner(o.select_one('.text')) for o in c.select('.mcq-option')}})
        elif 'options-pool' in cl:
            opts={}
            for ch_ in c.select('.opt-chip'):
                m=re.match(r'^([A-Z])\.\s*(.*)$',ch_.get_text().strip(),re.S);opts[m.group(1)]=m.group(2)
            area=ch[i];i+=1;assert 'match-area' in area.get('class',[])
            rows=[]
            for r in area.select('.match-row'):
                qb=r.select_one('.q-box');q=int(qb.get_text());qb.decompose();rows.append([q,r.select_one('.match-label').decode_contents().strip()])
            mid+=1;blocks.append({'type':'matching','id':'m%d'%mid,'rows':rows,'options':opts})
        elif 'multi-block' in cl:
            a,b_=[int(x) for x in c['data-group'].split('-')]
            txt=''
            if blocks and blocks[-1]['type']=='instructions': txt=blocks.pop()['html']
            blocks.append({'type':'multi','q1':a,'q2':b_,'text':txt,'options':{o.select_one('.text').get_text().split('. ',1)[0].strip():o.select_one('.text').get_text().split('. ',1)[1].strip() for o in c.select('.multi-option')}})
        else: print('UNHANDLED',p['id'],c.name,cl,str(c)[:120])
    parts.append(blocks)
assert len(parts)==4
# answers
answers={str(k):v for k,v in ANS.items()}
# transcript
out=[]
for k in sorted(TR,key=int):
    t=TR[k].strip();t=re.sub(r'^PART\s*\d+\s*','',t,flags=re.I)
    out.append('Part %s – Section %s\n%s\n'%(k,k,t))
open(D+'test-%d-transcript.txt'%N,'w',encoding='utf-8').write('\n'.join(out))
# auto evidence for word answers
ev={};norm=lambda s:re.sub(r'\s+',' ',s.lower())
def partof(q): return 1 if q<=10 else 2 if q<=20 else 3 if q<=30 else 4
for q,a in answers.items():
    if '-' in q: continue
    q=int(q)
    if not isinstance(a,list) or re.fullmatch(r'[A-H]',a[0] or ''): continue
    txt=norm(TR.get(str(partof(q)),''))
    for v in sorted(a,key=len,reverse=True):
        if len(v)>=3 and re.search(r'\b'+re.escape(v.lower())+r'\b',txt):
            ev[str(q)]=[r'\b'+re.escape(v)+r'\b',v];break
spec={'title':title,'transcript':'test-%d-transcript.txt'%N,'parts':parts,'answers':answers,'evidence':ev}
json.dump(spec,open(D+'test-%d.json'%N,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('spec ok; placeholders',placeholders,'unanswered',[q for q in range(1,41) if str(q) not in answers])
if placeholders:
    from PIL import Image,ImageDraw
    for local,fn in placeholders:
        im=Image.new('RGB',(900,520),'#f1f5f9');d=ImageDraw.Draw(im);d.rectangle([8,8,891,511],outline='#94a3b8',width=3)
        d.text((40,240),'Image coming soon: %s'%fn,fill='#334155');im.save(D+local)
