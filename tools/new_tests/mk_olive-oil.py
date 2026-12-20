import json,subprocess,re
pdf='new_pdfs/_new/Olive oil.pdf'
txt=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
s=txt.index('The early history of olive oil')
e=txt.index('Reading Passage 1',s)
body=txt[s:e].split('\n',1)[1]
lines=[l for l in body.split('\n') if 'Dhaka English Lab' not in l]
P=[];cur=[]
for l in lines:
    if l.strip():cur.append(l.strip())
    elif cur:P.append(' '.join(cur));cur=[]
if cur:P.append(' '.join(cur))
assert len(P)==6,len(P)
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the'))
TF="Do the following statements agree with the information given in Reading Passage 1?\nIn boxes 1–6 on your answer sheet, write\nTRUE if the statement agrees with the information\nFALSE if the statement contradicts the information\nNOT GIVEN if there is no information on this"
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[tf(1,"Dry conditions can be beneficial to the cultivation of olives.","TRUE","They actually produce better when subjected to these stressful conditions"),
tf(2,"The most fertile fields are usually chosen for growing olives.","FALSE","olive trees have traditionally been grown on land where little else will survive"),
tf(3,"In ancient Greece, the olive tree was believed to have divine origins.","TRUE","The ancient Greeks believed the olive tree was a priceless gift from the goddess Athena"),
tf(4,"Olive oil was more expensive to buy in Greece than gold.","NOT GIVEN",""),
tf(5,"Plato mentions the use of olive oil in cooking.","TRUE","Its employment in cooking dates at least as far back as the 5th century BC, as described by the Greek philosopher Plato"),
tf(6,"North African farmers initially resisted the introduction of olive trees.","NOT GIVEN",""),
co(7,"7. Harvest: Olives are collected by hand or by 7. ---------- the fruit from the trees.","beating","by beating the fruit from the trees with long sticks"),
co(8,"8. Pressing: The remaining seedless olive flesh is placed in 8. ---------- and pressed.","bags","The remaining seedless flesh was put in woven bags and pressed"),
co(9,"9. Separation: ... and 9. ---------- is added in cold weather to speed up the process.","salt","In cold weather a bit of salt was added to speed up the process"),
co(10,"10. In ancient times, amurca was often discarded, causing serious 10. ----------.","pollution","causing serious pollution because of its acidity and high salt content"),
co(11,"11. It was applied to the 11. ---------- of grain-storage buildings.","floors","it was often applied to the floors of grain storage buildings"),
co(12,"12. It was applied to 12. ---------- to soften the material for making clothing and shoes.","leather","applied to leather to soften it so that it was easier to shape into articles of clothing and shoes"),
co(13,"13. It was used on farms as a 13. ---------- to protect crops from insects and small rodents.","pesticide","as a fertiliser or as a pesticide helping them to protect their crops from insects and even small rodents")]
G=[{"start":1,"end":6,"title":"Questions 1–6","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":TF},
{"start":7,"end":9,"title":"Questions 7–9","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the flow chart below.\nWrite ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 7–9 on your answer sheet.","summaryTitle":"The Process of Making Olive Oil","summaryTitleStyle":"center-bold",
"summaryText":"1. Harvest: Olives are collected by hand or by {{7}} the fruit from the trees.\n↓\n2. Milling: The olives are washed and crushed, and their seeds are removed.\n↓\n3. Pressing: The remaining seedless olive flesh is placed in {{8}} and pressed.\n↓\n4. Separation: Hot water is poured over the bags. The resulting liquid is allowed to settle and separate, and {{9}} is added in cold weather to speed up the process.\n↓\n5. Refining: The oil is drawn off, and the separation process is repeated to refine the product."},
{"start":10,"end":13,"title":"Questions 10–13","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the notes below.\nWrite ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 10–13 on your answer sheet.","summaryTitle":"Amurca","summaryTitleStyle":"center-bold",
"summaryText":"In ancient times, amurca was often discarded, causing serious {{10}}.\nDuring the Roman period, however, it had several practical uses:\n• When spread on surfaces, it formed a hard finish and was applied to the {{11}} of grain-storage buildings.\n• It was applied to {{12}} to soften the material for making clothing and shoes.\n• It was fed to livestock.\n• It was used on farms as a {{13}} to protect crops from insects and small rodents."}]
E={
"1":("শুষ্ক পরিবেশ জলপাই চাষের জন্য উপকারী হতে পারে।","প্যাসেজের প্রথম প্যারাগ্রাফে বলা আছে, জলপাই গাছ প্রতিকূল (stressful) পরিবেশে আরও ভালো ফলন দেয়। গাছ গরম ও শুষ্ক অবস্থাও সহ্য করে। তাই বক্তব্যটি সঠিক।","beneficial = produce better, অর্থ মিলিয়ে দেখুন।"),
"2":("জলপাই চাষের জন্য সাধারণত সবচেয়ে উর্বর জমি বেছে নেওয়া হয়।","প্যাসেজে আছে জলপাই গাছ সাধারণত এমন জমিতে চাষ হয় যেখানে অন্য গাছ খুব কমই টিকে থাকে। অর্থাৎ উর্বর জমির কথা উল্টো, তাই উত্তর FALSE।","বিপরীত তথ্য থাকলে FALSE।"),
"3":("প্রাচীন গ্রিসে বিশ্বাস করা হতো জলপাই গাছের উৎপত্তি দেবতার কাছ থেকে।","প্যাসেজে আছে গ্রিকরা বিশ্বাস করত জলপাই গাছ দেবী অ্যাথেনার একটি অমূল্য উপহার। divine origins মানে ঐশ্বরিক উৎস, তাই বক্তব্যটি সঠিক।","শব্দ আলাদা হলেও অর্থ এক হলে TRUE।"),
"4":("গ্রিসে জলপাই তেল সোনার চেয়ে বেশি দামে বিক্রি হতো।","হোমার জলপাই তেলকে ‘liquid gold’ বলেছিলেন, কিন্তু দাম সোনার চেয়ে বেশি ছিল কি না, তা প্যাসেজে নেই। তাই NOT GIVEN।","উপমাকে বাস্তব তথ্য ধরবেন না।"),
"5":("প্লেটো রান্নায় জলপাই তেলের ব্যবহারের কথা উল্লেখ করেছেন।","প্যাসেজে স্পষ্ট আছে রান্নায় এর ব্যবহার অন্তত খ্রিষ্টপূর্ব ৫ম শতক থেকে, যা গ্রিক দার্শনিক প্লেটো বর্ণনা করেছেন। তাই TRUE।",""),
"6":("উত্তর আফ্রিকার কৃষকেরা শুরুতে জলপাই গাছ আনার বিরোধিতা করেছিল।","প্যাসেজে শুধু বলা আছে জলপাই গাছ উত্তর আফ্রিকা ও পরে স্পেনে নেওয়া হয়। কৃষকরা বাধা দিয়েছিল কি না, তার কোনো তথ্য নেই। তাই NOT GIVEN।",""),
"7":("ফসল হাতে বা গাছ থেকে ফল _____ করে সংগ্রহ করা হতো।","প্যাসেজে আছে জলপাই হাতে বা লম্বা লাঠি দিয়ে গাছ থেকে ফল ‘beating’ (পিটিয়ে ফেলে) সংগ্রহ করা হতো। ONE WORD ONLY, তাই উত্তর beating।",""),
"8":("বীজহীন শাঁস _____ এর মধ্যে রেখে চাপ দেওয়া হতো।","প্যাসেজে আছে বীজহীন শাঁস woven bags (বোনা ব্যাগ) এ রেখে চাপ দেওয়া হতো। এক শব্দ লাগবে, তাই bags।",""),
"9":("ঠান্ডা আবহাওয়ায় প্রক্রিয়া দ্রুত করতে _____ যোগ করা হতো।","প্যাসেজে আছে ঠান্ডা আবহাওয়ায় প্রক্রিয়া দ্রুত করার জন্য সামান্য salt (লবণ) মেশানো হতো। তাই উত্তর salt।",""),
"10":("amurca ফেলে দেওয়ার ফলে গুরুতর _____ হতো।","প্যাসেজে আছে amurca ফেলে দেওয়ায় এর অম্লতা ও লবণাক্ততার কারণে serious pollution (দূষণ) হতো। তাই pollution।",""),
"11":("শস্য গুদামের _____ এ amurca লাগানো হতো।","প্যাসেজে আছে এটি grain storage buildings এর floors (মেঝে) এ লাগানো হতো, যাতে পানি, কাদা ও পোকামাকড় ঢুকতে না পারে। তাই floors।",""),
"12":("পোশাক ও জুতা বানানোর জন্য নরম করতে amurca _____ এ লাগানো হতো।","প্যাসেজে আছে ফুটিয়ে ঘন করা amurca leather (চামড়া) এ লাগানো হতো, যাতে তা নরম হয়ে পোশাক ও জুতার আকার দেওয়া সহজ হয়। তাই leather।",""),
"13":("ফসলকে পোকামাকড় ও ছোট ইঁদুর থেকে রক্ষায় খামারে amurca _____ হিসেবে ব্যবহৃত হতো।","প্যাসেজে আছে কৃষকরা এটি fertiliser বা pesticide হিসেবে ব্যবহার করত, যা পোকামাকড় ও ইঁদুর থেকে ফসল রক্ষা করত। রক্ষা করার অর্থ pesticide, তাই উত্তর pesticide।","fertiliser ও pesticide দুটোই আছে, প্রশ্নের অর্থ দেখে বেছে নিন।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-olive-oil","title":"The Early History of Olive Oil","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/olive-oil.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
