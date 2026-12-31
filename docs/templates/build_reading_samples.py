import json,re,sys
SRC='/home/claude/ielts-mestrr-/www/reading/test-245.html'
s=open(SRC).read()
def tf(n,t,a,ev,kind='tfng'):
    L=['TRUE','FALSE','NOT GIVEN'] if kind=='tfng' else ['YES','NO','NOT GIVEN']
    return dict(number=n,text=t,options=[dict(letter=x,text=x) for x in L],type=kind,answer=a,ngNote=a=='NOT GIVEN',evidence=None if a=='NOT GIVEN' else ev)
def mcq(n,t,opts,a,ev):
    return dict(number=n,text=t,options=[dict(letter=l,text=x) for l,x in zip('ABCD',opts)],type='mcq',answer=a,ngNote=False,evidence=ev)
def comp(n,t,a,ev):
    return dict(number=n,text=t,options=[],type='completion',answer=a,ngNote=False,evidence=ev)
def hd(n,t,opts,a,ev):
    return dict(number=n,text=t,options=opts,type='matching_headings',answer=a,ngNote=False,evidence=ev)
def G(st,en,qt,ins,**k):
    d=dict(start=st,end=en,title=f'Questions {st}–{en}',questionType=qt,instructionSource='source-pdf',instruction=ins);d.update(k);return d
P1=["A. Bees have been kept by people for thousands of years, but only recently have scientists begun to study how a colony decides where to build a new home. When a hive becomes overcrowded, about half of the bees leave with the old queen and gather on a nearby branch. From there, several hundred scouts fly out to search for a suitable cavity.",
"B. Each scout returns and performs a dance on the surface of the cluster. The length of the dance shows how good the site is, and the direction of the dance points to its location. Scouts that found poor sites stop dancing sooner, so weaker choices slowly lose support.",
"C. Remarkably, the colony does not need a leader to make the final decision. Once about fifteen scouts are gathered at one site, the swarm treats this as a quorum and prepares to fly. The whole process usually takes only a few days.",
"D. Researchers have since applied the same idea to computer systems. Programs that copy the way scouts compare options have been used to route traffic on busy networks, although the method has not yet been tested on very large systems."]
H=[["i","A rule that tells the swarm when to act"],["ii","Why hives become too crowded"],["iii","How scouts report what they have found"],["iv","Human uses for an insect habit"],["v","The cost of keeping bees"],["vi","The search begins"]]
q1=[tf(1,"A colony of bees splits when its hive becomes too crowded.","TRUE","When a hive becomes overcrowded, about half of the bees leave with the old queen"),
tf(2,"Scouts that found poor sites dance for longer than other scouts.","FALSE","Scouts that found poor sites stop dancing sooner"),
tf(3,"Most swarms choose a site within one kilometre of the old hive.","NOT GIVEN",None),
tf(4,"The swarm takes only a few days to reach its decision.","TRUE","The whole process usually takes only a few days."),
hd(5,"Section A → ...............",H,"vi","several hundred scouts fly out to search for a suitable cavity"),
hd(6,"Section B → ...............",H,"iii","The length of the dance shows how good the site is, and the direction of the dance points to its location."),
hd(7,"Section C → ...............",H,"i","Once about fifteen scouts are gathered at one site, the swarm treats this as a quorum and prepares to fly."),
hd(8,"Section D → ...............",H,"iv","Researchers have since applied the same idea to computer systems."),
comp(9,"The old queen leaves the hive together with about ............... of the bees.","half","about half of the bees leave with the old queen"),
comp(10,"The ............... of the dance shows the quality of a site.","length","The length of the dance shows how good the site is"),
comp(11,"The swarm flies when a ............... is reached at one site.","quorum","the swarm treats this as a quorum and prepares to fly"),
mcq(12,"What do scouts do when they return to the cluster?",["They feed the queen.","They perform a dance.","They build a new hive.","They fight other scouts."],"B","Each scout returns and performs a dance on the surface of the cluster."),
mcq(13,"What is said about the computer applications?",["They have been widely adopted.","They copy the scouts' comparison of options.","They were invented before the bee research.","They work best on very large systems."],"B","Programs that copy the way scouts compare options have been used to route traffic")]
g1=[G(1,4,'true_false_not_given',"Do the following statements agree with the information given in Reading Passage 1?\nFor Questions 1–4, choose:\nTRUE — if the statement agrees with the information\nFALSE — if the statement contradicts the information\nNOT GIVEN — if there is no information about this"),
G(5,8,'matching_headings',"Reading Passage 1 has four sections, A–D.\nChoose the correct heading for each section from the list of headings below.\nWrite the correct number, i–vi, in boxes 5–8 on your answer sheet."),
G(9,11,'sentence_completion',"Complete the sentences below.\nChoose ONE WORD ONLY from the passage for each answer."),
G(12,13,'multiple_choice',"Choose the correct letter, A, B, C or D.")]
T1=dict(id='sample-swarm',source='Template sample',title='How Honeybees Choose a Home (sample)',durationMinutes=20,passage=P1,questions=q1,groups=g1)
P2=["Lighthouses were once the most important safety feature on any coast. Before electric lamps, keepers climbed the stairs every evening to light an oil flame behind a large glass lens.","The lens itself was a major advance. Instead of a single bright flame, a ring of glass prisms bent the light into one strong beam that could be seen from far out at sea.","Today most lighthouses are automatic and keepers are no longer needed. Many towers have been turned into museums, and some critics argue that this is the best use for them."]
q2=[tf(1,"Keepers lit the lamp every evening.","YES","keepers climbed the stairs every evening to light an oil flame","yesno"),
tf(2,"The writer believes that automatic lighthouses are less safe.","NOT GIVEN",None,"yesno"),
tf(3,"The writer says the glass lens was an important advance.","YES","The lens itself was a major advance.","yesno"),
tf(4,"Some critics think museums are a poor use for old towers.","NO","some critics argue that this is the best use for them","yesno"),
comp(5,"A ring of glass ............... bent the light into a beam.","prisms","a ring of glass prisms bent the light into one strong beam"),
comp(6,"Before electric lamps, keepers lit an ............... flame.","oil","to light an oil flame behind a large glass lens"),
mcq(7,"Why are keepers no longer needed?",["Towers are museums.","Lighthouses are automatic.","Ships use no lights.","Lenses are cheaper."],"B","Today most lighthouses are automatic and keepers are no longer needed.")]
g2=[G(1,4,'yes_no_not_given',"Do the following statements agree with the views of the writer?\nYES if the statement agrees with the claims of the writer.\nNO if the statement contradicts the claims of the writer.\nNOT GIVEN if it is impossible to say what the writer thinks about this."),
G(5,6,'sentence_completion',"Complete the sentences below.\nChoose ONE WORD ONLY from the passage for each answer."),G(7,7,'multiple_choice',"Choose the correct letter, A, B, C or D.")]
T2=dict(id='sample-lighthouse',source='Template sample',title='The Lighthouse Keepers (sample)',durationMinutes=10,passage=P2,questions=q2,groups=g2)
EX1={"1":dict(ans="TRUE",question="ঝাঁক কি বেশি ভিড় হলে ভাগ হয়?",explanation="Passage-এ আছে hive overcrowded হলে অর্ধেক bee রানির সাথে বেরিয়ে যায়। তাই উত্তর TRUE।",tip="evidence বাক্যটি passage-এ হুবহু থাকতে হবে।")}
def build(T,EX,out):
    i=s.index('const TESTS');j=s.index('=',i)+1
    k=s.index('</script>',j)
    # end of array: use raw_decode
    arr,end=json.JSONDecoder().raw_decode(s[j:].lstrip()); off=len(s[j:])-len(s[j:].lstrip())
    e=j+off+end
    a=s[:j]+' '+json.dumps([T],ensure_ascii=False,indent=1)+s[e:]
    m=re.search(r'window\.EXPLAIN_DATA\s*=\s*\{',a[a.index('Optional 💡'):])
    st=a.index('Optional 💡')+m.start()
    obj,en=json.JSONDecoder().raw_decode(a[st+m.group().index('{')+st-st:][0:0] or a[st:].split('=',1)[1].lstrip())
    sp=a.index('=',st)+1; sp2=sp+len(a[sp:])-len(a[sp:].lstrip())
    a=a[:sp2]+json.dumps(EX,ensure_ascii=False,indent=1)+a[sp2+en:]
    a=a.replace('chooseTestTime("pdf-andrew-carnegie")','chooseTestTime("%s")'%T['id'])
    a=a.replace('IELTS REP: Andrew Carnegie: industrialist and philanthropist','IELTS REP: '+T['title'])
    open(out,'w').write(a)
build(T1,EX1,'/tmp/t/reading.html');build(T2,{},'/tmp/t/reading-sample-2.html')
