#!/usr/bin/env python3
"""Build mock-only full reading tests (full-test-12..16) from three single tests each.
usage: python3 tools/build_mock_reading.py   (run from repo root)"""
import json,re,os
R='www/reading/'
PLAN={12:(89,90,63),13:(58,87,76),14:(83,77,60),15:(85,69,67),16:(91,52,81),17:(127,184,79),18:(129,185,6),19:(130,2,8),20:(131,5,14),21:(135,19,15),22:(138,21,16),23:(139,25,18),24:(140,27,41),25:(141,29,50),26:(142,31,62),27:(143,36,66),28:(144,47,78)}
def load(f):
    s=open(R+f,encoding='utf-8').read();i=s.index('const TESTS = ')+14;j=s.index('let current',i)
    return json.loads(s[i:j].strip().rstrip(';')),s,i,j
tpl,ts,ti,tj=load('full-test-11.html')
# partView must carry per-part bold phrases
PV="passageIntroItalic:!!p.intro,"
assert PV in ts
ts=ts.replace(PV,PV+"passageBold:p.passageBold||f.passageBold,",1)
# explanation data of the template does not apply
a=ts.index('window.EXPLAIN_DATA = {');b=a+len('window.EXPLAIN_DATA = ')
depth=0;k=b
while True:
    c=ts[k]
    if c=='{':depth+=1
    elif c=='}':
        depth-=1
        if depth==0:break
    k+=1
ts=ts[:b]+'{}'+ts[k+1:]
for N,(p1,p2,p3) in PLAN.items():
    parts=[];qs=[];gs=[];flat=[];titles=[]
    for idx,(n,lo,hi) in enumerate(((p1,1,13),(p2,14,26),(p3,27,40))):
        T,_,_,_=load('test-%02d.html'%n);t=T[0]
        nums=[q['number'] for q in t['questions']]
        assert min(nums)==lo and max(nums)==hi and len(nums)==hi-lo+1,(n,min(nums),max(nums))
        parts.append({'title':'Part %d – %s'%(idx+1,t['title']),'intro':'','start':lo,'end':hi,'passage':t['passage'],'passageBold':t.get('passageBold',[])})
        qs+=t['questions'];gs+=t['groups'];flat+=t['passage'];titles.append(t['title'])
    mn=N-1
    full={'id':'mock-%d-reading'%mn,'source':'IELTS REP','title':'Full Reading Mock Test %d – %s'%(mn,' / '.join(titles)),'durationMinutes':60,'passage':flat,'parts':parts,'groups':gs,'questions':qs}
    assert [q['number'] for q in qs]==list(range(1,41))
    out=ts[:ti]+json.dumps([full],indent=2,ensure_ascii=False)+';\n'+ts[tj:]
    out=out.replace('october-2026-test-1',full['id']).replace('Full Test — October 2026 Test 1','Mock Test %d Reading'%mn)
    open(R+'full-test-%02d.html'%N,'w',encoding='utf-8').write(out)
    print(N,full['title'])
