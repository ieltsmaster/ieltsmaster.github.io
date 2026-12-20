import json,subprocess,re
pdf='new_pdfs/_new/The origin and development of applause.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 14')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and l!='A recent exam passage' and l!='The origin and development of applause']
intro=[];secs=[];cur=None
for l in lines:
    if re.fullmatch(r'[A-G]',l) and l=="ABCDEFG"[len(secs)]:
        cur=[l];secs.append(cur)
    elif cur is None:intro.append(l)
    else:cur.append(l)
def j(ls):
    return re.sub(r'(\w)- (\w)',r'\1-\2',' '.join(ls))
P=[j(intro)]+[s[0]+'. '+j(s[1:]) for s in secs]
assert len(P)==8,len(P)
for p in P:
    assert not re.search(r'Questions|Choose|Complete the|TRUE|YES\b|Dhaka',p),p[:50]
H=[("i","The impact of musical performance on the etiquette of applause"),("ii","The negative effects of applause on a kind of public performer"),("iii","The initial emergence of applause as a behaviour"),("iv","A form of applause that is more far-reaching than before"),("v","The use of applause by political figures to evaluate their own popularity"),("vi","How music can influence an audience's level of applause"),("vii","The different methods of applause employed in ancient times, besides clapping"),("viii","The re-emergence and disappearance of fake appreciation"),("ix","How the theatrical world copied the world of politics in giving applause"),("x","The use of applause in working out how popular an opponent was")]
def mh(n,L,a,ev):return {"number":n,"text":"Paragraph "+L,"options":[list(h) for h in H],"type":"matching_headings","answer":a,"ngNote":False,"evidence":ev}
OA=[{"letter":l,"text":t} for l,t in zip("ABCDE",["As a practice in France, it first appeared in the 16th century.","It did not become a widespread practice within France.","The cost of hire depended on the fame of the client.","Claqueurs were divided into different categories.","The practice did not exist beyond France."])]
q21="Which TWO of the following statements are true of the ‘claque’ in France?"
def mc(n,t,o,a,ev):return {"number":n,"text":t,"options":o,"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mh(14,"A","iii","During the time of the Roman Republic (509 BC–27 BC), the common way to end a play was for a chief actor to yell plaudite!"),
mh(15,"B","v","One of the chief methods they used to estimate their standing with the people was gauging the greetings they got when they entered the arena."),
mh(16,"C","x","The clapping was, he says, invaluable when assessing an adversary’s fortunes."),
mh(17,"D","vii","ranging from claps, to snaps (of the finger and thumb), to waves (of the edge of the toga)"),
mh(18,"E","viii","16th-century French poet Jean Daurat is credited with bringing back the Roman practice of hiring professional applauders."),
mh(19,"F","i","In the 18th century, symphonies and concerts became more serious, aligning themselves with the reverence and spirituality associated with religious ceremonies."),
mh(20,"G","iv","Our kind of applause matters more now, in many ways, because it is no longer momentary and short-lived but is far more permanent instead."),
mc(21,q21,OA,"A","16th-century French poet Jean Daurat is credited with bringing back the Roman practice of hiring professional applauders. In France, this group became known as a ‘claque’."),
mc(22,q21,OA,"D","The claque also underwent a kind of classification: rieurs (laughers) would laugh loudly at the jokes"),
co(23,"23. In the 18th century, people could show their superiority by understanding when either 23. ---------- or applause was appropriate.","silence","Knowing when to maintain silence, as well as when to clap, became a mark of sophistication"),
co(24,"24. Performers in the 18th century, in particular those working in the 24. ----------, no longer had a meaningful dialogue with their audiences.","opera","Applause became much less of a true dialogue with an audience, especially so with opera"),
co(25,"25. In the 19th century, applause was no longer offered as a 25. ---------- to performers.","reward","had become an expectation rather than the reward it used to be"),
co(26,"26. Nowadays, kinds of applause are considered 26. ---------- than those of the past.","more permanent","it is no longer momentary and short-lived but is far more permanent instead")]
LH="\n".join("%s. %s"%h for h in H)
G=[{"start":14,"end":20,"title":"Questions 14–20","questionType":"matching_headings","instructionSource":"source-pdf","instruction":"Reading Passage 2 has seven paragraphs, A–G.\nChoose the correct heading for each paragraph from the list of headings below.\nWrite the correct number, i–x, in boxes 14–20 on your answer sheet.\n\nList of Headings\n"+LH},
{"start":21,"end":22,"title":"Questions 21–22","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose TWO letters, A–E.\nWrite the correct letters in boxes 21 and 22 on your answer sheet.\n"+q21,"correctAnswers":["A","D"]},
{"start":23,"end":26,"title":"Questions 23–26","questionType":"sentence_completion","instructionSource":"source-pdf","instruction":"Complete the sentences below.\nChoose NO MORE THAN TWO WORDS from the passage for each answer.\nWrite your answers in boxes 23–26 on your answer sheet."}]
E={
14:("অনুচ্ছেদ A-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ A-তে রোমান প্রজাতন্ত্রের সময় নাটক শেষে প্রধান অভিনেতা plaudite! বলে দর্শকদের হাততালি দিতে উৎসাহিত করতেন, এবং পেশাদার হাততালিদাতা নিয়োগের প্রথাও শুরু হয়। অর্থাৎ হাততালি আচরণ হিসেবে কীভাবে শুরু হলো তার বর্ণনা, তাই উত্তর iii।","Initial emergence = কোনো কিছুর শুরু বা উৎপত্তি।"),
15:("অনুচ্ছেদ B-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ B-তে রোমান সম্রাটরা arena-তে প্রবেশের সময় হাততালির জোর, ছন্দ ও দৈর্ঘ্য দেখে নিজেদের জনপ্রিয়তা বুঝতেন, যাকে opinion poll-এর সঙ্গে তুলনা করা হয়েছে। তাই উত্তর v।","evaluate popularity = estimate their standing / gauge the people।"),
16:("অনুচ্ছেদ C-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ C-তে Cicero বন্ধুদের arena-র বাইরে পাঠিয়ে প্রতিপক্ষ কর্মকর্তারা কেমন অভ্যর্থনা পান তা লিখে রাখতেন। adversary = opponent, তাই উত্তর x।","B-তে নেতারা নিজেদের জনপ্রিয়তা মাপতেন; C-তে প্রতিদ্বন্দ্বীর জনপ্রিয়তা মাপা হতো।"),
17:("অনুচ্ছেদ D-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ D-তে বলা হয়েছে হাততালির পাশাপাশি আঙুলের তুড়ি (snaps) এবং toga-র প্রান্ত নাড়ানো (waves) দিয়েও প্রশংসা জানানো হতো। তাই উত্তর vii।","Besides clapping দেখলে snaps, waves-এর মতো বিকল্প পদ্ধতি খুঁজুন।"),
18:("অনুচ্ছেদ E-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ E-তে Jean Daurat রোমান পেশাদার হাততালিদাতার প্রথা ফিরিয়ে আনেন (re-emergence), আর পরে claque মানুষ কৌশল বুঝে ফেললে জনপ্রিয়তা হারায় (disappearance)। তাই উত্তর viii।","bringing back = re-emergence; falling out of fashion = disappearance।"),
19:("অনুচ্ছেদ F-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ F-তে ১৮শ শতকে সিম্ফনি ও কনসার্ট গম্ভীর হয়ে ওঠায় কখন নীরব থাকতে হবে আর কখন হাততালি দিতে হবে তা শেখা শিষ্টাচারে পরিণত হয়। তাই উত্তর i।","etiquette = শিষ্টাচার; do or don't, silence, when to clap খুঁজুন।"),
20:("অনুচ্ছেদ G-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ G-তে বলা হয়েছে ডিজিটাল দুনিয়ায় like, share, comment-এর মাধ্যমে হাততালি এখন ক্ষণস্থায়ী নয়, বরং অনেক বেশি স্থায়ী ও বিস্তৃত। তাই উত্তর iv।","far-reaching = প্রভাব ও বিস্তার আগের চেয়ে বেশি।"),
21:("ফ্রান্সের ‘claque’ সম্পর্কে সঠিক দুটি বক্তব্যের একটি।","অনুচ্ছেদ E-তে আছে ১৬শ শতকের ফরাসি কবি Jean Daurat রোমান প্রথা ফিরিয়ে আনেন এবং ফ্রান্সে এই দল claque নামে পরিচিত হয়। তাই A সঠিক। (উত্তর A ও D যেকোনো ক্রমে।)","B ভুল: ১৮২০-এর দশকে প্যারিসে এজেন্সি ছিল। C-তে ক্লায়েন্টের খ্যাতির কথা নেই। E ভুল: মিলান, ভিয়েনা, লন্ডনেও ছড়ায়।"),
22:("ফ্রান্সের ‘claque’ সম্পর্কে সঠিক দুটি বক্তব্যের অন্যটি।","অনুচ্ছেদ E-তে claque-কে rieurs (হাসিয়ে), pleureurs (কান্নার অভিনেতা) ও commissaires (কর্মকর্তা) শ্রেণিতে ভাগ করার কথা আছে। তাই D সঠিক।",""),
23:("১৮শ শতকে কীসের সঠিক সময় বুঝতে পারা মার্জিত রুচির পরিচয় ছিল?","অনুচ্ছেদ F-তে আছে কখন silence বজায় রাখতে হবে এবং কখন হাততালি দিতে হবে তা জানা sophistication-এর চিহ্ন ছিল। তাই উত্তর silence।","either ... or applause-এর বিপরীত অর্থের শব্দ খুঁজুন।"),
24:("১৮শ শতকে বিশেষ করে কোন ক্ষেত্রের শিল্পীরা দর্শকদের সঙ্গে অর্থপূর্ণ সংলাপ হারিয়েছিলেন?","অনুচ্ছেদ F-তে বলা হয়েছে হাততালি দর্শকের সঙ্গে প্রকৃত সংলাপ কম থাকল, বিশেষত opera-তে, যেখানে গায়করা এটিকে লেনদেনের অংশ মনে করতেন। তাই উত্তর opera।","in particular those working in-এর পরে কাজের ক্ষেত্রের নাম খুঁজুন।"),
25:("১৯শ শতকে হাততালি আর শিল্পীদের কী হিসেবে দেওয়া হতো না?","অনুচ্ছেদ F-তে আছে হাততালি ‘an expectation rather than the reward it used to be’ হয়ে গিয়েছিল। তাই উত্তর reward।",""),
26:("বর্তমানে হাততালির ধরন অতীতের তুলনায় কেমন বলে ধরা হয়?","অনুচ্ছেদ G-তে বলা হয়েছে আজকের হাততালি আর ক্ষণস্থায়ী নয়, বরং ‘far more permanent’। তুলনামূলক বাক্য (than), তাই উত্তর more permanent (দুই শব্দ)।","than থাকলে তুলনামূলক রূপ (more ...) লিখুন।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-origin-of-applause","title":"The origin and development of applause","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/origin-of-applause.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
