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
def imgurl(path):
    b=io.BytesIO(); Image.open(path).convert('RGB').save(b,'JPEG',quality=88,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
IMG_MAP=imgurl('/tmp/t10/im-000.png'); IMG_DIA=imgurl('/tmp/t10/im-001.png')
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
p1=title('Questions 1–5')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+\
 '<div class="notes-card markable"><div class="heading">Get Away Tours</div>'+line('• Office hours: 10am to 7pm')+line('• Cost of cheapest tour per person is $ %s (this month only)'%blank(1))+line('• Price includes accommodation and meals')+line('• The number of bicycle trips to choose from is %s'%blank(2))+line('• Most tours last a %s'%blank(3))+line('• This company offers %s holidays as well as bicycling'%blank(4))+line('• Travellers start their trips on %s'%blank(5))+'</div>'+\
 title('Questions 6–10',' style="margin-top:24px"')+INS('Complete the table below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+\
 '<div class="notes-card markable" style="overflow-x:auto"><table class="ftable"><thead><tr><th>Tour</th><th>Number of nights</th><th>Terrain</th><th>Other attractions</th><th>Accommodation</th></tr></thead><tbody>'+\
 '<tr><td>Eastern United States</td><td>%s</td><td>Riverside and %s trails</td><td>Beautiful homes and %s</td><td>Hotels</td></tr>'%(blank(6),blank(7),blank(8))+\
 '<tr><td>Southern California</td><td>Ten</td><td>Mountain trail and %s roads</td><td>Inviting food and good weather</td><td>Hotels and a %s</td></tr>'%(blank(9),blank(10))+'</tbody></table></div>'
p2=title('Questions 11–15')+BADGE+INS('Label the map below.<br>The map has nine labels, <strong>A–I</strong>.<br>Write the correct letter, <strong>A–I</strong>, next to Questions 11–15.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="Map of Fitchton Railway Station"></div>'%IMG_MAP+\
 ''.join(letterrow(q,l,'ABCDEFGHI') for q,l in [(11,'Bike racks'),(12,'Luggage lockers'),(13,'Chemist’s'),(14,'Toilet'),(15,'News agency')])+'</div>'+\
 title('Questions 16–20',' style="margin-top:22px"')+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(16,'Where could the passengers see the exhibition?',[('A','In the town library'),('B','In Fitchton college'),('C','In the station')])+\
 mcq(17,'What is the best gift for passengers to buy and bring home?',[('A','Local food'),('B','Clothing'),('C','Jewelry')])+\
 mcq(18,'Where can passengers buy souvenir postcards?',[('A','In the museum'),('B','In the shop'),('C','In the college')])+\
 mcq(19,'What will the old cinema be converted to?',[('A','A housing area'),('B','A new theatre'),('C','A shop')])+\
 mcq(20,'Who is the statue in the train station modeled after?',[('A','A poet'),('B','An engineer'),('C','A politician')])
p3=title('Questions 21–26')+BADGE+INS('What is said about each of the following experiments?<br>Choose <strong>SIX</strong> answers from the box and write the correct letter, <strong>A–H</strong>, next to Questions 21–26.')+\
 matchblock('m1',[(21,'Steam engine'),(22,'Breakfast cereals'),(23,'Bouncing balls'),(24,'Making paper'),(25,'Tie-dyeing'),(26,'Glue from milk')],[('A','Very boring'),('B','Too difficult'),('C','Specialised equipment needed'),('D','Very expensive'),('E','Immediate results'),('F','Useful practice for maths'),('G','Cheap to do'),('H','Takes longer than usual to do')])+\
 title('Questions 27–30',' style="margin-top:22px"')+INS('Label the diagram below.<br>Write the correct letter, <strong>A–G</strong>, next to Questions 27–30.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="Diagram"></div>'%IMG_DIA+\
 ''.join(letterrow(q,l,'ABCDEFG') for q,l in [(27,'Metal container'),(28,'Integral strainer'),(29,'Drip tip'),(30,'Pottery container')])+'</div>'
p4=title('Questions 31–38')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Chimpanzee behaviours</div>'+\
 sub('Species')+line('• We can find Pan or Pan Troglodytes in West and Central Africa.')+line('• The Bonobo or Pan Paniscus are found in Democratic Republic of Congo.')+\
 sub('Current research')+line('• Rule out %s and biological factors.'%blank(31))+line('• Learn through %s of other chimps’ behaviour.'%blank(32))+\
 sub('Discoveries')+line('• The book The Third Chimpanzee by James Diamond discusses some physical features of chimpanzees.')+line('• The discovery reported by Jane Goodall suggests that chimpanzees know how to use %s.'%blank(33))+\
 sub('Chimpanzees in Senegal')+line('• Use spears sharpened with their teeth.')+line('• Can %s the shell of the coconut.'%blank(34))+line('• Use a %s hammer to crush nuts.'%blank(35))+line('• Are capable of learning %s and understanding human language.'%blank(36))+\
 sub('Sub-species')+line('• Bonobos live on the other side of %s.'%blank(37))+line('• Both of them are reducing alarmingly in population %s.'%blank(38))+'</div>'+\
 title('Questions 39–40',' style="margin-top:24px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('39-40',39,40,'Which <strong>TWO</strong> topics about chimpanzees will the students discuss next week?',[('A','They are slower than human in different ways.'),('B','They learn things by copying humans’ behaviour.'),('C','They develop behaviours generation by generation.'),('D','They have very strong ability of logical thinking.'),('E','They could be modified to adapt to the environment.')])

# replace panels
m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>',s,re.S)
if not m: sys.exit('panels anchor')
panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n\n</div></div>'%(p1,p2,p3,p4)
s=s[:m.start()]+panels+s[m.end():]

# answers
ANS="""const ANSWERS={
  1:['1100','1,100'],2:['36','thirty-six','thirtysix'],3:['week'],4:['walking'],5:['Tuesday'],6:['6','six'],7:['forest'],8:['gardens','garden'],9:['coastal'],10:['farm'],
  11:['G'],12:['E'],13:['B'],14:['F'],15:['D'],16:['A'],17:['A'],18:['C'],19:['A'],20:['C'],
  21:['B'],22:['G'],23:['F'],24:['A'],25:['H'],26:['E'],27:['D'],28:['F'],29:['G'],30:['C'],
  31:['genetic'],32:['observation'],33:['tools'],34:['open'],35:['stone'],36:['symbols'],37:['river'],38:['density'],'39-40':['B','C']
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
EV=[(1,r"one thousand one hundred dollars",'one thousand one hundred dollars'),(2,r"thirty-six different bicycling tours",'thirty-six'),(3,r"Most of them",'Most of them'),(4,r"walking tours",'walking'),(5,r"trips all begin on Tuesday",'Tuesday'),(6,r"just six n",'six'),(7,r"riverside and through the forest",'forest'),(8,r"see their gardens",'gardens'),(9,r"down to the coastal roads",'coastal'),(10,r"farm overlooking the sea",'farm'),
 (11,r"You can find a bike rack",'bike rack'),(12,r"find a luggage locker",'luggage locker'),(13,r"there's a chemist",'chemist'),(14,r"If you want to use the toilet",'toilet'),(15,r"The news agency is in the southeast",'southeast corner'),
 (16,r"art exhibition at the moment",'art exhibition'),(17,r"our local food is something I recommend",'local food'),(18,r"You can buy them in the community college",'community college'),(19,r"cannot compete against the new theater",'cannot compete against the new theater'),(20,r"a local government minister",'government minister'),
 (21,r"build a model of a steam engine",'steam engine'),(22,r"it wasn't expensive",'wasn\'t expensive'),(23,r"grasp of charts and graphs",'charts and graphs'),(24,r"it didn't engage them at all",'didn\'t engage them at all'),(25,r"over three classes",'three classes'),(26,r"feedback straight away",'feedback straight away'),
 (27,r"large container's made of metal",'metal'),(28,r"strainer which sits inside",'strainer'),(29,r"drip tip at the bottom",'drip tip'),(30,r"made of pottery",'pottery'),
 (31,r"once all biological and g",'biological and g'),(32,r"learn and adapt through observation",'observation'),(33,r"use of tools",'tools'),(34,r"open coconut shells",'open coconut shells'),(35,r"namely rocks",'rocks'),(36,r"learn and use symbols",'symbols'),(37,r"Congo River",'Congo River'),(38,r"decrease in population density",'population density'),(39,r"learn things t",'learn things t'),(40,r"next week's episode",'next week\'s episode')]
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

const GMAP={39:'39-40',40:'39-40'};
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
  [['39-40',39,40]].forEach(([g,q1,q2])=>{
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
rep("[18,19,20].forEach(q=>{","[11,12,13,14,15,27,28,29,30].forEach(q=>{")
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
s=s.replace('October 2026 Test 2','October 2026 Test 10').replace('audio/listening/test-2.mp3','audio/listening/test-10.mp3')
open(out,'w',encoding='utf-8').write(s)
print('ok',len(s))
