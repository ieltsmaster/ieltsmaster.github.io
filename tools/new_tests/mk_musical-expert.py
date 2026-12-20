import json,subprocess,re
pdf='new_pdfs/_new/What Makes a Musical Expert.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt[txt.index('What makes a musical expert?')+len('What makes a musical expert?'):]
body=body.split('Questions 27')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l]
starts=['How does someone','It is evident','Brain studies','Results of research','The evidence against','Anders Ericsson','The ten-thousand-hour','The classic rebuttal','Individuals with absolute pitch:']
P=[];cur=None
for l in lines:
    if any(l.startswith(s) for s in starts):
        cur=[l];P.append(cur)
    else:
        cur.append(l)
P=[re.sub(r'(\w)- (\w)',lambda m:m.group(1)+'-'+m.group(2),' '.join(p)) for p in P]
P[-1]='*'+P[-1] if False else P[-1]
assert len(P)==9,len(P)
for p in P:
    assert not re.search(r'Questions|Choose|Complete the|TRUE|YES\b',p),p[:50]
    assert 'Dhaka' not in p
def mc(n,t,o,a,ev):return {"number":n,"text":t,"options":[{"letter":l,"text":x} for l,x in zip("ABCD",o)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
O=[{"letter":x,"text":x} for x in ["YES","NO","NOT GIVEN"]]
def yn(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"yesno","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
W=["popular","artistic","completed","eight","tuition","encouragement","inherited","four","practice","two"]
BANK=[{"letter":l,"text":t} for l,t in zip("ABCDEFGHIJ",W)]
def mo(n,t,a,ev):return {"number":n,"text":t,"options":BANK,"type":"matching_options","answer":a,"ngNote":False,"evidence":ev}
Q=[
mc(27,"In the first paragraph, the writer suggests that a musician who is talented is someone",["who is aware of being set apart from other people.","whose brain structure is unlike that of other people.","who can perform extremely well in early childhood.","whose essential skills are more varied than those of ordinary people."],"B","they have a set of abilities - or neural structures - that are totally different from those of the rest of us"),
mc(28,"According to the writer, what is unclear about the findings of Gottfried Schlaug?",["which part of the brain is linked to a particular musical skill.","which type of musical skill leads to the greatest change in the brain.","whether a feature of the brain is a cause or an effect of a musical skill.","whether the acquisition of a musical skill is easier for some people than others."],"C","it’s not clear if it starts out larger in people who eventually acquire AP, or if the acquisition of AP makes the planum increase in size"),
mc(29,"According to the writer, what has been established by studies of violin players?",["Changes may occur in the brain following violin practice.","Left-handed violinists have a different brain structure from other people.","A violinist’s hand size is not due to practice but to genetic factors.","Violinists are born with brains that have a particular structure."],"A","increases in size as a result of practice"),
mc(30,"According to the writer, findings on the amount of practice done by expert musicians suggest that",["talent may have little to do with expertise.","practice may actually prevent the development of talent.","talent may not be recognised by teachers.","expertise may be related to quality of instruction."],"A","the students who achieved the highest performance ratings had practiced the most, irrespective of which ‘talent’ group they had been assigned to"),
yn(31,"Anders Ericsson’s work with cognitive psychology has influenced other researchers.","NOT GIVEN",""),
yn(32,"Different areas of expertise seem to have one specific thing in common.","YES","ten thousand hours of practice is required to achieve the level of mastery associated with being a world-class expert - in anything"),
yn(33,"In order to be useful, practice must be carried out regularly every day.","NOT GIVEN",""),
yn(34,"Anyone who practices for long enough can reach the level of a world-class expert.","NO","why some people do not seem to get anywhere when they practice"),
yn(35,"Occasionally, someone can become an expert at global level with fewer than 10,000 hours’ practice.","NO","no-one has yet found a case in which true world-class expertise was accomplished in less time"),
yn(36,"Existing knowledge of learning and cognitive skills supports the importance of practice.","YES","The ten-thousand-hour theory is consistent with what we know about how the brain learns"),
mo(37,"The case of Mozart: the young Mozart received a lot of 37. _______ from his father","E","Mozart had an expert teacher in his father"),
mo(38,"the symphony he wrote at the age of 38. ________","D","Mozart did not write it until he was eight"),
mo(39,"was not 39. _______ and may be of only academic interest","A","this early work received little acclaim and was not performed very often"),
mo(40,"expertise is not solely the result of 40. _______ characteristics","G","inborn traits may not be the only cause"),
]
YNI="Do the following statements agree with the claims of the writer in Reading Passage 3?\nIn boxes 31–36 on your answer sheet, write:\nYES if the statement agrees with the claims of the writer.\nNO if the statement contradicts the claims of the writer.\nNOT GIVEN if it is impossible to say what the writer thinks about this."
G=[{"start":27,"end":30,"title":"Questions 27–30","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D.\nWrite the correct letter in boxes 27–30 on your answer sheet."},
{"start":31,"end":36,"title":"Questions 31–36","questionType":"yes_no_not_given","instructionSource":"source-pdf","instruction":YNI,"options":[]},
{"start":37,"end":40,"title":"Questions 37–40","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary using the list of words, A–J, below.\nWrite the correct letter, A–J, in boxes 37–40 on your answer sheet.","summaryTitle":"Mozart","summaryTitleStyle":"center-bold","optionsTitle":"List of Words","options":BANK,
"summaryText":"The case of Mozart could be quoted as evidence against the 10,000-hour-practice theory. However, the writer points out that the young Mozart received a lot of {{37}} from his father, and that the symphony he wrote at the age of {{38}} was not {{39}} and may be of only academic interest. The case therefore supports the view that expertise is not solely the result of {{40}} characteristics."}]
E={
"27":("প্রথম অনুচ্ছেদে লেখক কী বোঝাতে চেয়েছেন যে একজন প্রতিভাবান সংগীতশিল্পী কেমন?","প্রথম অনুচ্ছেদে প্রশ্ন তোলা হয়েছে বিশেষজ্ঞদের এমন কিছু ক্ষমতা বা neural structures আছে কি না যা অন্যদের থেকে সম্পূর্ণ আলাদা (totally different)। talent বলতে জন্মগত মস্তিষ্কের গঠনকেই বোঝানো হয়েছে, তাই উত্তর B।","neural structures = brain structure; totally different = unlike other people।"),
"28":("গটফ্রিড শ্লাউগের গবেষণার কোন বিষয়টি অস্পষ্ট?","Absolute pitch আছে এমনদের planum temporale বড়। কিন্তু এটি আগে থেকেই বড় ছিল (cause), নাকি AP অর্জনের ফলে বড় হয়েছে (effect), তা পরিষ্কার নয়। তাই উত্তর C।",""),
"29":("বেহালাবাদকদের নিয়ে গবেষণা থেকে কী প্রতিষ্ঠিত হয়েছে?","বাম হাত নিয়ন্ত্রণকারী মস্তিষ্কের অংশ অনুশীলনের ফলে আকারে বড় হয় (increases in size as a result of practice)। অর্থাৎ অনুশীলনের পর মস্তিষ্কে পরিবর্তন ঘটতে পারে, তাই উত্তর A।",""),
"30":("বিশেষজ্ঞ সংগীতশিল্পীদের অনুশীলনের পরিমাণ নিয়ে গবেষণা কী ইঙ্গিত দেয়?","যারা সবচেয়ে বেশি অনুশীলন করেছে তারাই সেরা ফল করেছে, তারা ‘talent’ গ্রুপের যেটিতেই থাকুক না কেন (irrespective)। তাই talent-এর ভূমিকা সামান্য হতে পারে, উত্তর A।","irrespective of = বিবেচনা না করে।"),
"31":("অ্যান্ডার্স এরিকসনের cognitive psychology-সংক্রান্ত কাজ অন্য গবেষকদের প্রভাবিত করেছে।","প্যাসেজে বলা আছে এরিকসন বিষয়টিকে cognitive psychology-র সাধারণ সমস্যা হিসেবে দেখেন। কিন্তু তাঁর কাজ অন্য গবেষকদের প্রভাবিত করেছে কি না, সে তথ্য নেই। তাই NOT GIVEN।",""),
"32":("বিভিন্ন ক্ষেত্রের বিশেষজ্ঞতায় একটি নির্দিষ্ট সাধারণ বিষয় আছে বলে মনে হয়।","সুরকার, আইস স্কেটার, পিয়ানোবাদক, দাবাড়ু—সব ক্ষেত্রেই বিশ্বমানের দক্ষতার জন্য প্রায় দশ হাজার ঘণ্টা অনুশীলন লাগে। এটিই সাধারণ বিষয়, তাই YES।",""),
"33":("কার্যকর হতে হলে অনুশীলন প্রতিদিন নিয়মিত করতে হবে।","সপ্তাহে প্রায় ২০ ঘণ্টার উদাহরণ আছে, কিন্তু প্রতিদিন করতেই হবে এমন কথা লেখক বলেননি। তাই NOT GIVEN।","every day শব্দটি সতর্কভাবে দেখুন।"),
"34":("যথেষ্ট দীর্ঘ সময় অনুশীলন করলে যে কেউ বিশ্বমানের বিশেষজ্ঞ হতে পারে।","লেখক স্বীকার করেছেন কিছু মানুষ অনুশীলন করেও কোথাও পৌঁছাতে পারে না। তাই anyone কথাটি লেখকের বক্তব্যের বিপরীত, উত্তর NO।",""),
"35":("কখনো কখনো কেউ ১০,০০০ ঘণ্টার কম অনুশীলনে বিশ্বমানের বিশেষজ্ঞ হতে পারে।","লেখক বলেছেন এর চেয়ে কম সময়ে বিশ্বমানের দক্ষতা অর্জনের কোনো দৃষ্টান্ত এখনো পাওয়া যায়নি। তাই বক্তব্যটি বিপরীত, উত্তর NO।",""),
"36":("শেখা ও cognitive skills সম্পর্কে বিদ্যমান জ্ঞান অনুশীলনের গুরুত্বকে সমর্থন করে।","দশ হাজার ঘণ্টার তত্ত্ব মস্তিষ্ক কীভাবে শেখে তার সঙ্গে সামঞ্জস্যপূর্ণ (consistent with)। বেশি অনুশীলনে বেশি neural trace তৈরি হয়। তাই YES।","consistent with = supports।"),
"37":("মোৎসার্ট তাঁর বাবার কাছ থেকে কী পেয়েছিলেন?","প্যাসেজে বলা আছে মোৎসার্টের বাবা ছিলেন একজন দক্ষ শিক্ষক (expert teacher)। তাই সংগীত শিক্ষা বা tuition, উত্তর E।",""),
"38":("মোৎসার্ট কত বছর বয়সে প্রথম symphony লিখেছিলেন?","জনপ্রিয় ধারণা চার বছর, কিন্তু প্যাসেজে বলা হয়েছে এটি তথ্যগত ভুল; তিনি আট বছর বয়সের আগে লেখেননি। তাই উত্তর D (eight), H (four) ফাঁদ।","four হলো distractor।"),
"39":("সেই symphony-টি কেমন ছিল?","প্যাসেজে বলা আছে এটি সামান্য প্রশংসা পেয়েছিল এবং খুব কমই পরিবেশিত হয়েছিল। অর্থাৎ জনপ্রিয় ছিল না (not popular), উত্তর A।",""),
"40":("বিশেষজ্ঞতা শুধু কোন ধরনের বৈশিষ্ট্যের ফল নয়?","লেখক বলেছেন inborn traits-ই একমাত্র কারণ নাও হতে পারে। inborn = inherited, তাই উত্তর G।","inborn = inherited।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-musical-expert","title":"What makes a musical expert?","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/musical-expert.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
