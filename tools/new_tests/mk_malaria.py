import json,re
pdf='new_pdfs/_new/MALARIA.pdf'
exec(open('pdf_passage.py').read().split("print(title)")[0].replace("sys.argv[1]","pdf"))
P=[re.sub(r'(\w)- (\w)',lambda m:m.group(0) if m.group(1).isupper() else m.group(1)+'-'+m.group(2),x) for x in paras[1:]]
out=[]
for p in P:
    i=p.find('The third challenge is cultural.')
    if i>0: out+= [p[:i].strip(),p[i:].strip()]
    else: out.append(p)
P=out
assert len(P)==8,len(P)
for p in P: assert not any(k in p for k in ('Questions','Choose','Complete the','Shakhawoat'))
TF="Do the following statements agree with the information given in the passage?\nWrite TRUE, FALSE or NOT GIVEN."
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[co(1,"17th century – {{1}} discovered to effectively treat malaria.","Quinine","quinine from the bark of the cinchona tree"),
co(2,"Plasmodium pathogen: {{2}} and tricky; lives in both mosquito (cold-blooded) and human (warm-blooded).","Complex","is not only complex, but also devious"),
co(3,"7-stage life cycle; alters its {{3}} during each phase.","Physiology","presenting a different physiology at each stage"),
co(4,"Ability to stay {{4}} for a short or long time.","Dormant","It can also remain dormant in the human body"),
co(5,"Anopheles mosquitos like watery places for reproduction – should be focus for {{5}}.","Extermination campaign","it would seem logical to carry out an extermination campaign directed at these"),
co(6,"Different habits: most like it hot, but some can {{6}} in cold weather.","Hibernate","some hibernate (with their parasites) through northern winters"),
co(7,"Malaria often occurs in poor places without any {{7}} to allow distribution of treatment.","Infrastructure","there is no infrastructure in these places to effect delivery"),
co(8,"Malaria, although life-threatening, is considered {{8}} by those most likely to get it.","Normal","this potentially lethal disease is"),
tf(9,"DDT failed to kill all the mosquitos that were sprayed.","TRUE","Although the majority of mosquitos perished, those that survived the chemical bred new generations of mutated mosquitos"),
tf(10,"The WHO tried to kill mosquitos using chloroquine.","FALSE","They had developed a synthetic antimalarial drug, chloroquine"),
tf(11,"After the use of DDT and chloroquine, some people became immune to the disease.","FALSE","everyone was vulnerable and the death toll was huge"),
tf(12,"People in malarious areas refuse to use the bed nets.","NOT GIVEN",""),
tf(13,"One aim of the environmental approach is to shorten the lives of mosquitos.","TRUE","Anything that reduces mosquito longevity by removing breeding facilities")]
for q in Q:
    if q['type']=='completion': q['text']=q['text'].replace('{{%d}}'%q['number'],'%d. ----------'%q['number'])
G=[{"start":1,"end":8,"title":"Questions 1–8","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the notes below.\nChoose NO MORE THAN TWO WORDS from the passage for each answer.","summaryTitle":"The fight against Malaria","summaryTitleStyle":"center-bold",
"summaryText":"• Age-old disease still widespread today.\n• 17th century – {{1}} discovered to effectively treat malaria.\n• 19th century – mosquitos revealed as the carrier (not mal aria).\nThree problems to overcoming malaria:\n1. Scientific\n• Plasmodium pathogen: {{2}} and tricky; lives in both mosquito (cold-blooded) and human (warm-blooded).\n• 7-stage life cycle; alters its {{3}} during each phase.\n• Ability to stay {{4}} for a short or long time.\n• Anopheles mosquitos like watery places for reproduction – should be focus for {{5}}.\n• But different species favour different kinds of water.\n• Different habits: most like it hot, but some can {{6}} in cold weather.\n2. Economic\n• Malaria often occurs in poor places without any {{7}} to allow distribution of treatment.\n3. Cultural\n• Malaria, although life-threatening, is considered {{8}} by those most likely to get it.\n• All these problems add up to a fourth, political challenge.","renderMode":"numbered_tokens"},
{"start":9,"end":13,"title":"Questions 9–13","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":TF}]
E={
"1":("১৭শ শতাব্দীতে ম্যালেরিয়ার কার্যকর চিকিৎসা হিসেবে _____ আবিষ্কৃত হয়।","প্যাসেজের প্রথম প্যারাগ্রাফে আছে, ১৬০০-এর দশকে পেরুতে সিনকোনা গাছের ছাল থেকে quinine পাওয়া গিয়েছিল। 1600s মানে ১৭শ শতাব্দী, আর cure মানে চিকিৎসা। তাই উত্তর Quinine।","প্রশ্নে century থাকলে প্যাসেজে সাল বা দশক খুঁজুন।"),
"2":("Plasmodium রোগজীবাণুটি _____ এবং চতুর।","প্যাসেজে আছে plasmodium শুধু complex নয়, devious-ও। প্রশ্নের tricky শব্দটি devious-এর কাছাকাছি, তাই এর আগে বসবে complex।","প্রশ্নের শব্দের synonym খুঁজুন।"),
"3":("সাতটি ধাপের জীবনচক্রে প্রতিটি ধাপে এটি নিজের _____ বদলায়।","প্যাসেজে আছে এটি সাতবার রূপান্তরিত হয় এবং প্রতিটি ধাপে আলাদা physiology দেখায়। alters = বদলায়, তাই উত্তর Physiology।",""),
"4":("এটি অল্প বা দীর্ঘ সময় _____ অবস্থায় থাকতে পারে।","প্যাসেজে আছে এটি মানবদেহে কয়েক দিন থেকে কয়েক দশক পর্যন্ত dormant (সুপ্ত) থাকতে পারে। days to decades = short or long time।",""),
"5":("Anopheles মশা জলাভূমিতে বংশবৃদ্ধি করে, তাই এটিই হওয়া উচিত _____ এর লক্ষ্য।","প্যাসেজে আছে মশা ভেজা জায়গায় বংশবৃদ্ধি করে, তাই সেগুলোর বিরুদ্ধে extermination campaign চালানো যুক্তিসঙ্গত মনে হয়। উত্তর সর্বোচ্চ দুই শব্দ: Extermination campaign।",""),
"6":("বেশিরভাগ মশা গরম পছন্দ করলেও কিছু মশা ঠান্ডা আবহাওয়ায় _____ করতে পারে।","প্যাসেজে আছে কিছু মশা (পরজীবীসহ) উত্তরের শীতকালে hibernate করে, অর্থাৎ শীতনিদ্রায় যায়। প্রশ্নে can-এর পরে verb-এর মূল রূপ বসে, তাই Hibernate।",""),
"7":("দরিদ্র এলাকায় চিকিৎসা পৌঁছানোর মতো কোনো _____ নেই।","তৃতীয় প্যারাগ্রাফে আছে, সেসব জায়গায় delivery করার মতো infrastructure নেই: রাস্তা, বিদ্যুৎ, ক্লিনিক বা চিকিৎসক নেই। without any = no, তাই উত্তর Infrastructure।",""),
"8":("প্রাণঘাতী হলেও যাদের ম্যালেরিয়া হওয়ার ঝুঁকি বেশি, তারা এটিকে _____ মনে করে।","চতুর্থ প্যারাগ্রাফে আছে, ম্যালেরিয়াপ্রবণ এলাকায় এই potentially lethal রোগকে ‘normal’ ধরা হয়। life-threatening = potentially lethal, তাই উত্তর Normal।",""),
"9":("DDT স্প্রে করা সব মশাকে মারতে ব্যর্থ হয়েছিল।","প্যাসেজে আছে অধিকাংশ মশা মারা গেলেও যেগুলো বেঁচে ছিল তারা নতুন পরিবর্তিত (mutated) মশার বংশধর তৈরি করে। অর্থাৎ সব মশা মরেনি, তাই TRUE।","all-এর বিপরীতে majority, survived এমন শব্দ দেখুন।"),
"10":("WHO ক্লোরোকুইন ব্যবহার করে মশা মারার চেষ্টা করেছিল।","প্যাসেজে আছে WHO এবার শুধু পরজীবী (parasite)-কে লক্ষ্য করেছিল এবং chloroquine একটি antimalarial drug। মশা মারার কথা নয়, তাই FALSE।","মশা আর পরজীবীর পার্থক্য খেয়াল করুন।"),
"11":("DDT ও ক্লোরোকুইন ব্যবহারের পর কিছু মানুষ রোগপ্রতিরোধী হয়ে ওঠে।","প্যাসেজে আছে আগে আংশিক রোগপ্রতিরোধ ক্ষমতা ছিল, কিন্তু DDT ও chloroquine অভিযানের কারণে রোগমুক্ত থাকায় এখন সবাই ঝুঁকিতে (vulnerable) পড়ে। তাই উত্তর FALSE।","Previously ও Now, however দেখে সময়ের তফাত বুঝুন।"),
"12":("ম্যালেরিয়াপ্রবণ এলাকার মানুষ মশারি ব্যবহার করতে অস্বীকার করে।","প্যাসেজে আছে মানুষকে মশারি ব্যবহারে উৎসাহিত করতে হয় এবং মশারি অস্বস্তিকর। কিন্তু তারা অস্বীকার (refuse) করে, এমন কথা কোথাও নেই। তাই NOT GIVEN।","encourage আর refuse এক নয়।"),
"13":("পরিবেশগত পদ্ধতির একটি লক্ষ্য মশার আয়ু কমানো।","শেষ প্যারাগ্রাফে আছে যা কিছু mosquito longevity (মশার আয়ু) কমায়, যেমন প্রজননস্থল সরানো, তা ম্যালেরিয়া ছড়ানো কমাতে পারে। shorten the lives = reduces longevity, তাই TRUE।","longevity মানে আয়ু।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-malaria","title":"Malaria","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/malaria.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
