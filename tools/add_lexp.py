import re,json,sys
SRC=sys.argv[1]
MAP={1:455,2:401,3:456,4:402,5:457,6:403,7:458,8:459,9:460,10:461}
bn=str.maketrans('০১২৩৪৫৬৭৮৯','0123456789')
txt=open(SRC,encoding='utf-8').read()
parts=re.split(r'^IELTS Vol 1 Academic Listening Test (\d+) — .*$',txt,flags=re.M)
for k in range(1,len(parts),2):
    t=int(parts[k]);body=parts[k+1];n=MAP[t]
    ex={};cur=None
    for ln in body.splitlines():
        m=re.match(r'^([০-৯]+)(?:[–-]([০-৯]+))?\.?\s*(.*)$',ln)
        if m:
            a=int(m.group(1).translate(bn));b=int(m.group(2).translate(bn)) if m.group(2) else a
            cur=[a]+list(range(a+1,b+1));cur=cur if len(cur)>1 else a
            d={'a':m.group(3).strip()}
            if isinstance(cur,list):
                for q in cur: ex[q]=d  # shared dict for a range
            else: ex[cur]=d
            cur=a;continue
        m=re.match(r'^•\s*(প্রশ্নে কী বলেছে|অডিওর ব্যাখ্যা|Paraphrase|টিপ):\s*(.*)$',ln)
        if m and cur:
            ex[cur][{'প্রশ্নে কী বলেছে':'q','অডিওর ব্যাখ্যা':'e','Paraphrase':'p','টিপ':'t'}[m.group(1)]]=m.group(2).strip()
    fp='www/listening/test-%d.html'%n
    s=open(fp,encoding='utf-8').read()
    keys=dict((int(a),b) for a,b in re.findall(r'^\s*(\d+):\["([^"]*)"',s[s.find('const ANSWERS'):s.find('const TRANSCRIPTS')],re.M))
    bad=[q for q in range(1,41) if q in ex and keys.get(q) and keys[q].lower().replace(':','.') not in ex[q]['a'].lower().replace(':','.')]
    print('T%d -> %d: %d expl, mismatches %s'%(t,n,len(ex),bad))
    s=re.sub(r'<script>/\*LEXP\*/.*?</script>','',s,flags=re.S)
    inj='<script>/*LEXP*/window.LEXP='+json.dumps(ex,ensure_ascii=False)+';</script>'
    s=s.replace('<!--NOPLAY-->','').replace('</body>',inj+'</body>',1) if 'LEXP' not in s else s
    open(fp,'w',encoding='utf-8').write(s)
