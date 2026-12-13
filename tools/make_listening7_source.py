#!/usr/bin/env python3
"""Builds the Test 3 listening SOURCE html (same format as the user's Test 2 html, plus MCQ / choose-two / map letters)
from the Test 2 source + data below. Then run make_mock_listening.py on the output.
usage: make_listening3_source.py <test2 source html> <test1 source html (for css)> <map.png> <transcript.txt> <out.html>"""
import sys,re,json,base64,io
from PIL import Image
t2,t1,mapimg,trf,out=sys.argv[1:6]
s=open(t2,encoding='utf-8').read()
t1s=open(t1,encoding='utf-8').read()
def rep(a,b,count=1):
    global s
    if a not in s: sys.exit('ANCHOR NOT FOUND: '+a[:80])
    s=s.replace(a,b,count)

def blank(q,w=None):
    st=' style="min-width:%dpx"'%w if w else ''
    return '<span class="q-box">%d</span><input class="blank" data-q="%d" type="text" autocomplete="off" spellcheck="false"%s>'%(q,q,st)
def line(t): return '<div class="note-line">%s</div>'%t
def sub(t,small=False): return '<div class="subheading"%s>%s</div>'%(' style="font-size:13px;margin-top:8px"' if small else '',t)
def mcq(q,text,opts):
    h='<div class="mcq-block" data-q="%d"><div class="mcq-q"><span class="q-box">%d</span> %s</div>'%(q,q,text)
    for L,t in opts: h+='<label class="mcq-option" onclick="selectMCQ(this,%d,\'%s\')"><span class="letter">%s</span><span class="text">%s</span></label>'%(q,L,L,t)
    return h+'</div>'
def multi(g,q1,q2,text,opts):
    h='<div class="multi-block" data-group="%s"><div class="mcq-q"><span class="q-box">%d</span><span class="q-box">%d</span> %s</div>'%(g,q1,q2,text)
    for L,t in opts: h+='<label class="multi-option" onclick="toggleMulti(this,\'%s\',\'%s\')"><span class="check">✓</span><span class="text">%s. %s</span></label>'%(g,L,L,t)
    return h+'</div>'
def title(t,extra=''): return '<div class="section-title"%s>%s</div>'%(extra,t)
INS=lambda t:'<div class="instructions markable">%s</div>'%t
BADGE='<div class="section-meta"><span class="practice-badge">Practice this section only</span></div>'

# ---------------- Part 1
def matchblock(ident,rows,opts,hint='Tap an option first, then tap a blank above — or drag an option into a blank'):
    h='<div class="match-block" data-block="%s"><div class="match-area">'%ident
    for q,l in rows:
        h+='<div class="match-row markable"><span class="match-label"><span class="q-box">%d</span> %s</span><div class="drop-zone" data-q="%d" onclick="selectDrop(%d)">Drop answer here</div></div>'%(q,l,q,q)
    h+='</div><div class="options-pool"><div class="hint">%s</div>'%hint
    for L_,tx in opts:
        h+='<div class="opt-chip" data-val="%s" draggable="true" onclick="pickChip(this,\'%s\')">%s. %s</div>'%(L_,L_,L_,tx)
    return h+'</div></div>'
p1=title('Questions 1–10')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+\
 '<div class="notes-card markable"><div class="heading">Camp Sites</div>'+sub('Westerly Campsite')+line('Campsite for families with children under 12')+\
 line('• Location: near the %s'%blank(1))+line('• Special attraction for children: the %s'%blank(2))+line('• A local farmer sells %s.'%blank(3))+line('• Campers are allowed to have a %s.'%blank(4))+line('• Cost per night: £ %s for a family'%blank(5))+\
 sub('Snetton Forest Campsite')+line('• Cost per night: £5 per adult (children free)')+line('• Recommended for people who like %s'%blank(6))+line('• Campers can hire a %s'%blank(7))+line('• Activity organised for children: %s'%blank(8))+\
 sub('Trent Valley Campsite')+line('• Better month for families to go: %s'%blank(9))+line('• Has an outdoor %s'%blank(10))+'</div>'
p2=title('Questions 11–12')+BADGE+INS('Complete the sentences below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+\
 '<div class="notes-card markable">'+line('The program is made for travelers to make %s.'%blank(11))+line('The program operates in cooperation with the %s.'%blank(12))+'</div>'+\
 title('Questions 13–16',' style="margin-top:22px"')+INS('What is the internship stipulation of each country below?<br>Choose <strong>FOUR</strong> answers from the box and write the correct letter, <strong>A–F</strong>, next to Questions 13–16.')+\
 matchblock('m1',[(13,'USA'),(14,'Australia'),(15,'South Africa'),(16,'India')],[('A','home stay'),('B','no summer program'),('C','minimum time requirement'),('D','formal report required'),('E','specific time period'),('F','agriculture')])+\
 title('Questions 17–20',' style="margin-top:22px"')+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(17,'What should you do to get the Global Travel Certificate?',[('A','record activity everyday'),('B','formal report'),('C','talk the experience with the assessor')])+\
 mcq(18,'You can apply for the certificate',[('A','only after you come back.'),('B','while on the trip.'),('C','before you leave.')])+\
 mcq(19,'When should you pay the final installment?',[('A','the day before you leave'),('B','one month before you return'),('C','before you get your plane ticket')])+\
 mcq(20,'Before your application, you need',[('A','to take a health check.'),('B','to attend the workshop.'),('C','to meet people with whom you will work.')])
p3=title('Questions 21–26')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(21,'What part of Kathy’s dissertation has the tutor just read?',[('A','her results section'),('B','her introductory chapter'),('C','her review of the literature')])+\
 mcq(22,'What did the tutor like about Kathy’s work?',[('A','the organisation'),('B','the style of writing'),('C','the use of resources')])+\
 mcq(23,'Kathy and the tutor agree that she needs to',[('A','do some more library research.'),('B','record more data.'),('C','narrow down her topic.')])+\
 mcq(24,'Why does the tutor give an example from his own experience?',[('A','to show how successful he has become'),('B','to illustrate how times have changed'),('C','to encourage Kathy to do something similar')])+\
 mcq(25,'Kathy would like the tutor to advise her on her',[('A','layout.'),('B','bibliography.'),('C','appendices.')])+\
 mcq(26,'What is Kathy going to do next?',[('A','try out some software'),('B','go to a seminar'),('C','design a new type of pump')])+\
 title('Questions 27–30',' style="margin-top:22px"')+INS('How will Kathy benefit from doing each of the following activities?<br>Choose <strong>FOUR</strong> answers from the box and write the correct letter, <strong>A–F</strong>, next to Questions 27–30.')+\
 matchblock('m2',[(27,'going to Mechanical Engineers’ Society meetings'),(28,'visiting different workplaces'),(29,'getting some work experience abroad'),(30,'attending an international conference')],[('A','broadens practical experience of the field'),('B','chance to publicise own work'),('C','effective way of keeping up-to-date'),('D','looks good on a CV'),('E','provides useful access to resources'),('F','way to make useful contacts')])
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>NO MORE THAN TWO WORDS</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">British Music History</div>'+\
 sub('In the 18th century')+line('During the Industrial Revolution, people moved to cities to work in the %s.'%blank(31))+line('In the 1850s, the culture was influenced greatly by %s from different countries.'%blank(32))+line('Originally music reflected the work life of different %s in those days.'%blank(33))+\
 line('Different songs were created in the same %s although people were from a variety of nations.'%blank(34))+line('The songs written by the workers during this period mainly came from their feelings about harsh %s.'%blank(35))+\
 line('Some small musical works were composed by people who were protesting against difficult living conditions.')+line('The musical trends were led by %s performers.'%blank(36))+\
 sub('In the 19th century')+line('During this period, some musical groups had expanded their popularity among %s.'%blank(37))+line('In the late 1870s, the %s came into contact with these flourishing musical traditions.'%blank(38))+line('Some music produced by these groups is still preserved in museums.')+\
 sub('Nowadays')+line('These musical genres still exert an influence on %s culture.'%blank(39))+line('Enthusiastic fans are still collecting and keeping the %s of music from those days.'%blank(40))+'</div>'

# replace panels
m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>',s,re.S)
if not m: sys.exit('panels anchor')
panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n\n</div></div>'%(p1,p2,p3,p4)
s=s[:m.start()]+panels+s[m.end():]

# answers
ANS="""const ANSWERS={
  1:['sea'],2:['animals','animal'],3:['eggs','egg'],4:['fire'],5:['15.75','1575'],6:['fishing'],7:['bike','bikes','bicycle','bicycles'],8:['football'],9:['July'],10:['pool'],
  11:['money'],12:['school'],13:['E'],14:['C'],15:['F'],16:['A'],17:['A'],18:['C'],19:['B'],20:['A'],
  21:['B'],22:['A'],23:['B'],24:['C'],25:['C'],26:['A'],27:['F'],28:['C'],29:['A'],30:['B'],
  31:['factories','factory'],32:['immigration'],33:['industries','industry'],34:['English'],35:['jobs','job'],36:['young'],37:['audiences','audience'],38:['middle class','middleclass'],39:['classical'],40:['recordings','recording']
};"""
m=re.search(r'const ANSWERS=\{.*?\n\};',s,re.S)
if not m: sys.exit('ANSWERS anchor')
s=s[:m.start()]+ANS+s[m.end():]

# transcript
raw=open(trf,encoding='utf-8').read()
a=raw.index('SECTION 3'); b=raw.index('END OF TEST 7')
body=raw[a:b]
paras=[];cur=''
for ln in body.split('\n'):
    ln=ln.strip().replace('\x0c','')
    if not ln: continue
    cur=(cur+' '+ln).strip()
    if re.search(r'[.?!\]]$',cur) and not re.search(r'\b(Mr|Dr|St)\.$',cur):
        paras.append(cur);cur=''
if cur: paras.append(cur)
sents=[]
for p in paras:
    if p=='---': continue
    for x in re.split(r'(?<=[.?!])\s+(?=[A-Z\[\'"])',p):
        x=x.strip()
        if x: sents.append(x)
# evidence: (q, regex of sentence, answer text to bold)
EV=[(1,r"This one's by the sea",'sea'),(2,r"love the animals",'animals'),(3,r"buy eggs from him",'eggs'),(4,r"let you make a fire",'fire'),(5,r"fifteen pounds seventy-five",'fifteen pounds seventy-five'),(6,r"keen on fishing",'fishing'),(7,r"rent a bike",'bike'),(8,r"play football",'football'),(9,r"better in July",'July'),(10,r"open air pool",'pool'),
 (11,r"make money while traveling",'make money'),(12,r"partnership with the school",'school'),(13,r"commit eight months",'eight months'),(14,r"commit eight months",'eight months'),(15,r"sustainable farming",'farming'),(16,r"host family",'host family'),
 (17,r"written log of what you did",'written log'),(18,r"apply for it once you prepare to return",'once you prepare to return'),(19,r"one month prior to your return",'one month prior to your return'),(20,r"need a health check",'health check'),
 (21,r"been through your first chapter",'first chapter'),(22,r"overall structure of the piece is very clear",'structure'),(23,r"additional measurements",'additional measurements'),(24,r"I got my first research post",'I got my first research post'),(25,r"guidance though about what I should or shouldn't include in the appendices",'appendices'),(26,r"latest version of the CAD software",'CAD software'),
 (27,r"making yourself known to various people",'making yourself known to various people'),(28,r"cutting edge of what's going on",'cutting edge'),(29,r"work abroad",'work abroad'),(30,r"I could even present my dissertation",'present my dissertation'),
 (31,r"jobs in the factories",'factories'),(32,r"from other poorer nations",'other poorer nations'),(33,r"all kinds of industries",'industries'),(34,r"one common language: English",'English'),(35,r"hard and lab",'hard and lab'),(36,r"Young performers would often lead",'Young performers'),(37,r"popular with their audiences",'audiences'),(38,r"gained access to the middle class",'middle class'),(39,r"In classical culture",'classical'),(40,r"original recordings",'recordings')]
import html as H
lines=[];t=3.0;used=set()
for sx in sents:
    sx2=re.sub(r"\bO207\b","0207",sx) if False else sx
    h=H.escape(sx2,quote=False).replace("'","&#39;") if False else H.escape(sx2,quote=False)
    tags=[]
    for q,rx,ans in EV:
        if q in used: continue
        if re.search(rx,sx):
            used.add(q)
            i=h.lower().find(H.escape(ans,quote=False).lower())
            if i>=0: h=h[:i]+'<strong>'+h[i:i+len(ans)]+'</strong>'+h[i+len(ans):]
            tags.append(q)
    if tags:
        h="<span class='answer-evidence'>%s</span> "%h+' '.join("<span class='q-evidence-tag'>Q%d</span>"%q for q in tags)
    lines.append({'t':int(t),'html':h})
    w=len(sx.split());t+=max(1.2,w/2.6)
    if re.search(r'(look at questions|check your answers)',sx,re.I): t+=25 if 'look at' in sx else 40
missing=[q for q,_,_ in EV if q not in used]
print('evidence missing:',missing)
TR='const TRANSCRIPTS = '+json.dumps({'1':lines},ensure_ascii=False)+';'
m=re.search(r'const TRANSCRIPTS = \{.*?\};\n',s,re.S)
if not m: sys.exit('TR anchor')
s=s[:m.start()]+TR+'\n'+s[m.end():]

# css
css=re.findall(r'/\* MCQ \*/.*?\.mcq-option \.text \{[^}]*\}',t1s,re.S)[0]
mcss=re.search(r'\.multi-block \{.*?\.multi-option\.wrong-opt \.check \{[^}]*\}',t1s,re.S)
if not mcss: sys.exit('multi css')
FT=r'''.match-row{display:flex;align-items:center;gap:10px;margin:10px 0;flex-wrap:wrap}.match-label{font-size:14px;min-width:100px}
.drop-zone{border:1.5px dashed var(--gray-300);border-radius:8px;padding:8px 12px;min-width:150px;min-height:38px;font-size:13.5px;color:var(--gray-500);display:flex;align-items:center;gap:6px;cursor:pointer;background:#fafafa}
.drop-zone.active-target{outline:2px solid var(--primary);background:#eff6ff}.drop-zone.has-value{border-style:solid;border-color:var(--primary);background:#eff6ff;color:var(--gray-900);font-weight:500}
.drop-zone.correct{border-color:var(--success);background:var(--success-bg);color:#166534}.drop-zone.incorrect{border-color:var(--danger);background:var(--danger-bg);color:#991b1b}
.options-pool{margin-top:14px;background:var(--gray-50);border-radius:12px;padding:12px;border:1px solid var(--gray-200)}.options-pool .hint{font-size:12px;color:var(--gray-500);margin-bottom:8px}
.opt-chip{display:block;width:100%;text-align:left;background:#fff;border:1px solid var(--gray-200);border-radius:8px;padding:10px 14px;margin:5px 0;font-size:14px;cursor:grab;user-select:none;-webkit-user-select:none}
.opt-chip:hover{border-color:var(--primary);background:#eff6ff}.opt-chip.picked{background:#dbeafe;border-color:var(--primary)}.opt-chip.used{opacity:.35;pointer-events:none}
'''+'.ftable{width:100%;border-collapse:collapse;font-size:14px}.ftable th,.ftable td{border:1px solid #e2e8f0;padding:7px 8px;text-align:left;vertical-align:top}.ftable th{background:#f1f5f9;font-size:13px}.ftable .blank{min-width:64px!important;width:84px;font-size:14px;padding:5px 7px}.ftable .q-box{margin:0 3px}'
rep('</style>',FT+css+'\n'+mcss.group(0)+'\n</style>')
# js
JS="""
let pickedChip=null,pickedPool=null;
function pickChip(chip,val){
  if(isReview)return;
  document.querySelectorAll('.opt-chip').forEach(c=>c.classList.remove('picked'));
  chip.classList.add('picked');pickedChip=val;pickedPool=chip.closest('.match-block');
}
function selectDrop(q){
  if(isReview)return;
  const zone=document.querySelector('.drop-zone[data-q="'+q+'"]');
  const pool=zone.closest('.match-block');
  if(!pickedChip||pickedPool!==pool){
    if(zone.classList.contains('has-value')){
      const old=zone.dataset.val;
      zone.textContent='Drop answer here';zone.classList.remove('has-value');delete zone.dataset.val;delete userAns[q];
      pool.querySelectorAll('.opt-chip').forEach(c=>{if(c.dataset.val===old)c.classList.remove('used')});
      updateAnswered();
    }
    return;
  }
  if(zone.dataset.val){pool.querySelectorAll('.opt-chip').forEach(c=>{if(c.dataset.val===zone.dataset.val)c.classList.remove('used')})}
  const chip=pool.querySelector('.opt-chip[data-val="'+pickedChip+'"]');
  zone.textContent=chip.textContent;zone.classList.add('has-value');zone.dataset.val=pickedChip;userAns[q]=pickedChip;
  pool.querySelectorAll('.opt-chip').forEach(c=>{c.classList.remove('picked');if(c.dataset.val===pickedChip)c.classList.add('used')});
  pickedChip=null;pickedPool=null;updateAnswered();
}
document.addEventListener('dragstart',e=>{const c=e.target.closest&&e.target.closest('.opt-chip');if(!c||isReview||c.classList.contains('used')){if(c)e.preventDefault();return}pickChip(c,c.dataset.val);try{e.dataTransfer.setData('text/plain',c.dataset.val);e.dataTransfer.effectAllowed='move'}catch(x){}});
document.addEventListener('dragover',e=>{const z=e.target.closest&&e.target.closest('.drop-zone');if(z&&!isReview){e.preventDefault();z.classList.add('active-target')}});
document.addEventListener('dragleave',e=>{const z=e.target.closest&&e.target.closest('.drop-zone');if(z)z.classList.remove('active-target')});
document.addEventListener('drop',e=>{const z=e.target.closest&&e.target.closest('.drop-zone');if(!z||isReview)return;e.preventDefault();z.classList.remove('active-target');if(pickedChip)selectDrop(parseInt(z.dataset.q))});

const GMAP={};
function selectMCQ(el,q,val){
  if(isReview)return;
  el.closest('.mcq-block').querySelectorAll('.mcq-option').forEach(o=>o.classList.remove('selected'));
  el.classList.add('selected');userAns[q]=val;updateAnswered();
}
function toggleMulti(el,group,val){
  if(isReview)return;
  const block=el.closest('.multi-block');
  if(el.classList.contains('selected'))el.classList.remove('selected');
  else{if(block.querySelectorAll('.multi-option.selected').length>=2)return;el.classList.add('selected')}
  const vals=Array.from(block.querySelectorAll('.multi-option.selected')).map(o=>o.querySelector('.text').textContent.trim()[0]).sort();
  userAns[group]=vals;updateAnswered();
}
function updateAnswered(){
  document.querySelectorAll('.blank').forEach(inp=>{
    if(inp.value.trim())userAns[inp.dataset.q]=inp.value.trim(); else delete userAns[inp.dataset.q];
  });
  document.querySelectorAll('.q-num-btn').forEach(btn=>{
    const q=parseInt(btn.dataset.q);let a;
    const g=GMAP[q];if(g){a=!!(userAns[g]&&userAns[g].length>0)}else a=!!userAns[q];
    btn.classList.toggle('answered',a&&!isReview);
  });
}
"""
m=re.search(r'function updateAnswered\(\)\{.*?\n\}\n',s,re.S)
if not m: sys.exit('updateAnswered anchor')
s=s[:m.start()]+JS.lstrip('\n')+s[m.end():]
# submitTest scoring
a=s.index('  for(let q=1;q<=40;q++){\n    const u=userAns[q]; const ok=isCorrect(q,u||\'\');')
bnd=s.index("  results={total,wrong,skip,detail};")
SC="""  for(let q=1;q<=40;q++){
    if(GMAP[q])continue;
    const u=userAns[q]; const ok=isCorrect(q,u||'');
    const skipped=!u||!String(u).trim();
    detail[q]={user:u||'',correct:ok,key:ANSWERS[q],skip:skipped};
    if(skipped)skip++; else if(ok)total++; else wrong++;
  }
  [].forEach(([g,q1,q2])=>{
    const u=userAns[g]||[]; const k=ANSWERS[g]; let got=0;
    k.forEach(c=>{if(u.includes(c))got++});
    total+=got; const skipped=u.length===0;
    if(skipped)skip+=2; else wrong+=(2-got);
    detail[g]={user:u,correct:got===2,key:k,marks:got,skip:skipped};
    detail[q1]={user:u.join(', ')||'',correct:u.includes(k[0]),key:k,skip:skipped};
    detail[q2]={user:u.join(', ')||'',correct:u.includes(k[1]),key:k,skip:skipped};
  });
"""
s=s[:a]+SC+s[bnd:]
# review
rep("[18,19,20].forEach(q=>{","[].forEach(q=>{")
REV="""  document.querySelectorAll('.drop-zone').forEach(zone=>{
    const q=zone.dataset.q; const d=results.detail[q]; if(!d)return;
    const pool=zone.closest('.match-block');
    if(d.user){const ch=pool.querySelector('.opt-chip[data-val="'+d.user+'"]');zone.textContent=ch?ch.textContent:d.user;zone.classList.add('has-value')}
    zone.classList.add(d.correct?'correct':'incorrect');
    if(!d.correct){const kc=pool.querySelector('.opt-chip[data-val="'+d.key[0]+'"]');const tag=document.createElement('span');tag.className='correct-tag';tag.textContent='✓ '+(kc?kc.textContent:d.key[0]);zone.parentNode.appendChild(tag)}
  });
  document.querySelectorAll('.opt-chip').forEach(c=>{c.style.pointerEvents='none';c.setAttribute('draggable','false')});
  document.querySelectorAll('.mcq-block').forEach(blk=>{
    const q=blk.dataset.q; const d=results.detail[q]; if(!d)return;
    blk.querySelectorAll('.mcq-option').forEach(o=>{
      const L=o.querySelector('.letter').textContent.trim();
      if(L===d.key[0])o.classList.add('correct-opt');
      if(d.user===L){o.classList.add('selected'); if(!d.correct)o.classList.add('wrong-opt')}
      o.style.pointerEvents='none';
    });
  });
  document.querySelectorAll('.multi-block').forEach(blk=>{
    const d=results.detail[blk.dataset.group]; if(!d)return;
    const us=new Set(d.user||[]), cs=new Set(d.key);
    blk.querySelectorAll('.multi-option').forEach(o=>{
      const L=o.querySelector('.text').textContent.trim()[0];
      if(cs.has(L))o.classList.add('correct-opt');
      if(us.has(L)){o.classList.add('selected'); if(!cs.has(L))o.classList.add('wrong-opt')}
      o.style.pointerEvents='none';
    });
  });
"""
rep("  document.querySelectorAll('.q-num-btn').forEach(btn=>{\n    const q=parseInt(btn.dataset.q); btn.classList.remove('answered');",REV+"  document.querySelectorAll('.q-num-btn').forEach(btn=>{\n    const q=parseInt(btn.dataset.q); btn.classList.remove('answered');")
# names
s=s.replace('October 2026 Test 2','October 2026 Test 7').replace('audio/listening/test-2.mp3','audio/listening/test-7.mp3')
open(out,'w',encoding='utf-8').write(s)
print('ok',len(s))
