#!/usr/bin/env python3
"""Idempotent. Audio script (Detailed Report): paragraph text with INLINE sentences; the sentence that is playing is highlighted
(one sentence at a time, full stop to full stop); click a sentence = audio plays from there.
Evidence: only the answer sentence is light green (no side bar / no box), word answers: key word darker + bold + underline, Q pill after.
listening/ + mock/listening/"""
import glob,re
MARK='<!--SCRIPTFIX-->'
JS='''function formatTranscript(part){
  const lines=TRANSCRIPTS[String(part)]||[];let out='',open=false,cnt=0;
  const close=()=>{if(open){out+='</p>';open=false;cnt=0}};
  lines.forEach((L,i)=>{
    const plain=L.html.replace(/<[^>]+>/g,'').trim();
    if(/^Part \\d\\s*[–-]/.test(plain)){close();out+='<div class="tr-head">'+L.html+'</div>';return}
    const nxt=lines[i+1],len=plain.length;
    const spk=/^[A-Z][A-Za-z ]{1,18}:\\s/.test(plain);
    const nar=/^(Narrator|Now listen|Now turn|Before you|You now have|You will hear|You have some time|That is the end|Section \\d|First you have)/i.test(plain);
    if(!open||spk||nar&&cnt>0){close();out+='<p class="tr-p">';open=true}
    const has=L.html.includes('answer-evidence');
    out+='<span class="transcript-line markable'+(has?' has-answer':'')+'" data-start="'+L.t+'" onclick="playFromLine(this)">'+L.html+'</span> ';
    cnt++;
    const gap=nxt?(nxt.t-L.t):0,exp=len*0.085+1.2;
    if(cnt>=4||nar||(nxt&&gap>exp+3))close();
  });
  close();return out;
}
'''
CSS=MARK+'''<style>
.tr-p{margin:0 0 14px;line-height:1.85}
.tr-head{font-weight:800;margin:18px 0 8px;color:#0f172a}
.transcript-line{display:inline!important;margin:0!important;padding:1px 2px!important;border-radius:5px;cursor:pointer;-webkit-box-decoration-break:clone;box-decoration-break:clone;background:none;outline:none!important;border:0!important;transition:background .15s}
.transcript-line:hover{background:#f1f5f9}
.transcript-line.active-line{background:#dbeafe!important;outline:none!important}
.transcript-line.has-answer{background:none!important;border:0!important;padding:1px 2px!important;margin:0!important}
.transcript-line.has-answer.active-line{background:#dbeafe!important}
.answer-evidence{background:#bbf7d0;color:#14532d;border-radius:4px;padding:1px 3px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.answer-evidence strong{background:#4ade80;color:#052e16;font-weight:800;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:3px;border-radius:3px;padding:0 2px}
.q-evidence-tag{display:inline-block;margin:0 4px;padding:2px 9px;border-radius:999px;background:#16a34a;color:#fff;font-size:12px;font-weight:800;vertical-align:middle;line-height:1.3}
</style>'''
n=0
for f in glob.glob('www/listening/test-*.html')+glob.glob('www/mock/listening/test-*.html'):
    s=open(f,encoding='utf-8').read()
    if 'function formatTranscript(part){' not in s: continue
    a=s.index('function formatTranscript(part){');b=s.index('function playFromLine')
    if 'tr-p' not in s[a:b]: s=s[:a]+JS+s[b:]
    if MARK in s:
        x=s.index(MARK);y=s.index('</style>',x)+8;s=s[:x]+s[y:]
    i=s.rfind('</body>')
    open(f,'w',encoding='utf-8').write(s[:i]+CSS+s[i:]);n+=1
print('patched',n)
