import json,re,glob,pdfplumber
D='/mnt/user-data/attachments/fd6987ed-6892-55df-a952-1c26e0a11368/'
pdf=glob.glob(D+'*THE_SCIENCE_OF_HAPPINESS.pdf')[0]
exec(open('pdf_passage.py').read().split("print(title)")[0].replace("sys.argv[1]","pdf"))
sec=[]
for p in paras:
    if re.fullmatch(r'[A-H]',p.strip()):sec.append([p.strip(),[]])
    else:sec[-1][1].append(p)
txt=[]
for L,ps in sec:txt.append(L+' '+' '.join(ps))
fix=lambda s:re.sub(r' ,',',',s).replace('sabre- toothed','sabre-toothed').replace('self - improvement','self-improvement')
txt=[fix(t) for t in txt]
# split trailing "H" merged into G
out=[]
for t in txt:
    m=re.search(r'(.*?pleasure\.) (H In essence.*)',t)
    if m:out+= [m.group(1),m.group(2)]
    else:out.append(t)
P=out;assert len(P)==8,len(P)
MP=[{"letter":x,"text":x} for x in "ABCDEFGH"]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":MP,"type":"matching_paragraphs","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev,acc=None):
    q={"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
    if acc:q["acceptedAnswers"]=acc
    return q
Q=[mp(14,"An experiment involving dividing several groups, one of which received a positive stimulus.","B","Isen divided doctors making a tricky diagnosis into three groups"),
mp(15,"A review of a poorly researched area of psychology.","A","It has not been considered respectable science to study what happens when lives go well"),
mp(16,"A contrast being made between the brain's responses to positive and negative stimuli.","F","When subjects see landscapes or dolphins playing, part of the frontal lobe of the brain becomes active"),
mp(17,"A sceptical attitude questioning whether spending money on the research is worthwhile.","C","Can spending money on research into positive states be justified"),
mp(18,"A substance that produces much wanting instead of much liking.","G","a drug such as nicotine produces intense craving but little pleasure"),
mp(19,"A conclusion that lasting happiness is hardly obtained because of the nature of the brain.","H","our brains are designed to crave but never truly achieve lasting happiness"),
mp(20,"A description listing the categories of human emotions.","E","Of the six universal emotions"),
co(21,"21. the other two either were asked to read humanistic statements about medicine or received 21. ----------","Candy","One group received candy",["candy","Candy"]),
co(22,"22. Since critics are questioning the significance of the 22. ---------- for both levels of happiness and classification of the virtues","definition","What is the point of defining levels of happiness and classifying virtues"),
co(23,"23. a way of thinking that looks for what is wrong because we have 23. ----------","a catastrophic brain","we have a catastrophic brain",["a catastrophic brain","catastrophic brain"]),
co(24,"24. When positive images like 24. ---------- are shown, part of the frontal lobe of the brain becomes active.","landscapes or dolphins playing","When subjects see landscapes or dolphins playing",["landscapes or dolphins playing","landscapes","dolphins playing"]),
co(25,"25. when people are shown unpleasant images, the response comes from 25. ---------- of the brain.","more primitive parts","the response comes from more primitive parts of the brain",["more primitive parts","primitive parts"]),
{"number":26,"text":"According to Daniel Nettle in the last two paragraphs, what is true about what scientists can tell us about happiness?","options":[{"letter":"A","text":"Brain systems always mix liking and wanting together."},{"letter":"B","text":"Negative emotions can be easily eliminated if we think positively."},{"letter":"C","text":"Happiness is like nicotine: we crave it but get little pleasure from it."},{"letter":"D","text":"The inner mechanism of the human brain does not assist us in achieving lasting happiness."}],"type":"mcq","answer":"D","ngNote":False,"evidence":"our brains are designed to crave but never truly achieve lasting happiness"}]
G=[{"start":14,"end":20,"title":"Questions 14–20","questionType":"matching_information","instructionSource":"source-pdf","instruction":"The reading passage has eight paragraphs, A–H.\nWhich paragraph contains the following information?\nWrite the correct letter A–H in boxes 14–20 on your answer sheet."},
{"start":21,"end":25,"title":"Questions 21–25","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the following summary using NO MORE THAN THREE WORDS from the reading passage for each answer.","summaryText":"A few pioneers in experimental psychology study what happens when lives go well. Professor Alice divided doctors, making a tricky experiment, into three groups: besides the one control group, the other two either were asked to read humanistic statements about medicine or received {{21}}.\nThe latter displayed the most creative thinking and worked more efficiently. Since critics are questioning the significance of the {{22}} for both levels of happiness and classification of the virtues, Professor Seligman countered with an evolutionary theory: survival in a time of adversity forged our brains into a way of thinking that looks for what is wrong because we have {{23}}.\nThere is plenty of evidence to show that negative thinking is deeply built into the human psyche. Later, at Iowa University, a neuroscientist studied the active parts of the brain when people were shown pleasant and unpleasant pictures. When positive images like {{24}} are shown, part of the frontal lobe of the brain becomes active. But when people are shown unpleasant images, the response comes from {{25}} of the brain.","renderMode":"numbered_tokens"},
{"start":26,"end":26,"title":"Question 26","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D.\nWrite your answer in box 26 on your answer sheet."}]
E={
14:("এমন একটি পরীক্ষা যেখানে কয়েকটি দলে ভাগ করা হয়েছিল এবং একটি দল ইতিবাচক উদ্দীপনা পেয়েছিল।","প্যারাগ্রাফ B-তে Alice Isen চিকিৎসকদের তিনটি দলে ভাগ করেন। একটি দল candy পায়, একটি দল humanistic statements পড়ে, আর তৃতীয়টি control group ছিল। candy পাওয়া দলই ইতিবাচক উদ্দীপনা পেয়েছিল, তাই উত্তর B।","দল ভাগ করা পরীক্ষা মানেই ‘groups’, ‘control group’ শব্দ খুঁজুন।"),
15:("মনোবিজ্ঞানের এমন একটি ক্ষেত্রের পর্যালোচনা যেটি নিয়ে খুব কম গবেষণা হয়েছে।","প্যারাগ্রাফ A-তে বলা হয়েছে মনোবিজ্ঞান এতদিন দুঃখ-কষ্ট নিয়ে কাজ করেছে, আর সুখ-আনন্দের মতো ইতিবাচক বিষয় প্রায় উপেক্ষিত ছিল। ১০০টি গবেষণাপত্রের মধ্যে মাত্র ১টি ইতিবাচক বিষয় নিয়ে। তাই উত্তর A।",""),
16:("ইতিবাচক ও নেতিবাচক উদ্দীপনার প্রতি মস্তিষ্কের প্রতিক্রিয়ার তুলনা।","প্যারাগ্রাফ F-এ Iowa University-র গবেষণায় সুন্দর দৃশ্য দেখলে frontal lobe সক্রিয় হয়, আর অপ্রীতিকর ছবি দেখলে মস্তিষ্কের আরও আদিম (primitive) অংশ সাড়া দেয়। দুই ধরনের প্রতিক্রিয়ার তুলনা আছে, তাই উত্তর F।","contrast = however/but দিয়ে দুই দিকের তুলনা।"),
17:("গবেষণার পেছনে অর্থ ব্যয় করা যুক্তিযুক্ত কি না, এমন সন্দেহপ্রবণ মনোভাব।","প্যারাগ্রাফ C-তে সমালোচকেরা প্রশ্ন তুলেছেন, দুর্ভিক্ষ, বন্যা ও অন্যান্য সমস্যার মধ্যে ইতিবাচক অবস্থার গবেষণায় টাকা খরচ করা কি ঠিক। এটাই সন্দেহপ্রবণ মনোভাব, তাই উত্তর C।",""),
18:("এমন একটি পদার্থ যা প্রবল ইচ্ছা (wanting) তৈরি করে, কিন্তু তেমন আনন্দ (liking) দেয় না।","প্যারাগ্রাফ G-তে বলা হয়েছে মানুষের ক্ষেত্রে nicotine-এর মতো ড্রাগ তীব্র craving তৈরি করে কিন্তু আনন্দ খুব কম দেয়। তাই উত্তর G।","wanting = craving, liking = pleasure।"),
19:("মস্তিষ্কের গঠনের কারণে স্থায়ী সুখ পাওয়া কঠিন, এমন একটি উপসংহার।","শেষ প্যারাগ্রাফ H-এ উপসংহার টানা হয়েছে: আমাদের মস্তিষ্ক এমনভাবে তৈরি যে সে সবসময় আকাঙ্ক্ষা করে, কিন্তু স্থায়ী সুখ কখনো পায় না। তাই উত্তর H।","‘In essence’ দিয়ে শুরু হলে সাধারণত উপসংহার।"),
20:("মানুষের আবেগের শ্রেণিবিভাগ বা তালিকা সংক্রান্ত বর্ণনা।","প্যারাগ্রাফ E-তে ছয়টি সর্বজনীন আবেগের কথা আছে: anger, fear, disgust ও sadness নেতিবাচক, joy ইতিবাচক, আর surprise নিরপেক্ষ। এটাই আবেগের শ্রেণিবিভাগ, তাই উত্তর E।",""),
21:("Isen এর পরীক্ষায় control group ছাড়া একটি দল কী পেয়েছিল?","প্যারাগ্রাফ B-তে আছে, একটি দল candy পেয়েছিল আর আরেকটি দল humanistic statements পড়েছিল। শূন্যস্থানে পাওয়ার বিষয়টি বসবে, তাই উত্তর candy।",""),
22:("সমালোচকেরা সুখের স্তর ও গুণাবলীর শ্রেণিবিভাগ নিয়ে কী নিয়ে প্রশ্ন তুলেছিলেন?","প্যারাগ্রাফ C-তে সমালোচকেরা প্রশ্ন করেন ‘What is the point of defining levels of happiness…’। অর্থাৎ সংজ্ঞা নির্ধারণের (definition) তাৎপর্য নিয়ে প্রশ্ন, তাই উত্তর definition।","প্রশ্নের significance = the point of; defining থেকে noun রূপ definition।"),
23:("কঠিন পরিস্থিতিতে টিকে থাকার অভিজ্ঞতা আমাদের কী ধরনের মস্তিষ্ক দিয়েছে?","প্যারাগ্রাফ D-তে Seligman বলেছেন, বরফ, বন্যা ও দুর্ভিক্ষের সময়ে বিবর্তিত হওয়ায় ‘we have a catastrophic brain’। এই মস্তিষ্ক সবসময় কী ভুল আছে তা খোঁজে। তাই উত্তর a catastrophic brain।","সর্বোচ্চ তিন শব্দ, তাই ‘a’ সহ লেখা যায়।"),
24:("কোন ইতিবাচক ছবি দেখালে frontal lobe সক্রিয় হয়?","প্যারাগ্রাফ F-এ আছে, মানুষ যখন landscapes or dolphins playing দেখে, তখন frontal lobe-এর একটি অংশ সক্রিয় হয়। তাই উত্তর landscapes or dolphins playing।",""),
25:("অপ্রীতিকর ছবি দেখলে মস্তিষ্কের কোন অংশ থেকে সাড়া আসে?","প্যারাগ্রাফ F-এ বলা হয়েছে, অপ্রীতিকর ছবি (যেমন তেলে ঢাকা পাখি) দেখালে প্রতিক্রিয়া আসে মস্তিষ্কের ‘more primitive parts’ থেকে। তাই উত্তর more primitive parts।","‘of the brain’ আগে থেকেই আছে, তাই এর পরের অংশ লিখবেন না।"),
26:("Daniel Nettle-এর শেষ দুই প্যারাগ্রাফ অনুযায়ী সুখ সম্পর্কে বিজ্ঞানীরা কী বলতে পারেন?","শেষ প্যারাগ্রাফে বলা আছে মস্তিষ্ক এমনভাবে তৈরি যে সে আকাঙ্ক্ষা করে কিন্তু স্থায়ী সুখ পায় না। অর্থাৎ মস্তিষ্কের ভেতরের কাজের ধরন স্থায়ী সুখ অর্জনে সাহায্য করে না। তাই উত্তর D। A ভুল কারণ liking ও wanting আলাদা, B ভুল কারণ নেতিবাচক আবেগ সহজে দূর হয় না, C শুধু nicotine এর উদাহরণ, সব সুখের নয়।","")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
json.dump({"id":"pdf-the-science-of-happiness","title":"The Science of Happiness","passage":P,"questions":Q,"groups":G,"explain":ex},open('new_tests/the-science-of-happiness.json','w'),ensure_ascii=False,indent=1)
print('ok',len(P))
