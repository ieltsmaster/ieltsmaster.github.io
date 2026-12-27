#!/usr/bin/env python3
"""Apply Bengali explanations from IELTS_Explanations_by_Passage docx files to reading tests.
usage: apply_explanations.py DOC_NO [DOC_NO ...]   (writes www/reading/test-N.html, prints a report)
Takes per question: Ans, প্রশ্ন, ব্যাখ্যা, Tip (verbatim). Ignores Keyword/Location.
Evidence: sentence(s) of the passage containing the English quotes “…” of the explanation."""
import re,sys,os,json,glob,docx
EX='/tmp/ex'
MANUAL={1:16,44:7,54:114,61:117,97:119,101:33}
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower().replace('’',"'").replace("'",''))
def site_index():
    idx={}
    for f in glob.glob('www/reading/test-*.html'):
        t=open(f,encoding='utf-8').read()
        m=re.search(r'<title>IELTS REP Test \d+: ([^<]*)',t)
        n=int(re.search(r'test-(\d+)',f).group(1))
        if m: idx.setdefault(norm(m.group(1)),[]).append(n)
    return idx
def docfile(no):
    for f in os.listdir(EX):
        if f.startswith('%03d - '%no): return f
LAB=re.compile(r'^(প্রশ্ন|অর্থ|ব্যাখ্যা|Analysis|IELTS Tip|Smart Tip|Tip|Keywords?|Location|Evidence|Vocabulary|Reason|Explanation|Question Meaning|Question|Matching Line|Matching line|Answer|কেন\s*[A-Za-z0-9]+\s*\?|Ans)\s*[.:]\s*(.*)$',re.S)
KEY={'প্রশ্ন':'question','অর্থ':'question','ব্যাখ্যা':'explanation','Analysis':'explanation','IELTS Tip':'tip','Tip':'tip','Smart Tip':'tip','Explanation':'explanation','Reason':'reason','Question Meaning':'question','Question':'question','Answer':'ans','Evidence':'evidence_doc','Matching Line':'evidence_doc','Matching line':'evidence_doc','Ans':'ans','Keyword':'kw','Keywords':'kw','Location':'loc'}
def parse(path):
    d=docx.Document(path);qs={};cur=None;sec=''
    for p in d.paragraphs:
        x=p.text.strip()
        if not x: continue
        if p.style.name.startswith('Heading 2'): sec=x;continue
        if p.style.name.startswith('Heading 1'): continue
        m=LAB.match(x)
        if m and cur is not None:
            k=KEY.get(m.group(1)) or ('explanation' if m.group(1).startswith('কেন') else None)
            if k=='question' and 'question' in cur and 'explanation' not in cur and m.group(1)=='প্রশ্ন': k='explanation'
            if k=='explanation' and k in cur: cur[k]+='\n'+m.group(2).strip()
            elif k and (k not in cur or k=='ans'): cur[k]=m.group(2).strip()
            elif k and k=='question' and 'question' in cur: pass
            continue
        mh=re.match(r'^Question\s+(\d+)\s*$',x)
        if mh and int(mh.group(1)) not in qs:
            cur={'n':int(mh.group(1)),'ans':'','sec':sec,'stmt':'','hdr':1};qs[cur['n']]=cur;continue
        if cur is not None and cur.get('hdr') and 'question' not in cur and not LAB.match(x) and not x.startswith(('"','“')):
            cur['question']=x;continue
        m=re.match(r'^(?:Question\s+|প্রশ্ন\s+)?(\d+)\s*[.:।]\s*(.*)$',x) or re.match(r'^(?:Question\s+)(\d+)\s+(প্রশ্নটি.*)$',x)
        if m and int(m.group(1)) in qs: continue
        if m:
            st=re.sub(r'^Statement\s*:\s*','',m.group(2));cur={'n':int(m.group(1)),'ans':'','sec':sec,'stmt':st};qs[cur['n']]=cur
            m2=re.search(r'Ans\s*[.:]\s*(.*)$',m.group(2))
            if m2: cur['ans']=m2.group(1).strip()
            continue
        if cur is not None and cur.get('stmt','').startswith('প্রশ্নটি') and 'question' not in cur and not x.startswith(('"','“')):
            cur['question']=x
            continue
        if cur is not None and x[:1] in ('"','“') and not LAB.match(x):
            cur.setdefault('evq',[]).append(x.strip('"“” '))
    for c in qs.values():
        if c.get('stmt','').startswith('প্রশ্নটি') and c.get('question') is None and c.get('_q'): c['question']=c['_q']
        if not c.get('explanation') and c.get('question'):
            c['explanation']=c['question'];c['question']=c.get('stmt','')
        if not c.get('question') and c.get('stmt'): c['question']=c['stmt']
    return qs
def quotes(s):
    out=[]
    for m in re.finditer(r'[“"]([^”"]{6,}?)[”"]',s): out.append(m.group(1).strip())
    return out
def nz(s): return re.sub(r'\s+',' ',s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('—','-').replace('–','-')).strip()
def sentences(par):
    return re.split(r'(?<=[.!?])\s+(?=[A-Z“"‘\'(\[])',par)
def find_evidence(passage,qtxt):
    res=[]
    for qt in qtxt:
        parts=[p.strip() for p in re.split(r'\.\.\.|…|\[\.\.\.\]',qt) if len(p.strip())>=6]
        for part in parts:
            pn=nz(part).rstrip('.,;').lower()
            for par in passage:
                if pn in nz(par).lower():
                    for s in sentences(par):
                        if pn in nz(s).lower():
                            if s not in res: res.append(s)
                            break
                    break
    return res

STOP=set("the a an of to in on at for and or is are was were be been by with as that this it its from their his her they he she we you i not no do does did has have had which who whom what when where why how than then so but if into out up down over under about more most very can could would should may might will shall one two also only just such other any all some each both either neither".split())
def toks(x): return {w[:5] for w in re.findall(r"[a-z]{3,}",x.lower()) if w not in STOP}
def para_sel(passage,loc):
    if not loc: return list(range(len(passage)))
    loc=re.sub(r',?\s*Lines?\s*[\d–\-, ]+','',loc.replace('অনুচ্ছেদ','Paragraph'))
    m=re.search(r'(\d+)\s*[–-]\s*(\d+)',loc)
    if m:
        a,b=int(m.group(1)),int(m.group(2));return [i for i in range(a-1,b) if i<len(passage)]
    ls=re.findall(r'\b([A-I])\b',re.sub(r'Paragraphs?','',loc))
    out=[]
    for L in ls:
        for i,par in enumerate(passage):
            if re.match(r'^%s[.\s]'%L,par.strip()): out.append(i)
    if out: return out
    ns=re.findall(r'\d+',loc)
    out=[int(n)-1 for n in ns if 0<int(n)<=len(passage)]
    return out or list(range(len(passage)))
def kw_evidence(passage,kw,loc):
    if not kw: return []
    items=[]
    for it in re.split(r'[;,]',kw):
        side=re.split(r'→|↔|=|->',it)[-1]
        items.append(side)
    want=toks(' '.join(items))
    if not want: return []
    def pick(idxs,strict):
        best=None
        for pi in idxs:
            for st in sentences(passage[pi]):
                sc=len(want&toks(st))
                if sc and (best is None or sc>best[0]): best=(sc,st)
        if not best: return []
        need=max(2,-(-len(want)//2)) if strict else min(2,len(want))
        if best[0]>=need and (strict or best[0]>=max(1,len(want)//3)): return [best[1]]
        return []
    r=pick(para_sel(passage,loc),False)
    return r or pick(range(len(passage)),True)
def load(path):
    t=open(path,encoding='utf-8').read()
    i=t.index('\nconst TESTS = ')+len('\nconst TESTS = ')
    dec=json.JSONDecoder();data,end=dec.raw_decode(t[i:])
    seg=t[i:i+end]
    for kw in (dict(ensure_ascii=False,indent=2),dict(ensure_ascii=False),dict(ensure_ascii=False,separators=(',',':'))):
        if json.dumps(data,**kw)==seg: return t,i,end,data,kw
    return t,i,end,data,dict(ensure_ascii=False)
def gen_tip(ans,sec):
    a=head(ans)
    if a in('NG','NOTGIVEN'): return 'NOT GIVEN-এ statement-এর তথ্য passage-এ একেবারেই থাকে না। বিষয়টি passage-এ আছে বলেই TRUE/YES বা FALSE/NO ধরে নেবেন না; statement-এর প্রতিটি অংশ আলাদা করে মিলিয়ে দেখুন।'
    if a in('TRUE','YES'): return 'Statement-এর অর্থ passage-এর সঙ্গে মিললে TRUE/YES হয়। শব্দ হুবহু না মিললেও চলবে, তাই synonym ও paraphrase খুঁজুন।'
    if a in('FALSE','NO'): return 'Passage-এর তথ্য statement-এর উল্টো বললে FALSE/NO হয়। বিপরীত শব্দ, সংখ্যা বা negative শব্দের দিকে খেয়াল রাখুন।'
    sl=sec.lower()
    if 'heading' in sl: return 'Paragraph-এর মূল ভাবনা খুঁজুন, শুধু একটি বা দুটি শব্দ মিলিয়ে heading বেছে নেবেন না।'
    if 'multiple' in sl: return 'প্রতিটি option passage-এর সঙ্গে মিলিয়ে দেখুন। যে option-এর অর্থ passage-এ সরাসরি আছে সেটিই সঠিক।'
    return 'প্রশ্নের key শব্দ ধরে passage-এ সংশ্লিষ্ট অংশ খুঁজুন এবং paraphrase-এর দিকে খেয়াল রাখুন।'
def head(ans):
    a=re.sub(r'^[\s:]+','',ans or '').upper().replace('NOT GIVEN','NG')
    return re.split(r'[\s.—–,)]+',a)[0] if a else ''
def apply(no,write=True):
    f=docfile(no);name=re.match(r'\d+ - (.*)\.docx',f).group(1)
    tn=MANUAL.get(no) or (site_index().get(norm(name)) or [None])[0]
    rep={'doc':no,'name':name,'test':tn,'issues':[]}
    if not tn: rep['issues'].append('NO TEST MATCH');return rep
    qs=parse(os.path.join(EX,f))
    p=glob.glob('www/reading/test-%02d.html'%tn)[0]
    t,i,end,data,kw=load(p);T=data[0];passage=T['passage']
    ex={};tq={q['number']:q for q in T['questions']}
    missing=[n for n in tq if n not in qs];extra=[n for n in qs if n not in tq]
    if missing: rep['issues'].append('questions without explanation: %s'%missing)
    if extra: rep['issues'].append('docx questions not in test: %s'%extra)
    ev_changed=ev_kept=0
    for n,q in sorted(qs.items()):
        tq_=tq.get(n)
        if not tq_: continue
        e=q.get('explanation','');tip=q.get('tip','');qq=q.get('question','')
        if not e: rep['issues'].append('Q%d no explanation text'%n)
        if not tip: tip=gen_tip(q['ans'],q.get('sec',''));rep['gen_tips']=rep.get('gen_tips',0)+1
        if not qq: qq=re.sub(r'^\d+\.\s*','',tq_.get('text',''))
        ex[str(n)]={'ans':re.sub(r'^\d+\.\s*','',q['ans']) or str(tq_.get('answer','')).strip(),'question':qq,'explanation':e,'tip':tip}
        # answer-key check
        ka=str(tq_.get('answer','')).strip()
        mm=re.match(r'^\d*\.?\s*[A-Z]\s*\((.*)\)\s*$',q['ans'])
        if mm and nz(mm.group(1)).lower()==nz(ka).lower(): q=dict(q);q['ans_cmp_ok']=1
        if q['ans'] and not q.get('ans_cmp_ok') and head(ka)!=head(q['ans']) and not (len(head(q['ans']))>1 and nz(ka).lower()==nz(q['ans']).lower()):
            rep['issues'].append('Q%d ANSWER DIFFERS: site=%r docx=%r'%(n,ka,q['ans']))
        # evidence
        isng=head(q['ans']) in ('NG','NOTGIVEN') or tq_.get('ngNote')
        if isng: continue
        evs=find_evidence(passage,q.get('evq',[])) or find_evidence(passage,quotes(q.get('evidence_doc','')) or ([q['evidence_doc'].strip('"“” ')] if q.get('evidence_doc') else []))
        if not evs: evs=find_evidence(passage,quotes(e))
        if not evs: evs=kw_evidence(passage,q.get('kw',''),q.get('loc',''))
        if evs:
            tq_['evidence']=evs if len(evs)>1 else evs[0];ev_changed+=1
        else:
            ev_kept+=1;rep['issues'].append('Q%d evidence kept (could not locate)'%n)
    rep['evidence_set']=ev_changed;rep['issues'].append('generated tips: %d'%rep.get('gen_tips',0)) if rep.get('gen_tips') else None;rep['evidence_kept']=ev_kept;rep['n']=len(ex)
    if write:
        new=json.dumps(data,**kw)
        t=t[:i]+new+t[i+end:]
        blk='window.EXPLAIN_DATA='+json.dumps(ex,ensure_ascii=False)+';'
        if 'window.EXPLAIN_DATA=' in t:
            j=t.index('window.EXPLAIN_DATA=');dec=json.JSONDecoder();_,e2=dec.raw_decode(t[j+len('window.EXPLAIN_DATA='):])
            k=j+len('window.EXPLAIN_DATA=')+e2
            if t[k]==';':k+=1
            t=t[:j]+blk+t[k:]
        else:
            m=re.search(r'<script src="theme\.js[^"]*"></script>',t)
            t=t[:m.start()]+'<script>'+blk+'</script>\n'+t[m.start():]
        open(p,'w',encoding='utf-8').write(t)
    return rep
if __name__=='__main__':
    nos=[int(x) for x in sys.argv[1:] if x.isdigit()];dry='--dry' in sys.argv
    for no in nos:
        r=apply(no,write=not dry)
        print('DOC %03d %s -> test %s | q:%s evidence set:%s kept:%s'%(r['doc'],r['name'],r['test'],r.get('n'),r.get('evidence_set'),r.get('evidence_kept')))
        for x in r['issues']: print('   -',x)
