#!/usr/bin/env python3
"""usage: pdf_text.py file.pdf  -> prints text with Bijoy (SutonnyMJ) words converted to Unicode Bengali."""
import sys,pdfplumber
sys.path.insert(0,__import__('os').path.dirname(__file__))
from bijoy import conv
with pdfplumber.open(sys.argv[1]) as p:
    for n,pg in enumerate(p.pages):
        ws=pg.extract_words(extra_attrs=['fontname'],keep_blank_chars=False,use_text_flow=False,x_tolerance=1.5)
        lines=[]
        for w in sorted(ws,key=lambda w:(round(w['bottom']/4),w['x0'])):
            if lines and abs(lines[-1][0]-w['bottom'])<4:lines[-1][1].append(w)
            else:lines.append([w['bottom'],[w]])
        print('=====PAGE',n+1)
        for _,L in lines:
            print(' '.join(conv(w['text']) if 'Sutonny' in w['fontname'] else w['text'] for w in L))
