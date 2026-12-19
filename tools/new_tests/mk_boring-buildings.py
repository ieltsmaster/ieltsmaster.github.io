import json,subprocess,re
pdf='new_pdfs/Boring Buildings.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 14')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and l not in('A recent exam passages:','Boring Buildings')]
intro=[];secs=[];cur=None
for l in lines:
    if re.fullmatch(r'[A-F]',l):cur=[l];secs.append(cur)
    elif cur is None:intro.append(l)
    else:cur.append(l)
assert len(secs)==6
P=[' '.join(intro)]
for s in secs:
    t=' '.join(s[1:])
    # paragraph breaks inside a section: line ending a sentence followed by short previous line is not detectable; keep as one paragraph
    P.append(s[0]+'. '+t)
L="ABCDEF"
OP=[{"letter":x,"text":x} for x in L]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":OP,"type":"matching_paragraphs","answer":a,"ngNote":False,"evidence":ev}
R=[("A","Colin Ellard"),("B","Brendan Walker"),("C","Rudd, Vohs and Aaker"),("D","Charles Montgomery")]
OR=[{"letter":l,"text":t} for l,t in R]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":OR,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mp(14,"A description of a building that has a positive effect","F","Few New Yorkers who pass by would find this building boring."),
mp(15,"A reference to architecture affecting people’s performance in their jobs","A","People, they argue, function best in intricate settings, not ‘big, blank, boxy offices’."),
mp(16,"Examples of the intensity of people’s reactions in two urban settings","B","Passing the monolithic Whole Foods Market, people’s state of arousal plummeted."),
mp(17,"Details of a study where seeing certain pictures reduced people’s stress","D","those who said they were awed also felt less pressed for time"),
mp(18,"A claim about feelings experienced in response to both architecture and leisure settings","C","Complexity is thrilling whether in an amusement park or architecture."),
mf(19,"The aim of good city planning is to provide variety in architecture.","A","the main objective of urban design should be to produce some kind of novelty or change every few seconds"),
mf(20,"People in untidy areas were more helpful.","D","found a strong correlation between messier blocks and pro-social behavior"),
mf(21,"People who had recently felt amazed placed less importance on material goods.","C","Those who had just ‘felt awe’ were more likely to choose an experience over a possession"),
mf(22,"‘Attractive’ places are not necessarily the most enjoyable places to be.","D","Some of the happiest blocks in New York City, he argues, are ‘kind of ugly and messy’."),
mf(23,"One particular building failed to provide visual stimulation.","A","the long, blank facade of the Whole Foods Market"),
co(24,"24. The sight of the building’s 24. ----------","facade","From the outside, the facade jolts city dwellers from their daily commutes"),
co(25,"25. Inside the tower, 25. ---------- carry employees","escalators","workers travel upon diagonal escalators"),
co(26,"26. in the light-filled 26. ----------","atrium","through the tower’s historic atrium, flooded with light")]
G=[{"start":14,"end":18,"title":"Questions 14–18","questionType":"matching_information","instructionSource":"source-pdf","instruction":"Reading Passage 2 has six sections, A–F.\nWhich section contains the following information?\nWrite the correct letter, A–F, in boxes 14–18 on your Answer sheet."},
{"start":19,"end":23,"title":"Questions 19–23","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Match each statement with the correct researcher, A, B, C, or D.\nWrite the correct letter, A, B, C, or D, in boxes 19–23 on your Answer sheet.\nNB: You may use any letter more than once.","optionsTitle":"List of Researchers","options":OR},
{"start":24,"end":26,"title":"Questions 24–26","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each Answer.\nWrite your Answers in boxes 24–26 on your Answer sheet.","summaryTitle":"Hearst Tower","summaryTitleStyle":"center-bold",
"summaryText":"Norman Foster’s Hearst Tower was built in 2006. The 40-storey modern triangular-patterned building is made of glass and steel, contrasting with the base which is in the style of the 1920s. The sight of the building’s {{24}} has a striking impact on commuters and employees. Some passers-by may find the building’s design confusing, as it mixes old and new elements. Inside the tower, {{25}} carry employees up past a large water sculpture in the light-filled {{26}}.","renderMode":"numbered_tokens"}]
E={
"14":("এমন একটি ভবনের বর্ণনা যার ইতিবাচক প্রভাব আছে।","F অনুচ্ছেদে নিউইয়র্কের হার্স্ট টাওয়ারের বর্ণনা আছে। বলা হয়েছে এই ভবন কর্মীদের উদ্দীপিত করে এবং এটি দেখে মানুষ আরও সুখী ও সদয় হতে পারে। তাই উত্তর F।","positive effect = happier, energising, nicer।"),
"15":("স্থাপত্য মানুষের কাজের সক্ষমতাকে প্রভাবিত করে, এমন একটি উল্লেখ।","A অনুচ্ছেদে বলা হয়েছে মানুষ জটিল ও বৈচিত্র্যময় পরিবেশে সবচেয়ে ভালো কাজ করে, বড় ফাঁকা বাক্সের মতো অফিসে নয়। অর্থাৎ কর্মস্থলের নকশা কাজের ওপর প্রভাব ফেলে, উত্তর A।","performance in jobs = function best, offices।"),
"16":("দুটি শহুরে পরিবেশে মানুষের প্রতিক্রিয়ার তীব্রতার উদাহরণ।","B অনুচ্ছেদে দুটি জায়গার তুলনা আছে। Whole Foods Market-এর পাশ দিয়ে যাওয়ার সময় উত্তেজনা অনেক কমে যায়, আর রেস্তোরাঁভরা রাস্তায় উত্তেজনা বেশি ছিল। তাই উত্তর B।","দুটি জায়গার তুলনা (In contrast) খুঁজুন।"),
"17":("এমন একটি গবেষণার বিবরণ যেখানে কিছু ছবি দেখে মানুষের চাপ কমেছিল।","D অনুচ্ছেদে শিক্ষার্থীদের জলপ্রপাত, তিমি ও মহাকাশচারীর ৬০ সেকেন্ডের ভিডিও দেখানো হয়। যারা বিস্ময় অনুভব করেছিল, তারা সময়ের চাপ কম অনুভব করে। তাই উত্তর D।","stress reduced = felt less pressed for time।"),
"18":("স্থাপত্য ও অবসর বিনোদন দুই ক্ষেত্রেই অনুভূতি সম্পর্কে একটি দাবি।","C অনুচ্ছেদে Walker বলেছেন, জটিলতা রোমাঞ্চকর, সেটা অ্যামিউজমেন্ট পার্কে হোক বা স্থাপত্যে। দুটি ক্ষেত্রই এখানে আছে, তাই উত্তর C।","leisure = amusement park, roller-coaster।"),
"19":("ভালো নগর পরিকল্পনার লক্ষ্য হলো স্থাপত্যে বৈচিত্র্য দেওয়া।","Colin Ellard বলেছেন নগর নকশার মূল উদ্দেশ্য হওয়া উচিত প্রতি কয়েক সেকেন্ডে নতুনত্ব বা পরিবর্তন তৈরি করা। variety = novelty or change, তাই উত্তর A।","aim = main objective।"),
"20":("অগোছালো এলাকার মানুষ বেশি সাহায্যকারী ছিল।","Charles Montgomery-র পরীক্ষায় অগোছালো (messier) এলাকায় পথচারীরা প্রায় পাঁচ গুণ বেশি সাহায্য করতে চেয়েছিল। তাই উত্তর D।","untidy = messy, helpful = offer assistance।"),
"21":("যারা সম্প্রতি বিস্ময় অনুভব করেছিল তারা বস্তুগত জিনিসকে কম গুরুত্ব দিয়েছিল।","Rudd, Vohs ও Aaker-এর গবেষণায় বিস্ময় অনুভব করা মানুষ জিনিসের বদলে অভিজ্ঞতা বেছে নিতে বেশি আগ্রহী ছিল এবং কম বস্তুবাদী হয়। তাই উত্তর C।","amazed = awe, material goods = possession।"),
"22":("‘আকর্ষণীয়’ জায়গা মানেই সবচেয়ে উপভোগ্য জায়গা নয়।","Montgomery বলেছেন মানুষ শুধু সৌন্দর্যের দিকে বেশি নজর দেয়, অথচ নিউইয়র্কের কিছু সবচেয়ে সুখী ব্লক ‘কিছুটা কুৎসিত ও অগোছালো’। তাই উত্তর D।","attractive = aesthetics; enjoyable = happiest।"),
"23":("একটি নির্দিষ্ট ভবন চোখের জন্য কোনো উদ্দীপনা দিতে ব্যর্থ হয়েছিল।","Ellard-এর গবেষণায় বিশাল Whole Foods Market ভবনের লম্বা ফাঁকা দেয়ালের পাশ দিয়ে যাওয়ার সময় মানুষ বিরক্ত বোধ করেছিল। তাই উত্তর A।","one building = Whole Foods Market।"),
"24":("ভবনের _____ দেখে যাত্রী ও কর্মীদের ওপর জোরালো প্রভাব পড়ে।","F অনুচ্ছেদে আছে, বাইরে থেকে ভবনের facade শহরের মানুষকে প্রাত্যহিক যাতায়াতে নাড়া দেয় এবং কর্মীদের উদ্দীপিত করে। sight = দৃশ্য, তাই উত্তর facade।","এক শব্দ: facade।"),
"25":("টাওয়ারের ভেতরে _____ কর্মীদের বড় জলভাস্কর্যের পাশ দিয়ে উপরে নিয়ে যায়।","প্যাসেজে আছে ভেতরে কর্মীরা diagonal escalators দিয়ে ওঠানামা করেন। carry employees up = travel upon, তাই উত্তর escalators (বহুবচন)।","বহুবচন escalators লিখুন।"),
"26":("আলোয় ভরা _____ এর মধ্যে।","প্যাসেজে আছে কর্মীরা টাওয়ারের ঐতিহাসিক atrium দিয়ে যান, যা আলোয় প্লাবিত। light-filled = flooded with light, তাই উত্তর atrium।","")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-boring-buildings","title":"Boring Buildings","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/boring-buildings.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
