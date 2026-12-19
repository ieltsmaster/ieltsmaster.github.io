import json,subprocess,re
pdf='new_pdfs/AFRICAN COINS.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('QUESTIONS 14')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith('A recent Passage') and l!='AFRICAN COINS']
secs=[];cur=None
for l in lines:
    if re.fullmatch(r'[A-G]',l):
        cur=[l];secs.append(cur)
    else:cur.append(l)
P=[]
for s in secs:
    t=' '.join(s[1:]).replace('off- duty','off-duty')
    P.append(s[0]+'. '+t)
assert len(P)==7,len(P)
H=[("i","A possible explanation for why a discovery was made in a particular location"),("ii","A recent study casts doubt on an accepted interpretation of events"),("iii","Analysis reveals the origins of objects discovered by chance"),("iv","Documentary evidence that supports the study's initial findings"),("v","How the current study is going to be organised"),("vi","Evidence suggesting that traders once lived on the Wessel Islands"),("vii","A long-standing suggestion that further discoveries are possible"),("viii","The significance of a chance discovery goes undetected"),("ix","The aims of the current study"),("x","Written and anecdotal evidence of early trade in the region")]
def mh(n,L,a,ev):return {"number":n,"text":"Paragraph "+L,"options":[list(h) for h in H],"type":"matching_headings","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mh(14,"A","ix","The researchers are setting out to discover how the coins ended up in the sand"),
mh(15,"B","viii","but didn't think that he'd unearthed anything of great note"),
mh(16,"C","iii","five of them had been produced in the sultanate of Kilwa in East Africa"),
mh(17,"D","x","oral history from the indigenous Yolngu people who inhabit the islands suggests that they played host to many visitors over the centuries"),
mh(18,"E","i","the shape of the Wessel Islands serves as a 'big catching arm' for any ships blown off course"),
mh(19,"F","vii","a persistent rumour that, in one of the many caves in the islands, there are more coins and antique weaponry"),
mh(20,"G","v","The expedition is sponsored by the Australian Geographic Society and intends to follow the hand-drawn map given to them by Isenberg"),
co(21,"21. Maurie Isenberg first discovered the coins in the year 21. ----------","1944","One day in 1944, he came across a few old coins"),
co(22,"22. The African coins which Isenberg found were made of 22. ----------","copper","The copper coins, which were seldom used outside of East Africa"),
co(23,"23. The African coins are thought to have been made in the 23. ---------- century.","twelfth","are thought to date back to the twelfth century"),
co(24,"24. The later coins Isenberg found are called 24. ----------","duits","Dutch coins in the cache of the type known as duits"),
co(25,"25. The islands where Isenberg found the coins are named after a 25. ----------","Dutch ship","sailors aboard a Dutch ship called the Wesel gave the islands their current name"),
co(26,"26. Local people think there may be 26. ---------- as well as more coins on the islands.","antique weaponry","there are more coins and antique weaponry")]
LH="\n".join("%s. %s"%h for h in H)
G=[{"start":14,"end":20,"title":"Questions 14–20","questionType":"matching_headings","instructionSource":"source-pdf","instruction":"Reading Passage 2 has seven paragraphs, A–G.\nChoose the correct heading for paragraphs A–G from the list of headings below.\nWrite the correct Roman numeral, i–x, in boxes 14–20 on your answer sheet.\n\nList of Headings\n"+LH},
{"start":21,"end":26,"title":"Questions 21–26","questionType":"sentence_completion","instructionSource":"source-pdf","instruction":"Choose NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer."}]
E={
14:("অনুচ্ছেদ A-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ A-তে নতুন অভিযানের উদ্দেশ্য বলা হয়েছে: গবেষকরা জানতে চান মুদ্রাগুলো কীভাবে বালিতে এল, জাহাজডুবির কারণে ভেসে এসেছে কি না, এবং প্রাচীন বাণিজ্যপথ সম্পর্কে নতুন তথ্য পাওয়া যায় কি না। তাই উত্তর ix।","aim, purpose, investigate, set out to discover থাকলে গবেষণার উদ্দেশ্য-সংক্রান্ত heading খুঁজুন।"),
15:("অনুচ্ছেদ B-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ B-তে সৈনিক Isenberg ১৯৪৪ সালে কয়েকটি পুরোনো মুদ্রা পান, কিন্তু তিনি ভাবেননি যে এটি গুরুত্বপূর্ণ কিছু। অর্থাৎ আকস্মিক আবিষ্কারের গুরুত্ব তখন কেউ বোঝেনি, তাই উত্তর viii।","didn't think, unaware, unnoticed শব্দ থাকলে গুরুত্ব না বোঝার ধারণা খুঁজুন।"),
16:("অনুচ্ছেদ C-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ C-তে ১৯৭৯ সালে পরীক্ষা করে জানা যায় পাঁচটি মুদ্রা পূর্ব আফ্রিকার Kilwa সালতানাতে তৈরি, দ্বাদশ শতকের। অর্থাৎ বিশ্লেষণে হঠাৎ পাওয়া বস্তুর উৎস জানা গেল, তাই উত্তর iii।","authenticated, produced, date back to থাকলে বস্তুর উৎস বা ইতিহাস বিশ্লেষণের heading খুঁজুন।"),
17:("অনুচ্ছেদ D-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ D-তে ১৬২৩ সালের ডাচ জাহাজের লিখিত তথ্য এবং Yolngu মানুষের মৌখিক ইতিহাস (oral history) দুটিই আছে, যা এই অঞ্চলে আগের যোগাযোগের প্রমাণ দেয়। written = লিখিত, anecdotal = মৌখিক, তাই উত্তর x।","Heading-এর দুটি অংশই অনুচ্ছেদে মেলাতে হবে: written ও anecdotal।"),
18:("অনুচ্ছেদ E-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ E-তে ব্যাখ্যা করা হয়েছে কেন Wessel Islands-এ মুদ্রা পাওয়া যেতে পারে: দ্বীপগুলো প্রাচীন বাণিজ্যপথের কাছে, আর এর আকৃতি পথ হারানো জাহাজকে আটকে ফেলে। তাই উত্তর i।","why, because, may point to থাকলে কারণ বা সম্ভাব্য ব্যাখ্যার heading খুঁজুন।"),
19:("অনুচ্ছেদ F-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ F-তে বলা হয়েছে একটি দীর্ঘদিনের গুজব (persistent rumour) আছে যে কোনো গুহায় আরও মুদ্রা ও প্রাচীন অস্ত্র আছে, এবং আরও প্রমাণ পাওয়ার আশা আছে। তাই উত্তর vii।","persistent = দীর্ঘস্থায়ী, further discoveries = আরও আবিষ্কার।"),
20:("অনুচ্ছেদ G-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ G-তে অভিযান কীভাবে পরিচালিত হবে তা বলা হয়েছে: স্পনসর, হাতে আঁকা মানচিত্র অনুসরণ, দলের সদস্যদের কাজ। তাই উত্তর v।","team, sponsored, task, role থাকলে পরিকল্পনা ও সংগঠনের heading খুঁজুন।"),
21:("Isenberg প্রথম কোন সালে মুদ্রাগুলো আবিষ্কার করেন?","অনুচ্ছেদ B-তে আছে: ‘One day in 1944, he came across a few old coins’। first discovered = came across, তাই উত্তর 1944।","সাল বা সংখ্যা খুব সহজে খুঁজে পাওয়া যায়।"),
22:("Isenberg-এর পাওয়া আফ্রিকান মুদ্রা কী দিয়ে তৈরি ছিল?","অনুচ্ছেদ C-তে সরাসরি বলা হয়েছে ‘The copper coins’। made of = ধাতুর উপাদান, তাই উত্তর copper।","made of দেখলে উপাদান বা ধাতুর নাম খুঁজুন।"),
23:("আফ্রিকান মুদ্রাগুলো কোন শতকে তৈরি বলে ধারণা করা হয়?","অনুচ্ছেদ C-তে আছে ‘are thought to date back to the twelfth century’। তাই উত্তর twelfth।","date back to = সেই সময়ের।"),
24:("পরে পাওয়া মুদ্রাগুলোকে কী বলা হয়?","অনুচ্ছেদ D-তে আছে সপ্তদশ ও অষ্টাদশ শতকের ডাচ মুদ্রা, ‘of the type known as duits’। called = known as, তাই উত্তর duits।","called, known as, termed নাম নির্দেশ করে।"),
25:("যে দ্বীপগুলোতে মুদ্রা পাওয়া গেছে সেগুলোর নাম কিসের নামে রাখা হয়েছে?","অনুচ্ছেদ D-তে আছে ডাচ জাহাজ Wesel-এর নাবিকরা দ্বীপগুলোর বর্তমান নাম দিয়েছিল। named after = gave the islands their current name, তাই উত্তর Dutch ship (সর্বোচ্চ দুই শব্দ)।","named after একটি গুরুত্বপূর্ণ paraphrase।"),
26:("স্থানীয় লোকেরা মনে করে দ্বীপে আরও মুদ্রার সঙ্গে আর কী থাকতে পারে?","অনুচ্ছেদ F-এর শেষে আছে ‘more coins and antique weaponry’। as well as more coins = coins-এর সঙ্গে আর কী, তাই উত্তর antique weaponry।","as well as = পাশাপাশি; দ্বিতীয় তথ্যটি খুঁজুন।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],"tip":v[2]} for k,v in E.items()}
S={"id":"pdf-african-coins","title":"African Coins","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/african-coins.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
