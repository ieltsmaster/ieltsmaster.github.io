import re,json,html
SRC='/home/claude/ielts-mestrr-/www/listening/test-401.html'
s=open(SRC).read()
def gap(n): return f'<span class="q-box">{n}</span><input class="blank" data-q="{n}" type="text" autocomplete="off" spellcheck="false">'
def fill(t): return re.sub(r'\[(\d+)\]',lambda m:gap(int(m.group(1))),html.escape(t,quote=False))
def head(a,b,ins): return f'<div class="section-title markable" style="margin-top:18px">Questions {a}–{b}</div><div class="section-meta"><span class="practice-badge">Practice this section only</span></div><div class="instructions markable">{ins}</div>'
def table(rows): return '<div style="overflow-x:auto"><table class="ftable"><tbody>'+''.join('<tr>'+''.join(f'<td>{fill(c)}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def notes(title,lines): return '<div class="notes-card markable"><div class="note-line">'+html.escape(title)+'</div>'+''.join(f'<div class="note-line">{fill(l)}</div>' for l in lines)+'</div>'
def mcq(n,q,opts): return f'<div class="mcq-block markable" data-q="{n}"><div class="mcq-q"><span class="q-box">{n}</span> {html.escape(q)}</div>'+''.join(f'<label class="mcq-option" onclick="selectMCQ(this,{n},\'{l}\')"><span class="letter">{l}</span><span class="text">{html.escape(o)}</span></label>' for l,o in zip('ABC',opts))+'</div>'
def multi(a,b,q,opts): 
    g=f'{a}-{b}'
    return f'<div class="multi-block markable" data-group="{g}" data-cap="2" data-n="2"><div class="mcq-q"><span class="q-box">{a}</span><span class="q-box">{b}</span><div class="mq-t">{html.escape(q)}</div></div>'+''.join(f'<label class="multi-option" onclick="toggleMulti(this,\'{g}\',\'{l}\')"><span class="check">✓</span><span class="text">{l}. {html.escape(o)}</span></label>' for l,o in zip('ABCDE',opts))+'</label></div>'.replace('</label></div>','</div>') if False else f'<div class="multi-block markable" data-group="{g}" data-cap="2" data-n="2"><div class="mcq-q"><span class="q-box">{a}</span><span class="q-box">{b}</span><div class="mq-t">{html.escape(q)}</div></div>'+''.join(f'<label class="multi-option" onclick="toggleMulti(this,\'{g}\',\'{l}\')"><span class="check">✓</span><span class="text">{l}. {html.escape(o)}</span></label>' for l,o in zip('ABCDE',opts))+'</div>'
def match(opts,items):
    h='<div class="match-block markable" data-block="m1"><div class="options-pool"><div class="hint">Tap an option first, then tap a blank below — or drag an option into a blank</div>'+''.join(f'<div class="opt-chip" data-val="{l}" draggable="true" onclick="pickChip(this,\'{l}\')">{l}. {html.escape(o)}</div>' for l,o in zip('ABCDEF',opts))+'</div><div class="match-area">'
    for n,t in items: h+=f'<div class="match-row markable"><span class="match-label"><span class="q-box">{n}</span> {html.escape(t)}</span><div class="drop-zone" data-q="{n}" onclick="selectDrop({n})">Drop answer here</div></div>'
    return h+'</div></div>'
def build(D,out):
    P=[]
    P.append('<div class="part-panel active" id="part1">'+head(1,10,'Complete the form below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+'<div class="notes-card markable"><div class="note-line">'+D['p1t']+'</div>'+table(D['p1'])+'</div></div>')
    P.append('<div class="part-panel" id="part2">'+head(11,20,'Complete the notes below.<br>Write <strong>NO MORE THAN TWO WORDS</strong> for each answer.')+notes(D['p2t'],D['p2'])+'</div>')
    p3=head(21,26,'Choose the correct letter, A, B or C.')+''.join(mcq(n,q,o) for n,q,o in D['p3'])
    p3+=head(27,28,'Choose <strong>TWO</strong> letters, <strong>A-E</strong>.')+multi(27,28,*D['m1'])+head(29,30,'Choose <strong>TWO</strong> letters, <strong>A-E</strong>.')+multi(29,30,*D['m2'])
    P.append('<div class="part-panel" id="part3">'+p3+'</div>')
    p4=head(31,36,'Complete the table below.<br>Write <strong>NO MORE THAN TWO WORDS</strong> for each answer.')+'<div class="notes-card markable"><div class="note-line">'+D['p4t']+'</div>'+table(D['p4'])+'</div>'+head(37,40,D['mq']+'<br>Choose <strong>FOUR</strong> answers from the box and write the correct letter, <strong>A-F</strong>.')+match(D['mo'],D['mi'])
    P.append('<div class="part-panel" id="part4">'+p4+'</div>')
    a=s.index('<div class="part-panel active" id="part1">');b=s.index('</div></div>\n\n<div class="bottom-bar"')
    x=s[:a]+'\n\n'.join(P)+'\n'+s[b:]
    A='const ANSWERS={\n'+',\n'.join(f'  {json.dumps(k) if isinstance(k,str) else k}:{json.dumps(v)}' for k,v in D['ans'])+'\n};'
    i=x.index('const ANSWERS');j=x.index('};',i)+2;x=x[:i]+A+x[j:]
    i=x.index('const TRANSCRIPTS');j=x.index('\n',i);x=x[:i]+'const TRANSCRIPTS = '+json.dumps(D['tr'],ensure_ascii=False)+';'+x[j:]
    i=x.index('const AUDIO_URLS');j=x.index('\n',i);x=x[:i]+'const AUDIO_URLS='+json.dumps(D['audio'])+';'+x[j:]
    x=x.replace('IELTS Listening · Test 401','IELTS Listening · '+D['title']).replace('Recent Exam Test 1',D['title']).replace('listening/test-401.html',D['file'])
    x=re.sub(r'<title>[^<]*</title>','<title>IELTS Listening: '+D['title']+'</title>',x)
    open(out,'w').write(x)
def spk(t,who): return f"<span class='spk'>{who}:</span> {t}"
def tr(parts): 
    out={}
    for k,lines in parts.items():
        t=0;L=[{"t":0,"html":f"Part {k}"}]
        for ln in lines: t+=6;L.append({"t":float(t),"html":ln})
        out[k]=L
    return out
A=dict(title='Sample Test A',file='listening/sample-a.html',
p1t='Library Membership Form',
p1=[['Example Name:','Helen Brooks'],['Phone number:','[1] (mobile)'],['Email address:','helen@[2]'],['Street:','[3] Road'],['Membership type:','[4]'],['Start month:','[5]'],['Annual fee:','$[6]'],['Favourite books:','[7]'],['Collect from:','the [8] branch'],['Heard about us from:','a [9]'],['Also needs:','[10] access']],
p2t='The City Science Museum',
p2=['Visitor information','• open every day except [11]','• tickets are cheaper on [12] afternoons','• children under five enter [13]','Special exhibitions','• the dinosaur hall has a new [14]','• the space gallery is closed for [15]','• the workshop for teenagers is about [16]','Facilities','• a [17] sells hot food','• lockers cost one [18] coin','• the [19] is on the second floor','• a free [20] leaves from the main door'],
p3=[(21,'Why did the two students choose this topic?',['It was easy to research.','They had both visited the site.','Their tutor suggested it.']),(22,'What problem did they have with the survey?',['Too few people replied.','The questions were unclear.','It took too long to analyse.']),(23,'What do they decide about the introduction?',['Make it shorter.','Add a graph.','Rewrite the first line.']),(24,'The tutor thinks the results section',['needs more examples.','is well organised.','repeats earlier points.']),(25,'How will they practise the presentation?',['In front of friends.','By recording it.','In an empty room.']),(26,'When is the deadline?',['Monday.','Wednesday.','Friday.'])],
m1=('Which TWO things did the students find useful in the library?',['the quiet rooms','the printers','the online journals','the group tables','the café']),
m2=('Which TWO changes will they make to the slides?',['use larger text','add photos','remove the table','change the colours','add a summary']),
p4t='Renewable Energy Sources',
p4=[['Solar','panels on roofs','no [31] produced','weak in [32]'],['Wind','turbines on hills','cheap to run','some people dislike the [33]'],['Hydro','dams on rivers','provides steady [34]','changes the [35] of rivers'],['Tidal','barriers in estuaries','very predictable','high [36] cost']],
mq='What does the speaker say about each project?',mo=['already finished','too expensive','popular with locals','still being planned','criticised by experts','winning an award'],mi=[(37,'Harbour wind farm'),(38,'Hill solar park'),(39,'River dam'),(40,'Tidal barrier')],
ans=[(1,["0770090123"]),(2,["mailbox.com"]),(3,["Station"]),(4,["student"]),(5,["April"]),(6,["35"]),(7,["history"]),(8,["north"]),(9,["friend"]),(10,["wheelchair"]),(11,["Monday"]),(12,["Tuesday"]),(13,["free"]),(14,["robot"]),(15,["repairs"]),(16,["robotics"]),(17,["café","cafe"]),(18,["pound"]),(19,["library"]),(20,["bus"]),(21,["B"]),(22,["A"]),(23,["C"]),(24,["B"]),(25,["B"]),(26,["C"]),("27-28",["C","D"]),("29-30",["A","E"]),(31,["pollution"]),(32,["winter"]),(33,["noise"]),(34,["power"]),(35,["flow"]),(36,["building"]),(37,["A"]),(38,["D"]),(39,["E"]),(40,["F"])],
audio=[f'audio/sample-a-part{i}.mp3' for i in (1,2,3,4)],
tr=tr({"1":["<span class='spk'>Clerk:</span> Good morning, library membership. How can I help?","<span class='spk'>Helen:</span> I'd like to join. My mobile is 0 7 7 0 0 9 0 1 2 3."],"2":["<span class='spk'>Guide:</span> Welcome to the City Science Museum. We are open every day except Monday."],"3":["<span class='spk'>Tom:</span> Why did we choose this topic, Anna?","<span class='spk'>Anna:</span> Our tutor suggested it."],"4":["<span class='spk'>Lecturer:</span> Today we look at renewable energy sources."]}))
Bd=dict(A)
Bd.update(title='Sample Test B',file='listening/sample-b.html',p1t='Cycling Club Registration',
p1=[['Example Name:','Daniel Ross'],['Phone number:','[1]'],['Email address:','daniel@[2]'],['Address:','[3] Lane'],['Level:','[4]'],['Rides per week:','[5]'],['Fee:','£[6] per month'],['Bike type:','a [7] bike'],['Meeting point:','the [8] car park'],['Day:','[9]'],['Must bring:','a [10]']],
p2t='Riverside Nature Reserve',p2=['Opening times','• open from [11] a.m.','• closed on [12] in winter','Wildlife','• rare [13] nest near the lake','• [14] can be seen at dusk','• a hide for watching [15] is by the east gate','Tours','• guided walks last [16] hours','• tours start from the [17]','• tickets cost [18] pounds','• booking is online or by [19]','• dogs must be on a [20]'],
p4t='Types of Public Transport',p4=[['Bus','flexible routes','cheap tickets','slow in [31]'],['Tram','fixed rails','fast and [32]','costly to [33]'],['Metro','underground','very high [34]','needs [35] stations'],['Ferry','across water','good [36] views','depends on weather']],
ans=[(1,["0771234567"]),(2,["webmail.com"]),(3,["Mill"]),(4,["beginner"]),(5,["two"]),(6,["20"]),(7,["road"]),(8,["lake"]),(9,["Sunday"]),(10,["helmet"]),(11,["8"]),(12,["Tuesdays"]),(13,["swans"]),(14,["bats"]),(15,["birds"]),(16,["two"]),(17,["visitor centre","visitor center"]),(18,["12"]),(19,["phone"]),(20,["lead"]),(21,["A"]),(22,["B"]),(23,["A"]),(24,["C"]),(25,["C"]),(26,["B"]),("27-28",["A","B"]),("29-30",["B","D"]),(31,["traffic"]),(32,["quiet"]),(33,["build"]),(34,["capacity"]),(35,["underground"]),(36,["scenic"]),(37,["B"]),(38,["A"]),(39,["C"]),(40,["F"])],
audio=[f'audio/sample-b-part{i}.mp3' for i in (1,2,3,4)],
tr=tr({"1":["<span class='spk'>Secretary:</span> Cycling club, how can I help?","<span class='spk'>Daniel:</span> I'd like to register. My number is 0 7 7 1 2 3 4 5 6 7."],"2":["<span class='spk'>Ranger:</span> The reserve opens at eight each morning."],"3":["<span class='spk'>Sara:</span> Which topic did you pick?","<span class='spk'>Mark:</span> Public transport."],"4":["<span class='spk'>Speaker:</span> Let us compare different kinds of public transport."]}))
build(A,'/tmp/t/listening.html');build(Bd,'/tmp/t/listening-sample-2.html')
