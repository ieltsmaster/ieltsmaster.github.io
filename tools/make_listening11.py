#!/usr/bin/env python3
"""Builds www/mock/listening/test-11.html from test-10.html (mock listening) + Test 11 data (PDF 'October 2026 Test 6').
usage: make_listening11.py <map.png> <transcript_raw.txt>"""
import sys,re,json,base64,io,html as H
from PIL import Image
mapimg,trf=sys.argv[1:3]
s=open('www/mock/listening/test-10.html',encoding='utf-8').read()
def rep(a,b):
    global s
    if a not in s: sys.exit('ANCHOR NOT FOUND: '+a[:80])
    s=s.replace(a,b)
def blank(q,w=None):
    st=' style="min-width:%dpx"'%w if w else ''
    return '<span class="q-box">%d</span><input class="blank" data-q="%d" type="text" autocomplete="off" spellcheck="false"%s>'%(q,q,st)
def line(t): return '<div class="note-line">%s</div>'%t
def sub(t): return '<div class="subheading">%s</div>'%t
def mcq(q,text,opts):
    h='<div class="mcq-block" data-q="%d"><div class="mcq-q"><span class="q-box">%d</span> %s</div>'%(q,q,text)
    for L,t in opts: h+='<label class="mcq-option" onclick="selectMCQ(this,%d,\'%s\')"><span class="letter">%s</span><span class="text">%s</span></label>'%(q,L,L,t)
    return h+'</div>'
def title(t,extra=''): return '<div class="section-title"%s>%s</div>'%(extra,t)
INS=lambda t:'<div class="instructions markable">%s</div>'%t
BADGE='<div class="section-meta"><span class="practice-badge">Practice this section only</span></div>'
def matchblock(ident,rows,opts,hint='Tap an option first, then tap a blank above — or drag an option into a blank'):
    h='<div class="match-block" data-block="%s"><div class="match-area">'%ident
    for q,l in rows:
        h+='<div class="match-row markable"><span class="match-label"><span class="q-box">%d</span> %s</div>'%(q,l) if False else '<div class="match-row markable"><span class="match-label"><span class="q-box">%d</span> %s</span><div class="drop-zone" data-q="%d" onclick="selectDrop(%d)">Drop answer here</div></div>'%(q,l,q,q)
    h+='</div><div class="options-pool"><div class="hint">%s</div>'%hint
    for L_,tx in opts:
        h+='<div class="opt-chip" data-val="%s" draggable="true" onclick="pickChip(this,\'%s\')">%s. %s</div>'%(L_,L_,L_,tx)
    return h+'</div></div>'
def letterrow(q,label,letters):
    btns=''.join('<button type="button" class="letter-btn no-hl" data-val="%s" onclick="selectLetter(%d,\'%s\',this)">%s</button>'%(L_,q,L_,L_) for L_ in letters)
    return '<div class="map-q-row markable"><span class="label"><span class="q-box">%d</span> %s</span><div class="letter-opts no-hl" data-q="%d">%s</div></div>'%(q,label,q,btns)
b=io.BytesIO(); Image.open(mapimg).convert('RGB').save(b,'JPEG',quality=88,optimize=True)
IMG='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()

p1=title('Questions 1–10')+BADGE+INS('Complete the form below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+\
 '<div class="notes-card markable"><div class="heading">Building Work at Sally\'s House</div>'+line('<b>Address:</b> 15 Hill Street')+\
 sub('Contact Information')+line('Name: Sally %s'%blank(1))+line('Phone: 027 584 6613')+\
 sub('Kitchen')+line('• Needs a bigger window')+line('• The kitchen is too hot – fit a %s'%blank(2))+\
 sub('Bathroom')+line('• Put in a %s on the back wall.'%blank(3))+line('• Decide the %s of the small tiles later.'%blank(4))+\
 sub('Outside')+line('• Put a higher %s in the garden.'%blank(5))+line('• Put a new %s on the garage door.'%blank(6))+line('• Fix the roof – it was damaged by a %s.'%blank(7))+line('• Fit a new rain gutter made of %s.'%blank(8))+\
 sub('Other Information')+line('Start date: %s'%blank(9))+line('Security code: %s'%blank(10))+'</div>'
p2=title('Questions 11–16')+BADGE+INS('Which special feature does each of the following cooking tours and classes have?<br>Choose <strong>SIX</strong> answers from the box and write the correct letter, <strong>A–H</strong>, next to Questions 11–16.')+\
 matchblock('m1',[(11,'Northern California'),(12,'Italy'),(13,'New Orleans'),(14,'Budget Feasts'),(15,'Cooking for Two'),(16,'Variations on a Theme')],[('A','Cook with one particular ingredient'),('B','Learn about food history'),('C','Have individual cooking lessons'),('D','Make meals for college students'),('E','Prepare healthy meals'),('F','Go on a guided walking tour'),('G','Making time-saving meals'),('H','Go on an afternoon bus tour')])+\
 title('Questions 17–20',' style="margin-top:22px"')+INS('Label the map below.<br>Choose the correct letter, <strong>A–J</strong>, next to Questions 17–20.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="Map of the Culinary School"></div>'%IMG+\
 ''.join(letterrow(q,l,'ABCDEFGHIJ') for q,l in [(17,'Oven'),(18,'Refrigerator'),(19,'Demonstration kitchen'),(20,'Utensil cabinet')])+'</div>'
p3=title('Questions 21–26')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(21,'Why is Fiona keen to organise a debate?',[('A','She has attended debates in other departments.'),('B','She organised debates while at secondary school.'),('C','She has talked about debating with a friend.')])+\
 mcq(22,'Fiona says that an advantage of debating is that it can',[('A','help students to form opinions.'),('B','improve students\' listening skills.'),('C','develop students\' self-confidence.')])+\
 mcq(23,'How will the debate topic be selected?',[('A','Daniel and Fiona will ask the lecturer to choose one from a list.'),('B','The other students will select one of Daniel and Fiona\'s suggestions.'),('C','Daniel and Fiona will collect suggestions from the other students.')])+\
 mcq(24,'Fiona and Daniel know the key to a successful debate is for students to',[('A','choose a topic that really involves them.'),('B','plan their speeches carefully.'),('C','be given positions to defend.')])+\
 mcq(25,'Daniel thinks it would be good for the students to be in two teams because it would',[('A','give everyone a chance to speak.'),('B','help students with less confidence.'),('C','share the workload between students.')])+\
 mcq(26,'What does the lecturer agree to do after the debate?',[('A','make comments on students\' written work.'),('B','help Daniel and Fiona to write a report.'),('C','set the students an essay on a different topic.')])+\
 title('Questions 27–30',' style="margin-top:22px"')+INS('What do they think of each of the following courses?<br>Choose <strong>FOUR</strong> answers from the box and write the correct letter, <strong>A–F</strong>, next to Questions 27–30.')+\
 matchblock('m2',[(27,'Understanding debating procedures'),(28,'Using body language'),(29,'Accessing resources'),(30,'Asking and answering questions')],[('A','Ask for suggestions'),('B','Give a handout of key points'),('C','Write on the board'),('D','Provide a photocopy of an article'),('E','Recommend a textbook'),('F','Give a demonstration')])
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Bird Surveying Techniques</div>'+\
 sub('The study by Cunningham in 1995')+line('It aimed to study birds which were %s in cities.'%blank(31))+\
 sub('Methodology')+line('• Researchers were able to %s rather than count the number of birds by some methods, such as random sampling.'%blank(32))+line('• Using a %s system to study birds\' companionship habits.'%blank(33))+line('• Research attached tags to birds\' legs to decide the %s over time.'%blank(34))+\
 sub('Findings')+line('• Birds tended to choose the same nesting site in which they were raised.')+line('• Human activities, e.g. %s, can be a disadvantage to bird reproduction.'%blank(35))+\
 sub('Measures taken by local organisation')+line('• To increase birds\' rate of %s in various ways.'%blank(36))+line('• To reduce the dangers caused by %s farms, e.g. colliding with turbines.'%blank(37))+\
 sub('The study by Conway in 2006')+line('• Researchers monitored the %s of birds\' nocturnal callings during flight.'%blank(38))+line('• %s were taken to listen to birds\' sounds.'%blank(39))+line('• Data could be collected through noise detection devices placed at a great %s.'%blank(40))+'</div>'
m=re.search(r'<div class="part-panel active" id="part1">.*?\n</div>\n\n</div></div>',s,re.S)
if not m: sys.exit('panels anchor')
panels='<div class="part-panel active" id="part1">\n%s\n</div>\n\n<div class="part-panel" id="part2">\n%s\n</div>\n\n<div class="part-panel" id="part3">\n%s\n</div>\n\n<div class="part-panel" id="part4">\n%s\n</div>\n\n</div></div>'%(p1,p2,p3,p4)
s=s[:m.start()]+panels+s[m.end():]
ANS="""const ANSWERS={
  1:['Keyworth'],2:['fan'],3:['shower'],4:['color','colour'],5:['gate'],6:['lock'],7:['storm'],8:['plastic'],
  9:['May the 8th','8th May','8 May','May 8th','May 8','May the eighth','8th of May','the 8th of May'],10:['AG4176','AG 4176','A-G 4176','AG-4176'],
  11:['C'],12:['H'],13:['F'],14:['G'],15:['E'],16:['A'],17:['H'],18:['F'],19:['D'],20:['B'],
  21:['C'],22:['A'],23:['B'],24:['A'],25:['C'],26:['A'],27:['B'],28:['D'],29:['A'],30:['C'],
  31:['protected'],32:['estimate'],33:['mapping'],34:['trends'],35:['pollution'],36:['survival'],37:['wind'],38:['frequency'],39:['recordings'],40:['distance']
};"""
m=re.search(r'const ANSWERS=\{.*?\n\};',s,re.S)
if not m: sys.exit('ANSWERS anchor')
s=s[:m.start()]+ANS+s[m.end():]
rep("const GMAP={39:'39-40',40:'39-40'};","const GMAP={};")
rep("[['39-40',39,40]].forEach(","[].forEach(")
rep("[11,12,13,14,15,27,28,29,30].forEach(q=>{","[17,18,19,20].forEach(q=>{")
rep("'Test 10'","'Test 11'")
s=s.replace('October 2026 Test 10','October 2026 Test 11')
# transcript
raw=open(trf,encoding='utf-8').read()
a=raw.index('AUDIO SCRIPT');bb=raw.index('ANSWER KEY');body=raw[a:bb]
paras=[];cur=''
for ln in body.split('\n'):
    ln=ln.strip().replace('\x0c','')
    if not ln: continue
    if ln.startswith('AUDIO SCRIPT'): continue
    if re.match(r'^Part \d – ',ln):
        if cur: paras.append(cur);cur=''
        paras.append(ln);continue
    cur=(cur+' '+ln).strip()
    if re.search(r'[.?!\]…]$',cur): paras.append(cur);cur=''
if cur: paras.append(cur)
sents=[]
for p in paras:
    if re.match(r'^Part \d – ',p): sents.append(p);continue
    for x in re.split(r'(?<=[.?!])\s+(?=[A-Z\[\'"])',p):
        x=x.strip()
        if x: sents.append(x)
EV=[(1,r"K-E-Y-W-O-R-T-H",'K-E-Y-W-O-R-T-H'),(2,r"How about a fan",'fan'),(3,r"fit a shower",'shower'),(4,r"choose a color",'color'),(5,r"the gate, it's too low",'gate'),(6,r"but the lock",'lock'),(7,r"in the storm",'storm'),(8,r"plastic will be fine",'plastic'),(9,r"May the eighth",'May the eighth'),(10,r"A-G four one seven six",'A-G four one seven six'),
(11,r"one-on-one classes with a master chef",'one-on-one classes'),(12,r"bus excursion is organized",'bus excursion'),(13,r"city tour on foot",'on foot'),(14,r"preparation time",'preparation time'),(15,r"nutritious and elegant",'nutritious'),(16,r"using a specific",'specific ingredient'),
(17,r"state-of-the-art oven",'oven'),(18,r"industrial-sized refrigerator",'refrigerator'),(19,r"large demonstration kitchen",'demonstration kitchen'),(20,r"utensil cabinet",'utensil cabinet'),
(21,r"one of my friends did",'one of my friends'),(22,r"what you truly believe",'what you truly believe'),(23,r"vote for the one they like best",'vote'),(24,r"strong opinions about",'strong opinions'),(25,r"organize everyone into two teams",'two teams'),(26,r"give some feedback on them",'feedback'),
(27,r"hand that out",'hand that out'),(28,r"make some copies",'make some copies'),(29,r"offer their own suggestions",'suggestions'),(30,r"list of points on the board",'board'),
(31,r"protected species in urban regions",'protected'),(32,r"they managed to estimate",'estimate'),(33,r"a mapping system",'mapping'),(34,r"assess the trends",'trends'),(35,r"pollution had contributed",'pollution'),(36,r"alarming survival rates",'survival'),(37,r"safety of birds from wind farms",'wind'),(38,r"calling frequency",'frequency'),(39,r"recordings of the sounds",'recordings'),(40,r"recorded from a distance",'distance')]
lines=[];t=3.0;used=set()
for sx in sents:
    h=H.escape(sx,quote=False);tags=[]
    for q,rx,ans in EV:
        if q in used: continue
        if re.search(rx,sx):
            used.add(q);i=h.lower().find(H.escape(ans,quote=False).lower())
            if i>=0: h=h[:i]+'<strong>'+h[i:i+len(ans)]+'</strong>'+h[i+len(ans):]
            tags.append(q)
    if tags: h="<span class='answer-evidence'>%s</span> "%h+' '.join("<span class='q-evidence-tag'>Q%d</span>"%q for q in tags)
    lines.append({'t':int(t),'html':h})
    w=len(sx.split());t+=max(1.2,w/2.6)
    if re.search(r'(look at questions|check your answers)',sx,re.I): t+=25 if 'look at' in sx else 40
print('evidence missing:',[q for q,_,_ in EV if q not in used])
TR='const TRANSCRIPTS = '+json.dumps({'1':lines},ensure_ascii=False)+';'
m=re.search(r'const TRANSCRIPTS = \{.*?\};\n',s,re.S)
if not m: sys.exit('TR anchor')
s=s[:m.start()]+TR+'\n'+s[m.end():]
open('www/mock/listening/test-11.html','w',encoding='utf-8').write(s)
print('ok',len(s))
