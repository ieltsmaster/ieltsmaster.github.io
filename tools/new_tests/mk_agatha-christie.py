import json,subprocess,re
pdf='new_pdfs/_new/Agatha Christie.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Modified Question List')[0]; body=body[body.index('Crime fiction books'):]
lines=[l.strip() for l in body.split('\n')]
lines=['' if 'Dhaka English Lab' in l else l for l in lines]
P=[];cur=[]
for l in lines+['']:
    if l: cur.append(l)
    elif cur:
        P.append(re.sub(r'(\w)- (\w)',lambda m:m.group(1)+'-'+m.group(2),' '.join(cur)));cur=[]
assert len(P)==6,len(P)
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the')),p[:50]
P[1]=P[1].replace('non- fiction','non-fiction')
O=[{"letter":x,"text":x} for x in ["YES","NO","NOT GIVEN"]]
def yn(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"yesno","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def mc(n,t,o,a,ev):return {"number":n,"text":t,"options":[{"letter":l,"text":x} for l,x in zip("ABCD",o)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
EN=[("A","is an example of a book disliked by many critics."),("B","has sold more copies than her other books."),("C","has illustrated the fact that readers often cannot recall the identity of the villain."),("D","was Christie's own favourite among her books, possibly because of its literary qualities."),("E","is different from all of her other books."),("F","introduced one of her most famous and most often imitated characters.")]
OE=[{"letter":l,"text":t} for l,t in EN]
def me(n,t,a,ev):return {"number":n,"text":t,"options":OE,"type":"matching_sentence_endings","answer":a,"ngNote":False,"evidence":ev}
Q=[
yn(1,"Sales of crime fiction were surprisingly high at a recent London Book Fair.","NO","a development that had been widely anticipated"),
yn(2,"Sebastian Franklin believes that crime fiction is less deserving of literary recognition than other forms of literature.","YES","most crime fiction books better resemble crossword puzzles than literature"),
yn(3,"Agatha Christie and James M. Cain admired each other's writing.","NOT GIVEN",""),
yn(4,"Most people are more familiar with Christie's work through film adaptations than through her books.","YES","the majority of the general public have never picked up one of her books and are more familiar with Christie from the numerous adaptations of her work for films"),
yn(5,"Christie's descriptions of international locations were based on her own travel experiences.","YES","were not fictional depictions, but were informed by her extensive travels"),
yn(6,"Christie was pleased with the wealth and fame she gained through writing.","NOT GIVEN",""),
mc(7,"What is the writer doing in the third paragraph?",["Discussing one weakness of Christie's style","Identifying a writer who influenced Christie","Contrasting different techniques Christie used","Listing some features of a typical Christie story"],"D","The stories generally revolve around a well-off if not aristocratic circle of people"),
mc(8,"The writer refers to Michael Utley in order to",["reject a common criticism of Christie's books.","compare two of Christie's better-known books.","explain the conclusion of one of Christie's books.","suggest that each of Christie's books was different."],"A","This is not an infrequent complaint, but it is quite untrue."),
mc(9,"What point does the writer make about Christie's writing style in the fifth paragraph?",["Occasionally, the stories do not make sense.","Little happens compared to modern stories.","Important clues can easily be overlooked by readers.","Some unnecessary details are included."],"C","it is so simple to overlook vital clues"),
mc(10,"What does the writer conclude about Christie in the final paragraph?",["Her influence is slowly beginning to decrease.","She is more influential today than ever before.","One book was more influential than the others.","She has only influenced writers in certain countries."],"B","Agatha Christie's legacy is more important now than at any time previously"),
me(11,"Christie's book Come, Tell Me How You Live ...","E","so is unique among Christie's publications"),
me(12,"Christie's first book, The Mysterious Affair at Styles, ...","F","Poirot and Miss Marple are Christie's two best known and most frequently imitated characters"),
me(13,"Christie's sixteenth book, Murder on the Orient Express, ...","C","Most readers could not recall"),
me(14,"The Murder of Roger Ackroyd, published in 1926, ...","D","Christie herself is believed to have ranked The Murder of Roger Ackroyd above all her other work"),
]
YN="Do the following statements agree with the claims of the writer in Reading Passage 3?\nIn boxes 1–6 on your answer sheet, write:\nYES if the statement agrees with the claims of the writer.\nNO if the statement contradicts the claims of the writer.\nNOT GIVEN if it is impossible to say what the writer thinks about this."
G=[{"start":1,"end":6,"title":"Questions 1–6","questionType":"yes_no_not_given","instructionSource":"source-pdf","instruction":YN,"options":[]},
{"start":7,"end":10,"title":"Questions 7–10","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D.\nWrite the correct letter in boxes 7–10 on your answer sheet."},
{"start":11,"end":14,"title":"Questions 11–14","questionType":"matching_sentence_endings","instructionSource":"source-pdf","instruction":"Complete each sentence with the correct ending, A–F, below.\nWrite the correct letter, A–F, in boxes 11–14 on your answer sheet.","optionsTitle":"Sentence endings","options":OE}]
E={
"1":("লন্ডন বুক ফেয়ারে ক্রাইম ফিকশনের বিক্রি বিস্ময়কর রকম বেশি ছিল।","প্যাসেজের প্রথম অনুচ্ছেদে বলা আছে ক্রাইম ফিকশনের বিক্রি সাধারণ ফিকশনকে ছাড়িয়ে গেছে, কিন্তু এটি ছিল ‘widely anticipated’ অর্থাৎ সবাই আগে থেকেই আশা করছিল। তাই বিক্রি ‘surprisingly’ বেশি ছিল, এটি প্যাসেজের উল্টো। উত্তর NO।","surprisingly শব্দটিই উত্তর ঠিক করে দেয়। যা আগে থেকে প্রত্যাশিত, তা বিস্ময়কর নয়।"),
"2":("সেবাস্টিয়ান ফ্র্যাঙ্কলিন মনে করেন ক্রাইম ফিকশন অন্য সাহিত্যের তুলনায় সাহিত্যিক স্বীকৃতির কম যোগ্য।","ফ্র্যাঙ্কলিনের মতে বেশির ভাগ ক্রাইম ফিকশন সাহিত্যের চেয়ে ক্রসওয়ার্ড পাজলের মতো। অর্থাৎ তিনি একে উঁচু মানের সাহিত্য মনে করেন না। তাই উত্তর YES।","less deserving of recognition কথাটি একই অর্থ অন্য ভাষায় বলা (paraphrase)।"),
"3":("অ্যাগাথা ক্রিস্টি ও জেমস এম. কেইন একে অপরের লেখার প্রশংসা করতেন।","দ্বিতীয় অনুচ্ছেদে দুজনের নাম আছে, কিন্তু তাঁরা পরস্পরের লেখা পছন্দ করতেন কি না, সে কথা কোথাও নেই। তাই উত্তর NOT GIVEN।","দুজনের নাম একসঙ্গে থাকলেই তাঁদের সম্পর্ক নিয়ে সিদ্ধান্ত নেওয়া যায় না।"),
"4":("বেশির ভাগ মানুষ ক্রিস্টির বই নয়, বরং ফিল্ম অ্যাডাপ্টেশনের মাধ্যমে তাঁকে বেশি চেনে।","দ্বিতীয় অনুচ্ছেদে স্পষ্ট বলা আছে, সাধারণ মানুষের অধিকাংশ কখনো তাঁর বই হাতে নেয়নি এবং ফিল্ম অ্যাডাপ্টেশন থেকেই তাঁকে বেশি চেনে। তাই উত্তর YES।",""),
"5":("আন্তর্জাতিক স্থানের বর্ণনা ক্রিস্টির নিজের ভ্রমণ অভিজ্ঞতার ওপর ভিত্তি করে ছিল।","প্যাসেজে বলা আছে, রঙিন স্থানগুলো কাল্পনিক ছিল না; বরং তাঁর ব্যাপক ভ্রমণ (ওরিয়েন্ট এক্সপ্রেস, কায়রো, নীল নদ) থেকে অনুপ্রাণিত। informed by = based on। উত্তর YES।",""),
"6":("লেখালেখির মাধ্যমে পাওয়া সম্পদ ও খ্যাতিতে ক্রিস্টি খুশি ছিলেন।","প্যাসেজে বলা আছে সাফল্য তাঁকে প্রচুর সম্পদ ও খ্যাতি এনে দেয় এবং তিনি কাজ চালিয়ে যান। কিন্তু তিনি এতে খুশি ছিলেন কি না, তা বলা হয়নি। তাই উত্তর NOT GIVEN।","ঘটনা আছে বলেই অনুভূতি ধরে নেওয়া যায় না।"),
"7":("তৃতীয় অনুচ্ছেদে লেখক কী করছেন?","তৃতীয় অনুচ্ছেদে লেখক ক্রিস্টির গল্পে বারবার ফিরে আসা উপাদান বলছেন: ধনী সমাজের মানুষ, অপরাধে সেই জীবনে বিশৃঙ্খলা, এবং ট্রেন, দ্বীপ বা গ্রামের মতো সীমাবদ্ধ স্থান। অর্থাৎ একটি সাধারণ ক্রিস্টি গল্পের বৈশিষ্ট্যের তালিকা। উত্তর D।","অন্য অপশনগুলোর (দুর্বলতা, প্রভাবিত লেখক, কৌশলের তুলনা) কোনোটিই এখানে নেই।"),
"8":("লেখক মাইকেল উটলির কথা উল্লেখ করেছেন কেন?","উটলি বলেন ক্রিস্টির চরিত্রে গভীরতা নেই। লেখক বলেন এটি প্রায়ই শোনা অভিযোগ, কিন্তু সম্পূর্ণ ভুল। অর্থাৎ একটি প্রচলিত সমালোচনা তিনি খণ্ডন করছেন। উত্তর A।","not an infrequent complaint = common criticism, quite untrue = reject।"),
"9":("পঞ্চম অনুচ্ছেদে ক্রিস্টির লেখার ধরন নিয়ে লেখক কী বলেন?","পঞ্চম অনুচ্ছেদে বলা আছে ঘটনা এত দ্রুত ঘটে যে গুরুত্বপূর্ণ সূত্র (vital clues) সহজেই চোখ এড়িয়ে যায়। উত্তর C।",""),
"10":("শেষ অনুচ্ছেদে ক্রিস্টি সম্পর্কে লেখক কী সিদ্ধান্ত নেন?","শেষ অনুচ্ছেদে লেখক বলেন ক্রিস্টির উত্তরাধিকার আগের যেকোনো সময়ের চেয়ে এখন বেশি গুরুত্বপূর্ণ। অর্থাৎ তিনি আজ আগের চেয়ে বেশি প্রভাবশালী। উত্তর B।","more important now than at any time previously = more influential than ever।"),
"11":("ক্রিস্টির বই Come, Tell Me How You Live ...","দ্বিতীয় অনুচ্ছেদে বলা আছে এটি তাঁর ভ্রমণের বাস্তব বিবরণ (non-fiction), তাই ক্রিস্টির প্রকাশনার মধ্যে এটি অনন্য। অর্থাৎ অন্য সব বই থেকে আলাদা। উত্তর E।","unique = different from all others।"),
"12":("ক্রিস্টির প্রথম বই The Mysterious Affair at Styles ...","চতুর্থ অনুচ্ছেদে বলা আছে প্রথম বইয়ে হারকিউল পোয়ারো আছেন, এবং পোয়ারো ও মিস মার্পল ক্রিস্টির সবচেয়ে পরিচিত ও সবচেয়ে বেশি অনুকরণ করা চরিত্র। উত্তর F।",""),
"13":("ক্রিস্টির ষোড়শ বই Murder on the Orient Express ...","জরিপে পাঠকদের এই বইয়ের খলনায়ক কে জিজ্ঞেস করা হলে বেশির ভাগই মনে করতে পারেননি। অর্থাৎ পাঠকরা প্রায়ই খলনায়কের পরিচয় মনে রাখতে পারে না। উত্তর C।",""),
"14":("The Murder of Roger Ackroyd, ১৯২৬ সালে প্রকাশিত ...","শেষ অনুচ্ছেদে বলা আছে ক্রিস্টি নিজে এই বইকে তাঁর অন্য সব কাজের ওপরে স্থান দিয়েছেন বলে মনে করা হয়। তাই এটি তাঁর নিজের প্রিয় বই। উত্তর D।","ending D-তে ‘possibly because of its literary qualities’ থাকলেও মূল বিষয় হলো ‘own favourite’।"),
}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-agatha-christie","title":"Agatha Christie","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/agatha-christie.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
