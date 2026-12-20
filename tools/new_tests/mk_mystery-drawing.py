import json,re
pdf='new_pdfs/_new/Mystery Drawing.pdf'
exec(open('pdf_passage.py').read().split("print(title)")[0].replace("sys.argv[1]","pdf"))
P=[re.sub(r'(\w)- (\w)',lambda m:m.group(0) if m.group(1).isupper() else m.group(1)+'-'+m.group(2),x) for x in paras]
P=[p for p in P if not p.startswith('Is the drawing of a young Milanese')]
for p in P:
    assert not re.search(r'Questions|Choose|Complete the|Dhaka|Shakhawoat',p)
TF="Do the following statements agree with the information given in Reading Passage 1?\nIn boxes 8–13 on your answer sheet, write\nTRUE if the statement agrees with the information\nFALSE if the statement contradicts the information\nNOT GIVEN if there is no information on this"
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[co(1,"No new Da Vinci work had been authenticated for over 1. ---------- years.","75","it had been more than 75 years since the last authentication of one of the artist's paintings"),
co(2,"No 2. ---------- of the portrait were believed to exist.","copies","no copies were known to exist"),
co(3,"The 3. ---------- used in the drawing's darker shaded areas.","strokes","the distinctive strokes in the shaded areas"),
co(4,"The 4. ---------- on the girl's face.","expression","The girl's expression appeared self-confident but thoughtful"),
co(5,"The age of the 5. ---------- used as the material.","calfskin","the artist had used calfskin"),
co(6,"The style of the girl's clothing and 6. ----------.","hairstyles","elaborately bound hairstyles were fashionable"),
co(7,"The type of 7. ---------- from which the drawing had been taken.","book","it had come from a book"),
tf(8,"In 2010, there were mixed reactions to Kemp and Cotte's research on the drawing.","TRUE","Several prominent Leonardo scholars agreed with their conclusions, while others remained sceptical"),
tf(9,"Kemp contacted Professor David Wright for his advice on the drawing.","FALSE","a message arrived from David Wright"),
tf(10,"An Italian art restorer attempted to restore the colour to the drawing.","NOT GIVEN",""),
tf(11,"Research has revealed the location of Da Vinci's painting Battle of Anghiari.","FALSE","are using technology to investigate whether the painting might be hidden behind a wall in the Palazzo Vecchio"),
tf(12,"Most Da Vinci experts refused to respond to Kemp's findings.","TRUE","almost all of whom declined to comment"),
tf(13,"Kemp now doubts whether the drawing was really done by Da Vinci.","FALSE","he has strong confidence in the research they have conducted")]
G=[{"start":1,"end":7,"title":"Questions 1–7","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the notes below.\nChoose ONE WORD AND/OR A NUMBER from the passage for each answer.\nWrite your answers in boxes 1–7 on your answer sheet.","summaryTitle":"The Drawing’s Discovery and Early Research","summaryTitleStyle":"center-bold",
"summaryText":"Art dealer Kate Ganz bought a drawing of a girl made using chalk and ink. Ganz later sold the drawing to art collector Peter Silverman.\nSilverman suspected that the portrait was by Leonardo da Vinci but knew that:\n• No new Da Vinci work had been authenticated for over {{1}} years.\n• No {{2}} of the portrait were believed to exist.\nMartin Kemp believed that the drawing might be by Da Vinci because of:\n• The lines and colours.\n• The {{3}} used in the drawing's darker shaded areas.\n• The {{4}} on the girl's face.\nEvidence that the drawing had been produced during Da Vinci's lifetime came from:\n• The age of the {{5}} used as the material.\n• The style of the girl's clothing and {{6}}.\n• The type of {{7}} from which the drawing had been taken.","renderMode":"numbered_tokens"},
{"start":8,"end":13,"title":"Questions 8–13","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":TF}]
E={
"1":("লিওনার্দো দা ভিঞ্চির কোনো নতুন কাজ ______ বছরেরও বেশি সময় ধরে প্রামাণিক বলে স্বীকৃত হয়নি।","প্যাসেজের প্রথম প্যারাগ্রাফে আছে, সিলভারম্যানের কেনার সময় দা ভিঞ্চির কোনো ছবির সর্বশেষ প্রামাণ্যতা যাচাইয়ের পর ৭৫ বছরেরও বেশি সময় পার হয়ে গিয়েছিল। তাই উত্তর 75।","more than 75 years = over ___ years।"),
"2":("ছবিটির কোনো ______ আছে বলে জানা ছিল না।","প্রথম প্যারাগ্রাফে বলা আছে ‘no copies were known to exist’। অর্থাৎ ছবির কোনো অনুলিপি ছিল বলে জানা ছিল না। তাই উত্তর copies।",""),
"3":("ছবির গাঢ় ছায়াযুক্ত অংশে ব্যবহৃত ______।","দ্বিতীয় প্যারাগ্রাফে কেম্প ছবির নিখুঁত রেখা এবং ছায়াযুক্ত অংশে ব্যবহৃত বিশেষ strokes (টান) দেখে লিওনার্দোর হাতের ছাপ পেয়েছিলেন। তাই উত্তর strokes।","shaded areas এর সঙ্গে মিলিয়ে উত্তর খুঁজুন।"),
"4":("মেয়েটির মুখের ______।","দ্বিতীয় প্যারাগ্রাফে বলা হয়েছে মেয়েটির expression (মুখের ভাব) আত্মবিশ্বাসী কিন্তু চিন্তাশীল মনে হয়েছিল। ‘on the girl's face’ মানে মুখের ভাব, তাই উত্তর expression।",""),
"5":("উপাদান হিসেবে ব্যবহৃত ______ এর বয়স।","তৃতীয় প্যারাগ্রাফে আছে, উপাদান বিশ্লেষণে বোঝা গেছে শিল্পী calfskin (বাছুরের চামড়া) ব্যবহার করেছিলেন, তারপর তার কার্বন ডেটিং করা হয়। তাই উত্তর calfskin।","age = carbon-dated।"),
"6":("মেয়েটির পোশাক এবং ______ এর ধরন।","তৃতীয় প্যারাগ্রাফে পোশাক-গবেষণায় দেখা গেছে মেয়েটি ১৪৯০-এর দশকের মিলানের রাজদরবারের, যখন জটিলভাবে বাঁধা hairstyles (চুলের স্টাইল) প্রচলিত ছিল। তাই উত্তর hairstyles।",""),
"7":("যে ______ থেকে ছবিটি নেওয়া হয়েছিল তার ধরন।","তৃতীয় প্যারাগ্রাফে ছবির কিনারায় সেলাইয়ের চিহ্ন দেখে ধারণা করা হয় ছবিটি একটি book (বই) থেকে এসেছে। তাই উত্তর book।",""),
"8":("২০১০ সালে ছবিটি নিয়ে কেম্প ও কোটের গবেষণায় মিশ্র প্রতিক্রিয়া দেখা গিয়েছিল।","চতুর্থ প্যারাগ্রাফে আছে ২০১০ সালে তাঁদের গবেষণা প্রকাশের পর কয়েকজন বিশিষ্ট বিশেষজ্ঞ একমত হন, অন্যরা সন্দেহ প্রকাশ করেন। দুই ধরনের প্রতিক্রিয়া থাকায় উত্তর TRUE।","mixed reactions = কেউ পক্ষে, কেউ বিপক্ষে।"),
"9":("ছবিটি সম্পর্কে পরামর্শের জন্য কেম্প অধ্যাপক ডেভিড রাইটের সঙ্গে যোগাযোগ করেছিলেন।","প্যাসেজে আছে রাইটই কেম্পকে বার্তা পাঠিয়েছিলেন, যাঁর সঙ্গে তাঁর আগে কখনো দেখা হয়নি। কেম্প রাইটের সঙ্গে যোগাযোগ করেননি, তাই উত্তর FALSE।","কে কাকে যোগাযোগ করেছে, দিকটা খেয়াল করুন।"),
"10":("একজন ইতালীয় শিল্পকর্ম পুনরুদ্ধারকারী ছবিটির রং পুনরুদ্ধারের চেষ্টা করেছিলেন।","প্যাসেজে বলা আছে ছবিটি শিল্পকর্ম পুনরুদ্ধারে বিশেষজ্ঞ একজন ইতালীয় ব্যক্তি পান। কিন্তু তিনি রং ফেরানোর চেষ্টা করেছিলেন কি না, সে তথ্য নেই। তাই NOT GIVEN।","বিশেষজ্ঞ হওয়া মানে সেই কাজ করেছেন, এমন নয়।"),
"11":("গবেষণায় দা ভিঞ্চির ‘Battle of Anghiari’ চিত্রকর্মটি কোথায় আছে তা জানা গেছে।","শেষের দিকের প্যারাগ্রাফে বলা হয়েছে গবেষকেরা প্রযুক্তি দিয়ে পরীক্ষা করছেন ছবিটি Palazzo Vecchio-র দেয়ালের পেছনে লুকানো আছে কি না, এবং বিষয়টির সমাধান এখনো হয়নি। তাই অবস্থান জানা যায়নি, উত্তর FALSE।","investigate whether মানে এখনো নিশ্চিত নয়।"),
"12":("দা ভিঞ্চি বিশেষজ্ঞদের অধিকাংশই কেম্পের গবেষণার ফলাফলে সাড়া দিতে অস্বীকার করেন।","শেষ প্যারাগ্রাফে আছে কেম্প কয়েকজন শীর্ষ বিশেষজ্ঞের কাছে ফলাফল পাঠান, যাঁদের প্রায় সবাই (almost all) মন্তব্য করতে অস্বীকার করেন। almost all = most, তাই উত্তর TRUE।","declined to comment = refused to respond।"),
"13":("কেম্প এখন সন্দেহ করছেন ছবিটি সত্যিই দা ভিঞ্চির আঁকা কি না।","শেষ প্যারাগ্রাফে কেম্প বলেছেন সবার একমত হতে সময় লাগবে, কিন্তু তাঁদের গবেষণার ওপর তাঁর দৃঢ় আস্থা আছে। তিনি সন্দেহ করছেন না, তাই উত্তর FALSE।","strong confidence মানে সন্দেহের উল্টো।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-mystery-drawing","title":"Mystery Drawing","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/mystery-drawing.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
