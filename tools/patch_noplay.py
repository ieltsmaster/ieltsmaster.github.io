import glob,re
JS=r'''<script>/*NOPLAY*/(function(){
window.playFromLine=function(el){document.querySelectorAll('.transcript-line').forEach(function(l){l.classList.remove('active-line')});el.classList.add('active-line')};
window.syncTranscriptHighlight=function(){};
var _f=window.formatTranscript;
if(typeof _f==='function')window.formatTranscript=function(part){var out=_f(part);var X=window.LEXP;if(!X)return out;
 var d=document.createElement('div');d.innerHTML=out;
 d.querySelectorAll('p.tr-p').forEach(function(p){var qs=[];p.querySelectorAll('.q-evidence-tag').forEach(function(t){var m=/Q(\d+)/.exec(t.textContent);if(m&&X[m[1]]&&qs.indexOf(+m[1])<0)qs.push(+m[1])});
  var last=p,i=0;while(i<qs.length){var j=i;while(j+1<qs.length&&qs[j+1]==qs[j]+1&&X[qs[j+1]].e==X[qs[i]].e)j++;
   var x=X[qs[i]],a=(window.ANSWERS&&ANSWERS[qs[i]]||[x.a])[0];
   var b=document.createElement('div');b.className='lx';
   b.innerHTML='<div class="lxh">Q'+qs[i]+(j>i?'–'+qs[j]:'')+' · Answer: <b>'+esc2(x.a||a)+'</b></div>'+(x.q?'<div><b>প্রশ্নে কী বলেছে:</b> '+esc2(x.q)+'</div>':'')+(x.e?'<div><b>অডিওর ব্যাখ্যা:</b> '+esc2(x.e)+'</div>':'')+(x.p?'<div><b>Paraphrase:</b> '+esc2(x.p)+'</div>':'')+(x.t?'<div><b>টিপ:</b> '+esc2(x.t)+'</div>':'');
   last.parentNode.insertBefore(b,last.nextSibling);last=b;i=j+1}});
 return d.innerHTML};
function esc2(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
var st=document.createElement('style');st.textContent='.lx{margin:2px 0 16px;padding:10px 12px;border:1px solid #e2e8f0;border-left:4px solid #dc2626;border-radius:10px;background:#fff;font-size:13.5px;line-height:1.65;color:#1e293b}.lx .lxh{background:#fef2f2;padding:6px 8px;border-radius:6px;margin-bottom:6px;font-weight:700}.lx .lxh b{color:#dc2626}.lx div{margin-top:3px}';document.head.appendChild(st)})();</script>'''
n=0
for f in [x for x in glob.glob('www/listening/**/*.html',recursive=True) if '/active/' not in x]:
    s=open(f,encoding='utf-8').read()
    if 'playFromLine' not in s: continue
    s=re.sub(r'<script>/\*NOPLAY\*/.*?</script>','',s,flags=re.S)
    i=s.rfind('</body>')
    if i<0: print('nobody',f);continue
    s=s[:i]+JS+s[i:];open(f,'w',encoding='utf-8').write(s);n+=1
print(n)
