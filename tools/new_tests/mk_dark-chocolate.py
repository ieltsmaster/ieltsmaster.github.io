import json,subprocess,re
pdf='new_pdfs/_new/Dark Chocolate.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Glossary')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith("Dark Chocolate's Health")]
secs=[];cur=None
for l in lines:
    m=re.fullmatch(r'Paragraph ([A-G])',l)
    if m:cur=[m.group(1)];secs.append(cur)
    else:cur.append(l)
P=[s[0]+'. '+' '.join(s[1:]) for s in secs]
assert len(P)==7
for p in P:
    assert not any(k in p for k in ['Questions','Choose','Complete the'])
LET=list("ABCDEFG")
def mi(n,t,a,ev):return {"number":n,"text":t,"options":[{"letter":x,"text":x} for x in LET],"type":"matching_information","answer":a,"ngNote":False,"evidence":ev}
PEO=[{"letter":"A","text":"John Finley"},{"letter":"B","text":"Telmo Pereira"},{"letter":"C","text":"Grace Farhat"}]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":PEO,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[mi(14,"A reference to the different kinds of cocoa used to produce chocolate.","F","The researchers sent three types of cocoa down the lab-rigged digestive path: lightly processed, moderately processed and Dutch-processed."),
mi(15,"An explanation regarding chemicals produced from digesting cocoa which reduce inflammation.","B","They fermented these compounds, called flavonols, into smaller anti-inflammatory chemicals that could be absorbed into the bloodstream."),
mi(16,"A reference to people whose health may not be improved by eating chocolate.","E","you cannot expect benefits from chocolate"),
mi(17,"An example of an unconventional use of cocoa.","G","now I put cocoa on my oatmeal"),
mi(18,"A reference to the differences in people's digestive processes.","C","The composition of bacteria will vary in different individuals"),
mf(19,"Health benefits may be gained by consuming extra fibre together with cocoa.","A","combining cocoa with additional sources of dietary fiber might boost the effect even more"),
mf(20,"Healthcare expenses could be reduced by eating dark chocolate.","C","it could have a role to play in reducing medical costs as well"),
mf(21,"Chocolate cannot be used to replace drugs.","B","chocolate is not a substitute for prescribed medications"),
mf(22,"It is unclear exactly how much cocoa is good for health.","B","no one knows the ideal amount"),
co(23,"23. Even for young and healthy people, eating dark chocolate regularly and in moderation provides ----------.","benefits","regular, moderate consumption of dark chocolate offers benefits even for the young and healthy"),
co(24,"24. Dark chocolate is preferred as it is not as sweet and has fewer ----------.","fats","relatively lower added sugar and fats than milk chocolate"),
co(25,"25. Due to the way they are produced, certain brands of chocolate have only a limited amount of ---------- in the cocoa.","antioxidants","are low in antioxidants due to the methods of manufacturing"),
co(26,"26. During the digestion process, microbes break down ---------- that has been undigested.","fiber","the microbes broke down the undigested fiber in the cocoa")]
G=[{"start":14,"end":18,"title":"Questions 14–18","questionType":"matching_information","instructionSource":"source-pdf","instruction":"The text has seven paragraphs, A–G.\nWhich paragraph contains the following information?"},
{"start":19,"end":22,"title":"Questions 19–22","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Choose the correct person, A–C, for each statement.\nYou may choose any person more than once.\n\nList of People\nA. John Finley\nB. Telmo Pereira\nC. Grace Farhat","options":PEO},
{"start":23,"end":26,"title":"Questions 23–26","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the sentences.\nWrite ONE WORD ONLY from the text for each answer.","renderMode":"numbered_tokens","summaryText":"Even for young and healthy people, eating dark chocolate regularly and in moderation provides {{23}}.\nDark chocolate is preferred as it is not as sweet and has fewer {{24}}.\nDue to the way they are produced, certain brands of chocolate have only a limited amount of {{25}} in the cocoa.\nDuring the digestion process, microbes break down {{26}} that has been undigested."}]
E={
"14":("চকলেট তৈরিতে ব্যবহৃত বিভিন্ন ধরনের কোকোর উল্লেখ।","Paragraph F-এ বলা হয়েছে গবেষকেরা তিন ধরনের কোকো ব্যবহার করেছেন: lightly processed, moderately processed ও Dutch-processed। different kinds = three types, তাই উত্তর F।","different kinds = three types"),
"15":("কোকো হজম হলে যে রাসায়নিক পদার্থ তৈরি হয় এবং প্রদাহ কমায়, তার ব্যাখ্যা।","Paragraph B-তে আছে, অন্ত্রের জীবাণু flavonols-কে ছোট anti-inflammatory chemicals-এ রূপান্তর করে, যা রক্তে শোষিত হয়। reduce inflammation = anti-inflammatory, তাই উত্তর B।","anti-inflammatory মানে প্রদাহ কমানো"),
"16":("যাদের স্বাস্থ্য চকলেট খেয়ে উন্নত নাও হতে পারে তাদের উল্লেখ।","Paragraph E-তে Pereira বলেছেন, যাদের রক্তনালির কার্যক্ষমতা গুরুতর ক্ষতিগ্রস্ত তারা চকলেট থেকে উপকার আশা করতে পারে না, আর যারা আগে থেকেই খুব সুস্থ তারাও তেমন লাভ পাবে না। তাই উত্তর E।","may not be improved = cannot expect benefits"),
"17":("কোকোর অপ্রচলিত ব্যবহারের একটি উদাহরণ।","Paragraph G-তে Finley বলেছেন তিনি এখন তার oatmeal-এ কোকো ছিটিয়ে খান, যা তার স্ত্রীর কাছে অদ্ভুত মনে হয়। এটি non-traditional ব্যবহার, তাই উত্তর G।","unconventional = non-traditional"),
"18":("মানুষের হজম প্রক্রিয়ার পার্থক্যের উল্লেখ।","Paragraph C-তে Farhat বলেছেন, বিভিন্ন মানুষের অন্ত্রে ব্যাকটেরিয়ার গঠন আলাদা হয়, তাই সবার একই fermentation হবে কিনা নিশ্চিত নয়। তাই উত্তর C।","vary in different individuals = পার্থক্য"),
"19":("কোকোর সঙ্গে বাড়তি আঁশ (fibre) খেলে স্বাস্থ্য উপকার পাওয়া যেতে পারে।","Paragraph G-তে Finley বলেছেন কোকোর সঙ্গে additional sources of dietary fiber মেলালে প্রভাব আরও বাড়তে পারে। তাই উত্তর A (John Finley)।","extra fibre = additional dietary fiber"),
"20":("ডার্ক চকলেট খেলে স্বাস্থ্যসেবার খরচ কমতে পারে।","Paragraph D-র শেষে Farhat বলেছেন, মাঝারি পরিমাণে ডার্ক চকলেট হৃদরোগের ঝুঁকি কমালে তা medical costs কমাতেও ভূমিকা রাখতে পারে। তাই উত্তর C (Grace Farhat)।","healthcare expenses = medical costs"),
"21":("চকলেট ওষুধের বিকল্প হিসেবে ব্যবহার করা যায় না।","Paragraph E-তে Pereira বলেছেন, চকলেট prescribed medications-এর substitute নয়। replace = substitute, তাই উত্তর B (Telmo Pereira)।","replace = substitute"),
"22":("স্বাস্থ্যের জন্য ঠিক কতটা কোকো ভালো তা অস্পষ্ট।","Paragraph F-এ Pereira স্বীকার করেছেন, কোকোর আদর্শ পরিমাণ কত, তা কেউ জানে না। unclear = no one knows, তাই উত্তর B (Telmo Pereira)।","unclear = no one knows"),
"23":("তরুণ ও সুস্থ মানুষের জন্যও নিয়মিত ও পরিমিত ডার্ক চকলেট খাওয়া _____ দেয়।","Paragraph D-তে আছে, নিয়মিত ও পরিমিত ডার্ক চকলেট খাওয়া তরুণ ও সুস্থদেরও benefits দেয়। provides = offers, তাই উত্তর benefits।",""),
"24":("ডার্ক চকলেট বেশি পছন্দ করা হয় কারণ এতে মিষ্টি কম এবং কম _____ থাকে।","Paragraph F-এ বলা হয়েছে ডার্ক চকলেটে milk chocolate-এর চেয়ে added sugar ও fats কম থাকে। তাই উত্তর fats।",""),
"25":("উৎপাদন পদ্ধতির কারণে কিছু ব্র্যান্ডের কোকোয় _____ কম থাকে।","Paragraph F-এর শেষে Farhat বলেছেন, উৎপাদন পদ্ধতির কারণে কিছু ডার্ক চকলেট ব্র্যান্ডে antioxidants কম থাকে। তাই উত্তর antioxidants।",""),
"26":("হজমের সময় জীবাণু কোকোর অপরিপাকিত _____ ভেঙে ফেলে।","Paragraph G-তে আছে, জীবাণুগুলো কোকোর undigested fiber ভেঙে ফেলে। প্যাসেজে বানান fiber, তাই উত্তর fiber।","প্যাসেজের বানান fiber লিখুন।")}
A={q['number']:q['answer'] for q in Q}
ex={k:{"ans":A[int(k)],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-dark-chocolate","title":"Dark Chocolate","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/dark-chocolate.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
