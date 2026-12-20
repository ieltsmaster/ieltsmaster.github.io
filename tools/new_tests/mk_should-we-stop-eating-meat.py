import json,subprocess,re
pdf='new_pdfs/_new/Should we stop eating meat.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('QUESTIONS 14')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith('You should spend') and l!='Should we stop eating meat?']
intro=[];secs=[];cur=None
for l in lines:
    m=re.match(r'^([A-I])\s+(\S.*)$',l)
    if m and (cur is None and m.group(1)=='A' or cur is not None and m.group(1)=="ABCDEFGHI"[len(secs)]):
        cur=[m.group(1)+'. '+m.group(2)];secs.append(cur)
    elif cur is None:intro.append(l)
    else:cur.append(l)
P=[' '.join(intro)]+[' '.join(s) for s in secs]
assert len(P)==10,len(P)
for p in P:
    assert not re.search(r'Questions|Choose|Complete the',p),p[:50]
LET="ABCDEFGHI"
MP=[{"letter":x,"text":x} for x in LET]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":MP,"type":"matching_paragraphs","answer":a,"ngNote":False,"evidence":ev}
R=[("A","Allison Leach"),("B","Tara Garnett"),("C","Annette Pinner"),("D","Helmut Haberl"),("E","Walter Falcon")]
OR=[{"letter":l,"text":t} for l,t in R]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":OR,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mp(14,"the suggestion that people may need to adapt to a different quality of meat","E","people would have to get used to chicken, for example, with less fat"),
mp(15,"a description of the way animals fed in the past","D","For most of human history, livestock grazed on land that wasn't suitable for ploughing"),
mp(16,"a prediction in regard to human demand for meat","H","by 2050, the world will need to more than double its production of meat"),
mp(17,"the potential consequences of a meat-free world for textile industries","F","Such a world would have to replace the 11 million tonnes of leather and 2 million tonnes of wool"),
co(18,"18. the frequent use of 18. ---------- in modern farming","irrigation","the common use of irrigation systems"),
co(19,"19. more so than 19. ---------- is","transport","agriculture creates more greenhouse gases than all methods of transport put together"),
co(20,"20. less 20. ---------- could be used for crops","land","the land currently required for crops would drop by an estimated 21 per cent"),
co(21,"21. chemical pollution, specifically in the form of 21. ----------","nitrogen","the nitrogen emitted from agricultural processes"),
co(22,"22. considerable 22. ---------- is caused by the demand for grazing land","erosion","livestock account for 55% of erosion"),
mf(23,"It is not possible to say that a vegetarian diet is right for everyone.","C","we do have to be careful about saying it would be the best solution if the whole world went vegetarian"),
mf(24,"It may be economically preferable to farm animals in limited space.","E","the ones you'll want to keep are the intensive ones"),
mf(25,"It does not make sense to give up meat without giving up dairy products too.","D","there is surely no practical reason to waste so much meat"),
mf(26,"Some animals can be fed in a way that allows waste to be recycled.","B","By giving them your leftovers, she says, they deal with your rubbish")]
G=[{"start":14,"end":17,"title":"Questions 14–17","questionType":"matching_information","instructionSource":"source-pdf","instruction":"Reading Passage 2 has nine paragraphs, A–I.\nWhich paragraph contains the following information?\nWrite the correct letter, A–I, in boxes 14–17 on your answer sheet."},
{"start":18,"end":22,"title":"Questions 18–22","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 18–22 on your answer sheet.","summaryTitle":"How does agriculture damage the environment?","summaryTitleStyle":"center-bold","renderMode":"numbered_tokens",
"summaryText":"Agriculture causes significant harm to the environment in a number of ways, including the frequent use of {{18}} in modern farming and the cutting down of trees. It is also responsible for the production of many greenhouse gases, more so than {{19}} is. However, it is livestock farming in particular that is most harmful, because cows, chickens and sheep, for example, are given vast quantities of grain which could be consumed by people instead. A meat-free diet would mean that actually less {{20}} could be used for crops. Far less chemical pollution, specifically in the form of {{21}} would also be released into the environment, especially if consumers cut out dairy and egg products as well as meat. In the US, there is clear evidence that considerable {{22}} is caused by the demand for grazing land, although there is no information on this from other countries."},
{"start":23,"end":26,"title":"Questions 23–26","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Look at the following statements (Questions 23–26) and the list of people below.\nMatch each statement with the correct person, A–E.\nWrite the correct letter, A–E, in boxes 23–26 on your answer sheet.","optionsTitle":"List of People","options":OR}]
E={
14:("এমন ইঙ্গিত যে মানুষকে ভিন্ন মানের মাংসে অভ্যস্ত হতে হতে পারে।","অনুচ্ছেদ E-তে বলা হয়েছে উচ্ছিষ্ট খাইয়ে মুরগি পালন করলে মানুষকে কম চর্বিযুক্ত মুরগির মাংসে অভ্যস্ত হতে হবে (get used to chicken with less fat)। adapt = get used to, তাই উত্তর E।","adapt = get used to; different quality = less fat।"),
15:("অতীতে প্রাণীরা কীভাবে খাবার খেত তার বর্ণনা।","অনুচ্ছেদ D-তে আছে মানব ইতিহাসের বেশিরভাগ সময় গবাদিপশু চাষের অযোগ্য জমিতে ঘাস খেত (grazed)। in the past = for most of human history, তাই উত্তর D।",""),
16:("মাংসের জন্য মানুষের চাহিদা নিয়ে একটি পূর্বাভাস।","অনুচ্ছেদ H-এ জাতিসংঘের অনুমান: ২০৫০ সালের মধ্যে মাংস উৎপাদন দ্বিগুণেরও বেশি করতে হবে। prediction = best guess, তাই উত্তর H।",""),
17:("মাংসহীন পৃথিবীর বস্ত্রশিল্পের ওপর সম্ভাব্য প্রভাব।","অনুচ্ছেদ F-এ বলা হয়েছে প্রাণীজাত পণ্য না থাকলে পোশাকে ব্যবহৃত চামড়া ও উলের বিকল্প খুঁজতে হবে। textile = পোশাক তৈরির শিল্প, তাই উত্তর F।",""),
18:("আধুনিক চাষে কীসের ঘন ঘন ব্যবহার পরিবেশের ক্ষতি করে?","অনুচ্ছেদ B-তে আছে ‘the common use of irrigation systems’। frequent = common। এক শব্দ লাগবে, তাই উত্তর irrigation।","ONE WORD ONLY, তাই শুধু irrigation।"),
19:("কৃষি কীসের চেয়ে বেশি গ্রিনহাউস গ্যাস তৈরি করে?","অনুচ্ছেদ B-তে বলা হয়েছে কৃষি ‘all methods of transport put together’-এর চেয়ে বেশি গ্রিনহাউস গ্যাস তৈরি করে। তাই উত্তর transport।",""),
20:("মাংসহীন খাদ্যাভ্যাসে ফসলের জন্য কম কী লাগবে?","অনুচ্ছেদ B-তে আছে vegan diet-এ ফসলের জন্য প্রয়োজনীয় land ২১ শতাংশ কমবে। তাই উত্তর land।",""),
21:("দুগ্ধজাত ও ডিম বাদ দিলে কোন রাসায়নিক দূষণ কমবে?","অনুচ্ছেদ C-তে আছে কৃষিকাজ থেকে নির্গত nitrogen জলপথ ও ভূমিতে ছড়ায়, আর দুধ ও ডিম বাদ দিলে এই দূষণ ৬০% কমবে। তাই উত্তর nitrogen।",""),
22:("চারণভূমির চাহিদার কারণে যুক্তরাষ্ট্রে কোন ক্ষতি হয়?","অনুচ্ছেদ C-তে আছে যুক্তরাষ্ট্রে ভূমিক্ষয়ের (erosion) ৫৫% গবাদিপশুর কারণে, বেশিরভাগই চারণভূমির জন্য বন কাটার ফলে। তাই উত্তর erosion।",""),
23:("নিরামিষ খাদ্যাভ্যাস সবার জন্য সঠিক, এমনটা বলা যায় না।","অনুচ্ছেদ F-এ Annette Pinner বলেছেন পুরো পৃথিবী নিরামিষভোজী হলে সেটাই সেরা সমাধান, এমন কথা বলতে আমাদের সতর্ক হতে হবে। তাই উত্তর C।",""),
24:("সীমিত জায়গায় পশু পালন অর্থনৈতিকভাবে বেশি লাভজনক হতে পারে।","অনুচ্ছেদ I-এ Walter Falcon বলেছেন রাখতে হলে intensive (ঘন) পশুপালন ব্যবস্থাই রাখা উচিত। intensive = সীমিত জায়গায় অনেক পশু, তাই উত্তর E।",""),
25:("দুগ্ধজাত পণ্য না ছেড়ে শুধু মাংস ছাড়ার কোনো মানে হয় না।","অনুচ্ছেদ G-তে Helmut Haberl বলেছেন দুধের জন্য গাভীকে প্রতি বছর বাছুর দিতে হয়, অর্ধেক পুরুষ বাছুর; এত মাংস নষ্ট করার কোনো বাস্তব কারণ নেই। তাই উত্তর D।",""),
26:("কিছু প্রাণীকে এমনভাবে খাওয়ানো যায় যাতে বর্জ্য পুনর্ব্যবহার হয়।","অনুচ্ছেদ E-তে Tara Garnett বলেছেন প্রাণীকে উচ্ছিষ্ট খাওয়ালে তারা আপনার আবর্জনা সামলায়, আর আপনি মাংস পান। waste recycled = deal with your rubbish, তাই উত্তর B।","")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-should-we-stop-eating-meat","title":"Should we stop eating meat?","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/should-we-stop-eating-meat.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
