import json,subprocess,re
pdf='new_pdfs/How do plants talk to each other.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','4',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 14–26')[0].split('How do plants talk to each other?',1)[1]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l]
i0=next(i for i,l in enumerate(lines) if l.startswith('A In 1983'))
intro=' '.join(lines[:i0]);secs=[];cur=None
for l in lines[i0:]:
    if re.match(r'^[A-F] \S',l):
        cur=[l];secs.append(cur)
    else:cur.append(l)
P=[intro]
for s in secs:
    t=' '.join(s)
    t=re.sub(r'(\w)- (\w)',r'\1-\2',t)
    P.append(t[0]+'. '+t[2:])
assert len(P)==7,len(P)
H=[("i","Sending messages underground"),("ii","Potential advantages for farmers"),("iii","The widespread rejection of an idea"),("iv","One species accelerating growth in another"),("v","Some obstacles to plant communication"),("vi","Evidence leading to renewed belief in a theory"),("vii","New technologies which helped researchers"),("viii","A suggested benefit to the sender of plant communication")]
def mh(n,L,a,ev):return {"number":n,"text":"Paragraph "+L,"options":[list(h) for h in H],"type":"matching_headings","answer":a,"ngNote":False,"evidence":ev}
RR=[{"letter":l,"text":t} for l,t in zip("ABCDE",["Richard Karban","Ariel Novoplansky","David Johnson","Monica Gagliano","Carel ten Cate"])]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":RR,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mh(14,"A","iii","By the late 1980s, most ecologists felt that Schultz and Baldwin’s idea had been discredited."),
mh(15,"B","vi","a number of more carefully designed experiments began to yield convincing indications to the contrary"),
mh(16,"C","viii","VOC-based signaling between plants may have been favored because it enhances the ‘extended fitness’ of the sender by aiding related plants of the same species"),
mh(17,"D","i","distress signals can be passed through the plants’ roots"),
mh(18,"E","iv","chili plants growing next to fennel plants developed more quickly than seedlings grown with other chili plants"),
mh(19,"F","ii","Researchers believe that knowledge of this phenomenon could eventually be applied to agriculture, and lead to the cultivation of hardier crops"),
co(20,"Plants may send messages via their ______.","roots","distress signals can be passed through the plants’ roots"),
co(21,"conditions like a ______ around the first plant in each row","drought","conditions similar to those experienced in a drought"),
co(22,"the networks of ______ which connect the plants beneath the soil","fungi","the labyrinths of hair-like fungi that occur around the roots of most plants"),
co(23,"plant-eating insects called ______","aphids","broad bean plants were infested with aphids"),
mf(24,"It is likely that research into plant communication will one day help to improve our food supply.","C","applying our limited knowledge of plant-communication mechanisms to agriculture is a big jump, says Johnson"),
mf(25,"Plant communication could occur as a consequence of internal mechanisms intended to help a single plant.","A","The interplant signaling we see may be a result of plants co-opting that process."),
mf(26,"Attitudes towards plant communication have changed greatly in recent decades.","B","We now recognise that plants are capable of some very sophisticated exchanges of information with other plants.")]
LH="\n".join("%s. %s"%h for h in H)
G=[{"start":14,"end":19,"title":"Questions 14–19","questionType":"matching_headings","instructionSource":"source-pdf","instruction":"Reading Passage 2 has six paragraphs, A–F.\nChoose the correct heading for each paragraph from the list of headings below.\nWrite the correct number, i–viii, in boxes 14–19 on your Answer sheet.\n\nList of Headings\n"+LH},
{"start":20,"end":23,"title":"Questions 20–23","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each Answer.\nWrite your Answers in boxes 20–23 on your Answer sheet.","summaryTitle":"Plant communication research in Israel and Scotland","summaryTitleStyle":"center-bold",
"summaryText":"Plants may send messages via their {{20}} according to Ariel Novoplansky of Ben-Gurion University in Israel. In one study, Novoplansky’s team planted rows of garden peas, and created conditions like a {{21}} around the first plant in each row. The plants responded by closing the tiny holes on their leaf surfaces, known as pores. They then appeared to signal to other plants nearby, causing them to respond in a similar way.\nResearch at the University of Aberdeen in Scotland, meanwhile, has focused on the networks of {{22}} which connect the plants beneath the soil. These structures, which extract sugars from the plants and supply them with phosphorus and nitrogen, also seem to play a key role in plant communication.\nExperiments involving broad bean plants and plant-eating insects called {{23}} have also produced some interesting results.","renderMode":"numbered_tokens"},
{"start":24,"end":26,"title":"Questions 24–26","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Look at the following statements (Questions 24–26) and the list of researchers below.\nMatch each statement with the correct researcher, A–E.\nWrite the correct letter, A–E, in boxes 24–26 on your Answer sheet.","optionsTitle":"List of Researchers","options":RR}]
E={
14:("অনুচ্ছেদ A-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ A-তে বলা হয়েছে ১৯৮৩ সালে Schultz ও Baldwin-এর ধারণা গবেষকরা মানেননি, ফলাফল আবার পাওয়া কঠিন ছিল, আর ১৯৮০-র দশকের শেষে বেশিরভাগ বিজ্ঞানী ধারণাটিকে ‘discredited’ মনে করতেন। অর্থাৎ একটি ধারণার ব্যাপক প্রত্যাখ্যান, তাই উত্তর iii।","rejection, discredited, did not accept — এই শব্দগুলো প্রত্যাখ্যানের ইঙ্গিত দেয়।"),
15:("অনুচ্ছেদ B-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ B-তে বলা হয়েছে এক দশক পরে আরও সতর্কভাবে করা পরীক্ষায় বিপরীত প্রমাণ পাওয়া যায়: Karban-এর পরীক্ষায় ক্ষতিগ্রস্ত sagebrush-এর পাশে তামাক গাছ প্রতিরোধ ক্ষমতা পায়। অর্থাৎ পুরোনো ধারণার পক্ষে নতুন প্রমাণ, তাই উত্তর vi।","Evidence = প্রমাণ, renewed belief = আবার বিশ্বাস ফিরে আসা।"),
16:("অনুচ্ছেদ C-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ C-তে প্রশ্ন তোলা হয়েছে, একটি গাছ কেন অন্য গাছের জন্য সম্পদ খরচ করবে। একটি ব্যাখ্যা হলো, সংকেত পাঠানো গাছ একই প্রজাতির আত্মীয় গাছকে সাহায্য করে নিজের ‘extended fitness’ বাড়ায় (kin selection)। এটি প্রেরকের সম্ভাব্য উপকার, তাই উত্তর viii।","heading-এ sender থাকলে যে গাছ সংকেত পাঠায় তার উপকার খুঁজুন।"),
17:("অনুচ্ছেদ D-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ D-তে দেখানো হয়েছে বিপদের সংকেত গাছের শিকড়ের মাধ্যমে যায় এবং শিকড়ের চারপাশের fungi-র নেটওয়ার্কও সতর্কবার্তা পাঠানোর পথ। দুটোই মাটির নিচের যোগাযোগ, তাই উত্তর i।","underground = roots, fungi around roots, beneath the soil — একই ধারণার অন্য শব্দ।"),
18:("অনুচ্ছেদ E-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ E-তে Gagliano দেখান fennel-এর পাশে লাগানো chili গাছ অন্য chili-র সঙ্গে লাগানো চারার চেয়ে দ্রুত বেড়েছে। অর্থাৎ এক প্রজাতি অন্য প্রজাতির বৃদ্ধি দ্রুত করছে, তাই উত্তর iv।","accelerating growth = developed more quickly।"),
19:("অনুচ্ছেদ F-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ F-এর শুরুতে বলা হয়েছে এই জ্ঞান ভবিষ্যতে কৃষিতে কাজে লাগতে পারে এবং আরও শক্তিশালী ফসল চাষে সাহায্য করবে। তাই কৃষকদের সম্ভাব্য সুবিধা, উত্তর ii।","farmers শব্দ না থাকলেও agriculture, crops, cultivation দেখে বুঝুন।"),
20:("গাছ কীসের মাধ্যমে বার্তা পাঠাতে পারে?","অনুচ্ছেদ D-এর প্রথম বাক্যে আছে ‘distress signals can be passed through the plants’ roots’। তাই শূন্যস্থানে roots বসবে।","ONE WORD ONLY, তাই শুধু একটি শব্দ লিখুন।"),
21:("গবেষকরা প্রথম গাছের চারপাশে কেমন পরিস্থিতি তৈরি করেছিলেন?","অনুচ্ছেদ D-তে বলা হয়েছে প্রথম গাছটিকে ‘conditions similar to those experienced in a drought’ অর্থাৎ খরার মতো পরিস্থিতিতে রাখা হয়েছিল। তাই উত্তর drought।","similar to those experienced in = like a।"),
22:("Aberdeen-এর গবেষণা কোন নেটওয়ার্ক নিয়ে, যা মাটির নিচে গাছগুলোকে যুক্ত করে?","অনুচ্ছেদ D-তে আছে ‘the labyrinths of hair-like fungi that occur around the roots of most plants’। এই ছত্রাকের নেটওয়ার্ক গাছকে ফসফরাস ও নাইট্রোজেন দেয়, তাই উত্তর fungi।","networks কথাটি দেখে roots লিখবেন না, নেটওয়ার্কটি fungi-র।"),
23:("broad bean গাছে কোন ক্ষুদ্র উদ্ভিদভোজী পোকা ব্যবহার করা হয়েছিল?","অনুচ্ছেদ D-এর শেষে আছে ‘broad bean plants were infested with aphids – small herbivorous insects’। plant-eating = herbivorous, তাই উত্তর aphids।","insects নয়, নির্দিষ্ট নাম aphids লিখতে হবে।"),
24:("কোন গবেষক বলেছেন যে গবেষণা ভবিষ্যতে খাদ্য সরবরাহ উন্নত করবে?","অনুচ্ছেদ F-এ Johnson বলেন, কৃষিতে এই জ্ঞান প্রয়োগ করা বড় লাফ, কিন্তু এটি ‘on the horizon’ অর্থাৎ আসন্ন। তাই উত্তর C (David Johnson)।","agriculture = food supply, on the horizon = one day।"),
25:("কোন গবেষক বলেছেন গাছের যোগাযোগ একটি গাছের নিজের অভ্যন্তরীণ ব্যবস্থার ফল হতে পারে?","অনুচ্ছেদ C-তে Karban বলেন, ‘The interplant signaling we see may be a result of plants co-opting that process’। process বলতে গাছের নিজের ভেতরের সংকেত ব্যবস্থা বোঝানো হয়েছে, তাই উত্তর A (Richard Karban)।","internal mechanisms = within-plant signaling।"),
26:("কোন গবেষক বলেছেন গত কয়েক দশকে দৃষ্টিভঙ্গি অনেক বদলেছে?","অনুচ্ছেদ F-এ Novoplansky বলেন, ১৯৮০-র দশকের শেষে এসব ধারণা অদ্ভুত মনে হতো, কিন্তু এখন কোনো সন্দেহ নেই। তাই উত্তর B (Ariel Novoplansky)।","attitudes changed = আগে অদ্ভুত, এখন স্বীকৃত।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],"tip":v[2]} for k,v in E.items()}
S={"id":"pdf-how-plants-talk","title":"How Do Plants Talk to Each Other","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/how-plants-talk.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
