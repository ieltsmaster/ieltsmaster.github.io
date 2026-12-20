import json,subprocess,re
pdf='new_pdfs/_new/How Sleep Helps Us Learn.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 14')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and l not in('A recent Exam Passage:','How Sleep Helps Us Learn')]
intro=[];secs=[];cur=None
for l in lines:
    m=re.fullmatch(r'Paragraph ([A-H])',l)
    if m:cur=[m.group(1)];secs.append(cur)
    elif cur is None:intro.append(l)
    else:cur.append(l)
assert len(secs)==8
P=[' '.join(intro)]+[s[0]+'. '+' '.join(s[1:]) for s in secs]
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the','Answer Key')),p[:50]
OP=[{"letter":x,"text":x} for x in "ABCDEFGH"]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":OP,"type":"matching_paragraphs","answer":a,"ngNote":False,"evidence":ev}
R=[("A","Rebecca Spencer"),("B","Rebecca Gómez"),("C","Jamie Edgin"),("D","Maria Korman"),("E","Jeanne Duffy")]
OR=[{"letter":l,"text":t} for l,t in R]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":OR,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mp(14,"A difference between babies and adults with regard to a function of sleep.","C","infants don't replay memories during sleep, the way adults do"),
mp(15,"A reference to a developmental stage at which it is essential to have sufficient night-time sleep.","D","From the age of two, adequate sleep during the hours of darkness becomes critical for learning."),
mp(16,"The idea that the comparatively low levels of stimuli during sleep help us consolidate memories.","B","the reduced sensory inputs during sleep allow the brain to replay daytime experiences during a period relatively free of distracting information"),
mp(17,"The mention of the need to find out whether current theories are correct.","H","it's time to put it to the test"),
mp(18,"Research data that can be of direct help to people who are worried about memory loss.","G","an immediate real-world application"),
mp(19,"A reference to a strategy which could enable older people to remember certain things as well as younger people do.","E","taking a nap soon after learning can allow the elderly to retain procedural memories just as well as younger people"),
co(20,"20. But Rebecca Spencer noticed that her own research subjects did not appear to get as much 20. ---------- from sleep as the subjects in other studies did.","benefit","didn’t seem to experience the same benefit"),
co(21,"21. She wanted to know if a person's 21. ---------- made any difference to the process of memory consolidation,","age","Spencer wondered if age altered the relationship between sleep and memory"),
co(22,"22. so she conducted an experiment on children at the 22. ---------- stage.","preschool","chose nearby preschool children as subjects"),
co(23,"23. suffered a higher level of 23. ---------- from the day's events","interference","they have more interference from daytime experiences"),
mf(24,"The connection between lack of sleep and vocabulary acquisition.","C","the non-sleep-impaired children knew up to 190 more words"),
mf(25,"The impact of sleep on how well people learn to perform physical actions.","D","taking a nap soon after learning can allow the elderly to retain procedural memories"),
mf(26,"How the structure of very young brains may influence memory processes.","B","learning is thought to occur in the cortex because the hippocampus isn't yet fully developed")]
G=[{"start":14,"end":19,"title":"Questions 14–19","questionType":"matching_information","instructionSource":"source-pdf","instruction":"Reading Passage 2 has eight paragraphs, A–H.\nWhich paragraph contains the following information?\nWrite the correct letter, A–H, in boxes 14–19 on your answer sheet."},
{"start":20,"end":23,"title":"Questions 20–23","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each answer.","summaryTitle":"Sleep and Memory","summaryTitleStyle":"center-bold",
"summaryText":"In the past, most studies looking into how sleep helps us consolidate memories have used either animals or young adults as their subjects. But Rebecca Spencer noticed that her own research subjects did not appear to get as much {{20}} from sleep as the subjects in other studies did.\nShe wanted to know if a person's {{21}} made any difference to the process of memory consolidation, so she conducted an experiment on children at the {{22}} stage.\nShe found that children who did not have a daytime sleep suffered a higher level of {{23}} from the day's events, and were less able to remember things later.","renderMode":"numbered_tokens"},
{"start":24,"end":26,"title":"Questions 24–26","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Look at the following research areas (Questions 24–26) and the list of researchers below.\nMatch each statement with the correct researcher, A–E.\nWrite the correct letter, A–E, in boxes 24–26 on your answer sheet.","optionsTitle":"List of Researchers","options":OR}]
E={
14:("ঘুমের একটি কাজের ক্ষেত্রে শিশু ও প্রাপ্তবয়স্কদের পার্থক্য কোন অনুচ্ছেদে?","অনুচ্ছেদ C-তে বলা হয়েছে শিশুদের হিপোক্যাম্পাস তখনও পুরোপুরি বিকশিত হয় না, তাই তারা প্রাপ্তবয়স্কদের মতো ঘুমের সময় স্মৃতি পুনরায় সক্রিয় (replay) করে না। babies = infants, তাই উত্তর C।","Babies ও adults একসঙ্গে থাকলে তুলনামূলক অংশ খুঁজুন।"),
15:("কোন বিকাশ পর্যায়ে রাতের পর্যাপ্ত ঘুম জরুরি, তা কোন অনুচ্ছেদে?","অনুচ্ছেদ D-তে আছে, দুই বছর বয়স থেকে অন্ধকার সময়ের পর্যাপ্ত ঘুম শেখার জন্য critical হয়ে ওঠে। sufficient = adequate, night-time = hours of darkness, essential = critical। তাই উত্তর D।","প্রশ্নের শব্দ প্যাসেজে বদলে গেছে, প্রতিশব্দ মেলান।"),
16:("ঘুমের সময় উদ্দীপনা কম থাকা স্মৃতি সুসংহত করতে সাহায্য করে, এই ধারণা কোন অনুচ্ছেদে?","অনুচ্ছেদ B-তে বলা হয়েছে ঘুমের সময় sensory inputs কমে যায়, ফলে মস্তিষ্ক বিভ্রান্তিকর তথ্য ছাড়াই দিনের অভিজ্ঞতা পুনরায় চালাতে পারে। low levels of stimuli = reduced sensory inputs, তাই উত্তর B।","stimuli = sensory inputs।"),
17:("বর্তমান তত্ত্বগুলো সঠিক কি না তা যাচাই করার প্রয়োজনের কথা কোন অনুচ্ছেদে?","অনুচ্ছেদ H-এর শেষে Spencer বলেছেন, এখন ধারণাটি সুপ্রতিষ্ঠিত, তাই এটি পরীক্ষা করে দেখার (put it to the test) সময় এসেছে। find out whether correct = put it to the test, তাই উত্তর H।","Put it to the test = পরীক্ষা করে দেখা।"),
18:("স্মৃতি হারানোর দুশ্চিন্তায় থাকা মানুষের সরাসরি কাজে লাগে এমন গবেষণা তথ্য কোন অনুচ্ছেদে?","অনুচ্ছেদ G-তে Duffy-এর গবেষণায় ঘুমের পর নাম ও মুখ মনে রাখা ১২ শতাংশ বেড়েছে এবং তিনি বলেছেন এর ‘an immediate real-world application’ আছে, কারণ এটি সব বয়সের মানুষের স্মৃতি-দুশ্চিন্তা নিয়ে। তাই উত্তর G।","direct help = immediate real-world application।"),
19:("কোন কৌশলে বয়স্করা কিছু বিষয় তরুণদের মতোই মনে রাখতে পারে, তা কোন অনুচ্ছেদে?","অনুচ্ছেদ E-তে Korman দেখিয়েছেন শেখার পরপরই ঘুমালে (nap) বয়স্করাও procedural memory তরুণদের মতোই ধরে রাখতে পারে। এই nap-ই এখানে strategy, তাই উত্তর E।","প্যাসেজে strategy শব্দ নেই, অর্থ দেখে মেলান।"),
20:("Spencer-এর গবেষণার অংশগ্রহণকারীরা ঘুম থেকে কতটা _____ পাচ্ছিল না।","অনুচ্ছেদ A-তে আছে বয়স্করা তরুণদের মতো একই benefit পাচ্ছিল না (didn’t seem to experience the same benefit)। get as much ___ = noun দরকার, তাই উত্তর benefit।","as much-এর পরে noun বসে।"),
21:("মানুষের _____ স্মৃতি সুসংহত করার প্রক্রিয়ায় পার্থক্য ঘটায় কি না।","অনুচ্ছেদ A-তে Spencer ভেবেছিলেন age ঘুম ও স্মৃতির সম্পর্ক বদলে দেয় কি না। a person's = noun, তাই উত্তর age।","made any difference = altered the relationship।"),
22:("কোন _____ পর্যায়ের শিশুদের নিয়ে পরীক্ষা করা হয়েছিল?","অনুচ্ছেদ A-তে আছে তিনি কাছের preschool শিশুদের বেছে নেন। stage-এর আগে এক শব্দ লাগবে, তাই উত্তর preschool।","প্যাসেজ থেকে হুবহু শব্দ নিন।"),
23:("যে শিশুরা দিনে ঘুমায়নি তারা দিনের ঘটনা থেকে বেশি কিসের শিকার হয়েছিল?","অনুচ্ছেদ A-তে আছে জেগে থাকলে দিনের অভিজ্ঞতা থেকে বেশি interference হয়, ফলে স্মৃতি বেশি ক্ষয় হয়। staying awake = did not have a daytime sleep, তাই উত্তর interference।","higher level = more।"),
24:("ঘুমের অভাব ও শব্দভান্ডার অর্জনের সম্পর্ক কোন গবেষকের?","অনুচ্ছেদ D-তে Jamie Edgin Down’s syndrome শিশুদের নিয়ে গবেষণা করেছেন; যাদের ঘুমের সমস্যা নেই তারা ১৯০টি পর্যন্ত বেশি শব্দ জানত। vocabulary = words, তাই উত্তর C।","190 more words শক্তিশালী ক্লু।"),
25:("ঘুম কীভাবে শারীরিক কাজ শেখাকে প্রভাবিত করে, তা কোন গবেষকের?","অনুচ্ছেদ E-তে Maria Korman motor skills (আঙুল ও বুড়ো আঙুলের নড়াচড়া) শেখা ও ঘুমের প্রভাব নিয়ে কাজ করেছেন। physical actions = motor skills, তাই উত্তর D।","physical actions = motor skills।"),
26:("খুব ছোট শিশুর মস্তিষ্কের গঠন কীভাবে স্মৃতি প্রক্রিয়াকে প্রভাবিত করতে পারে, তা কোন গবেষকের?","অনুচ্ছেদ C-তে Rebecca Gómez ব্যাখ্যা করেছেন ১৮ মাসের কম বয়সী শিশুদের hippocampus পুরোপুরি বিকশিত নয়, তাই তারা ঘুমের সময় স্মৃতি replay করে না। এটি মস্তিষ্কের গঠনের প্রভাব, তাই উত্তর B।","structure of brain = hippocampus not fully developed।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-how-sleep-helps-us-learn","title":"How Sleep Helps Us Learn","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/how-sleep-helps-us-learn.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
