import json,subprocess,re
pdf='new_pdfs/Urban Regeneration.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('IELTS Reading Questions')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith('Urban Regeneration:')]
secs=[];cur=None
for l in lines:
    if re.fullmatch(r'[A-F]',l):
        cur=[l];secs.append(cur)
    else:cur.append(l)
P=[]
for s in secs:
    t=' '.join(s[1:])
    t=re.sub(r'(\d{4}[–-]) (\d{4})',r'\1\2',t)
    P.append(s[0]+'. '+t)
assert len(P)==6,len(P)
H=[("i","Objectives of the regeneration project"),("ii","Architectural details of the station buildings"),("iii","Features and facilities of the completed development"),("iv","The remains of a railway system"),("v","A positive evaluation of the finished project"),("vi","A way of controlling development costs"),("vii","Ways of crossing the site"),("viii","Reasons why the area had become neglected")]
def mh(n,L,a,ev):return {"number":n,"text":"Paragraph "+L,"options":[list(h) for h in H],"type":"matching_headings","answer":a,"ngNote":False,"evidence":ev}
OA=[{"letter":l,"text":t} for l,t in zip("ABCDE",["It was a habitat for some rare wildlife species.","It contained a particular tourist attraction.","It lay at the heart of the reunited city.","It was served by a major rail network.","It contained buildings which could be easily converted."])]
OB=[{"letter":l,"text":t} for l,t in zip("ABCDE",["To bring people of different ages together.","To encourage tourism.","To improve transport links.","To preserve industrial remains.","To generate income for the city."])]
def mc(n,t,o,a,ev):return {"number":n,"text":t,"options":o,"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
q20="Which TWO reasons are given for the choice of Gleisdreieck as a site for a park?"
q22="Which TWO things did the State of Berlin hope to achieve with the Gleisdreieck development?"
Q=[mh(14,"A","iv","Tracks, sheds and warehouses belonging to three old railway stations"),
mh(15,"B","viii","the whole area of Gleisdreieck became increasingly run down and abandoned"),
mh(16,"C","i","It was necessary to stimulate the development of sixteen new hectares of local amenities"),
mh(17,"D","vii","intersected from east to west by a concrete footpath, and from north to the south by a pair of railway lines"),
mh(18,"E","iii","The edges of the park are finished with a collection of distinctive, functional spaces"),
mh(19,"F","v","The heart of Berlin now has a new green lung"),
mc(20,q20,OA,"B","the German Museum of Technology was established there, attracting large numbers of visitors"),
mc(21,q20,OA,"C","the unification of the formerly divided city gave the location more centrality"),
mc(22,q22,OB,"A","capable of integrating different generations and social groups in a sustainable way"),
mc(23,q22,OB,"D","the need to reconcile these goals with the conservation of railway heritage also emerged"),
co(24,"24. In the middle of the new park is a 24. ----------","meadow","The project as a whole was planned around a large central meadow"),
co(25,"25. a regular journey between its base and a 25. ----------","museum","from its parking shed to the German Museum of Technology"),
co(26,"26. A range of sports and leisure areas are situated around the 26. ---------- of the site.","edges","The edges of the park are finished with a collection of distinctive, functional spaces")]
LH="\n".join("%s. %s"%h for h in H)
G=[{"start":14,"end":19,"title":"Questions 14–19","questionType":"matching_headings","instructionSource":"source-pdf","instruction":"The reading passage has six paragraphs, A–F.\nChoose the correct heading for each paragraph from the list of headings below.\nWrite the correct number, i–viii, in boxes 14–19 on your answer sheet.\n\nList of Headings\n"+LH},
{"start":20,"end":21,"title":"Questions 20–21","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose TWO letters, A–E.\nWrite your answers in boxes 20 and 21 on your answer sheet.\n"+q20,"correctAnswers":["B","C"]},
{"start":22,"end":23,"title":"Questions 22–23","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose TWO letters, A–E.\nWrite your answers in boxes 22 and 23 on your answer sheet.\n"+q22,"correctAnswers":["A","D"]},
{"start":24,"end":26,"title":"Questions 24–26","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 24–26 on your answer sheet.","summaryTitle":"The New Park","summaryTitleStyle":"center-bold",
"summaryText":"In the middle of the new park is a {{24}}, where there is a path for pedestrians and two railway lines. A slow train uses these lines to make a regular journey between its base and a {{25}}.\nBenches have been provided on the north side, so that people can relax and enjoy the sunshine, and to the east is an area with mature trees of various kinds, as well as sets of swings.\nA range of sports and leisure areas are situated around the {{26}} of the site.","renderMode":"numbered_tokens"}]
E={
14:("অনুচ্ছেদ A-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ A-তে Gleisdreieck এলাকার পুরোনো রেললাইন, শেড ও গুদাম এবং তিনটি পুরোনো রেলস্টেশনের কথা বলা হয়েছে। অর্থাৎ পুরোনো রেল ব্যবস্থার অবশিষ্টাংশের বর্ণনা, তাই উত্তর iv।","remains = ধ্বংসাবশেষ/অবশিষ্টাংশ। Heading ii ভুল, কারণ স্টেশন ভবনের স্থাপত্যের খুঁটিনাটি এখানে নেই।"),
15:("অনুচ্ছেদ B-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ B-তে বলা হয়েছে রেল অবকাঠামো ব্যবহার বন্ধ হয়ে গেলে এলাকাটি ক্রমশ জরাজীর্ণ ও পরিত্যক্ত হয়, আবর্জনা ফেলার জায়গা হয়, আর বার্লিন প্রাচীরের কাছে থাকায় নির্জন জমি হয়ে থাকে। এগুলো অবহেলিত হওয়ার কারণ, তাই উত্তর viii।","Reasons/causes থাকলে কারণ খুঁজুন। neglected = run down and abandoned।"),
16:("অনুচ্ছেদ C-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ C-তে বার্লিন রাজ্য সরকারের প্রস্তাব এবং লক্ষ্যগুলো আছে: বিভিন্ন এলাকাকে যুক্ত করা, বিভিন্ন বয়স ও সামাজিক গোষ্ঠীকে একত্র করা, প্রকৃতির সঙ্গে সামঞ্জস্য রাখা এবং রেল ঐতিহ্য সংরক্ষণ। এগুলো প্রকল্পের উদ্দেশ্য, তাই উত্তর i।","Objectives = aims/goals, অর্থাৎ প্রকল্পের লক্ষ্য।"),
17:("অনুচ্ছেদ D-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ D-তে পার্কের মাঝের মাঠ, পূর্ব থেকে পশ্চিমে কংক্রিটের হাঁটার পথ, উত্তর থেকে দক্ষিণে রেললাইন এবং চার মিটার উচ্চতার পার্থক্য পার হওয়ার সিঁড়ির কথা আছে। অর্থাৎ জায়গাটি পার হওয়ার বিভিন্ন উপায়, তাই উত্তর vii।","শুধু railway lines শব্দ দেখে iv বেছে নেবেন না। A-তে পুরোনো রেলের অবশিষ্টাংশ, D-তে চলাচলের পথ।"),
18:("অনুচ্ছেদ E-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ E-তে সম্পূর্ণ হওয়া পার্কের নানা সুবিধা বর্ণিত হয়েছে: রোদেলা ছাদ, বেঞ্চ, দোলনা, নার্সারি, খেলার মাঠ, স্কেটবোর্ডের জায়গা, নাচের মঞ্চ ও কমিউনিটি বাগান। তাই উত্তর iii।","Features and facilities = পার্কে কী কী আছে তার তালিকা।"),
19:("অনুচ্ছেদ F-এর জন্য সঠিক শিরোনাম।","অনুচ্ছেদ F-তে লেখক পার্কটিকে বার্লিনের হৃদয়ে একটি নতুন ‘green lung’ বলেছেন এবং বলেছেন ছোট ছোট কোণের পরিবেশ বড় পরিকল্পনার সঙ্গে সুন্দরভাবে মিশেছে। এটি সম্পূর্ণ প্রকল্পের ইতিবাচক মূল্যায়ন, তাই উত্তর v।","Positive evaluation = লেখকের প্রশংসাসূচক মূল্যায়ন।"),
20:("পার্কের জন্য Gleisdreieck বেছে নেওয়ার দুটি কারণের একটি।","অনুচ্ছেদ B-তে আছে এখানে German Museum of Technology প্রতিষ্ঠিত হয়, যা বহু দর্শনার্থী টানে। এটি একটি বিশেষ পর্যটন আকর্ষণ, তাই B সঠিক। (উত্তর B ও C যেকোনো ক্রমে।)","tourist attraction = বহু দর্শনার্থী টানে এমন জায়গা।"),
21:("পার্কের জন্য Gleisdreieck বেছে নেওয়ার দুটি কারণের অন্যটি।","অনুচ্ছেদ B-তে বলা হয়েছে বিভক্ত শহর এক হওয়ার পর জায়গাটির ‘centrality’ বেড়ে যায়। অর্থাৎ পুনরায় এক হওয়া শহরের কেন্দ্রে এর অবস্থান, তাই C সঠিক। A, D, E-এর কথা প্যাসেজে নেই।","at the heart of = more centrality।"),
22:("বার্লিন রাজ্য সরকার এই প্রকল্পে যা অর্জন করতে চেয়েছিল তার একটি।","অনুচ্ছেদ C-তে বলা হয়েছে এমন সুবিধা গড়তে হবে যা বিভিন্ন প্রজন্ম ও সামাজিক গোষ্ঠীকে একত্র করতে পারে। integrating different generations = বিভিন্ন বয়সের মানুষকে একত্র করা, তাই A সঠিক।","generations = বিভিন্ন বয়সের মানুষ।"),
23:("বার্লিন রাজ্য সরকার এই প্রকল্পে যা অর্জন করতে চেয়েছিল তার অন্যটি।","অনুচ্ছেদ C-তে এসেছে এই লক্ষ্যগুলোর সঙ্গে রেল ঐতিহ্য সংরক্ষণ (conservation of railway heritage) করার প্রয়োজনীয়তা। conservation = preserve, railway heritage = industrial remains, তাই D সঠিক। পর্যটন, পরিবহন বা আয়ের কথা লক্ষ্য হিসেবে নেই।",""),
24:("পার্কের মাঝখানে কী আছে, যেখানে হাঁটার পথ ও দুটি রেললাইন আছে?","অনুচ্ছেদ D-তে বলা হয়েছে পুরো প্রকল্প পরিকল্পিত হয়েছে একটি বড় ‘central meadow’ ঘিরে, যার মধ্য দিয়ে কংক্রিটের পথ ও দুটি রেললাইন গেছে। In the middle = central, তাই উত্তর meadow।","summary-র in the middle = প্যাসেজের central।"),
25:("ধীরগতির ট্রেনটি তার ঘাঁটি থেকে নিয়মিত কোথায় যায়?","অনুচ্ছেদ D-তে আছে মাসে একবার একটি ট্রেন তার parking shed থেকে German Museum of Technology পর্যন্ত যায়। base = parking shed, শূন্যস্থানে এক শব্দ লাগবে, তাই উত্তর museum।","ONE WORD ONLY, তাই পুরো নাম নয়, শুধু museum।"),
26:("খেলাধুলা ও বিনোদনের জায়গাগুলো পার্কের কোন অংশে?","অনুচ্ছেদ E-তে বলা হয়েছে ‘The edges of the park’ নার্সারি, খেলার মাঠ, স্কেটবোর্ডের জায়গা ইত্যাদি দিয়ে সাজানো। around the ... of the site = the edges of the park, তাই উত্তর edges।","around = পার্কের প্রান্ত/edges।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-urban-regeneration","title":"Urban Regeneration","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/urban-regeneration.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
