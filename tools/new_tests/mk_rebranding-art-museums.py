import json,re
pdf='new_pdfs/Rebranding Art Museums.pdf'
import pdfplumber
exec(open('pdf_passage.py').read().split("print(title)")[0].replace("sys.argv[1]","pdf"))
P=[];L=None
for p in paras:
    p=p.strip()
    if re.fullmatch(r'[A-H]',p):L=p;continue
    m=re.search(r' ([A-H])$',p)
    nxt=m.group(1) if m else None
    if m:p=p[:m.start()]
    if L is None:L='A'
    P.append(L+' '+p);L=nxt
assert len(P)==8,len(P)
def mc(n,t,opts,a,ev):return {"number":n,"text":t,"options":[{"letter":l,"text":x} for l,x in zip("ABCD",opts)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
O=[{"letter":x,"text":x} for x in ["YES","NO","NOT GIVEN"]]
def yn(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"yng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
EN=["The museum programme will lose its individuality.","The museum will lose credibility.","The art loses its importance.","It will have to balance opposing demands.","This will encourage museum visitors in the future.","It will have the capability of increasing revenue.","The architect's reputation might suffer."]
EO=[{"letter":l,"text":t} for l,t in zip("ABCDEFG",EN)]
def me(n,t,a,ev):return {"number":n,"text":t,"options":EO,"type":"matching_endings","answer":a,"ngNote":False,"evidence":ev}
Q=[mc(27,"What is the writer doing in paragraph 1?",["Comparing the old NGV with the new NGV","Describing the role of art museums in Australian culture","Considering the influence of gallery design on art appreciation","Suggesting there has been little recent change in gallery design"],"A","in the light of the aspirations embodied in the original building"),
mc(28,"The writer criticises the old NGV because",["The permanent collection was poorly displayed.","The building tended to make art seem remote.","Asian and Pacific art was neglected.","The foyer resembled a shop."],"B","a rather unwelcoming expression of the museum as a temple of culture set apart from the everyday world"),
mc(29,"What does the writer notice about the new NGV?",["He thinks the ticket booths are well positioned.","He is upset that he is made to move so quickly.","He is frustrated because the art is obscured by the entrance.","He thinks the redevelopment fails to keep up with international trends."],"C","where has the art gone?"),
mc(30,"The writer argues that rental 'blockbuster' exhibitions",["Should be cheaper.","Are a financial necessity.","Should be increased in number.","Allow the museum to present an original programme."],"B","the NGV needs something to keep the paying public coming back"),
yn(31,"Roy Grounds's design failed to recognise the importance of functions and performances in museums.","NO","an unprecedented emphasis on the ancillary roles of corporate functions and public performances"),
yn(32,"Mario Bellini's new NGV rejects international museum design trends.","NO","his design reflects what the new, improved, twenty-first century global museum feels it should be emphasising to its visitors"),
yn(33,"Mario Bellini's work on subsequent museum projects has been less successful than that on the NGV.","NOT GIVEN",""),
yn(34,"The NGV monitors the number of first-time visitors to permanent collections.","NOT GIVEN",""),
yn(35,"Too much change may have negative impacts on museums.","YES","the effect of too much innovation in museums can be disastrous"),
me(36,"If a large space is available in the museum, ...","F","museums have come to place increasing emphasis on corporate sponsorship, and on the need to generate additional funds via room hire"),
me(37,"If children are allowed to move freely in parts of the gallery, ...","E","As an unintimidating introduction to the lifelong rigours of visiting art museums, its impact on attendance cannot be overestimated"),
me(38,"If too much emphasis is placed on the museum building itself, ...","C","The mainstay elements of a permanent collection can become all too easily lost"),
me(39,"If there is an over-reliance on 'blockbuster' exhibitions, ...","A","introduce a certain 'off the rack' feeling to the institution's exhibition programme"),
me(40,"If the NGV wants to continue to be successful, ...","D","needs to be able to juggle numerous, often conflicting priorities")]
G=[{"start":27,"end":30,"title":"Questions 27–30","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D."},
{"start":31,"end":35,"title":"Questions 31–35","questionType":"yes_no_not_given","instructionSource":"source-pdf","instruction":"Do the following statements agree with the claims of the writer in Reading Passage 3?\nWrite YES if the statement agrees with the claims of the writer.\nWrite NO if the statement contradicts the claims of the writer.\nWrite NOT GIVEN if it is impossible to say what the writer thinks about this."},
{"start":36,"end":40,"title":"Questions 36–40","questionType":"matching_sentence_endings","instructionSource":"source-pdf","instruction":"Complete each sentence with the correct ending, A–G, below."}]
E={
"27":("১ নম্বর প্যারাগ্রাফে লেখক কী করছেন?","প্যারাগ্রাফ A-তে লেখক ২০০৩ সালে পুনর্নির্মিত NGV-কে তার মূল (পুরোনো) ভবনের আদর্শের আলোকে দেখার কথা বলেছেন। অর্থাৎ তিনি পুরোনো ও নতুন NGV-র তুলনা করছেন। তাই উত্তর A।","‘What is the writer doing’ ধরনের প্রশ্নে পুরো প্যারাগ্রাফের উদ্দেশ্য বুঝতে হয়।"),
"28":("লেখক পুরোনো NGV-র সমালোচনা করেন কারণ—","প্যারাগ্রাফ D-তে বলা আছে জানালাহীন বিশাল দেয়াল ও চারপাশের পরিখা জাদুঘরটিকে এমন এক মন্দিরের মতো করেছিল যা দৈনন্দিন জীবন থেকে আলাদা। অর্থাৎ ভবনটি শিল্পকে সাধারণ মানুষের কাছ থেকে দূরের মনে করাত। তাই উত্তর B।","remote মানে এখানে ‘দূরের/বিচ্ছিন্ন’; set apart from the everyday world = remote।"),
"29":("নতুন NGV সম্পর্কে লেখক কী লক্ষ করেন?","প্যারাগ্রাফ E-তে লেখক বলেন বিশাল ক্লোকরুম দৃষ্টি আড়াল করে দেয়, তারপর তথ্যকেন্দ্র, টিকিট কাউন্টার, ক্যাফে ও দোকান। তিনি হতাশ হয়ে প্রশ্ন করেন ‘where has the art gone?’। তাই উত্তর C।","screening off our vision = দৃষ্টি আড়াল করা = obscured।"),
"30":("লেখকের যুক্তি অনুযায়ী ভাড়া করা ‘blockbuster’ প্রদর্শনী—","প্যারাগ্রাফ G-তে বলা আছে স্থায়ী সংগ্রহ এখন বিনামূল্যে, তাই টিকিট কেটে আসা দর্শকদের ফিরিয়ে আনতে NGV-র কিছু দরকার, আর সমাধান blockbuster প্রদর্শনী। অর্থাৎ এগুলো আর্থিক প্রয়োজন। তাই উত্তর B।","‘financial necessity’ শব্দ সরাসরি নেই; paying public ও free entrance থেকে বুঝতে হবে।"),
"31":("Roy Grounds-এর নকশা জাদুঘরে অনুষ্ঠান ও পরিবেশনার গুরুত্ব বুঝতে ব্যর্থ হয়েছিল।","প্যারাগ্রাফ B-তে আছে তাঁর তৈরি Great Hall কর্পোরেট অনুষ্ঠান ও জনসমক্ষে পরিবেশনার ওপর অভূতপূর্ব গুরুত্ব দিয়েছিল। অর্থাৎ তিনি গুরুত্ব বুঝেছিলেন, তাই বক্তব্যটি ভুল। উত্তর NO।","failed to recognise এবং unprecedented emphasis পরস্পরবিরোধী।"),
"32":("Mario Bellini-র নতুন NGV আন্তর্জাতিক জাদুঘর-নকশার প্রবণতা প্রত্যাখ্যান করে।","প্যারাগ্রাফ E বলছে তাঁর নকশা একবিংশ শতকের বৈশ্বিক জাদুঘর যা গুরুত্ব দিতে চায় তা-ই প্রতিফলিত করে। অর্থাৎ প্রবণতা প্রত্যাখ্যান নয়, অনুসরণ করা হয়েছে। উত্তর NO।","reflects = অনুসরণ করে; rejects এর উল্টো।"),
"33":("পরবর্তী জাদুঘর প্রকল্পে Mario Bellini-র কাজ NGV-র তুলনায় কম সফল হয়েছে।","প্যাসেজে Bellini-র অন্য কোনো জাদুঘর প্রকল্পের কথা বা সাফল্য-তুলনা নেই। তাই উত্তর NOT GIVEN।","প্যাসেজে যে তুলনা নেই তা নিজে অনুমান করবেন না।"),
"34":("NGV স্থায়ী সংগ্রহে প্রথমবার আসা দর্শকের সংখ্যার হিসাব রাখে।","প্যারাগ্রাফ F-এ first-time visitors-এর কথা আছে, কিন্তু NGV তাদের সংখ্যা পর্যবেক্ষণ করে কি না তা বলা হয়নি। তাই উত্তর NOT GIVEN।","শব্দ মিললেও তথ্য না থাকলে NOT GIVEN।"),
"35":("অতিরিক্ত পরিবর্তন জাদুঘরের ওপর নেতিবাচক প্রভাব ফেলতে পারে।","শেষ প্যারাগ্রাফ H-এর শেষ বাক্যে লেখক বলেছেন, জাদুঘরে অতিরিক্ত উদ্ভাবনের ফল বিপর্যয়কর হতে পারে (disastrous)। এটি প্রশ্নের সঙ্গে মেলে, তাই YES।","too much change = too much innovation; negative impacts = disastrous।"),
"36":("যদি জাদুঘরে একটি বড় জায়গা থাকে, …","প্যারাগ্রাফ C-তে বলা আছে Great Hall-এর মতো বড় জায়গা কর্পোরেট স্পনসরশিপ ও ভাড়া দিয়ে বাড়তি অর্থ আয়ে সাহায্য করে। তাই ‘আয় বাড়ানোর সামর্থ্য থাকবে’, উত্তর F।","room hire = ভাড়া; generate funds = revenue বাড়ানো।"),
"37":("যদি শিশুদের গ্যালারির কিছু অংশে স্বাধীনভাবে ঘুরতে দেওয়া হয়, …","প্যারাগ্রাফ C-তে আছে Great Hall শিশুদের মুক্তভাবে ঘোরার জায়গা দেয় এবং জাদুঘরে যাওয়ার প্রতি ভীতিহীন পরিচিতি তৈরি করে, যা উপস্থিতিতে বড় প্রভাব ফেলে। অর্থাৎ ভবিষ্যতে দর্শকদের উৎসাহিত করবে। উত্তর E।","impact on attendance = ভবিষ্যৎ দর্শক উৎসাহিত হওয়া।"),
"38":("যদি জাদুঘর ভবনটিকেই অতিরিক্ত গুরুত্ব দেওয়া হয়, …","প্যারাগ্রাফ F-এ বলা আছে ভবনকে বেশি গুরুত্ব দিলে স্থায়ী সংগ্রহের মূল অংশ হারিয়ে যায়, ভবনই প্রধান আকর্ষণ হয়ে শিল্পকর্মকে সরিয়ে দেয়। তাই শিল্পের গুরুত্ব কমে, উত্তর C।","lost = importance হারানো; artworks supplanted।"),
"39":("যদি ‘blockbuster’ প্রদর্শনীর ওপর অতিরিক্ত নির্ভরতা থাকে, …","প্যারাগ্রাফ G-তে বলা হয়েছে ভাড়া করা এই প্রদর্শনী প্রতিষ্ঠানের প্রদর্শনী কর্মসূচিতে ‘off the rack’ (তৈরি পোশাকের মতো, নিজস্বতাহীন) ভাব আনে। অর্থাৎ কর্মসূচি স্বকীয়তা হারাবে। উত্তর A।","off the rack = সাধারণ/নিজস্বতাহীন = lose individuality।"),
"40":("যদি NGV সফল থাকতে চায়, …","শেষ প্যারাগ্রাফ H-এ বলা হয়েছে প্রতিষ্ঠানকে অনেক পরস্পরবিরোধী অগ্রাধিকার সামলাতে হয় (যেমন গবেষণা বনাম প্রবেশাধিকার)। তাই তাকে বিপরীত চাহিদার ভারসাম্য রাখতে হবে, উত্তর D।","conflicting priorities = opposing demands।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],"tip":v[2]} for k,v in E.items()}
S={"id":"pdf-rebranding-art-museums","title":"Rebranding Art Museums","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/rebranding-art-museums.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
