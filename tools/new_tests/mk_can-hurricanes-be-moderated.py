import json,subprocess,re
pdf='new_pdfs/_new/Can Hurricanes be Moderated or Diverted.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','2',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 27')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith('A recent exam') and not l.startswith('Can Hurricanes')]
secs=[]
for l in lines:
    m=re.match(r'^([A-G]) (\S.*)$',l)
    if m and (not secs or ord(m.group(1))==ord(secs[-1][0])+1):
        secs.append([m.group(1),m.group(2)])
    else:secs[-1].append(l)
P=[s[0]+'. '+' '.join(s[1:]) for s in secs]
assert len(P)==7
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the')),p[:50]
H=["Hurricanes in history","How hurricanes form","How a laboratory exercise can reroute a hurricane","Exciting ways to utilise future technologies","Are hurricanes unbeatable?","Revisiting earlier ideas","How lives might have been saved","A range of low-tech methods"]
R=["i","ii","iii","iv","v","vi","vii","viii"]
HO=[[r,h] for r,h in zip(R,H)]
def mh(n,l,a,ev):return {"number":n,"text":"Paragraph "+l,"options":HO,"type":"matching_headings","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
def mc(n,t,ops,a,ev):return {"number":n,"text":t,"options":[{"letter":L,"text":x} for L,x in zip("ABCD",ops)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
Q=[mh(27,"A","v","But can we ever find a way to control these formidable forces of nature?"),
mh(28,"B","ii","Hurricanes grow in the forms of thunderstorms above the tropical seas."),
mh(29,"C","vi","I can now renew my enthusiasm in large-scale weather control."),
mh(30,"D","iii","our research team ran simulation experiments on computers for a hurricane named Iniki that occurred in 1992"),
mh(31,"E","vii","leaving Kauai untouched"),
mh(32,"F","iv","might be adapted to beam microwaves which turn to be absorbed by water vapour molecules inside or around the storm"),
mh(33,"G","viii","exquisitely targeted clouds bearing silver iodide or other rainfall-inducing elements"),
co(34,"Hurricanes originate as groups of 34. __________ over the tropical oceans.","thunderstorms","Hurricanes grow in the forms of thunderstorms above the tropical seas."),
co(35,"35. __________ releases heat—the solar heat it took to evaporate the water at the ocean surface.","condensation","Condensation gives out heat in the process"),
co(36,"This so-called latent 36. __________ of condensation makes the air more buoyant.","heat","This so-called invisible heat of condensation makes the air more buoyant"),
co(37,"Eventually the tropical depression begins to organise and strengthen, forming the familiar 37. __________, the calm central hub.","eye","creating the familiar eye the calm centre hub that a hurricane spins around"),
co(38,"On passing over 38. __________, the hurricane's sustaining source of warm water is cut off.","land","When reaching the land, the hurricane no longer has a continuous supply of warm water"),
mc(39,"What encouraged the writer to resume researching hurricane control?",["The enormous damage caused by hurricanes","Developments in computer technology","Requests from some local people","The chaos theory the writer had studied as a student"],"B","thanks to the advancement of computer simulation and remote-sensing technologies over the last 10 years, I can now renew my enthusiasm"),
mc(40,"What was the writer's reaction after the first experiment?",["Surprise that the intervention had not achieved much","Delight at the success of the first experiment","Surprise that the intervention had produced the intended effect","Regret about the imminent success"],"C","it took us by surprise that our first simulation turned out to be an immediate success")]
HI="Reading Passage has seven paragraphs, A–G.\nChoose the correct heading for each paragraph from the list of headings below.\nWrite the correct Roman numeral, i–viii, in boxes 27–33 on your Answer sheet.\n\nList of Headings\n"+"\n".join(r+". "+h for r,h in zip(R,H))
G=[{"start":27,"end":33,"title":"Questions 27–33","questionType":"matching_headings","instructionSource":"source-pdf","instruction":HI},
{"start":34,"end":38,"title":"Questions 34–38","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each Answer.",
"summaryText":"Hurricanes originate as groups of {{34}} over the tropical oceans. Low-latitude seas continuously provide heat and moisture to the atmosphere, producing warm, humid air above the sea surface. When this air rises, the water vapour in it condenses to form clouds and precipitation. {{35}} releases heat—the solar heat it took to evaporate the water at the ocean surface. This so-called latent {{36}} of condensation makes the air more buoyant, causing it to ascend still higher in a self-reinforcing feedback process. Eventually, the tropical depression begins to organise and strengthen, forming the familiar {{37}}, the calm central hub around which a hurricane spins. On passing over {{38}}, the hurricane's sustaining source of warm water is cut off, which leads to the storm's rapid weakening.","renderMode":"numbered_tokens"},
{"start":39,"end":40,"title":"Questions 39–40","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D."}]
E={
"27":("অনুচ্ছেদ A-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ A-তে হারিকেনের ধ্বংসাত্মক ক্ষমতা বলা হয়েছে এবং শেষে প্রশ্ন করা হয়েছে এই শক্তিকে নিয়ন্ত্রণ করার উপায় আছে কি না। কেউ এগুলোর পথ আটকাতে পারে না, তাই heading v (Are hurricanes unbeatable?)।","অনুচ্ছেদের শেষ বাক্যে প্রশ্ন থাকলে সেটাই প্রায়ই মূল ভাবনা।"),
"28":("অনুচ্ছেদ B-এর জন্য সঠিক শিরোনাম।","এই অনুচ্ছেদে ধাপে ধাপে বলা হয়েছে সমুদ্রের উষ্ণ বাতাস কীভাবে উঠে মেঘ তৈরি করে, তাপ ছাড়ে এবং শেষে হারিকেনের চোখ তৈরি হয়। তাই উত্তর ii (How hurricanes form)।",""),
"29":("অনুচ্ছেদ C-এর জন্য সঠিক শিরোনাম।","লেখক ৩০ বছর আগের নিজের ধারণা (chaos theory থেকে পাওয়া) আবার ফিরে দেখছেন এবং এখন তা পরীক্ষা করতে উৎসাহী। তাই উত্তর vi (Revisiting earlier ideas)।","past intuition ও renew my enthusiasm = আগের ধারণায় ফিরে যাওয়া।"),
"30":("অনুচ্ছেদ D-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ D-তে বলা হয়েছে গবেষক দল কম্পিউটার সিমুলেশনে Iniki হারিকেনের গতিপথ বদলানোর পরীক্ষা চালিয়েছে। তাই উত্তর iii (How a laboratory exercise can reroute a hurricane)।",""),
"31":("অনুচ্ছেদ E-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ E-তে দেখানো হয়েছে সামান্য পরিবর্তনে ঝড় পশ্চিমে সরে গিয়ে উত্তরে যায় এবং Kauai দ্বীপ অক্ষত থাকে। এ থেকে বোঝা যায় জীবন বাঁচানো সম্ভব হতে পারত, তাই উত্তর vii।","heading-এ ‘might have been’ থাকায় এটি পরোক্ষ ভাবনা, সরাসরি তথ্য নয়।"),
"32":("অনুচ্ছেদ F-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ F-তে ভবিষ্যতের কক্ষপথে থাকা সৌরবিদ্যুৎ কেন্দ্র থেকে মাইক্রোওয়েভ পাঠিয়ে হারিকেন প্রভাবিত করার কথা আছে। তাই উত্তর iv (Exciting ways to utilise future technologies)।","Future ও might be adapted দেখে ভবিষ্যৎ প্রযুক্তি চিনুন।"),
"33":("অনুচ্ছেদ G-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ G-তে বৃষ্টি, বাষ্পীভবন ও তাপমাত্রা বদলে সিলভার আয়োডাইডযুক্ত মেঘের মতো নানা পদ্ধতির কথা বলা হয়েছে। তাই উত্তর viii (A range of low-tech methods)।","A range of = একাধিক পদ্ধতি।"),
"34":("হারিকেন ক্রান্তীয় সমুদ্রের ওপর _____ এর গুচ্ছ হিসেবে শুরু হয়।","অনুচ্ছেদ B-তে আছে ‘Hurricanes grow in the forms of thunderstorms above the tropical seas’। তাই উত্তর thunderstorms।",""),
"35":("_____ তাপ ছাড়ে—সমুদ্রপৃষ্ঠের পানি বাষ্প করতে যে সৌরতাপ লেগেছিল।","অনুচ্ছেদ B-তে ‘Condensation gives out heat’ আছে। gives out = releases, তাই উত্তর condensation।","gives out = releases (paraphrase)।"),
"36":("একে বলা হয় সুপ্ত (latent) _____ of condensation।","প্যাসেজে আছে ‘invisible heat of condensation’। summary-তে invisible-এর জায়গায় latent আছে, তাই উত্তর heat।","শূন্যস্থানের পরে of condensation আছে, তাই এক শব্দ heat।"),
"37":("হারিকেনের পরিচিত শান্ত কেন্দ্র, যাকে ঘিরে ঝড় ঘোরে, তাকে বলে _____।","প্যাসেজে আছে ‘the familiar eye the calm centre hub that a hurricane spins around’। তাই উত্তর eye।",""),
"38":("_____ এর ওপর দিয়ে গেলে হারিকেনের উষ্ণ পানির সরবরাহ বন্ধ হয়ে যায়।","প্যাসেজে আছে ‘When reaching the land’ হারিকেন আর উষ্ণ পানি পায় না এবং দ্রুত দুর্বল হয়। তাই উত্তর land।","passing over = reaching।"),
"39":("কোন বিষয়টি লেখককে হারিকেন নিয়ন্ত্রণের গবেষণা আবার শুরু করতে উৎসাহ দিয়েছে?","অনুচ্ছেদ C-তে লেখক বলেছেন গত ১০ বছরে কম্পিউটার সিমুলেশন ও রিমোট-সেন্সিং প্রযুক্তির উন্নতির কারণে তিনি আবার উৎসাহী হয়েছেন। তাই উত্তর B। A ও C প্যাসেজে কারণ হিসেবে নেই; D (chaos theory) ধারণার উৎস, কিন্তু পুনরায় শুরুর কারণ নয়।","renew my enthusiasm = resume-এর ইঙ্গিত।"),
"40":("প্রথম পরীক্ষার পর লেখকের প্রতিক্রিয়া কী ছিল?","অনুচ্ছেদ D-তে আছে ‘it took us by surprise that our first simulation turned out to be an immediate success’। অর্থাৎ হস্তক্ষেপ কাঙ্ক্ষিত ফল দেওয়ায় তাঁরা অবাক হন। তাই উত্তর C। A ভুল কারণ পরীক্ষা সফল হয়েছে; B-তে আনন্দের কথা নেই; D-তে অনুশোচনার কথা নেই।","took us by surprise = surprise।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-can-hurricanes-be-moderated","title":"Can Hurricanes be Moderated or Diverted","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/can-hurricanes-be-moderated.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
