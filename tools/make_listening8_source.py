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
 '<div class="notes-card markable"><div class="heading">Coxhead Motorhomes</div>'+line('• Representative: Dave Sparrow')+line('• Model of motorhome recommended: “Two berth end kitchen”')+line('• Cost: £545–£755 per week')+\
 line('• Damage deposit: £ %s (for drivers of 21–25)'%blank(1))+line('• No charge for an %s driver'%blank(2))+line('• An %s driving licence is acceptable'%blank(3))+line('• All vehicles are under 30 months old')+line('• All motorhomes have %s gearboxes'%blank(4))+line('• Customers’ %s are allowed'%blank(5))+\
 sub('Facilities')+line('• All cooking facilities including a %s and a microwave'%blank(6))+line('• A %s (new this year)'%blank(7))+line('• Satellite navigation system')+line('• A %s rack'%blank(8))+line('• Electricity: mains hook-up or can hire a %s'%blank(9))+\
 sub('Collection')+line('• Nearest station: %s (Customers can be picked up from there.)'%blank(10))+'</div>'
p2=title('Questions 11–16')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(11,'When was Eyesaver founded?',[('A','15 years ago'),('B','30 years ago'),('C','60 years ago')])+\
 mcq(12,'What was the original aim of the program?',[('A','To offer common equipment'),('B','To offer medication to children with eye diseases'),('C','To offer operational help to people who had eye problems')])+\
 mcq(13,'The main funding comes from',[('A','Monthly donation'),('B','Donation from rich people'),('C','Money collected on the street')])+\
 mcq(14,'What does the speaker expect listeners to provide?',[('A','Glasses for the patients'),('B','Money donation'),('C','Voluntary work')])+\
 mcq(15,'What is the main purpose of this program?',[('A','To show people their donation can make a difference'),('B','To show people how easily eye problems can be cured'),('C','To educate people about common eye diseases')])+\
 mcq(16,'Eyesaver advertises for the program through',[('A','Computers'),('B','Recordings'),('C','Training')])+\
 title('Questions 17–20',' style="margin-top:22px"')+INS('Write the correct letter, <strong>A–F</strong>, next to Questions 17–20.')+\
 matchblock('m1',[(17,'National Vision Funding Group'),(18,'Eye for the Future'),(19,'Sam’s Eyecare Institution'),(20,'Youth Health')],[('A','Gain more donation'),('B','Involve more children in need'),('C','Earn support from colleges'),('D','Help look for equipment manufacturers'),('E','Take the reputation to a higher level'),('F','Recruit and support staff')])
p3=title('Questions 21–24')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(21,'What is the students’ purpose in mentioning the way dolphins make sounds?',[('A','To show comparison with human speech'),('B','To show the unusual anatomy of a dolphin’s head'),('C','To show recent developments in understanding the meaning of the sounds')])+\
 mcq(22,'According to Fran, Hector’s dolphins are unaffected by',[('A','Tourist numbers'),('B','The threat from fishing nets'),('C','Their slow breeding rate')])+\
 mcq(23,'The New Zealand Government set up a marine sanctuary',[('A','Because of public pressure'),('B','As a result of scientific research'),('C','To protect a dolphin feeding ground')])+\
 mcq(24,'Where is the largest population of Hector’s dolphins in New Zealand?',[('A','The east coast'),('B','Southland'),('C','The west coast')])+\
 title('Questions 25–30',' style="margin-top:22px"')+INS('Which special characteristic does each of the following types of dolphin have?<br>Choose <strong>SIX</strong> answers from the box and write the correct letter, <strong>A–H</strong>, next to Questions 25–30.')+\
 matchblock('m2',[(25,'Common dolphins'),(26,'Dusky dolphins'),(27,'Hector’s dolphins'),(28,'Maui’s dolphins'),(29,'Orcas'),(30,'Bottle-nose dolphins')],[('A','Swim along behind boats'),('B','Swim in unusually large groups'),('C','Live along New Zealand’s entire coastline'),('D','Swim beneath slow-moving boats'),('E','Tend to be solitary'),('F','Live only off New Zealand’s northwest coast'),('G','Are the second largest dolphin species in New Zealand'),('H','Are seen mostly in Kaikoura')])
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Ancient cave art symbols</div>'+\
 sub('The most common symbols include:')+line('• Simple shapes, e.g. dots and a %s'%blank(31))+line('• More complex shapes, e.g. a wavy line to represent a %s'%blank(32))+\
 sub('How the hand symbol was made')+line('• The paint was made by mixing charcoal with %s and saliva.'%blank(33))+line('• The paint was applied using something similar to a %s.'%blank(34))+line('• Applying paint made an unusual %s and also caused lightheadedness.'%blank(35))+\
 sub('The importance of the symbols')+line('• Researchers are developing a database to help identify any patterns.')+line('• The symbols are likely to be a %s used by different groups.'%blank(36))+line('• A sequence of five of the symbols has been found on cave walls in Spain and on a %s made from a deer’s teeth.'%blank(37))+\
 sub('What researchers disagree about')+line('• Some researchers say the symbols were part of the ‘Great Leap Forward’ which also included innovations such as the first %s.'%blank(38))+line('• Others say the discovery in Africa of earlier artefacts such as types of %s disproves the theory.'%blank(39))+line('• It is likely that some art painted on %s did not survive.'%blank(40))+'</div>'

# replace panels
m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>',s,re.S)
if not m: sys.exit('panels anchor')
panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n\n</div></div>'%(p1,p2,p3,p4)
s=s[:m.start()]+panels+s[m.end():]

# answers
ANS="""const ANSWERS={
  1:['460'],2:['extra'],3:['international'],4:['manual'],5:['pets','pet'],6:['fridge','refrigerator'],7:['television','tv'],8:['bicycle','bike'],9:['generator'],10:['Grateley','Grately'],
  11:['B'],12:['A'],13:['C'],14:['A'],15:['A'],16:['B'],17:['E'],18:['D'],19:['C'],20:['B'],
  21:['B'],22:['A'],23:['B'],24:['C'],25:['C'],26:['B'],27:['A'],28:['F'],29:['H'],30:['G'],
  31:['triangle'],32:['horse'],33:['fat'],34:['straw','straws'],35:['noise'],36:['code'],37:['necklace'],38:['boat','boats'],39:['arrows','arrow'],40:['wood']
};"""
m=re.search(r'const ANSWERS=\{.*?\n\};',s,re.S)
if not m: sys.exit('ANSWERS anchor')
s=s[:m.start()]+ANS+s[m.end():]

# transcript
raw=open(trf,encoding='utf-8').read()
a=raw.index('FULL AUDIO SCRIPT'); b=raw.index('END OF TEST')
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
EV=[(1,r"deposit would be four hundred and sixty",'four hundred and sixty'),(2,r"extra drivers are free",'extra'),(3,r"international one",'international'),(4,r"They're all manual",'manual'),(5,r"bring their pets",'pets'),(6,r"Like a fridge",'fridge'),(7,r"installed a television",'television'),(8,r"rack for my bicycle",'bicycle'),(9,r"hire one for you",'hire one for you'),(10,r"nearest station to us is",'Grately'),
 (11,r"helping people for three decades",'three decades'),(12,r"common eye equipment",'common eye equipment'),(13,r"little red donation boxes",'little red donation boxes'),(14,r"collect glasses for our patients",'collect glasses'),(15,r"smallest of donations can help change",'smallest of donations can help change a person\'s life'),(16,r"audio recordings",'audio recordings'),
 (17,r"gain fame and to become even more significant",'gain fame and to become even more significant'),(18,r"special training",'special training'),(19,r"academic institutions",'academic institutions'),(20,r"link directly with young kids",'link directly with young kids'),
 (21,r"sounds are focused",'sounds are focused'),(22,r"impact of the tourism industry",'impact of the tourism industry'),(23,r"consequence of a study",'consequence of a study'),(24,r"eighty-nine",'eighty-nine'),
 (25,r"whole of the sea around New Zealand",'whole of the sea around New Zealand'),(26,r"pods as big as eight hundred",'eight hundred'),(27,r"in the wake of boats",'in the wake of boats'),(28,r"western coastal waters",'western coastal waters'),(29,r"Kaikoura in the South Island",'Kaikoura'),(30,r"bigger than nearly all the other dolphins",'bigger than nearly all the other dolphins'),
 (31,r"such as the triangle",'triangle'),(32,r"larger picture of a horse",'horse'),(33,r"fat from the animals",'fat'),(34,r"looked like a straw",'straw'),(35,r"feel lightheaded|not only is it a difficult technique",'lightheaded'),(36,r"call them a type of code",'code'),(37,r"necklace made from the teeth",'necklace'),(38,r"sudden increase in creativity",'creativity'),(39,r"different sorts of arrows",'arrows'),(40,r"more symbols haven't been found",'symbols haven\'t been found')]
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
s=s.replace('October 2026 Test 2','October 2026 Test 8').replace('audio/listening/test-2.mp3','audio/listening/test-8.mp3')
open(out,'w',encoding='utf-8').write(s)
print('ok',len(s))
