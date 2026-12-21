#!/usr/bin/env python3
"""Idempotent: converts every map/diagram/letter question group (rows of A-J buttons) into ONE exam-style grid table
(rows = questions, columns = letters, radio circles). Original buttons stay hidden so all scoring/review logic keeps working.
Applies to www/listening/test-*.html and www/mock/listening/test-*.html"""
import glob
MARK='<!--GRIDFIX-->'
BLOCK=MARK+'''<style>
.lgrid{width:100%;table-layout:fixed;border-collapse:collapse;margin:10px 0 6px;font-size:15px}
.lgrid th{background:#f1f5f9;color:#334155;font-weight:700;font-size:14px;padding:8px 2px;border:1px solid #e2e8f0;text-align:center}
.lgrid td{border:1px solid #e2e8f0;padding:6px 2px;text-align:center;vertical-align:middle}
.lgrid td.rl,.lgrid th:first-child{width:34%}.lgrid td.rl{text-align:left;padding:8px 8px;font-weight:500;font-size:14px;word-break:break-word}@media(max-width:480px){.lgrid .rcc{width:16px;height:16px;border-width:1.5px}.lgrid td.rl,.lgrid th:first-child{width:28%}.lgrid td.rl{padding:6px 5px;font-size:13px}}
.lgrid td.rl .q-box{margin-right:6px}
.lgrid td.rc{cursor:pointer}.lgrid td.rc:hover .rcc{border-color:#2563eb}
.lgrid .rcc{display:inline-block;width:24px;height:24px;border-radius:50%;border:2px solid #cbd5e1;background:#fff;vertical-align:middle;box-sizing:border-box}
.lgrid td.sel .rcc{border-color:#2563eb;background:radial-gradient(#2563eb 0 45%,#fff 50%)}
.lgrid td.ok .rcc{border-color:#16a34a;background:radial-gradient(#16a34a 0 45%,#dcfce7 50%)}
.lgrid td.bad .rcc{border-color:#dc2626;background:radial-gradient(#dc2626 0 45%,#fee2e2 50%)}
.lgrid td.ok{background:#f0fdf4}.lgrid td.bad{background:#fef2f2}
.lgwrap{overflow-x:auto}
.lgsrc{display:none!important}
</style><script>
(function(){
function build(){
 var rows=[].slice.call(document.querySelectorAll('.map-q-row'));if(!rows.length)return;
 var done=new Set();
 rows.forEach(function(r){
  if(done.has(r)||r.classList.contains('lgsrc'))return;
  var grp=[r],n=r.nextElementSibling;
  while(n&&n.classList.contains('map-q-row')){grp.push(n);n=n.nextElementSibling}
  grp.forEach(function(x){done.add(x)});
  var letters=[].slice.call(grp[0].querySelectorAll('.letter-btn')).map(function(b){return b.dataset.val});
  var t=document.createElement('table');t.className='lgrid';
  var h='<thead><tr><th></th>'+letters.map(function(L){return '<th>'+L+'</th>'}).join('')+'</tr></thead><tbody>';
  grp.forEach(function(x){
   var q=x.querySelector('.letter-opts').dataset.q;
   h+='<tr data-q="'+q+'"><td class="rl">'+x.querySelector('.label').innerHTML+'</td>'+letters.map(function(L){return '<td class="rc" data-val="'+L+'"><span class="rcc"></span></td>'}).join('')+'</tr>';
  });
  t.innerHTML=h+'</tbody>';
  var w=document.createElement('div');w.className='lgwrap';w.appendChild(t);
  grp[0].parentNode.insertBefore(w,grp[0]);
  grp.forEach(function(x){x.classList.add('lgsrc')});
  [].slice.call(t.querySelectorAll('tr[data-q]')).forEach(function(tr){
   var q=tr.dataset.q,src=document.querySelector('.letter-opts[data-q="'+q+'"]');
   function sync(){[].slice.call(tr.querySelectorAll('td.rc')).forEach(function(td){
     var b=src.querySelector('.letter-btn[data-val="'+td.dataset.val+'"]');
     td.classList.toggle('sel',b.classList.contains('selected')&&!b.classList.contains('correct')&&!b.classList.contains('wrong'));
     td.classList.toggle('ok',b.classList.contains('correct'));td.classList.toggle('bad',b.classList.contains('wrong'))})}
   [].slice.call(tr.querySelectorAll('td.rc')).forEach(function(td){td.onclick=function(){
     var b=src.querySelector('.letter-btn[data-val="'+td.dataset.val+'"]');if(b)b.click();sync()}});
   new MutationObserver(sync).observe(src,{subtree:true,attributes:true,attributeFilter:['class']});sync();
  });
 });
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',build);else build();
})();
</script>'''
n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if 'map-q-row' not in s: continue
    if MARK in s:
        a=s.index(MARK);b=s.index('</script>',a)+9;s=s[:a]+s[b:]
    i=s.rfind('</body>')
    if i<0: print('no body',f);continue
    open(f,'w',encoding='utf-8').write(s[:i]+BLOCK+s[i:]);n+=1
print('patched',n)
