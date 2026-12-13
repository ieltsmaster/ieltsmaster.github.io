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
def letterrow(q,label,letters):
    btns=''.join('<button type="button" class="letter-btn no-hl" data-val="%s" onclick="selectLetter(%d,\'%s\',this)">%s</button>'%(L_,q,L_,L_) for L_ in letters)
    return '<div class="map-q-row markable"><span class="label"><span class="q-box">%d</span> %s</span><div class="letter-opts no-hl" data-q="%d">%s</div></div>'%(q,label,q,btns)
def box(title_,items): return '<div class="notes-card markable"><div class="heading">%s</div>'%title_+''.join(line('<b>%s.</b> %s'%(a,b)) for a,b in items)+'</div>'
p1=title('Questions 1–10')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+\
 '<div class="notes-card markable"><div class="heading">Film club</div>'+sub('Membership information')+line('• Club meets every 2 weeks.')+line('• No %s limit'%blank(1))+line('• Student membership costs £ %s per season.'%blank(2))+\
 sub('Members get:',True)+line('• Free entry to club films')+line('• £ %s reduction on other films at cinema'%blank(3))+line('• Members are entitled to 3 hours’ free %s.'%blank(4))+\
 sub('Films to be shown')+sub('Oct 14: Pablo',True)+line('• About a child in %s who runs away from home'%blank(5))+line('• A %s competition on TV'%blank(6))+\
 sub('Oct 28: The Soldier',True)+line('• With live %s accompaniment'%blank(7))+line('• Made in the year %s'%blank(8))+line('• Type of film: a %s'%blank(9))+\
 sub('Nov 11: Tiger',True)+line('• Cartoon aimed at adults')+line('• Followed by a %s by the director'%blank(10))+'</div>'
p2=title('Questions 11–14')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(11,'The company is having this meeting about fire procedures because',[('A','Employees did badly in the last annual fire drill.'),('B','There have been changes in the building layout.'),('C','New staff have joined the company.')])+\
 mcq(12,'There has been a recent upgrade to',[('A','The sprinkler system.'),('B','The fire extinguishers.'),('C','The alarm system.')])+\
 mcq(13,'During the minor fire in January, some staff working in the factory',[('A','Were unable to read fire notices.'),('B','Left fire doors open.'),('C','Were unwilling to start the fire alarm.')])+\
 mcq(14,'In the fire in January, the problem with office staff was that they',[('A','Refused to leave personal items behind.'),('B','Moved too slowly during the evacuation.'),('C','Did not move far away enough from the building.')])+\
 title('Questions 15–20',' style="margin-top:22px"')+INS('What comment does the speaker make about each of the following aspects of fire safety?<br>Write the correct letter, <strong>A, B or C</strong>, next to Questions 15–20.<br><em>You may use any letter more than once.</em>')+\
 box('Comments',[('A','It should be a priority for fire wardens.'),('B','It will be dealt with by an external specialist.'),('C','It does not require attention.')])+\
 '<div class="notes-card">'+''.join(letterrow(q,l,'ABC') for q,l in [(15,'Ensuring there are no obstacles in fire escape routes'),(16,'Checking that fire doors are easily opened'),(17,'Showing staff how to look after each other'),(18,'Training staff to use fire extinguishers correctly'),(19,'Checking that staff are aware of evacuation points'),(20,'Checking that flammable liquids are properly stored')])+'</div>'
p3=title('Questions 21–22')+BADGE+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('21-22',21,22,'What are the <strong>TWO</strong> results that happen as elephants step on a farmer’s field?',[('A','Farmers moved away from the affected areas.'),('B','Some farmers’ homes were destroyed.'),('C','Farmers have less support for elephant conservation.'),('D','Farmers tried to protect their families.'),('E','Elephants became aggressive towards the farmers.')])+\
 title('Questions 23–24',' style="margin-top:22px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('23-24',23,24,'What <strong>TWO</strong> impacts could be made by bees to elephants?',[('A','They can hurt the skin of the adult elephants.'),('B','They like to attack the sensitive parts of the elephants.'),('C','Elephants are not afraid of bees.'),('D','Young elephants are affected negatively.'),('E','They have little effect on elephants.')])+\
 title('Questions 25–30',' style="margin-top:22px"')+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(25,'What is result of the experiment of hanging a container of bees by the farms?',[('A','The trees with bees were trampled down by elephants.'),('B','The elephants started to look for the trees with bees.'),('C','It can be used for protecting farmer’s crops.')])+\
 mcq(26,'How did the elephants respond to the audio recording of bees?',[('A','They were not aware of the danger.'),('B','They ran away quickly and kept looking back.'),('C','They stopped and looked for the source of the sound.')])+\
 mcq(27,'The reason why one herd of elephants didn’t run away',[('A','They didn’t hear the sound clearly.'),('B','They never had the experience before.'),('C','They didn’t pay attention to the recording.')])+\
 mcq(28,'What surprised the researchers when elephants heard the recording?',[('A','Some elephants reacted to it immediately.'),('B','They were scared for only 10 seconds.'),('C','Most elephants didn’t take any action.')])+\
 mcq(29,'What is the drawback of the application of bee recording?',[('A','Finding suitable power to run the device.'),('B','Training suitable people to set out the device.'),('C','The battery can’t last a long time.')])+\
 mcq(30,'What is the other effective method as a deterrent to elephants?',[('A','Hanging cowbells.'),('B','Setting up electric fences.'),('C','Growing chili peppers.')])
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Research on children’s humour</div>'+\
 sub('Aim of study')+line('• To find out what children laugh at school and at home, e.g. the types of %s told in the playground'%blank(31))+line('• Humour on television at home')+\
 sub('Methods')+line('• Children were interviewed at school in small %s.'%blank(32))+line('• A ‘humour diary’ was kept by some %s for six months.'%blank(33))+\
 sub('Main findings')+line('Children laugh:')+line('• When they don’t know what %s to take.'%blank(34))+line('• When people do things which don’t follow usual conventions.')+line('• When people, especially %s, look foolish.'%blank(35))+line('In games and role plays, laughter is connected with the opportunity to be %s.'%blank(36))+\
 sub('Other findings')+line('• What children find funny depends very little on their %s.'%blank(37))+line('• There has been little %s in children’s humour.'%blank(38))+line('Children still react positively to:')+line('• Humour shown in %s in the media.'%blank(39))+line('• Humour which is based on %s since they know it’s unreal.'%blank(40))+'</div>'

# replace panels
m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>',s,re.S)
if not m: sys.exit('panels anchor')
panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n\n</div></div>'%(p1,p2,p3,p4)
s=s[:m.start()]+panels+s[m.end():]

# answers
ANS="""const ANSWERS={
  1:['age'],2:['21.50','21.5'],3:['2','two'],4:['parking'],5:['Argentina'],6:['singing'],7:['piano'],8:['1922'],9:['comedy'],10:['talk'],
  11:['B'],12:['C'],13:['C'],14:['C'],15:['A'],16:['A'],17:['B'],18:['B'],19:['A'],20:['C'],
  '21-22':['C','E'],'23-24':['B','D'],25:['C'],26:['B'],27:['B'],28:['A'],29:['B'],30:['A'],
  31:['jokes','joke'],32:['groups'],33:['parents'],34:['action'],35:['adults'],36:['creative'],37:['gender'],38:['change'],39:['pictures'],40:['danger']
};"""
m=re.search(r'const ANSWERS=\{.*?\n\};',s,re.S)
if not m: sys.exit('ANSWERS anchor')
s=s[:m.start()]+ANS+s[m.end():]

# transcript
raw=open(trf,encoding='utf-8').read()
a=raw.index('Full Audio Script'); b=len(raw)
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
EV=[(1,r"People of any age can join",'any age'),(2,r"it's £21\.50",'£21.50'),(3,r"£2 off tickets",'£2'),(4,r"complimentary parking",'parking'),(5,r"set in Argentina",'Argentina'),(6,r"singing competition",'singing'),(7,r"accompany it on the piano",'piano'),(8,r"this was made in 1922",'1922'),(9,r"billed as a comedy",'comedy'),(10,r"talk afterwards given by the director",'talk'),
 (11,r"construction work is finished",'construction work is finished'),(12,r"alarm system has been replaced",'alarm system has been replaced'),(13,r"reluctant to activate",'reluctant to activate'),(14,r"stood right in front of the doors",'stood right in front of the doors'),
 (15,r"nothing blocking the way",'nothing blocking the way'),(16,r"on your to-do list",'to-do list'),(17,r"smoke inhalation",'smoke inhalation'),(18,r"how to handle the fire extinguishers",'fire extinguishers'),(19,r"make sure all staff are familiar",'make sure all staff are familiar'),(20,r"been resolved now",'resolved'),
 (21,r"don't feel like supporting elephant conservation",'don\'t feel like supporting elephant conservation'),(22,r"very hostile to humans",'hostile'),(23,r"target the sensitive areas",'sensitive areas'),(24,r"baby elephants, the calves",'calves'),
 (25,r"trampled down the trees that didn't",'trampled down the trees'),(26,r"kept turning their heads around",'kept turning their heads around'),(27,r"lacked any experience of bees",'lacked any experience of bees'),(28,r"within ten seconds",'within ten seconds'),(29,r"someone's got to set it all out",'someone\'s got to set it all out'),(30,r"hang cowbells",'cowbells'),
 (31,r"what sort of jokes",'jokes'),(32,r"each consisting of three or four children",'groups'),(33,r"asked the parents",'parents'),(34,r"what sort of action",'action'),(35,r"particularly if these are adults",'adults'),(36,r"link between laughter and being creative",'creative'),(37,r"children's gender",'gender'),(38,r"There hasn't been much change",'change'),(39,r"comes from pictures",'pictures'),(40,r"founded on some kind of danger",'danger')]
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

const GMAP={21:'21-22',22:'21-22',23:'23-24',24:'23-24'};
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
  [['21-22',21,22],['23-24',23,24]].forEach(([g,q1,q2])=>{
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
rep("[18,19,20].forEach(q=>{","[15,16,17,18,19,20].forEach(q=>{")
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
s=s.replace('October 2026 Test 2','October 2026 Test 9').replace('audio/listening/test-2.mp3','audio/listening/test-9.mp3')
open(out,'w',encoding='utf-8').write(s)
print('ok',len(s))
