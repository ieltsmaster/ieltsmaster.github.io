#!/usr/bin/env python3
"""Idempotent: makes Listening answer boxes short & fixed-width, keeps text after a blank on the same line.
Applies to www/listening/test-*.html and www/mock/listening/test-*.html"""
import glob
MARK='/*BLANKFIX*/'
CSS=MARK+'.note-line{display:block!important;line-height:2}.note-line .q-box{display:inline-flex;vertical-align:middle;margin:0 3px 0 0}.blank,.ftable .blank,.note-line .blank{width:76px!important;min-width:76px!important;max-width:76px!important;box-sizing:border-box;vertical-align:middle;padding:5px 7px;margin:0 2px}'
n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if MARK in s or '</style>' not in s: continue
    s=s.replace('</style>',CSS+'</style>',1);open(f,'w',encoding='utf-8').write(s);n+=1
print('patched',n)
