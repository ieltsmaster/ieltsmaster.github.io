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
b64=io.BytesIO(); im=Image.open(mapimg).convert('RGB'); im.save(b64,'JPEG',quality=88,optimize=True)
img='data:image/jpeg;base64,'+base64.b64encode(b64.getvalue()).decode()
def letterrow(q,label,letters):
    btns=''.join('<button type="button" class="letter-btn no-hl" data-val="%s" onclick="selectLetter(%d,\'%s\',this)">%s</button>'%(L_,q,L_,L_) for L_ in letters)
    return '<div class="map-q-row markable"><span class="label"><span class="q-box">%d</span> %s</span><div class="letter-opts no-hl" data-q="%d">%s</div></div>'%(q,label,q,btns)
def box(title_,items): return '<div class="notes-card markable"><div class="heading">%s</div>'%title_+''.join(line('<b>%s.</b> %s'%(a,b)) for a,b in items)+'</div>'
p1=title('Questions 1–10')+BADGE+INS('Complete the form below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+\
 '<div class="notes-card markable"><div class="heading">Address: 15 Hill Street</div>'+sub('Contact Information')+line('Name: Sally %s'%blank(1))+line('Phone: 027 584 6613')+\
 sub('Kitchen')+line('• Needs a bigger window')+line('• The kitchen is too hot – fit a %s'%blank(2))+\
 sub('Bathroom')+line('• Put in a %s on the back wall.'%blank(3))+line('• Decide the %s of the small tiles later.'%blank(4))+\
 sub('Outside')+line('• Put a higher %s in the garden.'%blank(5))+line('• Put a new %s on the garage door.'%blank(6))+line('• Fix the roof – it was damaged by a %s.'%blank(7))+line('• Fit a new rain gutter made of %s.'%blank(8))+\
 sub('Other Information')+line('Start date: %s'%blank(9,150))+line('Security code: %s'%blank(10,150))+'</div>'
p2=title('Questions 11–16')+BADGE+INS('Which special feature does each of the following cooking tours and classes have?<br>Choose <strong>SIX</strong> answers from the box and write the correct letter, <strong>A–H</strong>, next to Questions 11–16.')+\
 box('Special features',[('A','Cook with one particular ingredient'),('B','Learn about food history'),('C','Have individual cooking lessons'),('D','Make meals for college students'),('E','Prepare healthy meals'),('F','Go on a guided walking tour'),('G','Making time-saving meals'),('H','Go on an afternoon bus tour')])+\
 '<div class="notes-card">'+''.join(letterrow(q,l,'ABCDEFGH') for q,l in [(11,'Northern California'),(12,'Italy'),(13,'New Orleans'),(14,'Budget Feasts'),(15,'Cooking for Two'),(16,'Variations on a Theme')])+'</div>'+\
 title('Questions 17–20',' style="margin-top:22px"')+INS('Label the map below.<br>Choose the correct letter, <strong>A–J</strong>, next to Questions 17–20.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="Culinary School plan"></div>'%img+\
 ''.join(letterrow(q,l,'ABCDEFGHIJ') for q,l in [(17,'Oven'),(18,'Refrigerator'),(19,'Demonstration kitchen'),(20,'Utensil cabinet')])+'</div>'
p3=title('Questions 21–26')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(21,'Why is Fiona keen to organise a debate?',[('A','She has attended debates in other departments.'),('B','She organised debates while at secondary school.'),('C','She has talked about debating with a friend.')])+\
 mcq(22,'Fiona says that an advantage of debating is that it can',[('A','help students to form opinions.'),('B','improve students’ listening skills.'),('C','develop students’ self-confidence.')])+\
 mcq(23,'How will the debate topic be selected?',[('A','Daniel and Fiona will ask the lecturer to choose one from a list.'),('B','The other students will select one of Daniel and Fiona’s suggestions.'),('C','Daniel and Fiona will collect suggestions from the other students.')])+\
 mcq(24,'Fiona and Daniel know the key to a successful debate is for students to',[('A','choose a topic that really involves them.'),('B','plan their speeches carefully.'),('C','be given positions to defend.')])+\
 mcq(25,'Daniel thinks it would be good for the students to be in two teams because it would',[('A','give everyone a chance to speak.'),('B','help students with less confidence.'),('C','share the workload between students.')])+\
 mcq(26,'What does the lecturer agree to do after the debate?',[('A','make comments on students’ written work.'),('B','help Daniel and Fiona to write a report.'),('C','set the students an essay on a different topic.')])+\
 title('Questions 27–30',' style="margin-top:22px"')+INS('What do they think of each of the following courses?<br>Choose <strong>FOUR</strong> answers from the box and write the correct letter, <strong>A–F</strong>, next to Questions 27–30.')+\
 box('Options',[('A','Ask for suggestions'),('B','Give a handout of key points'),('C','Write on the board'),('D','Provide a photocopy of an article'),('E','Recommend a textbook'),('F','Give a demonstration')])+\
 '<div class="notes-card">'+''.join(letterrow(q,l,'ABCDEF') for q,l in [(27,'Understanding debating procedures'),(28,'Using body language'),(29,'Accessing resources'),(30,'Asking and answering questions')])+'</div>'
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Bird Surveying Techniques</div>'+\
 sub('The study by Cunningham in 1995')+line('It aimed to study birds which were %s in cities.'%blank(31))+sub('Methodology',True)+\
 line('• Researchers were able to %s rather than count the number of birds by some methods, such as random sampling.'%blank(32))+line('• Using a %s system to study birds’ companionship habits.'%blank(33))+line('• Research attached tags to birds’ legs to decide the %s over time.'%blank(34))+\
 sub('Findings',True)+line('• Birds tended to choose the same nesting site in which they were raised.')+line('• Human activities, e.g. %s, can be a disadvantage to bird reproduction.'%blank(35))+\
 sub('Measures taken by local organisation',True)+line('• To increase birds’ rate of %s in various ways.'%blank(36))+line('• To reduce the dangers caused by %s farms, e.g. colliding with turbines.'%blank(37))+\
 sub('The study by Conway in 2006')+line('• Researchers monitored the %s of birds’ nocturnal callings during flight.'%blank(38))+line('• %s were taken to listen to birds’ sounds.'%blank(39))+line('• Data could be collected through noise detection devices placed at a great %s.'%blank(40))+'</div>'

# replace panels
m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>',s,re.S)
if not m: sys.exit('panels anchor')
panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n\n</div></div>'%(p1,p2,p3,p4)
s=s[:m.start()]+panels+s[m.end():]

# answers
ANS="""const ANSWERS={
  1:['keyworth'],2:['fan'],3:['shower'],4:['color','colour'],5:['gate'],6:['lock'],7:['storm'],8:['plastic'],9:['may8','may8th','maythe8th','8may','8thmay','8','8th','may the 8th','8th may','8 may','may 8th','may 8'],10:['AG4176','AG 4176'],
  11:['C'],12:['H'],13:['F'],14:['G'],15:['E'],16:['A'],17:['H'],18:['F'],19:['D'],20:['B'],
  21:['C'],22:['A'],23:['B'],24:['A'],25:['C'],26:['A'],27:['B'],28:['D'],29:['A'],30:['C'],
  31:['protected'],32:['estimate'],33:['mapping'],34:['trends','trend'],35:['pollution'],36:['survival'],37:['wind'],38:['frequency'],39:['recordings','recording'],40:['distance']
};"""
m=re.search(r'const ANSWERS=\{.*?\n\};',s,re.S)
if not m: sys.exit('ANSWERS anchor')
s=s[:m.start()]+ANS+s[m.end():]

# transcript
raw=open(trf,encoding='utf-8').read()
a=raw.index('AUDIO SCRIPT'); b=raw.index('ANSWER KEY')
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
EV=[(1,r"It's Keyworth",'Keyworth'),(2,r"How about a fan",'fan'),(3,r"fit a shower",'shower'),(4,r"choose a color now",'color'),(5,r"the gate, it's too low",'gate'),(6,r"the lock, I'll replace",'lock'),(7,r"storm a couple of weeks ago",'storm'),(8,r"plastic will be fine",'plastic'),(9,r"let's say May the eighth",'May the eighth'),(10,r"A-G four one seven six",'A-G four one seven six'),
 (11,r"one-on-one classes",'one-on-one classes'),(12,r"bus excursion",'bus excursion'),(13,r"tour on foot led by a local chef",'on foot'),(14,r"Budget Feasts class",'Budget Feasts'),(15,r"nutritious and elegant",'nutritious'),(16,r"specific ingredient",'specific ingredient'),
 (17,r"state-of-the-art oven",'oven'),(18,r"industrial-sized refrigerator",'refrigerator'),(19,r"large demonstration kitchen",'demonstration kitchen'),(20,r"utensil cabinet",'utensil cabinet'),
 (21,r"one of my friends did",'one of my friends did'),(22,r"don't know what you truly believe",'truly believe'),(23,r"vote for the one they like",'vote for the one they like'),(24,r"strong opinions about",'strong opinions'),(25,r"save time for the main speakers",'save time for the main speakers'),(26,r"read them and report back",'read them and report back'),
 (27,r"make a summary of the main stages",'summary of the main stages'),(28,r"make some copies",'copies'),(29,r"offer their own suggestions",'own suggestions'),(30,r"put up a list of points on the board",'on the board'),
 (31,r"protected species",'protected'),(32,r"managed to estimate",'estimate'),(33,r"a mapping system",'mapping'),(34,r"assess the trends",'trends'),(35,r"pollution had contributed",'pollution'),(36,r"survival rates",'survival'),(37,r"wind farms",'wind'),(38,r"calling frequency",'frequency'),(39,r"took recordings",'recordings'),(40,r"from a distance",'distance')]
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
FT='.ftable{width:100%;border-collapse:collapse;font-size:14px}.ftable th,.ftable td{border:1px solid #e2e8f0;padding:7px 8px;text-align:left;vertical-align:top}.ftable th{background:#f1f5f9;font-size:13px}.ftable .blank{min-width:64px!important;width:84px;font-size:14px;padding:5px 7px}.ftable .q-box{margin:0 3px}'
rep('</style>',FT+css+'\n'+mcss.group(0)+'\n</style>')
# js
JS="""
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
rep("[18,19,20].forEach(q=>{","[11,12,13,14,15,16,17,18,19,20,27,28,29,30].forEach(q=>{")
REV="""  document.querySelectorAll('.mcq-block').forEach(blk=>{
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
s=s.replace('October 2026 Test 2','October 2026 Test 6').replace('audio/listening/test-2.mp3','audio/listening/test-6.mp3')
open(out,'w',encoding='utf-8').write(s)
print('ok',len(s))
