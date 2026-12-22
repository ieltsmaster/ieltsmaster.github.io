#!/usr/bin/env python3
"""Idempotent: all 4 parts — bigger, darker text; true dark bold; uniform square-ish number badge (Reading look).
listening/ + mock/listening/"""
import glob
MARK='<!--BOLDFIX-->'
BLOCK=MARK+'''<style>
.instructions{font-size:18px!important;line-height:1.55!important;color:#111!important;font-weight:500}
.instructions strong,.instructions b,.note-line strong,.note-line b,.mcq-q strong,.mcq-q b,.ftable strong,.ftable b,.match-label strong,.match-label b,.multi-block strong,.notes-card strong,.notes-card b,.section-title strong{font-weight:800!important;color:#000!important;-webkit-text-stroke:.25px #000;text-shadow:none!important;opacity:1!important}
.notes-card .heading,.notes-card .subheading,.subheading{color:#000!important;font-weight:800!important}
.mcq-q{font-size:18px!important;line-height:1.5!important;color:#111!important;font-weight:600!important;align-items:flex-start}
.mcq-option,.mcq-option .text,.multi-option,.multi-option .text{font-size:17.5px!important;color:#111!important}
.match-label,.ftable td,.ftable th{font-size:17.5px!important;color:#111!important}
.ftable th{font-weight:800!important;color:#000!important}
.note-line,.lgrid td.rl{color:#111!important}
.q-box{min-width:2.1em!important;height:1.85em!important;font-size:16px!important;border-radius:7px!important;padding:0 .4em!important;flex-shrink:0;line-height:1!important;font-weight:800!important;margin-top:0!important}
.mcq-q .q-box,.match-label .q-box,.lgrid .q-box,.ftable .q-box{margin-right:.4em!important}
.mcq-q .q-box{margin-top:.12em!important}
.lgrid .q-box,.match-label .q-box,.ftable .q-box{font-size:14px!important;min-width:1.9em!important;height:1.6em!important}
@media(min-width:900px){.instructions{font-size:clamp(20px,1.4vw,28px)!important}.mcq-q{font-size:clamp(20px,1.4vw,28px)!important}.mcq-option,.mcq-option .text,.multi-option,.multi-option .text,.match-label,.ftable td,.ftable th{font-size:clamp(19px,1.35vw,27px)!important}.q-box{font-size:clamp(17px,1.2vw,24px)!important}}
</style>'''
n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if '.blank' not in s: continue
    if MARK in s:
        a=s.index(MARK);b=s.index('</style>',a)+8;s=s[:a]+s[b:]
    i=s.rfind('</body>')
    if i<0: continue
    open(f,'w',encoding='utf-8').write(s[:i]+BLOCK+s[i:]);n+=1
print('patched',n)
