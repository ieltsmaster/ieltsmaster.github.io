import json,subprocess,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
pdf=os.path.join(R,'tools/new_pdfs/The Good-Enough Mother.pdf')
raw=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
raw=raw.split('The Good-Enough Mother',1)[1].split('Questions 27')[0]
raw=re.sub(r'\s*[^\n]*Shakhawoat Hossen[^\n]*\s*','\n',raw,count=0)
raw=raw.replace('supervision.The model','supervision.\n\nThe model')
P=[]
for b in re.split(r'\n\s*\n',raw):
    b=re.sub(r'\s+',' ',b).strip().replace('good- enough','good-enough')
    if b:P.append(b)
assert len(P)==10,len(P)
YN="Do the following statements agree with the views of the writer of the text?\nIn boxes 27–30 on your answer sheet, write\nYES if the statement agrees with the writer’s views\nNO if the statement doesn’t agree with the writer’s views\nNOT GIVEN if it is impossible to say what the writer thinks about this"
O=[{"letter":x,"text":x} for x in ["YES","NO","NOT GIVEN"]]
def yn(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"yesno","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev,acc=None):
    q={"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
    if acc:q["acceptedAnswers"]=acc
    return q
Q=[yn(27,"Mothers are under pressure from themselves and society’s expectations to be good mothers.","YES","is under stress to fulfill the expectations that she and society puts on her"),
yn(28,"Today, the field of child development is not influenced much by Winnicott’s theories.","NO","remain important in the study of child development"),
yn(29,"A man’s traditional role as the breadwinner means that he has less pressure to be an excellent parent.","NOT GIVEN",""),
yn(30,"Parenting has not been a subject that has been widely studied.","NO","this subject being intensively examined"),
co(31,"31. Based on how reactions to children’s ------- are reinforced.","behaviour","children’s behaviour will improve when appropriately reinforced"),
co(32,"32. Parents can be taught -------","strategies","teach parents strategies for punishing child misconduct"),
co(33,"33. Based on the powerful ------- between an infant and its caregiver","emotional bond","a strong emotional bond with their primary caregiver",["emotional bond","bond"]),
co(34,"34. Parents can be taught a better sensitivity and ------- of children’s needs and behaviour.","understanding","increasing parents’ understanding of their children’s requirements"),
co(35,"35. Parents are taught to encourage appropriate -------","risk-taking","experience risk-taking amidst high levels of supervision",["risk-taking","risk taking"]),
co(36,"36. Based on a child’s relationship with its environment and the risks ------- within it.","protective factors","strengthen protective factors"),
co(37,"37. an ------- on the part of the mother builds the relationship between mother and child.","unconscious process","provided by an unconscious process within an ordinary mother"),
co(38,"38. The good-enough mother manages her child to develop his/her healthy -------","maturational processes","facilitates healthy maturational processes in her baby"),
co(39,"39. the baby slowly realises he/she is safe and must abandon its feelings of -------","omnipotence","facilitates her baby’s thoughts and expressions of omnipotence"),
co(40,"40. Critics say Winnicott ... increased ------- that she must be solely responsible for rearing the child successfully.","undue expectations","has placed the undue expectations upon the ‘real’ mother",["undue expectations","expectations"])]
for q in Q:
    if q["answer"]=="NOT GIVEN":q.pop("evidence")
S=lambda n,pre,suf:{"q":n,"prefix":pre,"suffix":suf}
sk={"skip":True}
G=[{"start":27,"end":30,"title":"Questions 27–30","questionType":"yes_no_not_given","instructionSource":"source-pdf","instruction":YN,"options":[]},
{"start":31,"end":36,"title":"Questions 31–36","questionType":"table_completion","instructionSource":"source-pdf","instruction":"Complete the table below.\nWrite NO MORE THAN TWO WORDS from the text for each answer.\nWrite your answers in boxes 31–36 on your answer sheet.","options":[],
 "tableData":{"caption":"Four Core Theories of Parenting","headers":["Theory","Description"],"rows":[
 [{"text":"Social Learning Theory","rowspan":3},S(31,"Based on how reactions to children’s "," are reinforced.")],
 [sk,"Good conduct is rewarded and poor conduct ignored or sanctioned."],
 [sk,S(32,"Parents can be taught ","")],
 [{"text":"Attachment Theory","rowspan":2},S(33,"Based on the powerful "," between an infant and its caregiver and how this is created by how parents deal with their children’s needs.")],
 [sk,S(34,"Parents can be taught a better sensitivity and "," of children’s needs and behaviour.")],
 [{"text":"Parenting Styles Theory","rowspan":3},"Based on the relationship between a child’s behaviour and the parents’ parenting skills."],
 [sk,"Also known as an authoritative style."],
 [sk,S(35,"Parents are taught to encourage appropriate ","")],
 ["Human Ecology",S(36,"Based on a child’s relationship with its environment and the risks "," within it.")]]}},
{"start":37,"end":40,"title":"Questions 37–40","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nWrite NO MORE THAN TWO WORDS from the text for each answer.\nWrite your answers in boxes 37–40 on your answer sheet.","summaryTitle":"The Good-Enough Mother","summaryTitleStyle":"center-bold","renderMode":"numbered_tokens",
 "summaryText":"Winnicott’s theories are linked to the theory of attachment - an {{37}} on the part of the mother builds the relationship between mother and child. A mother’s heightened sensitivity before and after birth soon changes and allows her to realise how life carries on away from her child.\nThe good-enough mother manages her child to develop his/her healthy {{38}} She provides care and love and deals with the natural negative feelings produced by the pressure of caring for a baby. By doing so, the baby slowly realises he/she is safe and must abandon its feelings of {{39}}. In order to succeed, a good-enough mother must fail to fulfil some of the baby’s needs, so the baby learns the realities and independence of life.\nCritics say Winnicott did not alleviate pressure from mothers, but increased {{40}} that she must be solely responsible for rearing the child successfully."}]
E={
27:("মায়েরা নিজেদের এবং সমাজের প্রত্যাশার কারণে ভালো মা হওয়ার চাপে থাকেন কি?","প্রথম প্যারাগ্রাফে লেখক বলেছেন মা নিজে ও সমাজ যে প্রত্যাশা রাখে তা পূরণ করতে তিনি stress-এ থাকেন। প্রশ্নের pressure আর passage-এর stress একই অর্থ, তাই উত্তর YES।","pressure = stress, synonym খুঁজুন।"),
28:("এখন শিশুবিকাশের ক্ষেত্রে Winnicott-এর তত্ত্বের প্রভাব কম, লেখক কি তাই বলেছেন?","প্রথম প্যারাগ্রাফের শেষে আছে Winnicott-এর ধারণা শিশুবিকাশ পড়াশোনায় এখনও গুরুত্বপূর্ণ (remain important)। প্রশ্নে বলা হয়েছে প্রভাব কম, যা উল্টো কথা, তাই উত্তর NO।","remain important মানে এখনও গুরুত্বপূর্ণ, not influenced much-এর বিপরীত।"),
29:("পুরুষের breadwinner ভূমিকার কারণে তার ভালো বাবা হওয়ার চাপ কম, লেখক কি তা বলেছেন?","দ্বিতীয় প্যারাগ্রাফে নারী ও পুরুষ দুজনের কথা আছে, কিন্তু breadwinner ভূমিকা বা পুরুষের চাপ কম হওয়ার বিষয়ে কিছুই বলা হয়নি। তাই উত্তর NOT GIVEN।","শুধু men শব্দ থাকলেই উত্তর মেলে না, পুরো ধারণা থাকতে হবে।"),
30:("লেখক কি বলেছেন parenting নিয়ে ব্যাপক গবেষণা হয়নি?","দ্বিতীয় প্যারাগ্রাফে বলা আছে এই বিষয়টি intensively examined হয়েছে এবং নানা তত্ত্ব তৈরি হয়েছে। অর্থাৎ ব্যাপক গবেষণা হয়েছে, প্রশ্নের উল্টো। তাই উত্তর NO।","not widely studied বনাম intensively examined, স্পষ্ট বিপরীত।"),
31:("Social Learning Theory শিশুদের কিসের প্রতিক্রিয়া শক্তিশালী করার ওপর ভিত্তি করে?","তৃতীয় প্যারাগ্রাফে আছে children’s behaviour appropriately reinforced হলে উন্নতি হয়। তাই শূন্যস্থানে behaviour।","exact word নিন: behaviour।"),
32:("এই তত্ত্বে অভিভাবকদের কী শেখানো যায়?","একই প্যারাগ্রাফে আছে programmes teach parents strategies, অর্থাৎ শাস্তি ও পুরস্কারের কৌশল। তাই উত্তর strategies।","taught = teach parents, তার পরের শব্দ দেখুন।"),
33:("Attachment Theory শিশু ও যত্নকারীর মধ্যে কোন শক্তিশালী সম্পর্কের ওপর দাঁড়িয়ে?","চতুর্থ প্যারাগ্রাফে strong emotional bond with primary caregiver বলা আছে। powerful = strong, তাই উত্তর emotional bond।","দুই শব্দের সীমা, তাই emotional bond।"),
34:("অভিভাবকদের sensitivity ছাড়া আর কী উন্নত করা শেখানো হয়?","চতুর্থ প্যারাগ্রাফে আছে increasing parents’ understanding of their children’s requirements। needs = requirements, তাই উত্তর understanding।","better sensitivity and ___ এর পরে noun দরকার।"),
35:("Parenting Styles Theory-তে অভিভাবকদের কী উৎসাহিত করতে শেখানো হয়?","পঞ্চম প্যারাগ্রাফে আছে সন্তানদের high supervision-এর মধ্যে risk-taking অভিজ্ঞতা পেতে দিতে উৎসাহিত করা হয়। তাই উত্তর risk-taking।","encourage শব্দ ধরে ‘allow children to experience’ অংশ দেখুন।"),
36:("Human Ecology মডেল পরিবেশের ঝুঁকির পাশাপাশি কী বিবেচনা করে?","প্যারাগ্রাফের শেষে আছে এই মডেলের programme ঝুঁকি সামলাতে protective factors শক্তিশালী করার উপায় দেখে। তাই উত্তর protective factors।","risk শব্দের কাছেই নয়, শেষ বাক্যে উত্তর আছে।"),
37:("কিসের মাধ্যমে মা ও শিশুর সম্পর্ক গড়ে ওঠে?","ষষ্ঠ প্যারাগ্রাফে বলা আছে facilitating environment আসে একজন সাধারণ মায়ের মধ্যে থাকা unconscious process থেকে। তাই উত্তর unconscious process।","an এর পরে ব্যঞ্জনবর্ণ-শুরু শব্দ নয়, স্বরবর্ণ-শুরু শব্দ খুঁজুন।"),
38:("good-enough মা শিশুর কোন সুস্থ বিকাশ সহজ করেন?","সপ্তম প্যারাগ্রাফে আছে তিনি healthy maturational processes সহজ করে এমন পরিবেশ দেন। তাই উত্তর maturational processes।","healthy শব্দের পরের অংশটি নিন।"),
39:("নিরাপদ বোধ করলে শিশু কোন অনুভূতি ছেড়ে দেয়?","সপ্তম প্যারাগ্রাফে আছে শিশু নিরাপদ বোধ করলে omnipotence-এর অনুভূতি relinquish (ত্যাগ) করে। abandon = relinquish, তাই উত্তর omnipotence।","abandon = relinquish।"),
40:("সমালোচকদের মতে Winnicott মায়ের ওপর কী বাড়িয়েছেন?","অষ্টম প্যারাগ্রাফে সমালোচকেরা বলেন এই ধারণা বাস্তব মায়ের ওপর undue expectations চাপিয়েছে যে তাকেই বেশির ভাগ দায়িত্ব নিতে হবে। তাই উত্তর undue expectations।","increased এর পরে noun phrase, দুই শব্দের মধ্যে।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],"tip":v[2]} for k,v in E.items()}
json.dump({"id":"pdf-good-enough-mother","title":"The Good-Enough Mother","passage":P,"questions":Q,"groups":G,"explain":ex},open(os.path.join(R,'tools/new_tests/good-enough-mother.json'),'w'),ensure_ascii=False,indent=1)
print('ok',len(P))
