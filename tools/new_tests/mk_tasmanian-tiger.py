import json,re,subprocess
pdf='new_pdfs/Tasmanian Tiger.pdf'
t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
lines=[]
for l in t.split('\n'):
    if 'Dhaka English Lab' in l: continue
    if l.startswith('Questions 14'): break
    lines.append(l.strip())
body=[l for l in lines if l and l!='Tasmanian Tiger']
txt='\n'.join(body)
parts=re.split(r'(?m)^(?=[A-O] [A-Z"])',txt)
P=[re.sub(r'\s+',' ',x).strip() for x in parts if x.strip()]
assert len(P)==15,len(P)
O=lambda s:[{"letter":x,"text":x} for x in s]
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
PEOPLE=[{"letter":"A","text":"Hans Naarding"},{"letter":"B","text":"Randolph Rose"},{"letter":"C","text":"David Pemberton"},{"letter":"D","text":"Nick Mooney"}]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":PEOPLE,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def mc(n,t,opts,a,ev):return {"number":n,"text":t,"options":[{"letter":l,"text":x} for l,x in zip("ABCD",opts)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
Q=[co(14,"14. The Tasmanian tiger resembles a dog and has 14. ---------- on its fur coat.","black stripes","it looked like a dog with black stripes on its back"),
co(15,"15. Thylacines existed as early as 15. ---------- years ago.","12 million","dating from about almost 12 million years ago"),
co(16,"16. They lived throughout 16. ---------- before disappearing from the mainland.","Australia","They were widespread in Australia 7,000 years ago"),
co(17,"17. Soon after the 17. ---------- settlers arrived, the size of the thylacine population in Tasmania shrank at a higher rate.","European","at the time of European settlement 200 years ago"),
mf(18,"His report of seeing a live thylacine in the wild attracted international interest.","A","I was besieged by television crews, including four to five from Japan"),
mf(19,"Many eyewitnesses' reports are not trustworthy.","D","the mistakes, the hoaxes, the illusions and the plausible accounts of sightings"),
mf(20,"It does not require a certain number of animals to ensure the survival of a species.","C","despite scientific thinking that 500 animals are required to sustain a population"),
mf(21,"There is no hope of finding a surviving Tasmanian tiger.","B","is now convinced that his dream will go unfulfilled"),
mf(22,"Do not disturb them if there are any Tasmanian tigers still living today.","A","they are better off right where they are"),
mf(23,"The interpretation of evidence can be affected by people's beliefs.","D","It is a blind optimism that something is, rather than a cynicism that something isn't"),
mc(24,"Hans Naarding's sighting has resulted in",["government and organisations' cooperative efforts to protect the thylacine.","extensive interest in finding a living thylacine.","an increase in the number of thylacine reports worldwide.","the growing popularity of the thylacine in literature."],"B","I was besieged by television crews"),
mc(25,"The example of the coelacanth is used to illustrate that",["it lived during the same period as the dinosaurs.","dinosaurs evolved legs.","some animals are difficult to find in the wild.","the extinction of certain species can be mistaken."],"C","animals can be notoriously elusive"),
mc(26,"Mooney believes that all sighting reports should be",["given some credit, even if they are untrue.","acted upon immediately.","viewed as equally untrustworthy.","questioned and carefully investigated."],"A","Mooney treats all reports on face value")]
G=[{"start":14,"end":17,"title":"Questions 14–17","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose NO MORE THAN TWO WORDS AND/OR A NUMBER from the passage for each answer.\nWrite your answers in boxes 14–17 on your answer sheet.","summaryText":"The Tasmanian tiger, also called the thylacine, resembles a dog and has {{14}} on its fur coat. Many fossils have been found, showing that thylacines existed as early as {{15}} years ago. They lived throughout {{16}} before disappearing from the mainland. Soon after the {{17}} settlers arrived, the size of the thylacine population in Tasmania shrank at a higher rate.","renderMode":"numbered_tokens"},
{"start":18,"end":23,"title":"Questions 18–23","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Look at the following statements (Questions 18–23) and match each statement with the correct person, A, B, C or D, from the list below.\nWrite the correct letter, A, B, C or D, in boxes 18–23 on your answer sheet.\nNB: You may use any letter more than once.","optionsTitle":"List of People","options":PEOPLE},
{"start":24,"end":26,"title":"Questions 24–26","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D.\nWrite the correct letter in boxes 24–26 on your answer sheet."}]
E={
14:("থাইলাসিনের লোমের কোটে কী ছিল?","প্যারাগ্রাফ A-তে বলা আছে প্রাণীটি দেখতে কুকুরের মতো, আর এর পিঠে কালো ডোরা (black stripes) ছিল। fur coat মানে গায়ের লোম। তাই উত্তর black stripes।","সর্বোচ্চ দুটি শব্দ, তাই black stripes লিখুন।"),
15:("কত বছর আগে থেকে থাইলাসিনের অস্তিত্ব ছিল?","প্যারাগ্রাফ B-তে আছে প্রায় ১২ মিলিয়ন বছর আগের থাইলাসিনের ফসিল পাওয়া গেছে। প্রশ্নে years আগে থেকেই আছে, তাই উত্তর 12 million।","fossils ও years ago শব্দ দুটি সংকেত।"),
16:("মূল ভূখণ্ড থেকে বিলুপ্ত হওয়ার আগে তারা কোথায় ছড়িয়ে ছিল?","প্যারাগ্রাফ B-তে বলা হয়েছে ৭,০০০ বছর আগে থাইলাসিন Australia জুড়ে ছড়িয়ে (widespread) ছিল। throughout = ছড়িয়ে, তাই উত্তর Australia।",""),
17:("কোন ধরনের বসতি স্থাপনকারী আসার পর থাইলাসিনের সংখ্যা আরও দ্রুত কমে?","প্যারাগ্রাফ B-তে আছে European settlement-এর সময় সংখ্যা কমছিল এবং নতুন আগন্তুকদের কারণে পতন আরও দ্রুত হয়। তাই উত্তর European।","settlement থেকে settlers; আগের শব্দ European।"),
18:("বনে জীবিত থাইলাসিন দেখার তাঁর বিবরণ আন্তর্জাতিক আগ্রহ তৈরি করেছিল।","Hans Naarding-এর দেখার খবর প্রকাশ হলে জাপান, যুক্তরাজ্য, জার্মানি, নিউজিল্যান্ড ও দক্ষিণ আমেরিকা থেকে টিভি দল তাঁর কাছে ভিড় করে (প্যারাগ্রাফ E)। তাই উত্তর A।","international interest = বিভিন্ন দেশের টিভি দল।"),
19:("অনেক প্রত্যক্ষদর্শীর বিবরণ বিশ্বাসযোগ্য নয়।","প্যারাগ্রাফ L-এ Nick Mooney বলেন তিনি অনেক ভুল, প্রতারণা ও বিভ্রম দেখেছেন, এবং অনেকে অন্ধ আশাবাদে বিশ্বাস করে ফেলে। তাই উত্তর D।","mistakes, hoaxes, illusions = বিশ্বাসযোগ্য নয়।"),
20:("প্রজাতি টিকে থাকতে নির্দিষ্ট সংখ্যক প্রাণী লাগে না।","প্যারাগ্রাফ I-তে David Pemberton বলেন ৫০০টি প্রাণী দরকার বলে ধারণা থাকলেও ফ্লোরিডা প্যান্থার মাত্র এক ডজনের মতো হয়েও টিকে আছে। তাই উত্তর C।",""),
21:("জীবিত তাসমানিয়ান বাঘ পাওয়ার কোনো আশা নেই।","প্যারাগ্রাফ G-তে Randolph Rose দেখতে চাইলেও এখন নিশ্চিত যে তাঁর স্বপ্ন পূরণ হবে না (dream will go unfulfilled)। তাই উত্তর B।","no hope = স্বপ্ন অপূর্ণ থাকবে।"),
22:("যদি এখনও বেঁচে থাকে, তাদের বিরক্ত করবেন না।","প্যারাগ্রাফ O-তে Naarding বলেন, যদি থাইলাসিন থাকে তবে তারা যেখানে আছে সেখানেই থাকা ভালো (better off right where they are)। তাই উত্তর A।","Do not disturb = তাদের ছেড়ে দেওয়া ভালো।"),
23:("প্রমাণের ব্যাখ্যা মানুষের বিশ্বাসে প্রভাবিত হতে পারে।","প্যারাগ্রাফ L-এ Mooney বলেন মানুষ অন্ধ আশাবাদে ধরে নেয় রাস্তা পার হওয়া প্রাণীটি থাইলাসিন, যেন সোনা-সন্ধানীর অন্ধ বিশ্বাস। অর্থাৎ বিশ্বাস ব্যাখ্যাকে প্রভাবিত করে। তাই উত্তর D।",""),
24:("Hans Naarding-এর দেখার ফলে কী হয়েছিল?","প্যারাগ্রাফ E ও F-এ খবর প্রকাশের পর টিভি দলের ভিড় এবং সরকারি ও বেসরকারি অনুসন্ধান দল এলাকা চষে ফেলে। অর্থাৎ জীবিত থাইলাসিন খোঁজার ব্যাপক আগ্রহ তৈরি হয়। তাই B। A ভুল কারণ সংরক্ষণে যৌথ উদ্যোগের কথা নেই; C ও D-এর তথ্য নেই।",""),
25:("Coelacanth মাছের উদাহরণ কী বোঝাতে দেওয়া হয়েছে?","প্যারাগ্রাফ J শুরু হয়েছে ‘animals can be notoriously elusive’ দিয়ে। বিলুপ্ত ভাবা মাছটি ১৯৩৮ সালে ধরা পড়ে। অর্থাৎ কিছু প্রাণী বনে খুঁজে পাওয়া কঠিন। তাই C।",""),
26:("Mooney-র মতে সব দেখার প্রতিবেদন কীভাবে নেওয়া উচিত?","প্যারাগ্রাফ M-এ আছে Mooney সব প্রতিবেদন face value-তে নেন এবং কাউকে বিব্রত করেন না। অর্থাৎ ভুল হলেও কিছুটা গুরুত্ব দেন। তাই A।","face value মানে প্রাথমিকভাবে গুরুত্ব দেওয়া, যাচাই ছাড়া সত্য ধরা নয়।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
json.dump({"id":"pdf-tasmanian-tiger","title":"Tasmanian Tiger","passage":P,"questions":Q,"groups":G,"explain":ex},open('new_tests/tasmanian-tiger.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
