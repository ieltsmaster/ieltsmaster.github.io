#!/usr/bin/env python3
"""Idempotent: on desktop/laptop (>=900px) Listening pages use the full screen width with larger text & controls.
Applies to www/listening/test-*.html and www/mock/listening/test-*.html"""
import glob
MARK='<!--DESKTOPFIX-->'
CSS=MARK+'''<style>
@media(min-width:900px){
 body{font-size:18px}
 .topbar{height:60px;padding:8px 28px}.exit-btn{font-size:16px;padding:9px 18px}.clear-top-btn{font-size:15px;padding:9px 16px}.timer{font-size:19px}
 .audio-bar{top:60px;padding:12px 28px}.audio-bar *{font-size:inherit}.part-label{font-size:18px}
 .main{max-width:1500px;padding:28px 4vw 150px}
 .section-title{font-size:26px;margin-bottom:10px}.practice-badge{font-size:14px;padding:5px 12px}
 .instructions{font-size:19px;line-height:1.6}
 .notes-card{padding:26px 30px}.notes-card .heading{font-size:23px}.notes-card .subheading,.subheading{font-size:19px!important}
 .note-line{font-size:19px!important;line-height:2.3!important}
 .q-box{min-width:32px;height:28px;font-size:16px}
 .blank,.ftable .blank,.note-line .blank{width:130px!important;min-width:130px!important;max-width:130px!important;font-size:18px;padding:7px 10px}
 .mcq-q{font-size:20px}.mcq-option{font-size:19px;padding:14px 16px;margin:6px 0}.mcq-option .letter{width:34px;height:34px;font-size:16px}
 .multi-option,.multi-block .mcq-q{font-size:19px}
 .match-label{font-size:19px}.drop-zone{font-size:17px;min-height:48px;padding:12px 16px}.opt-chip{font-size:18px;padding:13px 16px}.options-pool .hint{font-size:15px}
 .ftable{font-size:18px}.ftable th{font-size:17px}.ftable th,.ftable td{padding:12px 14px}
 .lgrid{font-size:19px}.lgrid th{font-size:18px;padding:12px 4px}.lgrid td.rl{font-size:19px;padding:12px 14px}.lgrid .rcc{width:30px;height:30px}
 .map-wrap img{max-width:900px;display:block;margin:0 auto}
 .map-q-row .label{font-size:19px}.letter-btn{width:46px;height:46px;font-size:18px}
 .bottom-bar{padding:12px 24px 14px}.bottom-inner{max-width:1500px}
 .q-num-btn{width:44px;height:44px;font-size:16px;border-radius:8px}.submit-btn{font-size:18px;padding:12px 28px}
 .split-top{font-size:17px;padding:16px 28px}.split-bottom{padding:18px 28px 140px}
 .results-page{max-width:1200px;font-size:18px}
 #stOv .w{max-width:820px}#stOv h1{font-size:32px}#stOv .sub,#stOv .note{font-size:17px}#stOv input.nm{font-size:19px;padding:14px 16px}#stOv .mode{font-size:17px}#stOv .go{font-size:20px;padding:16px}
}
</style>'''
n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if MARK in s:
        a=s.index(MARK);b=s.index('</style>',a)+8;s=s[:a]+s[b:]
    i=s.rfind('</body>')
    if i<0: continue
    open(f,'w',encoding='utf-8').write(s[:i]+CSS+s[i:]);n+=1
print('patched',n)
