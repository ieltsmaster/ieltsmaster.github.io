import json,subprocess,re,glob
D='/mnt/user-data/attachments/fd6987ed-6892-55df-a952-1c26e0a11368/'
pdf=glob.glob(D+'*Fishbourne*.pdf')[0]
out=subprocess.run(['python3','pdf_passage.py',pdf],capture_output=True,text=True,cwd='.').stdout
import pdfplumber
# re-run passage extraction directly for full text
exec(open('pdf_passage.py').read().split("print(title)")[0].replace("sys.argv[1]","pdf"))
P=[re.sub(r'(\w)- (\w)',lambda m:m.group(0) if m.group(1).isupper() else m.group(1)+'-'+m.group(2),x) for x in paras]
TF="Do the following statements agree with the information given in Reading Passage 1?\nIn boxes 1–6 on your answer sheet, write\nTRUE if the statement agrees with the information\nFALSE if the statement contradicts the information\nNOT GIVEN if there is no information on this"
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[tf(1,"Fishbourne Palace was the first structure to be built on its site.","FALSE","on the site of Roman army grain stores which had been established after the invasion"),
tf(2,"Fishbourne Palace was renovated more than once.","TRUE","There were extensive alterations in the 2nd and 3rd centuries AD"),
tf(3,"Fishbourne Palace was large in comparison with Roman palaces in Italy.","FALSE","approximately equivalent to some of the great Roman palaces of Italy"),
tf(4,"Research is continuing in the area close to Fishbourne Palace.","TRUE","ongoing archaeological excavation on the site of nearby, possibly military, buildings"),
tf(5,"Researchers agree on the identity of the person for whom Fishbourne Palace was constructed.","FALSE","there are a number of theories"),
tf(6,"Fishbourne Palace was burnt down by local people.","NOT GIVEN",""),
co(7,"7. The first buildings on the site contained food for the 7. ----------","Roman army","Roman army grain stores"),
co(8,"8. The palace building surrounded 8. ----------","gardens","The rectangular palace was built around formal gardens"),
co(9,"9. In the 2nd and 3rd centuries, colour was added to the 9. ---------- of the palace.","floors","original black and white mosaic floors being overlaid with more sophisticated coloured ones"),
co(10,"10. The first part of the palace to be found was part of a 10. ----------","wall","workmen had accidentally uncovered a wall while they were laying a water main"),
co(11,"11. Sallustius Lucullus: he may have lived there until approximately 11. ---------- AD.","93","Lucullus was executed by the Emperor Domitian in or shortly after 93 AD"),
co(12,"12. Catuarus: his 12. ---------- was found there.","gold ring","the recent discovery of a gold ring belonging to him"),
co(13,"13. A 13. ---------- has been built on the site to help protect it.","modern museum","A modern museum has been built by the Sussex Archaeological Society")]
G=[{"start":1,"end":6,"title":"Questions 1–6","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":TF},
{"start":7,"end":13,"title":"Questions 7–13","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the notes below.\nChoose NO MORE THAN TWO WORDS AND/OR A NUMBER from the passage for each answer.\nWrite your answers in boxes 7–13 on your answer sheet.","summaryTitle":"Fishbourne Palace","summaryTitleStyle":"center-bold",
"summaryText":"Construction\n• The first buildings on the site contained food for the {{7}}.\n• The palace building surrounded {{8}}.\n• In the 2nd and 3rd centuries, colour was added to the {{9}} of the palace.\nDiscovery\nThe first part of the palace to be found was part of a {{10}}.\nPossible inhabitants\n• Cogidubnus — he is named in several writings.\n• Sallustius Lucullus — he may have lived there until approximately {{11}} AD.\n• Verica — a British king.\n• Catuarus — his {{12}} was found there.\nPresent Day\nA {{13}} has been built on the site to help protect it.","renderMode":"numbered_tokens"}]
E={
"1":("ফিশবোর্ন প্রাসাদটি ওই স্থানে নির্মিত প্রথম স্থাপনা ছিল।","প্যাসেজের প্রথম প্যারাগ্রাফে বলা আছে, প্রাসাদ তৈরির আগে ওই জায়গায় রোমান সেনাবাহিনীর শস্যভাণ্ডার ছিল। আবার ৪ নম্বর প্যারাগ্রাফে ৪৩ খ্রিষ্টাব্দে প্রথমে কয়েকটি ভবন তৈরির কথা আছে। তাই প্রাসাদটি প্রথম স্থাপনা নয়, উত্তর FALSE।",""),
"2":("ফিশবোর্ন প্রাসাদটি একাধিকবার সংস্কার করা হয়েছিল।","প্যাসেজে দ্বিতীয় ও তৃতীয় শতাব্দীতে ব্যাপক পরিবর্তনের কথা আছে। এছাড়া দ্বিতীয় শতাব্দীর শুরুতে নতুন করে পরিকল্পনা এবং তৃতীয় শতাব্দীর শেষে আরও কাজ শুরু হয়। একাধিকবার পরিবর্তনের তথ্য থাকায় উত্তর TRUE।","alterations, re-planned ও redevelopment শব্দগুলো ‘সংস্কার/পরিবর্তন’ বোঝায়।"),
"3":("ইতালির রোমান প্রাসাদগুলোর তুলনায় ফিশবোর্ন প্রাসাদটি আকারে বড় ছিল।","প্যাসেজে বলা হয়েছে প্রাসাদটি ইতালির কিছু বিশাল রোমান প্রাসাদের ‘প্রায় সমান’ (approximately equivalent) ছিল। অন্যগুলোর চেয়ে বড় বলা হয়নি, তাই উত্তর FALSE।","approximately equivalent মানে ‘প্রায় সমান’, ‘বড়’ নয়।"),
"4":("ফিশবোর্ন প্রাসাদের কাছাকাছি এলাকায় গবেষণা এখনও চলমান রয়েছে।","প্যাসেজে আছে, স্বেচ্ছাসেবক ও পেশাদার প্রত্নতত্ত্ববিদদের একটি দল কাছাকাছি সম্ভাব্য সামরিক ভবনের জায়গায় চলমান খননকাজে যুক্ত। এটাই প্রশ্নের তথ্যের সঙ্গে মেলে, তাই TRUE।","research is continuing = ongoing archaeological excavation।"),
"5":("ফিশবোর্ন প্রাসাদটি কার জন্য নির্মিত হয়েছিল, সে বিষয়ে গবেষকেরা একমত।","প্যাসেজে বলা হয়েছে প্রাসাদের মালিক সম্পর্কে অনেক তত্ত্ব আছে (Cogidubnus, Lucullus, Verica, Catuarus)। অর্থাৎ গবেষকদের মধ্যে একমত নেই, তাই উত্তর FALSE।","a number of theories থাকলে ‘সবাই একমত’ দাবি ভুল।"),
"6":("স্থানীয় লোকজন ফিশবোর্ন প্রাসাদটিতে আগুন লাগিয়ে দিয়েছিল।","প্যাসেজে আনুমানিক ২৭০ খ্রিষ্টাব্দে প্রাসাদে আগুন লাগার কথা আছে, কিন্তু কারা আগুন লাগিয়েছিল তা বলা হয়নি। স্থানীয় লোকজনের কথা কোথাও নেই, তাই NOT GIVEN।","ঘটনা ঘটেছে এক কথা, কে ঘটিয়েছে আলাদা তথ্য।"),
"7":("ওই স্থানে প্রথম ভবনগুলোতে _____ এর জন্য খাদ্যশস্য রাখা হতো।","প্যাসেজে আছে প্রাসাদটি এমন জায়গায় তৈরি যেখানে আগে ‘Roman army grain stores’ ছিল। grain stores মানে শস্যের গুদাম, তাই food = grain এবং উত্তর Roman army।","প্যাসেজের word-for-word মিল নেই; food = grain stores।"),
"8":("প্রাসাদ ভবনটি _____ কে ঘিরে নির্মিত হয়েছিল।","প্যাসেজে আছে ‘The rectangular palace was built around formal gardens’। surrounded = built around, তাই উত্তর gardens।",""),
"9":("দ্বিতীয় ও তৃতীয় শতাব্দীতে প্রাসাদের _____ এ রং যুক্ত করা হয়েছিল।","প্যাসেজে বলা হয়েছে সাদা-কালো মোজাইক floors এর ওপর আরও উন্নত রঙিন (coloured) মোজাইক বসানো হয়েছিল। তাই উত্তর floors।","প্যাসেজের ‘coloured ones’ মানে আগের ‘mosaic floors’।"),
"10":("প্রাসাদের প্রথম যে অংশটি আবিষ্কৃত হয়েছিল, সেটি একটি _____ এর অংশ ছিল।","প্যাসেজে আছে পানির পাইপ বসানোর সময় শ্রমিকেরা দুর্ঘটনাক্রমে একটি wall (দেয়াল) বের করে ফেলেন, এরপরই খনন শুরু হয়। তাই উত্তর wall।","to be found = uncovered।"),
"11":("Sallustius Lucullus সম্ভবত আনুমানিক _____ খ্রিষ্টাব্দ পর্যন্ত সেখানে বসবাস করেছিলেন।","প্যাসেজে আছে সম্রাট Domitian ৯৩ খ্রিষ্টাব্দে বা তার কিছু পরে Lucullus কে মৃত্যুদণ্ড দেন। তাই সে প্রায় ৯৩ সাল পর্যন্ত ছিল ধরা হয়, উত্তর 93।","‘AD’ আগে থেকেই দেওয়া আছে, তাই শুধু সংখ্যা 93 লিখুন।"),
"12":("Catuarus এর _____ সেখানে পাওয়া গিয়েছিল।","প্যাসেজে আছে Catuarus এর মালিকানাধীন একটি সোনার আংটি (gold ring) সম্প্রতি পাওয়া গেছে। belonging to him = তার নিজের জিনিস, তাই উত্তর gold ring।",""),
"13":("স্থানটির নিদর্শন সংরক্ষণে সহায়তার জন্য সেখানে একটি _____ নির্মাণ করা হয়েছে।","প্যাসেজের শেষ প্যারাগ্রাফে আছে, Sussex Archaeological Society একটি ‘modern museum’ বানিয়েছে যেখানে প্রাসাদের দৃশ্যমান অবশিষ্টাংশ রয়েছে। তাই উত্তর modern museum।","দুই শব্দের মধ্যে উত্তর: modern museum।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-fishbourne-roman-palace","title":"Fishbourne Roman Palace","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/fishbourne-roman-palace.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
