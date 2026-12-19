import json,subprocess,re
pdf='new_pdfs/ROLLER COASTER.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 1–4')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and l!='ROLLER COASTER']
secs=[];cur=None
for l in lines:
    if re.fullmatch(r'[A-F]',l):
        cur=[l];secs.append(cur)
    else:cur.append(l)
P=[]
for s in secs:
    t=' '.join(s[1:])
    t=re.sub(r'(\d)- (degree)',r'\1-\2',t)
    P.append(s[0]+'. '+t)
assert len(P)==6,len(P)
O=[{"letter":x,"text":x} for x in ["YES","NO","NOT GIVEN"]]
def yn(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"yesno","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[co(1,"1. Traditional roller coasters' lifting force depends on a long line of ----------  for climbing up, which is connected firmly to a ----------","Chain","The traditional lifting mechanism consists of a long chain running up the hill beneath the track."),
co(2,"2. The chain is connected firmly to a ----------  -shaped track.","Loop","The chain is fastened into a loop"),
co(3,"3. There are both ----------  on the top and underneath the hill.","Gears","which is wound around a gear at the top of the hill and another at the bottom"),
co(4,"4. The bottom gear is powered by a ----------  when it takes a turn.","Motor","The gear at the bottom of the hill is turned by a simple motor."),
co(5,"5. The slides in Russia were covered with ----------.","Ice","long, steep wooden slides covered with ice"),
co(6,"6. In France the slides were modified into ----------.","Waxed slides","the French began constructing waxed slides instead"),
co(7,"7. The warmer climate caused the ice to ----------.","Melt","France's warmer climate tended to melt the ice"),
co(8,"8. At that time, ---------- were added to the sleds.","Wheels","eventually added wheels to the sleds"),
co(9,"9. The railway was designed to transport ---------- between two mountains.","Coal","it was initially used to transport coal from the top of Mount Pisgah to the bottom of Mount Jefferson"),
co(10,"10. A ---------- allowed riders to slide backwards down the track.","Dead end","This type of track featured a dead end where the steam engine would detach its cars, allowing the riders to slide backwards down the track."),
yn(11,"The most exciting roller coaster in the world is located in New Jersey.","NOT GIVEN",""),
yn(12,"The French introduced further innovations to Russian ice slides, including both cars and tracks.","YES","The French continued to develop this idea, introducing more complex track layouts, multiple cars and various twists and turns."),
yn(13,"Switch Back Railways began to gain popularity after the first one was constructed in New York.","YES","Originally built at New York's Coney Island in 1884, Switch Back Railways soon began appearing all over the country."),
yn(14,"Although the Great Depression affected amusement parks, it did not diminish the significant role of American roller coasters in the world.","NOT GIVEN","")]
Q[0]["text"]="1. Traditional roller coasters' lifting force depends on a long line of ----------  for climbing up."
YN="Do the following statements agree with the information given in the Reading Passage?\nYES if the statement agrees with the information.\nNO if the statement contradicts the information.\nNOT GIVEN if there is no information on this."
G=[{"start":1,"end":4,"image":"img/roller-coaster-diagram.jpg","title":"Questions 1–4","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Diagram Labelling\nLabel the diagram below.\nChoose NO MORE THAN TWO WORDS AND/OR A NUMBER from the passage for each answer.","summaryTitle":"Traditional Roller Coaster Lifting Mechanism","summaryTitleStyle":"center-bold","renderMode":"numbered_tokens",
"summaryText":"Traditional roller coasters’ lifting force depends on a long line of {{1}} for climbing up, which is connected firmly to a {{2}}-shaped track.\nThere are both {{3}} on the top and underneath the hill and it is powered by a {{4}} when it takes a turn."},
{"start":5,"end":10,"title":"Questions 5–10","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose NO MORE THAN TWO WORDS from the Reading Passage for each answer.\nWrite your answers in boxes 5–10 on your answer sheet.","renderMode":"numbered_tokens",
"summaryText":"The first roller coasters perhaps originated in Russia, where the slides were covered with {{5}}. This idea was later introduced to France, where the slides were modified into {{6}} because the warmer climate caused the ice to {{7}}. At that time, {{8}} were added to the sleds.\nIn America, the first roller coaster was believed to have appeared in Pennsylvania. It was originally a railway designed to transport {{9}} between two mountains. Josiah White later transformed it into a thrill ride. It was also known as a switchback railroad, where a {{10}} allowed riders to slide backwards down the track."},
{"start":11,"end":14,"title":"Questions 11–14","questionType":"yes_no_not_given","instructionSource":"source-pdf","instruction":YN,"options":[]}]
E={
"1":("রোলার কোস্টারকে ওপরে তোলার শক্তি নির্ভর করে একটি লম্বা _____ এর ওপর।","প্যাসেজের B অংশে বলা আছে, ঐতিহ্যবাহী তোলার ব্যবস্থায় পাহাড়ের ঢাল বরাবর ট্র্যাকের নিচে একটি লম্বা chain (শিকল) থাকে। এই শিকলই গাড়িকে ওপরে টানে, তাই উত্তর Chain।","ডায়াগ্রামে ‘Chain’ লেবেলটি শিকলের দিকেই নির্দেশ করে।"),
"2":("শিকলটি একটি _____ আকৃতির ট্র্যাকের সঙ্গে শক্তভাবে যুক্ত থাকে।","প্যাসেজে আছে, শিকলটি একটি loop (বৃত্তাকার ফাঁস) আকারে বাঁধা থাকে, যা ওপরের ও নিচের গিয়ারের চারপাশে ঘোরে। fastened = firmly connected, তাই উত্তর Loop।",""),
"3":("পাহাড়ের ওপরে ও নিচে দুটোতেই _____ আছে।","প্যাসেজে বলা হয়েছে শিকলটি পাহাড়ের চূড়ার একটি gear এবং নিচের আরেকটি gear এর চারপাশে জড়ানো। দুটি আছে বলে বহুবচন Gears লিখতে হবে।","ডায়াগ্রামে দুটি ‘Gear’ দেখানো আছে, তাই plural।"),
"4":("ঘোরার সময় এটি একটি _____ দ্বারা চালিত হয়।","প্যাসেজে আছে, পাহাড়ের নিচের গিয়ারটি একটি সাধারণ motor দিয়ে ঘোরানো হয়। turned by = powered by, তাই উত্তর Motor।",""),
"5":("রাশিয়ার স্লাইডগুলো _____ দিয়ে ঢাকা ছিল।","C অংশে আছে, রাশিয়ার আদি রোলার কোস্টার ছিল লম্বা, খাড়া কাঠের স্লাইড যা ice (বরফ) দিয়ে ঢাকা থাকত। তাই উত্তর Ice।",""),
"6":("ফ্রান্সে স্লাইডগুলো পরিবর্তন করে _____ বানানো হয়েছিল।","প্যাসেজে বলা হয়েছে ফ্রান্সের গরম আবহাওয়ায় বরফ গলে যেত, তাই ফরাসিরা waxed slides (মোম মাখানো স্লাইড) বানাতে শুরু করে। উত্তর Waxed slides।",""),
"7":("উষ্ণ আবহাওয়ার কারণে বরফ _____ হয়ে যেত।","প্যাসেজে আছে ‘France's warmer climate tended to melt the ice’। অর্থাৎ বরফ গলে যেত, তাই উত্তর Melt।","caused = tended to, কাজেই ক্রিয়াপদ Melt বসবে।"),
"8":("ওই সময় স্লেজগুলোতে _____ যুক্ত করা হয়েছিল।","প্যাসেজে আছে ফরাসিরা পরে স্লেজে wheels (চাকা) যুক্ত করে। তাই উত্তর Wheels।",""),
"9":("রেলপথটি দুই পাহাড়ের মধ্যে _____ পরিবহনের জন্য তৈরি হয়েছিল।","D অংশে বলা আছে, এটি প্রথমে Mount Pisgah এর চূড়া থেকে Mount Jefferson এর নিচ পর্যন্ত coal (কয়লা) পরিবহনে ব্যবহৃত হতো। তাই উত্তর Coal।",""),
"10":("একটি _____ যাত্রীদের ট্র্যাক বেয়ে পেছনের দিকে নামতে দিত।","প্যাসেজে আছে, এই ধরনের ট্র্যাকে একটি dead end ছিল, যেখানে স্টিম ইঞ্জিন গাড়ি আলাদা করে দিত এবং যাত্রীরা পেছনের দিকে নেমে আসত। উত্তর Dead end।","দুই শব্দের উত্তর: Dead end।"),
"11":("বিশ্বের সবচেয়ে রোমাঞ্চকর রোলার কোস্টারটি নিউ জার্সিতে অবস্থিত।","A অংশে Kingda Ka কে বিশ্বের সবচেয়ে উঁচু ও দ্রুততম কোস্টার বলা হয়েছে এবং এটি নিউ জার্সিতে। কিন্তু এটিকে সবচেয়ে ‘রোমাঞ্চকর’ (exciting) বলা হয়নি। তাই উত্তর NOT GIVEN।","tallest/fastest আর most exciting এক কথা নয়।"),
"12":("ফরাসিরা রাশিয়ান বরফ স্লাইডে আরও উন্নতি এনেছিল, যার মধ্যে গাড়ি ও ট্র্যাক দুটোই ছিল।","C অংশে আছে, ফরাসিরা এই ধারণাকে আরও এগিয়ে নিয়ে জটিল ট্র্যাক নকশা, একাধিক গাড়ি এবং নানা বাঁক ও মোড় যুক্ত করে। অর্থাৎ গাড়ি ও ট্র্যাক দুটোই আছে, তাই YES।","further innovations = continued to develop this idea।"),
"13":("নিউইয়র্কে প্রথম Switch Back Railway তৈরির পর এগুলো জনপ্রিয়তা পেতে শুরু করে।","E অংশে বলা আছে, ১৮৮৪ সালে কোনি আইল্যান্ডে এটি তৈরি হওয়ার পর খুব দ্রুত সারা দেশে Switch Back Railway দেখা দিতে থাকে। এতে জনপ্রিয়তা বাড়ার কথা বোঝায়, তাই YES।",""),
"14":("গ্রেট ডিপ্রেশন বিনোদন পার্কগুলোকে প্রভাবিত করলেও বিশ্বে আমেরিকান রোলার কোস্টারের গুরুত্বপূর্ণ ভূমিকা কমাতে পারেনি।","F অংশে ডিপ্রেশনের আঘাত ও পরে কোস্টারের সংখ্যা কমে যাওয়ার কথা আছে। কিন্তু বিশ্বে আমেরিকান কোস্টারের ‘গুরুত্বপূর্ণ ভূমিকা’ কমেছে কি না, সে তথ্য প্যাসেজে নেই। তাই NOT GIVEN।","প্রশ্নের শেষ অংশ (role in the world) প্যাসেজে খুঁজে না পেলে NOT GIVEN।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-roller-coaster","title":"Roller Coaster","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/roller-coaster.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
