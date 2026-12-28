#!/usr/bin/env python3
"""Apply agent-written /tmp/wl/out-N.json (ex + evidence) into www/reading/test-NN.html"""
import sys,json,re,glob
sys.path.insert(0,'tools')
import apply_explanations as A
for n in sys.argv[1:]:
    o=json.load(open('/tmp/wl/out-%s.json'%n));p=glob.glob('www/reading/test-%02d.html'%int(n))[0]
    t,i,end,data,kw=A.load(p);T=data[0]
    P=[re.sub(r'^\d+\.\s*','',x) for x in T['passage']]
    for q in T['questions']:
        k=str(q['number']);e=o['evidence'].get(k)
        if e:
            assert any(e in x for x in P),(n,k)
            q['evidence']=e
        elif q.get('ngNote'): q['evidence']=None
    new=json.dumps(data,**kw);t=t[:i]+new+t[i+end:]
    blk='window.EXPLAIN_DATA='+json.dumps(o['ex'],ensure_ascii=False)+';'
    if 'window.EXPLAIN_DATA=' in t:
        j=t.index('window.EXPLAIN_DATA=');dec=json.JSONDecoder();_,e2=dec.raw_decode(t[j+len('window.EXPLAIN_DATA='):]);k=j+len('window.EXPLAIN_DATA=')+e2
        if t[k]==';':k+=1
        t=t[:j]+blk+t[k:]
    else:
        m=re.search(r'<script src="theme\.js[^"]*"></script>',t);t=t[:m.start()]+'<script>'+blk+'</script>\n'+t[m.start():]
    open(p,'w',encoding='utf-8').write(t);print('applied',n)
