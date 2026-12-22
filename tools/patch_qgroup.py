#!/usr/bin/env python3
"""Idempotent: number badge + answer box stay together (never wrap apart); badge glows blue with the focused box;
answered nav buttons are green; review: correct = green, wrong = red (box + badge). listening/ + mock/listening/"""
import glob
MARK='<!--QGROUPFIX-->'
BLOCK=MARK+'''<style>
.qgrp{white-space:nowrap;display:inline-block}
.qgrp:focus-within .q-box{border-color:#2563eb!important;background:#eff6ff!important;box-shadow:0 0 0 3px rgba(37,99,235,.22)}
.qgrp .blank:focus{border-color:#2563eb!important;box-shadow:0 0 0 3px rgba(37,99,235,.18);outline:none}
.q-num-btn.answered{background:#16a34a!important;color:#fff!important;border-color:#16a34a!important}
.q-num-btn.correct{background:#16a34a!important;color:#fff!important;border-color:#16a34a!important}
.q-num-btn.wrong{background:#dc2626!important;color:#fff!important;border-color:#dc2626!important}
.blank.correct,.ftable .blank.correct,.note-line .blank.correct{border-color:#16a34a!important;background:#ecfdf5!important;color:#166534!important}
.blank.incorrect,.ftable .blank.incorrect,.note-line .blank.incorrect{border-color:#dc2626!important;background:#fef2f2!important;color:#991b1b!important}
.qgrp:has(.blank.correct) .q-box{border-color:#16a34a!important;background:#ecfdf5!important;color:#166534!important}
.qgrp:has(.blank.incorrect) .q-box{border-color:#dc2626!important;background:#fef2f2!important;color:#991b1b!important}
</style><script>
(function(){function w(){document.querySelectorAll('.q-box').forEach(function(b){
 var n=b.nextElementSibling;if(n&&n.tagName==='INPUT'&&n.classList.contains('blank')&&!b.parentNode.classList.contains('qgrp')){
  var s=document.createElement('span');s.className='qgrp';b.parentNode.insertBefore(s,b);s.appendChild(b);s.appendChild(n)}})}
function rv(){if(typeof buildQNumbers!=='function'||buildQNumbers.__rv)return;var o=buildQNumbers;
 buildQNumbers=function(){var r=o.apply(this,arguments);try{if(typeof results!=='undefined'&&results&&results.detail){document.querySelectorAll('.q-num-btn').forEach(function(b){var d=results.detail[parseInt(b.dataset.q)];b.classList.remove('answered');if(d){if(d.correct)b.classList.add('correct');else if(!d.skip)b.classList.add('wrong')}})}}catch(e){}return r};buildQNumbers.__rv=1}
function go(){w();rv()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
</script>'''
n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if '.blank' not in s: continue
    if MARK in s:
        a=s.index(MARK);b=s.index('</script>',a)+9;s=s[:a]+s[b:]
    i=s.rfind('</body>')
    if i<0: continue
    open(f,'w',encoding='utf-8').write(s[:i]+BLOCK+s[i:]);n+=1
print('patched',n)
