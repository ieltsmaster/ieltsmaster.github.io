import json,subprocess,re
pdf='new_pdfs/_new/Reclaiming the future of Aral Sea.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('IELTS Reading – Questions 1–13')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith('A recent exam') and l!='Reclaiming the future of Aral Sea']
secs=[];cur=None
for l in lines:
    m=re.fullmatch(r'Paragraph ([A-F])',l)
    if m:cur=[m.group(1)];secs.append(cur)
    else:cur.append(l)
assert len(secs)==6
P=[s[0]+'. '+' '.join(s[1:]) for s in secs]
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the','Answer','Write the','Dhaka'))
L="ABCDEF"
OP=[{"letter":x,"text":x} for x in L]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":OP,"type":"matching_paragraphs","answer":a,"ngNote":False,"evidence":ev}
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mp(1,"A mission impossible","D","Returning the entire Aral Sea to its 1960s state is unrealistic."),
mp(2,"An extremely worrying trend for one main part of the Aral Sea","F","The Large Aral faces a difficult future; it continues to shrink rapidly."),
mp(3,"An uncompleted project because of political reasons","A","ending a grand Soviet plan to channel in water from distant Siberian rivers"),
mp(4,"A promising recovery in the future","E","Marshlands and fish populations would improve even more"),
mp(5,"A strongly affected populated district","C","the most densely settled and most economically and ecologically important area in the region"),
mp(6,"The disclosure of a big secret","A","The Soviet Union hid the sea’s demise for decades until 1985, when leader Mikhail Gorbachev revealed the great environmental and human tragedy"),
tf(7,"In response to the increasingly growing population, not all nations near the Aral Sea consider plans which will enhance the severity of the problems the Aral Sea is faced with.","TRUE","Yet four of the five former Soviet republics in the Aral Sea basin (Kazakhstan is the exception) intend to expand irrigation, mainly to feed growing populations."),
tf(8,"The willingness of Kazakhstan to take restoration action to save the Small Aral Sea is somehow not certain.","TRUE","it is not clear that Kazakhstan has the means or desire to pursue it"),
tf(9,"The western basin seems to have a destined future regardless of the influx of groundwater.","FALSE","The western basin’s fate depends on ground-water inflow"),
co(10,"10. The 10. ---------- freshwater and sediment","spring floods","Greatly reduced river flows ended the spring floods that sustained wetlands with freshwater and enriched sediment."),
co(11,"11. decrease in 11. ---------- river flows","reduced","Greatly reduced river flows ended the spring floods"),
co(12,"12. increase in 12. ---------- salinity","rising","because of rising salinity and loss of spawning and feeding grounds"),
co(13,"13. spots for 13. ---------- spawning and feeding","spawning and feeding","loss of spawning and feeding grounds")]
# fix 13: blank covers the words themselves
Q[12]["text"]="13. decrease in spots for 13. ----------"
G=[{"start":1,"end":6,"title":"Questions 1–6","questionType":"matching_information","instructionSource":"source-pdf","instruction":"Matching Information\nThe Reading Passage has seven paragraphs, A–F.\nWhich paragraph contains the following information?\nWrite the correct letter A–F in boxes 1–6 on your answer sheet.\nNB: You may use any letter more than once."},
{"start":7,"end":9,"title":"Questions 7–9","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":"TRUE / FALSE / NOT GIVEN\nDo the following statements agree with the information given in the Reading Passage?\nIn boxes 7–9 on your answer sheet, write:\nTRUE — if the statement agrees with the information\nFALSE — if the statement contradicts the information\nNOT GIVEN — if there is no information on this"},
{"start":10,"end":13,"title":"Questions 10–13","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Summary Completion\nComplete the following summary of the paragraphs of the Reading Passage, using NO MORE THAN THREE WORDS from the Reading Passage for each answer.\nWrite your answers in boxes 10–13 on your answer sheet.","renderMode":"numbered_tokens",
"summaryText":"The {{10}} freshwater and sediment produced by the floodwaters, which were ceased because of the decrease in {{11}} river flows of the Aral Sea, are the main sources to keep the wetlands alive. The types of fish living in it experienced a devastating tragedy as a result of the increase in {{12}} salinity and a decrease in spots for {{13}} spawning and feeding, with a good example being the extinction of a specific fish."}]
E={
"1":("কোন প্যারাগ্রাফে ‘অসম্ভব এক মিশন’ সম্পর্কে তথ্য আছে।","D প্যারাগ্রাফে বলা হয়েছে পুরো আরাল সাগরকে ১৯৬০-এর অবস্থায় ফিরিয়ে নেওয়া ‘unrealistic’ (অবাস্তব)। mission impossible = unrealistic, তাই উত্তর D।","প্রশ্নের শব্দ হুবহু খুঁজবেন না, সমার্থক শব্দ খুঁজুন।"),
"2":("আরাল সাগরের একটি প্রধান অংশের জন্য অত্যন্ত উদ্বেগজনক প্রবণতা কোন প্যারাগ্রাফে।","F প্যারাগ্রাফের শুরুতেই আছে, Large Aral-এর ভবিষ্যৎ কঠিন এবং এটি দ্রুত সংকুচিত হচ্ছে। এটাই উদ্বেগজনক প্রবণতা, তাই উত্তর F।",""),
"3":("রাজনৈতিক কারণে অসমাপ্ত একটি প্রকল্প কোন প্যারাগ্রাফে।","A প্যারাগ্রাফে আছে, ১৯৯১ সালে সোভিয়েত ইউনিয়ন ভেঙে যাওয়ায় সাইবেরিয়ার নদী থেকে পানি আনার বিশাল সোভিয়েত পরিকল্পনা শেষ হয়ে যায়। তাই উত্তর A।","political reasons = সোভিয়েত ইউনিয়নের বিলুপ্তি।"),
"4":("ভবিষ্যতে আশাব্যঞ্জক পুনরুদ্ধার কোন প্যারাগ্রাফে।","E প্যারাগ্রাফে Small Aral-এর পুনরুদ্ধারের সম্ভাবনা আছে: লবণাক্ততা কমবে, জলাভূমি ও মাছ বাড়বে, নৌচলাচল আবার শুরু হতে পারে। তাই উত্তর E।","recovery-এর সমার্থক: restoration, improve, restart।"),
"5":("গুরুতরভাবে ক্ষতিগ্রস্ত ঘনবসতিপূর্ণ এলাকা কোন প্যারাগ্রাফে।","C প্যারাগ্রাফে বলা হয়েছে ঝড়ে Amu delta সবচেয়ে বেশি ক্ষতিগ্রস্ত হয়, যা অঞ্চলের সবচেয়ে ঘনবসতিপূর্ণ ও গুরুত্বপূর্ণ এলাকা। populated district = densely settled area, তাই উত্তর C।",""),
"6":("একটি বড় গোপন তথ্য প্রকাশ কোন প্যারাগ্রাফে।","A প্যারাগ্রাফে আছে সোভিয়েত ইউনিয়ন সাগরের ধ্বংস গোপন রেখেছিল, ১৯৮৫ সালে গর্বাচেভ তা প্রকাশ করেন। disclosure = revealed, তাই উত্তর A।","একই অক্ষর (A) একাধিকবার উত্তর হতে পারে, কারণ NB-তে তা বলা আছে।"),
"7":("ক্রমবর্ধমান জনসংখ্যার কারণে আরাল সাগরের আশপাশের সব দেশ সমস্যা বাড়ানোর পরিকল্পনা করছে না।","D প্যারাগ্রাফে বলা আছে পাঁচটির মধ্যে চারটি দেশ সেচ বাড়াতে চায়, কিন্তু Kazakhstan ব্যতিক্রম। অর্থাৎ সব দেশ নয় (not all), তাই TRUE।","‘not all’ ও ‘exception’ শব্দ দুটি লক্ষ করুন।"),
"8":("ছোট আরাল সাগর বাঁচাতে Kazakhstan-এর ইচ্ছা কিছুটা অনিশ্চিত।","E প্যারাগ্রাফে আছে ‘it is not clear that Kazakhstan has the means or desire’। desire = willingness, not clear = not certain, তাই TRUE।","willingness = desire।"),
"9":("ভূগর্ভস্থ পানির প্রবাহ যাই হোক, পশ্চিম অববাহিকার ভবিষ্যৎ নির্ধারিত।","F প্যারাগ্রাফে আছে পশ্চিম অববাহিকার ভাগ্য ground-water inflow-এর ওপর নির্ভর করে। প্রশ্নে বলা হয়েছে ‘regardless of’ (নির্ভর করে না), যা বিপরীত, তাই FALSE।","regardless of ↔ depends on।"),
"10":("বন্যার পানি যে মিষ্টি পানি ও পলি আনত, তার আগে বসবে কোন ধরনের বন্যা।","B প্যারাগ্রাফে আছে নদীর প্রবাহ কমে যাওয়ায় ‘spring floods’ বন্ধ হয়ে যায়, যেগুলো জলাভূমিকে মিষ্টি পানি ও উর্বর পলি দিয়ে বাঁচিয়ে রাখত। তাই উত্তর spring floods।",""),
"11":("কোন ধরনের নদীপ্রবাহের হ্রাসের কারণে বন্যা বন্ধ হয়।","প্যাসেজে আছে ‘Greatly reduced river flows ended the spring floods’। সারাংশে decrease আছে, প্যাসেজে সমার্থক শব্দ reduced, তাই উত্তর reduced।","decrease = reduced।"),
"12":("মাছের প্রজাতি কমার কারণ কোন ধরনের লবণাক্ততা।","B প্যারাগ্রাফে আছে ‘because of rising salinity’। সারাংশের increase = প্যাসেজের rising, তাই উত্তর rising।","increase = rising।"),
"13":("মাছের জন্য কোন কাজের জায়গা কমে গিয়েছিল।","প্যাসেজে আছে ‘loss of spawning and feeding grounds’ অর্থাৎ ডিম পাড়া ও খাদ্য সংগ্রহের জায়গা হারানো। সর্বোচ্চ তিন শব্দের মধ্যে উত্তর spawning and feeding।","শব্দসীমা: তিন শব্দের বেশি লেখা যাবে না।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-reclaiming-aral-sea","title":"Reclaiming the future of Aral Sea","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/reclaiming-aral-sea.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
