import json,re
pdf='new_pdfs/Herbal Medicines.pdf'
import pdfplumber
exec(open('pdf_passage.py').read().split("print(title)")[0].replace("sys.argv[1]","pdf"))
fix=lambda s:re.sub(r'\s+[A-F]$','',s.strip())
body=[fix(paras[i]) for i in (3,5,6,7,9,11)]
P=[L+' '+b for L,b in zip("ABCDEF",body)]
MP=[{"letter":x,"text":x} for x in "ABCDEF"]
PP=[{"letter":l,"text":t} for l,t in zip("ABCD",["Phil Rasmussen","Malcolm Douglas","Sandra Clair","Isla Burgess"])]
def mp(n,t,a,ev):return {"number":n,"text":t,"options":MP,"type":"matching_information","answer":a,"ngNote":False,"evidence":ev}
def mf(n,t,a,ev):return {"number":n,"text":t,"options":PP,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mp(14,"A reference to the interest shown by large corporations in herbal remedies.","D","global pharmaceutical companies are buying up natural supplement brands or developing their own"),
mp(15,"Examples of the uses of one particular herbal medicine.","A","a popular pharmaceutical herb used to treat bruises and joint problems"),
mp(16,"A warning that small companies cannot afford stricter controls of the herbal medicine industry.","F","more regulation would be prohibitively expensive for all but the largest manufacturers"),
mp(17,"A statement by one expert about the effectiveness and limitations of herbal medicines.","E","particularly in terms of preventative health care"),
co(18,"18. Originally, the Maori people consumed plants to help deal with 18. ----------, and also as food.","pain","taken for the relief of pain as well"),
co(19,"19. a 19. ---------- by James Neil showed that some of them also recognised the medicinal value of native plants.","book","in his book published in 1891"),
co(20,"20. The following year, the use of herbal medicines was made more difficult because of a new 20. ----------","law","the government passed a controversial law"),
co(21,"21. Then in the 1980s a number of institutions started offering a 21. ---------- in the subject","course","complete a course in herbal medicine"),
mf(22,"There ought to be restrictions on where you can buy some herbal medicines.","A","some herbs should require a prescription from a suitably qualified medical herbalist or doctor"),
mf(23,"The authorities stopped supporting one project without a good reason.","B","It was an unjustified move, according to agronomist Malcolm Douglas"),
mf(24,"The herbal medicine industry has an effect on the environment where some plant-based medicines are found.","D","they each have an impact on their local ecosystem"),
mf(25,"New Zealand has the human resources and natural environment to grow herbs commercially.","A","excellent growing conditions and expertise there"),
mf(26,"It is essential for herbal medicines to have international certification, despite the cost.","C","such assurance is expensive but necessary if you want to export")]
G=[{"start":14,"end":17,"title":"Questions 14–17","questionType":"matching_information","instructionSource":"source-pdf","instruction":"Reading Passage 2 has six paragraphs, A–F.\nWhich paragraph contains the following information?\nWrite the correct letter, A–F, in boxes 14–17 on your answer sheet.\nNB: You may use any letter more than once."},
{"start":18,"end":21,"title":"Questions 18–21","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 18–21 on your answer sheet.","summaryTitle":"The history of herbal medicines in New Zealand","summaryTitleStyle":"center-bold","summaryText":"Originally, the Maori people consumed plants to help deal with {{18}}, and also as food. When Europeans settled in the country, a {{19}} by James Neil showed that some of them also recognised the medicinal value of native plants. However, criticism of herbal medicine appeared in one newspaper in 1907. The following year, the use of herbal medicines was made more difficult because of a new {{20}}, and for a time in the mid-20th century, they were largely ignored.\nThen in the 1980s a number of institutions started offering a {{21}} in the subject, although for many years there was still little evidence to support their use, because doctors and academics were not interested.","renderMode":"numbered_tokens"},
{"start":22,"end":26,"title":"Questions 22–26","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Look at the following statements (Questions 22–26) and the list of people below.\nMatch each statement with the correct person, A, B, C or D.\nWrite the correct letter, A, B, C or D, in boxes 22–26 on your answer sheet.\nNB: You may use any letter more than once.","options":PP}]
E={
14:("বড় কর্পোরেশনগুলোর ভেষজ ওষুধের প্রতি আগ্রহের উল্লেখ।","প্যারাগ্রাফ D-তে বলা আছে বিশ্বব্যাপী ওষুধ কোম্পানিগুলো (global pharmaceutical companies) প্রাকৃতিক সাপ্লিমেন্টের ব্র্যান্ড কিনে নিচ্ছে বা নিজেরাই তৈরি করছে। large corporations = global pharmaceutical companies, তাই উত্তর D।","প্রশ্নের শব্দ হুবহু খুঁজবেন না, সমার্থক শব্দ খুঁজুন।"),
15:("একটি নির্দিষ্ট ভেষজ ওষুধের ব্যবহারের উদাহরণ।","প্যারাগ্রাফ A-তে arnica নামের ভেষজের কথা আছে, যা bruises (আঘাতের কালশিটে) ও joint problems (জয়েন্টের সমস্যা) সারাতে ব্যবহৃত হয়। একটি নির্দিষ্ট ভেষজের একাধিক ব্যবহার, তাই উত্তর A।",""),
16:("কড়া নিয়ন্ত্রণ এলে ছোট কোম্পানির পক্ষে খরচ বহন করা সম্ভব নয়, এমন সতর্কবার্তা।","প্যারাগ্রাফ F-এর শেষে বলা হয়েছে আরও নিয়ন্ত্রণ সবচেয়ে বড় উৎপাদনকারী ছাড়া সবার জন্য অত্যন্ত ব্যয়বহুল (prohibitively expensive) হবে, এতে কিছু স্থানীয় কোম্পানি বন্ধ হতে পারে। তাই উত্তর F।","cannot afford = prohibitively expensive; small companies = all but the largest।"),
17:("একজন বিশেষজ্ঞের বক্তব্য, ভেষজ ওষুধের কার্যকারিতা ও সীমাবদ্ধতা নিয়ে।","প্যারাগ্রাফ E-তে Rasmussen বলেছেন, 'It doesn't do everything' (সীমাবদ্ধতা), কিন্তু 'there's a lot it does do', বিশেষ করে প্রতিরোধমূলক স্বাস্থ্যসেবায় (কার্যকারিতা)। তাই উত্তর E।","একই বক্তব্যে ভালো ও সীমাবদ্ধতা দুই দিকই থাকে।"),
18:("মাওরিরা খাদ্য ছাড়াও কোন সমস্যা মোকাবেলায় উদ্ভিদ খেত?","প্যারাগ্রাফ B-তে আছে উদ্ভিদগুলো 'taken for the relief of pain as well'। relief of pain = ব্যথা উপশম, help deal with এর সমার্থক, তাই উত্তর pain।","deal with = relief of।"),
19:("জেমস নিলের কোনটি দেখায় যে কিছু ইউরোপীয় দেশীয় উদ্ভিদের ওষুধি গুণ বুঝেছিলেন?","প্যারাগ্রাফ B-তে আছে 'in his book published in 1891' জেমস নিল manuka ও koromiko কে মূল্যবান ভেষজ বলেছেন। তাই উত্তর book।","একটি শব্দ লাগবে, noun: book।"),
20:("১৯০৮ সালে কোন নতুন বিষয়ের কারণে ভেষজ ওষুধের ব্যবহার কঠিন হয়?","প্যারাগ্রাফ C-তে বলা আছে ১৯০৮ সালে সরকার একটি বিতর্কিত আইন (controversial law) পাস করে, যা ঐতিহ্যবাহী ভেষজ চর্চা সীমিত করে দেয়। তাই উত্তর law।","made more difficult = restricting।"),
21:("১৯৮০-র দশকে কয়েকটি প্রতিষ্ঠান ভেষজ বিষয়ে কী দিতে শুরু করে?","প্যারাগ্রাফ C-তে আছে ১৯৮০-র দশকে বেশ কয়েকটি polytechnic-এ ভেষজ চিকিৎসায় 'a course' সম্পন্ন করা সম্ভব হয়। offering = সুযোগ দেওয়া, তাই উত্তর course।",""),
22:("কিছু ভেষজ ওষুধ কোথা থেকে কেনা যাবে তার ওপর বিধিনিষেধ থাকা উচিত।","প্যারাগ্রাফ F-এ Rasmussen বলেছেন কিছু ভেষজের জন্য প্রেসক্রিপশন লাগা উচিত এবং St John's Wort সুপারমার্কেটে কেনা যাওয়া উচিত নয়। তাই উত্তর A (Phil Rasmussen)।","restrictions on where you can buy = prescription, not in supermarkets।"),
23:("কর্তৃপক্ষ যথাযথ কারণ ছাড়াই একটি প্রকল্পে সহায়তা বন্ধ করে দিয়েছিল।","প্যারাগ্রাফ A-তে সরকার arnica গবেষণার অর্থায়ন হঠাৎ বন্ধ করে দেয়। agronomist Malcolm Douglas এটিকে 'unjustified move' (অযৌক্তিক পদক্ষেপ) বলেছেন। তাই উত্তর B।","without a good reason = unjustified।"),
24:("ভেষজ শিল্প সেই পরিবেশে প্রভাব ফেলে যেখানে উদ্ভিদ পাওয়া যায়।","প্যারাগ্রাফ F-এ Isla Burgess বলেছেন বেশিরভাগ ওষুধি উদ্ভিদ বন থেকে সংগ্রহ করা হয়, তাই স্থানীয় বাস্তুতন্ত্রে (local ecosystem) প্রভাব পড়ে। তাই উত্তর D।","environment = ecosystem; effect = impact।"),
25:("বাণিজ্যিকভাবে ভেষজ চাষের জন্য নিউজিল্যান্ডের জনসম্পদ ও প্রাকৃতিক পরিবেশ আছে।","প্যারাগ্রাফ A-তে Phil Rasmussen বলেছেন নিউজিল্যান্ডে ভেষজ শিল্পের জন্য চমৎকার growing conditions (প্রাকৃতিক পরিবেশ) ও expertise (দক্ষ জনবল) আছে। তাই উত্তর A।","human resources = expertise; natural environment = growing conditions।"),
26:("খরচ সত্ত্বেও ভেষজ ওষুধের আন্তর্জাতিক সনদ থাকা অপরিহার্য।","প্যারাগ্রাফ E-তে Sandra Clair বলেছেন এই নিশ্চয়তা ব্যয়বহুল কিন্তু প্রয়োজনীয় (expensive but necessary), যদি বিশ্বে রপ্তানি করতে চান। তাই উত্তর C।","despite the cost = expensive but necessary।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
json.dump({"id":"pdf-herbal-medicines","title":"Herbal Medicines","passage":P,"questions":Q,"groups":G,"explain":ex},open('new_tests/herbal-medicines.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
