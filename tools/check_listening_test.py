#!/usr/bin/env python3
"""usage: python3 tools/check_listening_test.py N   (server: cd www && python3 -m http.server 8765)
Opens www/listening/test-NN.html, answers every question using the page's own ANSWERS key through the real UI
(typing, MCQ, multi-select, drag-match, letter buttons), submits, expects 40/40 and no page errors."""
import sys
from playwright.sync_api import sync_playwright
n=sys.argv[1].zfill(2)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':430,'height':900});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('dialog',lambda d:d.accept())
    pg.goto(f'http://localhost:8765/listening/test-{n}.html');pg.wait_for_timeout(800)
    pg.evaluate("document.getElementById('stName').value='T';beginTest()");pg.wait_for_timeout(500)
    A=pg.evaluate("ANSWERS");G=pg.evaluate("GMAP")
    missing=[q for q in range(1,41) if str(q) not in A and str(G.get(str(q),'')) not in A]
    for q in range(1,41):
        k=str(q)
        if k in G: continue
        a=A.get(k)
        if a is None: continue
        a=a[0]
        if pg.query_selector(f'input.blank[data-q="{k}"]'): pg.evaluate("([k,a])=>{const e=document.querySelector('input.blank[data-q=\"'+k+'\"]');e.value=a;e.dispatchEvent(new Event('input',{bubbles:true}))}",[k,a])
        elif pg.query_selector(f'.mcq-block[data-q="{k}"]'): pg.evaluate("([k,a])=>[...document.querySelectorAll('.mcq-block[data-q=\"'+k+'\"] .mcq-option')].find(o=>o.querySelector('.letter').textContent.trim()===a).click()",[k,a])
        elif pg.query_selector(f'.letter-opts[data-q="{k}"]'): pg.evaluate("([k,a])=>document.querySelector('.letter-opts[data-q=\"'+k+'\"] .letter-btn[data-val=\"'+a+'\"]').click()",[k,a])
        elif pg.query_selector(f'.drop-zone[data-q="{k}"]'):
            pg.evaluate(f"document.querySelector('.drop-zone[data-q=\"{k}\"]').closest('.match-block').querySelectorAll('.opt-chip').forEach(c=>c.classList.remove('used'))")
            pg.evaluate(f"(()=>{{const z=document.querySelector('.drop-zone[data-q=\"{k}\"]');const c=z.closest('.match-block').querySelector('.opt-chip[data-val=\"{a}\"]');pickChip(c,'{a}');selectDrop({k})}})()")
        else: errs.append('no widget for Q'+k)
    for g,v in A.items():
        if '-' in g:
            for L in v: pg.evaluate(f"(()=>{{const o=[...document.querySelectorAll('.multi-block[data-group=\"{g}\"] .multi-option')].find(x=>x.querySelector('.text').textContent.trim()[0]==='{L}');toggleMulti(o,'{g}','{L}')}})()")
    pg.evaluate("submitTest(true)");pg.wait_for_timeout(500)
    sc=pg.inner_text('#statCorrect')
    print('wrong:',pg.evaluate("Object.entries(results.detail).filter(([k,v])=>!v.correct).map(([k,v])=>k+':'+JSON.stringify(v.user)+' vs '+JSON.stringify(v.key))"))
    print('score',sc,'missing keys',missing,'errors',errs)
    tp=pg.evaluate("Object.values(TRANSCRIPTS).map(a=>a.length)")
    if len(tp)!=4 or min(tp)<10: errs.append('TRANSCRIPT NOT SPLIT INTO 4 PARTS: %s'%tp)
    print('transcript parts',tp)
    print('PASS' if sc.startswith('40 /') and not errs and not missing else 'FAIL')
