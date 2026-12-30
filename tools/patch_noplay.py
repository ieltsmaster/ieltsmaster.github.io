"""Patch every listening page: click on a transcript line = highlight only (no audio jump/auto-follow) + book-icon explanations (window.LEXP).
Run again after building new listening pages:  python3 tools/patch_noplay.py"""
import glob,re,json
JS=r'''<script>/*NOPLAY*/(function(){
window.playFromLine=function(el){document.querySelectorAll('.transcript-line').forEach(function(l){l.classList.remove('active-line')});el.classList.add('active-line')};
window.syncTranscriptHighlight=function(){};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]}).replace(/\n/g,'<br>')}
var st=document.createElement('style');st.textContent='.explain-bulb{display:inline-flex!important;align-items:center;justify-content:center;width:20px;height:20px;margin-left:4px;padding:0;border:none;border-radius:50%;background:#fef3c7;color:#b45309;font-size:12px;line-height:1;cursor:pointer;vertical-align:middle;box-shadow:0 1px 2px rgba(0,0,0,.12)}.explain-bulb:active{transform:scale(.92)}.ex-pop{position:fixed;z-index:9999;width:min(88vw,300px);background:#fff;border-radius:8px;box-shadow:0 4px 16px rgba(0,0,0,.18),0 0 0 1px rgba(0,0,0,.05);overflow:hidden;font-family:system-ui,-apple-system,sans-serif;text-align:left}.ex-pop-head{display:flex;align-items:center;justify-content:space-between;padding:4px 8px;background:#0d3552;color:#fff}.ex-pop-head h3{margin:0;font-size:11px;font-weight:700}.ex-pop-x{background:transparent;border:none;color:#fff;font-size:16px;cursor:pointer;line-height:1;padding:0 2px}.ex-pop-body{padding:4px 6px 5px}.ex-row{border-radius:4px;padding:3px 6px;margin-bottom:2px}.ex-row.ans{background:#ecfdf5;border:1px solid #a7f3d0}.ex-row.q{background:#eff6ff;border:1px solid #bfdbfe}.ex-row.exp{background:#f5f3ff;border:1px solid #ddd6fe}.ex-row.par{background:#fdf2f8;border:1px solid #fbcfe8}.ex-row.tip{background:#fffbeb;border:1px solid #fde68a}.ex-row .lab{font-size:10px;font-weight:800;display:inline;margin-right:4px}.ex-row.ans .lab{color:#047857}.ex-row.q .lab{color:#1d4ed8}.ex-row.exp .lab{color:#6d28d9}.ex-row.par .lab{color:#be185d}.ex-row.tip .lab{color:#b45309}.ex-row .txt{font-size:11px;line-height:1.4;color:#1e293b;display:inline}';document.head.appendChild(st);
function D(n){return window.LEXP&&window.LEXP[n]}
function bulb(n){return '<button type="button" class="explain-bulb" data-q="'+n+'" title="ব্যাখ্যা">📖</button>'}
var busy=false;
function add(){if(busy||!window.LEXP)return;busy=true;try{
 [].forEach.call(document.querySelectorAll('.q-evidence-tag'),function(b){var m=/Q(\d+)/.exec(b.textContent);if(!m||!D(m[1]))return;var nx=b.nextElementSibling;if(nx&&nx.classList.contains('explain-bulb'))return;b.insertAdjacentHTML('afterend',bulb(m[1]))});
 [].forEach.call(document.querySelectorAll('.answer-item .q-header .num'),function(b){var m=/(\d+)/.exec(b.textContent);if(!m||!D(m[1]))return;var nx=b.nextElementSibling;if(nx&&nx.classList.contains('explain-bulb'))return;b.insertAdjacentHTML('afterend',bulb(m[1]))});
}finally{busy=false}}
new MutationObserver(add).observe(document.body,{childList:true,subtree:true});add();
var pop=null,anchor=null;
function close(){if(pop){pop.remove();pop=null;anchor=null}}
function place(){if(!pop||!anchor)return;var r=anchor.getBoundingClientRect(),pw=pop.offsetWidth||300,ph=pop.offsetHeight||120,l=r.left,t=r.bottom+4;
 if(t+ph>innerHeight-8&&r.top>ph+8)t=r.top-ph-4;if(l+pw>innerWidth-8)l=innerWidth-pw-8;if(l<8)l=8;if(r.bottom<0)t=8;if(r.top>innerHeight)t=innerHeight-ph-8;pop.style.left=l+'px';pop.style.top=t+'px'}
function open(btn){close();var n=btn.getAttribute('data-q'),d=D(n)||{};pop=document.createElement('div');pop.className='ex-pop';
 pop.innerHTML='<div class="ex-pop-head"><h3>📖 Question '+esc(n)+' Explanation</h3><button type="button" class="ex-pop-x">×</button></div><div class="ex-pop-body">'+
 '<div class="ex-row ans"><div class="lab">✓ Ans:</div><div class="txt">'+esc(d.a||'—')+'</div></div>'+
 (d.q?'<div class="ex-row q"><div class="lab">❓ প্রশ্ন:</div><div class="txt">'+esc(d.q)+'</div></div>':'')+
 (d.e?'<div class="ex-row exp"><div class="lab">📘 ব্যাখ্যা:</div><div class="txt">'+esc(d.e)+'</div></div>':'')+
 (d.p?'<div class="ex-row par"><div class="lab">🔁 Paraphrase:</div><div class="txt">'+esc(d.p)+'</div></div>':'')+
 (d.t?'<div class="ex-row tip"><div class="lab">🎯 Tip:</div><div class="txt">'+esc(d.t)+'</div></div>':'')+'</div>';
 document.body.appendChild(pop);anchor=btn;pop.querySelector('.ex-pop-x').onclick=function(e){e.stopPropagation();close()};pop.addEventListener('click',function(e){e.stopPropagation()});place()}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.explain-bulb');if(b){e.preventDefault();e.stopPropagation();if(pop&&anchor===b){close();return}open(b)}},true);
document.addEventListener('scroll',place,true);addEventListener('resize',place);
})();</script>'''
RX=re.compile(r'<script>/\*NOPLAY\*/.*?</script>',re.S)
n=0
for f in glob.glob('www/listening/**/*.html',recursive=True):
    s=open(f,encoding='utf-8').read()
    if '/active/' in f:
        m=re.search(r'(id="TPL">)(.*?)(</script>)',s,re.S)
        if not m: continue
        t=json.loads(m.group(2));t=RX.sub('',t);i=t.rfind('</body>')
        t=t[:i]+JS+t[i:]
        s=s[:m.start(2)]+json.dumps(t,ensure_ascii=False).replace('</','<\\/')+s[m.end(2):]
    else:
        if 'playFromLine' not in s: continue
        s=RX.sub('',s);i=s.rfind('</body>')
        if i<0: continue
        s=s[:i]+JS+s[i:]
    open(f,'w',encoding='utf-8').write(s);n+=1
print(n)
