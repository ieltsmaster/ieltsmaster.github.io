#!/usr/bin/env python3
"""Idempotent: makes Listening answer boxes short & fixed-width, keeps text after a blank on the same line.
Applies to www/listening/test-*.html and www/mock/listening/test-*.html"""
import glob
MARK='/*BLANKFIX*/'
CSS=MARK+'.note-line{display:block!important;font-size:18px;line-height:2.25!important}.q-box{display:inline-flex!important;align-items:center;justify-content:center;background:#fff!important;color:#111!important;border:1.8px solid #111!important;border-radius:8px;min-width:1.75em;height:1.55em;padding:0 .35em;font-size:.82em!important;font-weight:800;line-height:1;margin:0 .35em 0 0;vertical-align:middle;box-sizing:border-box}.note-line .q-box::after,.ftable .q-box::after,.mcq-q .q-box::after,.lgrid .q-box::after,.match-label .q-box::after{content:"."}.blank,.ftable .blank,.note-line .blank{width:7.5em!important;min-width:7.5em!important;max-width:7.5em!important;height:1.9em!important;font-size:1em!important;font-weight:700;box-sizing:border-box;vertical-align:middle;padding:2px 8px;margin:0 .2em;border:1.5px solid #98a2b3;border-radius:5px;background:#fff;overflow:hidden;white-space:nowrap}'

n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if '</style>' not in s: continue
    if MARK in s:
        i=s.index(MARK);s=s[:i]+s[s.index('</style>',i):]
    s=s.replace('</style>',CSS+'</style>',1);open(f,'w',encoding='utf-8').write(s);n+=1
print('patched',n)
