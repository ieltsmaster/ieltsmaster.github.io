#!/usr/bin/env python3
"""Idempotent. (1) TWO-answer MCQ: badges on top row, question text full width below.
(2) Drag&drop matching: when questions > options, every option can be used many times.
listening/ + mock/listening/"""
import glob,re
MARK='<!--LAYOUTFIX-->'
BLOCK=MARK+'''<style>
.multi-block .mcq-q{display:block!important}
.multi-block .mcq-q .q-box{display:inline-flex!important;margin:0 8px 6px 0!important;vertical-align:middle}
.multi-block .mq-t{display:block;width:100%;margin-top:4px;line-height:1.5}
</style><script>
(function(){function go(){document.querySelectorAll('.match-block').forEach(function(b){
 var z=b.querySelectorAll('.drop-zone').length,c=b.querySelectorAll('.opt-chip');
 if(z>c.length){b.setAttribute('data-reuse','1');
  var fix=function(){c.forEach(function(x){if(x.classList.contains('used'))x.classList.remove('used')})};
  var mo=new MutationObserver(fix);c.forEach(function(x){mo.observe(x,{attributes:true,attributeFilter:['class']})});fix();
  var h=b.querySelector('.hint');if(h&&!h.dataset.r){h.dataset.r=1;h.textContent+=' (you can use an option more than once)'}}})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();
</script>'''
pat=re.compile(r'(<div class="multi-block"[^>]*><div class="mcq-q">(?:<span class="q-box">\d+</span>)+) (.*?)</div>',re.S)
n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if '.blank' not in s: continue
    s=pat.sub(lambda m:m.group(1)+'<div class="mq-t">'+m.group(2)+'</div></div>',s)
    if MARK in s:
        a=s.index(MARK);b=s.index('</script>',a)+9;s=s[:a]+s[b:]
    i=s.rfind('</body>')
    if i<0: continue
    open(f,'w',encoding='utf-8').write(s[:i]+BLOCK+s[i:]);n+=1
print('patched',n)
