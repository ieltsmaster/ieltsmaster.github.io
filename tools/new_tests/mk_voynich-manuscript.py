import json,subprocess,re
pdf='new_pdfs/_new/Voynich Manuscript.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 27')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and not l.startswith('A recent exam') and l!='Voynich Manuscript']
secs=[]
for l in lines:
    if re.fullmatch(r'[A-G]',l) and ord(l)==ord(secs[-1][0])+1 if secs else l=='A':
        secs.append([l])
    else:secs[-1].append(l)
P=[s[0]+'. '+' '.join(s[1:]) for s in secs]
assert len(P)==7,len(P)
for p in P:
    assert not re.search(r'Questions|Choose|Complete the|TRUE|YES\b',p),p[:50]
O=[{"letter":x,"text":x} for x in ("TRUE","FALSE","NOT GIVEN")]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
R=["Gordon Rugg","Roger Bacon","William Newbold","William Friedman","Rob Churchill","Gabriel Landini","Ren Zandbergen","Girolamo Cardano"]
OR=[{"letter":l,"text":t} for l,t in zip("ABCDEFGH",R)]
def mf(n,t,a,ev):return {"number":n,"text":t,"options":OR,"type":"matching_features","answer":a,"ngNote":False,"evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
def mc(n,t,ops,a,ev):return {"number":n,"text":t,"options":[{"letter":L,"text":x} for L,x in zip("ABCD",ops)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
Q=[tf(27,"It is uncertain when the Voynich Manuscript was written.","TRUE","text of unknown age and authorship"),
tf(28,"Wilfrid Voynich donated the manuscript to the Beinecke Library.","NOT GIVEN","who bought the manuscript from a Jesuit college in Italy in 1912"),
tf(29,"Interest in the Voynich Manuscript extends beyond that of academics and professional codebreakers.","TRUE","the manuscript has attracted the attention of everyone from amateur dabblers to top codebreakers"),
tf(30,"The text of the Voynich Manuscript contains just under 70 symbols.","FALSE","it\u2019s possible to make out more than 70 distinct symbols among the 170,000-character text"),
mf(31,"The number of times that some words occur makes it unlikely that the manuscript is based on an authentic language.","D","some words and phrases appeared more often than expected in a standard language, casting doubt on claims that the manuscript concealed a real language"),
mf(32,"Unlike some other similar objects of fascination, people can gain direct access to the Voynich Manuscript.","A","Most other mysteries involve second-hand reports"),
mf(33,"The person who wrote the manuscript may not have been entirely sane.","E","hints at an author who had lost touch with reality"),
mf(34,"It is likely that the author of the manuscript is the same person as suggested by Wilfrid Voynich.","C","Voynich\u2019s view that Bacon was the writer appeared to win support from the work of William Newbold"),
co(35,"William Newbold believed that the author of the Voynich Manuscript had been able to look at cells through a 35. ----------","microscope","Bacon had access to microscopes centuries before they were supposedly first invented"),
co(36,"William Friedman concluded that the manuscript was written in an artificial language that was based on 36. ----------","concepts","whose words are devised from concepts rather than linguistics"),
co(37,"he believed that the 37. ---------- would continue to bring advances in codebreaking","computer","major insights would come from the device that had already transformed codebreaking: the computer"),
co(38,"Dr Gabriel Landini used a system known as 38. ----------","spectral analysis","detecting method called spectral analysis"),
co(39,"select symbols that appeared in a 39. ----------","table","a specially constructed grille is used to pick out symbols from a table"),
mc(40,"The writer\u2019s main aim in this passage is to",["Explain the meaning of the manuscript.","Determine the true identity of the manuscript\u2019s author.","Describe the numerous attempts to decode the manuscript.","Identify which research into the manuscript has had the most media coverage."],"C","the manuscript has attracted the attention of everyone from amateur dabblers to top codebreakers, all determined to succeed where countless others have failed")]
G=[{"start":27,"end":30,"title":"Questions 27\u201330","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":"Do the following statements agree with the information given in Reading Passage?\nIn boxes 27\u201330 on your answer sheet, write:\nTRUE if the statement agrees with the information\nFALSE if the statement contradicts the information\nNOT GIVEN if there is no information on this"},
{"start":31,"end":34,"title":"Questions 31\u201334","questionType":"matching_features","instructionSource":"source-pdf","instruction":"Look at the following statements (Questions 31\u201334) and the list of people below.\nMatch each statement with the correct person, A\u2013H.\nWrite the correct letter, A\u2013H, in boxes 31\u201334 on your answer sheet.","optionsTitle":"List of People","options":OR},
{"start":35,"end":39,"title":"Questions 35\u201339","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Choose NO MORE THAN TWO WORDS from the passage for each answer.\nWrite your answers in boxes 35\u201339 on your answer sheet.","summaryTitle":"Voynich Researchers","summaryTitleStyle":"center-bold","renderMode":"numbered_tokens",
"summaryText":"William Newbold believed that the author of the Voynich Manuscript had been able to look at cells through a {{35}}. Other researchers later demonstrated that there were flaws in his argument.\nWilliam Friedman concluded that the manuscript was written in an artificial language that was based on {{36}}. He couldn\u2019t find out the meaning of this language, but he believed that the {{37}} would continue to bring advances in codebreaking.\nDr Gabriel Landini used a system known as {{38}} in his research and claimed to have demonstrated the presence of genuine words.\nDr Gordon Rugg\u2019s system involved a grille that made it possible to quickly select symbols that appeared in a {{39}}. Rugg\u2019s conclusion was that the manuscript lacked genuine meaning."},
{"start":40,"end":40,"title":"Question 40","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D.\nWrite the correct letter in box 40 on your answer sheet."}]
E={
27:("Voynich Manuscript কখন লেখা হয়েছিল তা কি অনিশ্চিত?","অনুচ্ছেদ A-তে বলা হয়েছে পাণ্ডুলিপিটির বয়স ও লেখক অজানা (unknown age and authorship)। uncertain when = unknown age, তাই উত্তর TRUE।","uncertain, unknown, unclear জাতীয় শব্দ খুঁজুন।"),
28:("Wilfrid Voynich কি পাণ্ডুলিপিটি Beinecke Library-কে দান করেছিলেন?","অনুচ্ছেদ A-তে শুধু বলা আছে তিনি ১৯১২ সালে ইতালির একটি Jesuit college থেকে এটি কিনেছিলেন। তিনি লাইব্রেরিকে দান করেছিলেন কি না, সে তথ্য নেই, তাই উত্তর NOT GIVEN।","অনুমান করবেন না; তথ্য না থাকলে NOT GIVEN।"),
29:("আগ্রহ কি শুধু শিক্ষাবিদ ও পেশাদার কোডব্রেকারদের মধ্যে সীমাবদ্ধ নয়?","অনুচ্ছেদ B-তে আছে amateur dabblers থেকে top codebreakers পর্যন্ত সবাই এতে আগ্রহী। extends beyond = everyone from amateurs to..., তাই উত্তর TRUE।",""),
30:("পাণ্ডুলিপির লেখায় কি ৭০-এর সামান্য কম প্রতীক আছে?","অনুচ্ছেদ C-তে আছে ৭০টির বেশি (more than 70) আলাদা প্রতীক শনাক্ত করা সম্ভব। just under 70 এর বিপরীত, তাই উত্তর FALSE।","সংখ্যার শব্দ খেয়াল করুন: under, more than, at least।"),
31:("কিছু শব্দের ঘন ঘন ব্যবহার থেকে কে মনে করেছিলেন যে পাণ্ডুলিপিটি আসল ভাষার ওপর ভিত্তি করে নয়?","অনুচ্ছেদ C-তে Friedman লক্ষ করেন কিছু শব্দ ও বাক্যাংশ স্বাভাবিকের চেয়ে বেশি বার এসেছে, যা আসল ভাষা লুকানোর ধারণায় সন্দেহ তৈরি করে। তাই উত্তর D।",""),
32:("অন্যান্য রহস্যের মতো নয়, মানুষ নিজেই পাণ্ডুলিপিটি দেখতে পারে, এ কথা কে বলেছেন?","অনুচ্ছেদ B-তে Gordon Rugg বলেছেন অন্য রহস্যে দ্বিতীয় হাতের বিবরণ থাকে, কিন্তু এটি নিজে দেখা যায়। তাই উত্তর A।",""),
33:("পাণ্ডুলিপির লেখক সম্পূর্ণ সুস্থ না-ও থাকতে পারেন, এ কথা কে বলেছেন?","অনুচ্ছেদ G-তে Churchill বলেছেন অদ্ভুত চিত্র ও লেখা ইঙ্গিত দেয় লেখক বাস্তবতার সঙ্গে যোগ হারিয়েছিলেন। not entirely sane = lost touch with reality, তাই উত্তর E।",""),
34:("Voynich-এর প্রস্তাবিত লেখকই যে আসল লেখক, এই ধারণাকে কে সমর্থন করেছিলেন?","অনুচ্ছেদ C-তে Voynich মনে করতেন লেখক Bacon, আর Newbold-এর কাজ সেই ধারণাকে সমর্থন করেছিল বলে মনে হয়েছিল। তাই উত্তর C (Bacon নন)।","লেখকের নাম (Bacon) আর সমর্থনকারীর নাম (Newbold) গুলিয়ে ফেলবেন না।"),
35:("Newbold-এর মতে লেখক কীসের মাধ্যমে কোষ দেখেছিলেন?","অনুচ্ছেদ C-তে আছে Bacon-এর microscopes-এ প্রবেশাধিকার ছিল। প্রশ্নে a আছে, তাই একবচন microscope।","a-এর পরে একবচন বসবে।"),
36:("Friedman-এর মতে কৃত্রিম ভাষাটি কীসের ওপর ভিত্তি করে তৈরি?","অনুচ্ছেদ D-তে আছে এর শব্দগুলো concepts থেকে তৈরি, ভাষাতত্ত্ব থেকে নয়। based on = devised from, তাই উত্তর concepts।",""),
37:("Friedman কী কোডব্রেকিংয়ে অগ্রগতি আনবে বলে বিশ্বাস করতেন?","অনুচ্ছেদ D-তে আছে বড় অন্তর্দৃষ্টি আসবে যে যন্ত্র কোডব্রেকিং বদলে দিয়েছে তা থেকে, অর্থাৎ computer।",""),
38:("Landini কোন পদ্ধতি ব্যবহার করেছিলেন?","অনুচ্ছেদ E-তে আছে pattern-detecting method called spectral analysis। known as = called, তাই উত্তর spectral analysis।",""),
39:("Rugg-এর grille দিয়ে প্রতীক বাছাই করা হতো কোথা থেকে?","অনুচ্ছেদ G-তে আছে grille দিয়ে a table থেকে প্রতীক বেছে নেওয়া হয়। select = pick out, তাই উত্তর table।",""),
40:("লেখকের মূল উদ্দেশ্য কী?","পুরো প্যাসেজে পাণ্ডুলিপির রহস্য ভাঙার বিভিন্ন গবেষকের নানা প্রচেষ্টার বর্ণনা আছে। A ভুল (অর্থ উদ্ধার হয়নি), B ভুল (লেখক অজানা), D-এর কোনো উল্লেখ নেই। তাই উত্তর C।","")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-voynich-manuscript","title":"Voynich Manuscript","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/voynich-manuscript.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
