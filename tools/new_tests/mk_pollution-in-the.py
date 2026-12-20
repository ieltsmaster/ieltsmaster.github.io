import json,subprocess,re
pdf='new_pdfs/_new/Pollution! In the.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','4',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 1–4')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith('A recent Exam') and l!='Pollution! In the Bay']
secs=[];cur=None
for l in lines:
    if re.fullmatch(r'[A-J]',l):cur=[l];secs.append(cur)
    else:cur.append(l)
assert len(secs)==10
P=[s[0]+'. '+' '.join(s[1:]) for s in secs]
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the','Answer Key','Write the'))
L="ABCDEFGHIJ"
OP=[{"letter":x,"text":x} for x in L]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":OP,"type":"matching_paragraphs","answer":a,"ngNote":False,"evidence":ev}
R=[("A","Bill Kruczynski"),("B","Brian Lapointe"),("C","Joseph Zieman")]
OR=[{"letter":l,"text":t} for l,t in R]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":OR,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
Q=[mp(1,"Seagrass is believed to be more resistant to the saline water level in the bay.","E","He thinks seagrasses can tolerate much higher levels of salinity than the bay actually displays"),
mp(2,"The significance of finding a specific reason for the controversy.","C","the answer is of no small consequence"),
mp(3,"Expensive proposals raised to solve the nitrogen dilemma.","H","That would be costly"),
mp(4,"A statistic of ecological changes in both the coral area and species.","B","coral cover has dropped by 40%, and a third of the coral species have gone"),
mf(5,"The drainage system in the Everglades actually results in highly saline water in the bay.","C","making the water in the bay, overall, more saline"),
mf(6,"Restoring water with high nitrogen levels will cause more ecological damage.","B","restoring freshwater rich in nitrogen will do more damage to the reef"),
mf(7,"High nitrogen levels may be caused by nearby farmland.","B","Freshwater running off from well-fertilised farmlands, he says, caused a fivefold rise in nitrogen levels in the bay"),
mf(8,"Sewage discharges, rather than nutrients from agricultural areas, may increase the nitrogen level.","A","increased nutrients arriving from local sewage discharges from the thousands of cesspits along the Florida Keys are part of the problem"),
tf(9,"Everyone agrees that pouring water into the sea is harmless, even in the Florida Bay area.","FALSE","researchers are divided over whether it will help or hinder"),
tf(10,"Nitrogen is carried into the bay from different types of crops as water flows through the area.","NOT GIVEN",""),
tf(11,"The Everglades restoration project can be effective regardless of the cause of the pollution.","FALSE","If, however, nitrogen is the problem, increasing the flow of freshwater could make matters much worse."),
tf(12,"Humans have changed Florida Bay, and its condition before the 1950s is no longer known.","TRUE","Nobody knows what Florida Bay was like before the 1950s"),
tf(13,"Tourism contributes fundamentally to the Florida Bay area.","TRUE","The economy of the Florida Keys depends on tourism")]
G=[{"start":1,"end":4,"title":"Questions 1–4","questionType":"matching_information","instructionSource":"source-pdf","instruction":"The Reading Passage has ten paragraphs, A–J.\nWhich paragraph contains the following information?"},
{"start":5,"end":8,"title":"Questions 5–8","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Use the information in the passage to match the people (listed A–C) with the opinions or deeds below.\nWrite the appropriate letters A–C.","optionsTitle":"List of People","options":OR},
{"start":9,"end":13,"title":"Questions 9–13","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":"Do the following statements agree with the information given in the Reading Passage?\nWrite\nTRUE if the statement agrees with the information\nFALSE if the statement contradicts the information\nNOT GIVEN if there is no information on this"}]
E={
"1":("সমুদ্রঘাসকে বে-র পানির লবণাক্ততার প্রতি বেশি সহনশীল মনে করা হয়।","E প্যারাগ্রাফে Lapointe বলেন, সমুদ্রঘাস বে-তে থাকা লবণাক্ততার চেয়ে অনেক বেশি লবণাক্ততা সহ্য করতে পারে। resistant = tolerate, saline = salinity। তাই উত্তর E।","প্রশ্নের ‘resistant’ প্যাসেজে ‘tolerate’ হয়ে এসেছে।"),
"2":("বিতর্কের নির্দিষ্ট কারণ খুঁজে বের করার গুরুত্ব।","C প্যারাগ্রাফে বলা আছে পরিবর্তনের কারণ নিয়ে অনেক বিতর্ক, আর উত্তরটির ‘no small consequence’ অর্থাৎ অনেক গুরুত্ব আছে। কারণ সরকার ৮ বিলিয়ন ডলার খরচ করবে। তাই উত্তর C।","no small consequence = অনেক গুরুত্বপূর্ণ।"),
"3":("নাইট্রোজেন সমস্যা সমাধানের জন্য ব্যয়বহুল প্রস্তাবগুলো।","H প্যারাগ্রাফে খামার বা পয়ঃনিষ্কাশন থেকে নাইট্রোজেন সরানোর উপায়গুলোকে costly বলা হয়েছে এবং cesspit বদলে সুয়ারেজ বসানোর খরচ ৬৫০ মিলিয়ন ডলার বলা হয়েছে। তাই উত্তর H।","expensive = costly।"),
"4":("প্রবাল এলাকা ও প্রজাতি উভয়ের পরিবেশগত পরিবর্তনের পরিসংখ্যান।","B প্যারাগ্রাফে আছে ১৯৮০-র দশক থেকে প্রবালের আবরণ ৪০% কমেছে এবং এক-তৃতীয়াংশ প্রবাল প্রজাতি হারিয়ে গেছে। এটাই পরিসংখ্যান, তাই উত্তর B।","statistic দেখলে সংখ্যা/শতাংশ খুঁজুন।"),
"5":("এভারগ্লেডসের পানি নিষ্কাশন ব্যবস্থার কারণে বে-র পানি অত্যন্ত লবণাক্ত হয়।","D প্যারাগ্রাফে Zieman বলেন, এভারগ্লেডসে পানি নিষ্কাশনের ফলে বে-তে মিষ্টি পানির প্রবাহ কমেছে এবং পানি আরও saline (লবণাক্ত) হয়েছে। তাই উত্তর C (Joseph Zieman)।",""),
"6":("বেশি নাইট্রোজেনযুক্ত পানি ফিরিয়ে দিলে আরও বেশি পরিবেশগত ক্ষতি হবে।","E প্যারাগ্রাফে Lapointe বলেন, নাইট্রোজেন-সমৃদ্ধ মিষ্টি পানি ফিরিয়ে দিলে প্রবালপ্রাচীরের আরও বেশি ক্ষতি হবে। তাই উত্তর B (Brian Lapointe)।",""),
"7":("কাছের খামারজমি থেকে নাইট্রোজেনের মাত্রা বাড়তে পারে।","Lapointe বলেন, সার দেওয়া খামারজমি থেকে বয়ে আসা পানির কারণে বে-তে নাইট্রোজেন পাঁচগুণ বেড়েছে। তাই উত্তর B (Brian Lapointe)। Kruczynski এই মতকে প্রধান সমস্যা মনে করেন না।","এখানে F প্যারাগ্রাফের Kruczynski এর সঙ্গে গুলিয়ে ফেলবেন না।"),
"8":("কৃষিজমির পুষ্টির বদলে পয়ঃনিষ্কাশনের বর্জ্য নাইট্রোজেনের মাত্রা বাড়াতে পারে।","F প্যারাগ্রাফে Kruczynski মনে করেন খামারের নাইট্রোজেন প্রধান সমস্যা নয়; ফ্লোরিডা কিজের হাজার হাজার cesspit থেকে আসা পয়ঃনিষ্কাশনের বর্জ্য সমস্যার অংশ। তাই উত্তর A (Bill Kruczynski)।",""),
"9":("সবাই একমত যে সমুদ্রে পানি ঢালা ক্ষতিকর নয়, ফ্লোরিডা বে-র ক্ষেত্রেও।","প্রথম প্যারাগ্রাফে আছে, সমুদ্রে পানি ঢালা নিরীহ শোনালেও ফ্লোরিডা বে-তে এটি বিতর্কিত, কারণ গবেষকেরা বিভক্ত। তাই ‘সবাই একমত’ কথাটি ভুল, উত্তর FALSE।","Everyone/সবাই শব্দ থাকলে সতর্ক হন।"),
"10":("পানি বয়ে যাওয়ার সময় বিভিন্ন ধরনের ফসল থেকে নাইট্রোজেন বে-তে আসে।","প্যাসেজে সার দেওয়া ফসলের জমি থেকে নাইট্রোজেন আসার কথা আছে, কিন্তু ‘বিভিন্ন ধরনের ফসল’ (different types of crops) নিয়ে কিছু বলা হয়নি। তাই NOT GIVEN।","এই তথ্য প্যাসেজে নেই।"),
"11":("দূষণের কারণ যা-ই হোক, এভারগ্লেডস পুনরুদ্ধার প্রকল্প কার্যকর হতে পারে।","G প্যারাগ্রাফে বলা আছে লবণাক্ততা সমস্যা হলে প্রকল্প উপকারী, কিন্তু নাইট্রোজেন সমস্যা হলে আরও মিষ্টি পানি ছাড়লে পরিস্থিতি আরও খারাপ হবে। অর্থাৎ কারণের ওপর নির্ভর করে, তাই FALSE।","regardless of = কারণ যা-ই হোক।"),
"12":("মানুষ ফ্লোরিডা বে বদলে দিয়েছে, এবং ১৯৫০-এর আগে এর অবস্থা আর জানা নেই।","I প্যারাগ্রাফে আছে, ১৯৫০-এর দশকে প্রকৌশলীরা খাল কেটে পানি সরিয়ে নেওয়ার আগে বে-টি কেমন ছিল তা কেউ জানে না (Nobody knows)। তাই TRUE।",""),
"13":("ফ্লোরিডা বে এলাকার অর্থনীতিতে পর্যটনের মৌলিক অবদান আছে।","J প্যারাগ্রাফে বলা আছে ফ্লোরিডা কিজের অর্থনীতি পর্যটনের ওপর নির্ভরশীল (depends on), বার্ষিক আয় ২.৫ বিলিয়ন ডলার। তাই TRUE।","depends on ≈ contributes fundamentally।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-pollution","title":"Pollution! In the Bay","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/pollution-in-the.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
