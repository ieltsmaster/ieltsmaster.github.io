import json,subprocess,re
pdf='new_pdfs/_new/The art of deception.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','2',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('IELTS Academic Reading')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if 'Dhaka English Lab' not in l and not l.startswith('IELTS Reading') and l!='The art of deception' and not l.startswith('Do tiny changes')]
blocks=[];cur=[]
for l in lines:
    if l: cur.append(l)
    elif cur: blocks.append(' '.join(cur));cur=[]
if cur: blocks.append(' '.join(cur))
P=[]
for b in blocks:
    if P and not re.search(r'[.!?"”]$',P[-1]): P[-1]+=' '+b
    else: P.append(b)
P=[re.sub(r'(\w)- (\w)',lambda m:m.group(1)+'-'+m.group(2),x) for x in P]
P=[y for x in P for y in (re.split(r'(?<=stop them\.) (?=Fortunately)',x))]
assert len(P)==7,len(P)
for p in P: assert not re.search(r'Questions|Choose|Complete the|TRUE|YES\b',p),p[:50]
def mc(n,t,o,a,ev):return {"number":n,"text":t,"options":[{"letter":l,"text":x} for l,x in zip("ABCD",o)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
W=["consequences","crimes","false beliefs","motives","justice","accuracy","acting","research","ratings"]
BANK=[{"letter":l,"text":t} for l,t in zip("ABCDEFGHI",W)]
def mo(n,t,a,ev):return {"number":n,"text":t,"options":BANK,"type":"matching_options","answer":a,"ngNote":False,"evidence":ev}
Q=[mc(27,"According to the writer, Ekman became interested in lying after a question from his",["peers","patients","students","teachers"],"C","addressing a group of young psychiatrists in training when he was asked a question"),
mc(28,"The writer refers to the 12-minute interviews in order to",["illustrate how frequently patients lie","describe the origins of Ekman’s theories","compare Ekman’s research to previous studies","show how patients’ behaviour is affected by filming"],"B","He termed his discovery"),
mc(29,"What is the writer’s point in the third paragraph?",["Micro-expressions are common to all people.","Recent research has refuted an old idea.","With practice we can learn to control our micro-expressions.","Human society is too complex to allow for generalisations."],"A","are universal"),
mc(30,"What are we told about Ekman’s conclusions from his tests?",["It’s natural for people to lie.","Few untrained people can detect lying.","Most liars suffer from periods of depression.","All of his subjects were trained to identify micro-expressions."],"B","only 50 people, whom he calls"),
mc(31,"What point does the writer make about Ekman’s techniques in the fourth paragraph?",["They take decades to teach.","They have been in great demand.","They have aroused the suspicions of some agencies.","They can be used by a limited range of occupations."],"B","he has been called in by the FBI and CIA"),
mo(32,"Initially, Ekman was unenthusiastic about the TV project because he feared the possibility of encouraging viewers 32. ________","C","create the quite inaccurate impression among audiences"),
mo(33,"For example, he was worried that one day the programme could result in 33. __________ not being carried out.","E","he was concerned about unfair convictions"),
mo(34,"he is not aware of any other comparable programme based on a single person’s 34. __________","H","a commercial TV drama has been based on the work of just one scientist"),
mo(35,"The 35. __________ of the show’s producer have been another pleasant surprise","D","the producer's manifestly serious and well-intentioned reasons for making the programme"),
mo(36,"considering the genre of the programme, Ekman is happy with the show’s overall 36. __________","F","probably 80-90 per cent of the show is based on fact"),
tf(37,"Ekman regrets the lies he told as a child.","NOT GIVEN",""),
tf(38,"People who are good at lying tend to be good at detecting lies.","FALSE","ability to detect a lie and the ability to lie successfully are completely unrelated"),
tf(39,"Ekman has worked with poker players to help them lie more convincingly.","NOT GIVEN",""),
tf(40,"Ekman is more interested in the types of lies with serious consequences.","TRUE","He prefers to focus on the kinds of lies where the liar would be on grave trouble if they were found out")]
TFI="Do the following statements agree with the claims of the writer in Reading Passage 3?\nWrite the correct answer in boxes 37–40 on your answer sheet.\nWrite\nTRUE if the statement is true\nFALSE if the statement is false\nNOT GIVEN if the information is not given in the passage"
G=[{"start":27,"end":31,"title":"Questions 27–31","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D.\nWrite the correct letter in boxes 27–31 on your answer sheet."},
{"start":32,"end":36,"title":"Questions 32–36","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary using the list of words, A–I, below.\nWrite the correct letter, A–I, in boxes 32–36 on your answer sheet.","summaryTitle":"The television series based on Ekman’s work","summaryTitleStyle":"center-bold","optionsTitle":"List of Words","options":BANK,
"summaryText":"A new TV series based on Ekman’s work features a hero named Lightman, who detects lies. Initially, Ekman was unenthusiastic about the TV project because he feared the possibility of encouraging viewers {{32}} For example, he was worried that one day the programme could result in {{33}} not being carried out. Ultimately, though, he has given the show his blessing because he is not aware of any other comparable programme based on a single person’s {{34}} The {{35}} of the show’s producer have been another pleasant surprise and, considering the genre of the programme, Ekman is happy with the show’s overall {{36}}"},
{"start":37,"end":40,"title":"Questions 37–40","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":TFI}]
E={27:("Ekman কার প্রশ্নের পর মিথ্যা নিয়ে আগ্রহী হন?","প্রথম অনুচ্ছেদে বলা হয়েছে Ekman প্রশিক্ষণরত তরুণ psychiatrists-দের সামনে বক্তব্য দিচ্ছিলেন এবং তাদেরই একজন প্রশ্নটি করেন। তারা training-এ থাকা শিক্ষার্থী, তাই উত্তর C (students)।","patients শব্দটি passage-এ আছে, কিন্তু প্রশ্নকারী patient নয়।"),
28:("12-minute interview কেন উল্লেখ করা হয়েছে?","দ্বিতীয় অনুচ্ছেদে ওই interview ফিল্ম ধীর করে দেখে Ekman প্রথম micro-expression আবিষ্কার করেন। অর্থাৎ interview তাঁর তত্ত্বের সূচনা (origin) দেখায়, তাই উত্তর B।","'কেন উল্লেখ' প্রশ্নে উদ্দেশ্য বুঝতে হয়।"),
29:("তৃতীয় অনুচ্ছেদের মূল বক্তব্য কী?","এখানে বলা হয়েছে সাতটি মৌলিক আবেগের মুখের পেশি ভাষা ও সংস্কৃতি নির্বিশেষে একই। universal = সবার মধ্যে common, তাই উত্তর A।","B ভুল, কারণ গবেষণা Darwin-এর পুরনো ধারণাকে সমর্থন করেছে, খণ্ডন করেনি।"),
30:("Ekman-এর test থেকে কী জানা যায়?","১৫০০০ জনের মধ্যে মাত্র ৫০ জন এই ক্ষণস্থায়ী সংকেত ধরতে পেরেছেন। অর্থাৎ প্রশিক্ষণহীন খুব কম মানুষ মিথ্যা ধরতে পারে, তাই উত্তর B।",""),
31:("চতুর্থ অনুচ্ছেদে Ekman-এর কৌশল সম্পর্কে কী বলা হয়েছে?","FBI, CIA ও অসংখ্য সংস্থা তাঁকে ডেকেছে, কর্মশালাও করেছেন। অর্থাৎ কৌশলটির চাহিদা অনেক বেশি (in great demand), তাই উত্তর B।",""),
32:("শুরুতে Ekman কেন টিভি প্রকল্প নিয়ে অনুৎসাহী ছিলেন?","তিনি ভয় পেয়েছিলেন দর্শকদের মধ্যে ভুল ধারণা তৈরি হবে যে অপরাধীরা আর মিথ্যা বলে পার পাবে না। inaccurate impression = false beliefs, তাই উত্তর C।",""),
33:("অনুষ্ঠানের কারণে কী যথাযথভাবে বাস্তবায়িত না হওয়ার আশঙ্কা ছিল?","তিনি অন্যায় দণ্ডের (unfair convictions) আশঙ্কা করেছিলেন, অর্থাৎ ন্যায়বিচার (justice) ঠিকভাবে না হওয়ার, তাই উত্তর E।",""),
34:("একজনের কীসের ওপর ভিত্তি করে এমন অনুষ্ঠান আর নেই?","প্রথমবার একটি টিভি নাটক একজন বিজ্ঞানীর কাজের ওপর ভিত্তি করে তৈরি হয়েছে। বিজ্ঞানীর কাজ = research, তাই উত্তর H।",""),
35:("প্রযোজকের কোন বিষয় তাঁকে মুগ্ধ করেছে?","প্রযোজকের manifestly serious ও well-intentioned reasons, অর্থাৎ motives, তাই উত্তর D।",""),
36:("অনুষ্ঠানের সামগ্রিক কীসে Ekman সন্তুষ্ট?","তাঁর মতে ৮০-৯০ শতাংশ তথ্য বাস্তবভিত্তিক, নাটকের জন্য যথেষ্ট। এটি accuracy বোঝায়, তাই উত্তর F।",""),
37:("ছোটবেলায় বলা মিথ্যার জন্য Ekman অনুতপ্ত।","passage-এ তিনি ছোটবেলা থেকেই খারাপ মিথ্যাবাদী ছিলেন বলা আছে, কিন্তু অনুতাপের কোনো তথ্য নেই। তাই NOT GIVEN।",""),
38:("যারা ভালো মিথ্যা বলে তারা মিথ্যা ধরতেও ভালো।","passage বলছে মিথ্যা ধরার ও সফলভাবে মিথ্যা বলার ক্ষমতা সম্পূর্ণ সম্পর্কহীন (completely unrelated)। তাই FALSE।",""),
39:("Ekman poker player-দের আরও বিশ্বাসযোগ্যভাবে মিথ্যা বলতে সাহায্য করেছেন।","poker player-এর কথা আছে, কিন্তু তাদের সঙ্গে Ekman কাজ করেছেন এমন তথ্য নেই। তাই NOT GIVEN।",""),
40:("Ekman গুরুতর পরিণতির মিথ্যায় বেশি আগ্রহী।","তিনি এমন মিথ্যায় মনোযোগ দিতে পছন্দ করেন যেখানে ধরা পড়লে মিথ্যাবাদী grave trouble-এ পড়ত। তাই TRUE।","")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-the-art-of-deception","title":"The art of deception","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/the-art-of-deception.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
