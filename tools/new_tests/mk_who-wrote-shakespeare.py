import json,subprocess,re
pdf='new_pdfs/_new/Who wrote Shakespeare\'s plays.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 14')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and l!="Who wrote Shakespeare's plays?"]
intro=[];secs=[];cur=None
for l in lines:
    m=re.match(r'^([A-G])\s+(\S.*)$',l)
    if m and ((cur is None and m.group(1)=='A') or (cur is not None and m.group(1)=="ABCDEFG"[len(secs)])):
        cur=[m.group(1)+'. '+m.group(2)];secs.append(cur)
    elif cur is None:intro.append(l)
    else:cur.append(l)
P=[' '.join(intro)]+[' '.join(s) for s in secs]
assert len(P)==8,len(P)
for p in P:
    assert not re.search(r'Questions|Choose|Complete the|TRUE|YES\b|Dhaka',p),p[:50]
LET="ABCDEFG"
MP=[{"letter":x,"text":x} for x in LET]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":MP,"type":"matching_paragraphs","answer":a,"ngNote":False,"evidence":ev}
R=[("A","Thomas Mendenhall"),("B","Ward Elliott and Robert Valenza"),("C","Professor Kate McLuskie"),("D","Dr Thomas Merriam"),("E","Dr Markus Dahl")]
OR=[{"letter":l,"text":t} for l,t in R]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":OR,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mp(14,"Uncertainty about why an author would wish to remain anonymous","C","Bacon's possible motivation for not wanting to be known as the author of such masterpieces is far from clear"),
mp(15,"A reference to the continuing popularity of Shakespeare's work","A","the works of the famous English dramatist William Shakespeare have lost none of their appeal"),
mp(16,"The reasons why a particular researcher's approach proved unsatisfactory","C","Mendenhall's biggest fault was perhaps simply that he was too far ahead of his time"),
mp(17,"Mention of the time when the use of stylometry was first proposed","B","The idea of using these basic scientific techniques to probe questions of authorship dates back to 1851"),
mp(18,"Support for the opinion that Shakespeare became more skilful as he grew older","G","Shakespeare as a hardworking professional who perfected his skills throughout his career"),
mp(19,"A similarity between Shakespeare and a scientist with exceptional ability","A","Shakespeare was a genius whose gift is no more suspicious than that of the physicist Albert Einstein"),
co(20,"in 20. ---------- with others","collaboration","Was he a lone genius or was his work the result of collaboration?"),
co(21,"invention of 21. ----------","computers","The text-crunching power of computers allows researchers to pinpoint phrases, words or even individual letters"),
co(22,"a so-called 22. ---------- of a writer","fingerprint","Pattern recognition techniques are then used to develop a 'fingerprint' for each author."),
mf(23,"People search for a more distinguished author because they cannot accept that a normal individual could write such brilliant plays.","C","I think these claims were driven initially by a sense that Shakespeare is too \"important\" to be an ordinary person"),
mf(24,"It should be possible to recognise writers by examining the number of letters in the words they use.","A","different authors might be identified through the frequency with which they used words of different lengths"),
mf(25,"The fact that Shakespeare's works are likely to have been altered over the years raises doubts about any stylometric analysis.","E","If they have been edited, amended or shortened, then the data from them is highly compromised"),
mf(26,"Analysis proves that Shakespeare's style differs from those of writers who have been suggested as the authors of the plays.","B","found that none of the claimants had a stylometric 'fingerprint' similar to that of Shakespeare")]
norm=lambda s:re.sub(r'\s+',' ',s).replace('\u2019',"'")
allp=norm(' '.join(P))
for q in Q:
    assert norm(q['evidence']) in allp or norm(q['evidence']).replace('"','"') in allp,q['number']
G=[{"start":14,"end":19,"title":"Questions 14–19","questionType":"matching_information","instructionSource":"source-pdf","instruction":"Reading Passage 2 has seven paragraphs, A–G.\nWhich paragraph contains the following information?\nNB: You may use any letter more than once.\nWrite the correct letter, A–G, in boxes 14–19 on your answer sheet."},
{"start":20,"end":22,"title":"Questions 20–22","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 20–22 on your answer sheet.","summaryTitle":"Stylometry","summaryTitleStyle":"center-bold","renderMode":"numbered_tokens",
"summaryText":"A key controversy is Shakespeare's relationships with other writers. It has always been uncertain whether he worked in {{20}} with others or not. To investigate this issue, literary experts traditionally looked at stylistic features such as the writer's choice of metaphor, although it was recognised that this choice may have been influenced by cultural factors.\n\nCurrent stylometric analysis has been made possible by the invention of {{21}}. These can identify different features of writing such as the frequency with which particular letters, words or phrases are used by different writers. By using stylometric analysis of particular characteristics and pattern recognition systems, a so-called {{22}} of a writer can be identified."},
{"start":23,"end":26,"title":"Questions 23–26","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Look at the following statements (Questions 23–26) and the list of people below.\nMatch each statement with the correct person, A–E.\nWrite the correct letter, A–E, in boxes 23–26 on your answer sheet.","optionsTitle":"List of People","options":OR}]
E={
14:("লেখক কেন নিজের পরিচয় গোপন রাখতে চাইবেন, সে সম্পর্কে অনিশ্চয়তা কোথায় আছে?","অনুচ্ছেদ C-তে বলা হয়েছে Bacon কেন এত অসাধারণ সাহিত্যকর্মের লেখক হিসেবে পরিচিত হতে চাইবেন না, তার সম্ভাব্য কারণ স্পষ্ট নয় (far from clear)। motivation = কারণ, তাই উত্তর C।","motivation for not wanting to be known = why wish to remain anonymous।"),
15:("Shakespeare-এর কাজের জনপ্রিয়তা এখনো অটুট, এমন তথ্য কোন অনুচ্ছেদে?","অনুচ্ছেদ A-তে বলা হয়েছে প্রায় ৪০০ বছর পরেও তাঁর রচনা appeal হারায়নি (lost none of their appeal)। continuing popularity = lost none of their appeal, তাই উত্তর A।",""),
16:("একজন গবেষকের পদ্ধতি কেন সন্তোষজনক ছিল না, তার কারণ কোথায়?","অনুচ্ছেদ C-তে Mendenhall-এর পদ্ধতির একাধিক সীমাবদ্ধতা দেখানো হয়েছে: সব রচনা একসঙ্গে মেশানো, শুধু শব্দের দৈর্ঘ্যের ওপর নির্ভরতা এবং সময়ের তুলনায় এগিয়ে থাকা। reasons বহুবচন, তাই উত্তর C।",""),
17:("stylometry ব্যবহারের প্রস্তাব প্রথম কখন এসেছিল?","অনুচ্ছেদ B-তে বলা হয়েছে এই বৈজ্ঞানিক কৌশল ব্যবহারের ধারণা ১৮৫১ সাল পর্যন্ত পিছিয়ে যায় (dates back to 1851)। তাই উত্তর B।","first proposed = dates back to 1851।"),
18:("Shakespeare বয়সের সঙ্গে আরও দক্ষ হয়েছেন, এই মতের সমর্থন কোথায়?","অনুচ্ছেদ G-তে বলা হয়েছে ফলাফল এই ক্রমবর্ধমান ধারণার সঙ্গে সামঞ্জস্যপূর্ণ যে তিনি ছিলেন পরিশ্রমী পেশাদার, যিনি পুরো কর্মজীবনে দক্ষতা পরিপূর্ণ করেছেন (perfected his skills)। তাই উত্তর G।",""),
19:("অসাধারণ প্রতিভাবান এক বিজ্ঞানীর সঙ্গে Shakespeare-এর মিল কোথায়?","অনুচ্ছেদ A-তে Shakespeare-এর প্রতিভাকে পদার্থবিজ্ঞানী Albert Einstein-এর প্রতিভার মতোই অসন্দেহজনক বলা হয়েছে। তাই উত্তর A।",""),
20:("Shakespeare অন্যদের সঙ্গে কীসের মাধ্যমে কাজ করেছিলেন কি না, তা অনিশ্চিত।","অনুচ্ছেদ D-তে প্রশ্ন তোলা হয়েছে, তিনি একক প্রতিভা ছিলেন নাকি তাঁর কাজ collaboration-এর ফল। 'in collaboration with others' ফাঁকা স্থানে বসে, তাই উত্তর collaboration।",""),
21:("আধুনিক stylometric বিশ্লেষণ কোন জিনিসের আবিষ্কারে সম্ভব হয়েছে?","অনুচ্ছেদ D-তে বলা হয়েছে computers-এর text-crunching ক্ষমতা গবেষকদের বিভিন্ন লেখকের শব্দ, বাক্যাংশ ও অক্ষরের ব্যবহারের হার চিহ্নিত করতে দেয়। These বহুবচন, তাই উত্তর computers।","These can identify... বহুবচন, তাই computers।"),
22:("pattern recognition ব্যবহার করে লেখকের কোন পরিচিতি তৈরি হয়?","অনুচ্ছেদ D-তে আছে pattern recognition কৌশল দিয়ে প্রত্যেক লেখকের জন্য একটি 'fingerprint' তৈরি করা হয়। তাই উত্তর fingerprint।",""),
23:("মানুষ কেন আরও বিখ্যাত কাউকে প্রকৃত লেখক খোঁজে?","অনুচ্ছেদ E-তে Professor Kate McLuskie বলেছেন, এসব দাবি শুরুতে এই ধারণা থেকে এসেছে যে Shakespeare সাধারণ মানুষ হওয়ার পক্ষে অতি 'important'। তাই উত্তর C।",""),
24:("শব্দের অক্ষরসংখ্যা বিশ্লেষণ করে লেখক চেনা সম্ভব, এই ধারণা কার?","অনুচ্ছেদ B-তে Augustus de Morgan শব্দের দৈর্ঘ্যের ভিত্তিতে লেখক শনাক্ত করার প্রস্তাব দেন, কিন্তু তালিকায় তাঁর নাম নেই। সেই ধারণা অনুসরণ করে word length দিয়ে গবেষণা করেন Thomas Mendenhall। তাই উত্তর A।","de Morgan তালিকায় নেই; Mendenhall-ই word length ব্যবহার করেছেন।"),
25:("Shakespeare-এর রচনা বছরের পর বছর পরিবর্তিত হয়ে থাকতে পারে, তাই stylometric বিশ্লেষণে সন্দেহ।","অনুচ্ছেদ G-তে Dr Markus Dahl বলেছেন, লেখাগুলো edited, amended বা shortened হয়ে থাকলে তা থেকে পাওয়া তথ্য মারাত্মকভাবে ক্ষতিগ্রস্ত (compromised)। altered = edited, amended, shortened, তাই উত্তর E।",""),
26:("বিশ্লেষণে প্রমাণ, প্রস্তাবিত লেখকদের শৈলী Shakespeare-এর থেকে আলাদা।","অনুচ্ছেদ E-তে Ward Elliott ও Robert Valenza ৫১টি পরীক্ষা চালিয়ে দেখেছেন কোনো দাবিদারের stylometric fingerprint Shakespeare-এর মতো নয়। তাই উত্তর B।","")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-who-wrote-shakespeare","title":"Who wrote Shakespeare's plays?","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/who-wrote-shakespeare.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
