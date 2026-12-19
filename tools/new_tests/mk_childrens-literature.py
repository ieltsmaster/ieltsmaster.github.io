import json,subprocess,re
pdf="new_pdfs/_new/Children's literature.pdf"
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 1–3')[0]
lines=[]
for l in body.split('\n'):
    s=l.strip()
    if 'Dhaka English Lab' in s or s.startswith('IELTS Academic Reading') or s=='Children’s literature studies today':continue
    lines.append(s)
paras=[];cur=[]
for s in lines:
    if not s:
        if cur:paras.append(' '.join(cur));cur=[]
    else:cur.append(s)
if cur:paras.append(' '.join(cur))
P=[re.sub(r'\s+',' ',p).strip() for p in paras]
out=[]
for p in P:
    if out and p[0].islower():out[-1]+=' '+p
    else:out.append(p)
P=out
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the')),p[:60]
P2=[]
for p in P:
    if ' Firstly, ' in p:
        a,b=p.split(' Firstly, ',1);P2+=[a,'Firstly, '+b]
    else:P2.append(p)
P=P2
assert len(P)==10,len(P)
YN=[{"letter":x,"text":x} for x in ["YES","NO","NOT GIVEN"]]
def mc(n,t,opts,a,ev):return {"number":n,"text":t,"options":[{"letter":l,"text":x} for l,x in zip("ABCD",opts)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
def yn(n,t,a,ev):return {"number":n,"text":t,"options":YN,"type":"yesno","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
END={"A":"accepting that literature exists in a variety of forms today","B":"verbalising the words in their heads","C":"discovering the reading techniques used by others","D":"the style of written stories changing over time","E":"the lack of some specific abilities","F":"a deeper knowledge of the intricacies of reading","G":"children teaching adults to play computer games","H":"creating a variety of images in their minds."}
EO=[{"letter":k,"text":v} for k,v in END.items()]
def me(n,t,a,ev):return {"number":n,"text":t,"options":EO,"type":"matching_endings","answer":a,"ngNote":False,"evidence":ev}
Q=[mc(1,"Which of the following best summarises the writer’s argument in the second paragraph?",["Children are portrayed as adults see them.","Children are unable to write their own stories.","Adults fail to stimulate children’s imaginations.","Adult literature is too difficult for children."],"A","Adults write for children, and thus adult perceptions of what children are and of what they could and should be become woven into the literature."),
mc(2,"In the third paragraph, what does the writer say is the main interest of some people who study children’s literature?",["the quality of the writing","the imaginative content of stories","the instructive nature of children’s books","the way children are written about in stories"],"C","are less interested in literary values than in the kinds of lessons it can teach"),
mc(3,"The main point of the writer’s argument in the fifth paragraph is to",["demonstrate that academics consider computer games to be a logical extension of children’s literature.","explore the impact of computers on the boundaries of children’s literature.","illustrate that literature and computer games have from different origins.","prove that children are using computers more than they are reading literature."],"B","texts in an ever-increasing range of new media compete with print media for the attention of the child reader, and create definitional issues for scholars"),
yn(4,"Children tend to make a clear distinction between print literature and electronic media.","NO","children themselves undoubtedly perceive their print literature as part of a broader continuum"),
yn(5,"The study of children’s literature at higher education institutions is restricted to one subject area.","NO","at least three disciplinary frameworks (English, education, and librarianship) fragment the focus of scholarly study of children’s literature"),
yn(6,"Exploring children’s perceptions of reading will assist parents to choose suitable books for children.","NOT GIVEN",""),
yn(7,"Adults may appreciate the appeal of illustrated stories better, if they have more information on how children read.","YES","when children’s responses to literature are accessed and interpreted, they frequently lead to an understanding of how picture books appeal to children"),
yn(8,"Children should be asked what features they would like digital games to include.","NOT GIVEN",""),
me(9,"Young people’s accounts of how they read lead to","F","enable a more sophisticated description of many of the complex processes involved in reading"),
me(10,"The risk of solipsism is reduced by","C","Asking other readers how they read, however, reduces that risk."),
me(11,"Strong visualisers judge books on the basis that they are","H","I may judge books by their capacity to evoke a vivid visual response"),
me(12,"Children’s insights are important in","A","Children’s insights are even more important when it comes to understanding the significance of print literature as one aspect of literary culture."),
me(13,"When adults read a book more easily than they play a digital game it simply suggests","E","This does not indicate that a book is better, but that a particular set of skills is absent"),
mc(14,"What was the writer’s main purpose in writing this article?",["to evaluate how the process of reading fits into children’s literature studies","to discuss the impact of the increasing commercial influence on children’s literature studies","to review the challenges in the field of children’s literature studies and suggest how to proceed","to provide arguments in favor of including computerized forms of children’s literature studies"],"C","One route through this maze is to ask the child readers for help.")]
YNI="Do the following statements agree with the views of the writer in Reading Passage?\nIn boxes 4–8 on your answer sheet, write\nYES if the statement agrees with the views of the writer\nNO if the statement contradicts the views of the writer\nNOT GIVEN if it is impossible to say what the writer thinks about this"
G=[{"start":1,"end":3,"title":"Questions 1–3","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter A, B, C or D.\nWrite the correct answer in boxes 1–3 on your answer sheet."},
{"start":4,"end":8,"title":"Questions 4–8","questionType":"yes_no_not_given","instructionSource":"source-pdf","instruction":YNI},
{"start":9,"end":13,"title":"Questions 9–13","questionType":"matching_sentence_endings","instructionSource":"source-pdf","instruction":"Complete each sentence with the correct ending, A–H, below.\nWrite the correct letter, A–H, in boxes 9–13 on your answer sheet."},
{"start":14,"end":14,"title":"Question 14","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter A, B, C or D.\nWrite the correct letter in box 14 on your answer sheet."}]
E={
"1":("দ্বিতীয় প্যারাগ্রাফে লেখকের যুক্তির সারাংশ কোনটি?","লেখক বলেছেন শিশুসাহিত্য সাধারণত শিশুরা নিজে লেখে না, প্রাপ্তবয়স্করা লেখে। ফলে শিশুরা কী এবং কেমন হওয়া উচিত, সে বিষয়ে বড়দের ধারণা সাহিত্যে মিশে যায়। অর্থাৎ শিশুদের বড়দের দৃষ্টিতে দেখানো হয়, তাই উত্তর A।","B ভুল: শিশুরা লিখতে অক্ষম—এমন কথা নেই, শুধু সাধারণত লেখে না বলা হয়েছে।"),
"2":("তৃতীয় প্যারাগ্রাফে লেখক বলেছেন কিছু গবেষকের মূল আগ্রহ কী?","প্যাসেজে আছে তাঁরা সাহিত্যের মানের চেয়ে বইটি কী ধরনের শিক্ষা (lessons) দিতে পারে তাতে বেশি আগ্রহী। শিক্ষামূলক বা instructive বৈশিষ্ট্যই তাঁদের মূল আগ্রহ, তাই উত্তর C।","lessons it can teach = instructive nature।"),
"3":("পঞ্চম প্যারাগ্রাফের মূল বক্তব্য কী?","এই প্যারাগ্রাফে বলা হয়েছে নতুন মিডিয়া (কম্পিউটার গেম, ইন্টারনেট) ছাপা সাহিত্যের সঙ্গে শিশুদের মনোযোগের জন্য প্রতিযোগিতা করছে এবং ‘সাহিত্য’ বলতে কী বোঝায়, তার সীমা নিয়ে প্রশ্ন তুলছে। অর্থাৎ কম্পিউটারের প্রভাবে সাহিত্যের সীমানা নিয়ে আলোচনা, তাই উত্তর B।","definitional issues ও limits মানে সীমানা/সংজ্ঞার প্রশ্ন।"),
"4":("শিশুরা ছাপা সাহিত্য ও ইলেকট্রনিক মিডিয়ার মধ্যে স্পষ্ট পার্থক্য করে।","লেখক বলেছেন শিশুরা নিজেরাই ছাপা সাহিত্যকে একটি বিস্তৃত ধারাবাহিকতার (broader continuum) অংশ হিসেবে দেখে। অর্থাৎ তারা আলাদা করে না, তাই উত্তর NO।","clear distinction বনাম broader continuum—বিপরীত।"),
"5":("উচ্চশিক্ষা প্রতিষ্ঠানে শিশুসাহিত্য পড়া মাত্র একটি বিষয়ের মধ্যে সীমাবদ্ধ।","প্যাসেজে বলা আছে অন্তত তিনটি বিষয়ভিত্তিক কাঠামো (English, education, librarianship) এই পড়াশোনাকে ভাগ করে দেয়। তাই এটি একটি বিষয়ে সীমাবদ্ধ নয়, উত্তর NO।","three বনাম one—সরাসরি বিরোধ।"),
"6":("শিশুদের পড়ার ধারণা জানলে অভিভাবকরা শিশুদের জন্য উপযুক্ত বই বাছাই করতে পারবেন।","প্যাসেজে শিক্ষা উন্নত করা এবং picture book কেন শিশুদের আকর্ষণ করে তা বোঝার কথা আছে। কিন্তু অভিভাবকদের বই বাছাইয়ে সাহায্যের কথা কোথাও নেই, তাই NOT GIVEN।","parents-এর বই বাছাইয়ের তথ্য প্যাসেজে খুঁজে পাওয়া যায় না।"),
"7":("শিশুরা কীভাবে পড়ে সে সম্পর্কে বেশি জানলে বড়রা illustrated গল্পের আকর্ষণ ভালো বুঝতে পারেন।","লেখক লুইসের কথা উদ্ধৃত করে বলেছেন শিশুদের প্রতিক্রিয়া জানা ও ব্যাখ্যা করা গেলে picture book কীভাবে শিশুদের আকর্ষণ করে তা বোঝা যায়। এটি বিবৃতির সঙ্গে মেলে, তাই YES।","picture books = illustrated stories।"),
"8":("ডিজিটাল গেমে কী কী বৈশিষ্ট্য থাকা উচিত তা শিশুদের জিজ্ঞেস করা উচিত।","শেষ প্যারাগ্রাফে বলা হয়েছে খেলোয়াড়ের কাছে গেমটি কেন আকর্ষণীয় তা জিজ্ঞেস করা উচিত। কিন্তু গেমে কী বৈশিষ্ট্য চায় তা জিজ্ঞেসের কথা নেই, তাই NOT GIVEN।","‘কেন আকর্ষণীয়’ এবং ‘কী ফিচার চায়’ আলাদা বিষয়।"),
"9":("তরুণদের নিজেদের পড়ার বিবরণ কীসের দিকে নিয়ে যায়?","প্যাসেজে আছে তরুণদের বিবরণ পড়ার সঙ্গে জড়িত অনেক জটিল প্রক্রিয়ার আরও উন্নত বর্ণনা দিতে সাহায্য করে। অর্থাৎ পড়ার জটিলতা সম্পর্কে গভীরতর জ্ঞান, উত্তর F।","sophisticated description of complex processes = deeper knowledge of intricacies।"),
"10":("solipsism-এর ঝুঁকি কীভাবে কমে?","লেখক বলেছেন, অন্য পাঠকদের কীভাবে পড়ে জিজ্ঞেস করলে এই ঝুঁকি কমে। অর্থাৎ অন্যদের পড়ার কৌশল জানা, তাই উত্তর C।","Asking other readers how they read = discovering reading techniques used by others।"),
"11":("যারা মনে ছবি দেখে পড়েন, তাঁরা বই বিচার করেন এই ভিত্তিতে যে বইগুলো—","প্যাসেজে আছে strong visualizer বইকে তার স্পষ্ট দৃশ্যগত প্রতিক্রিয়া (vivid visual response) তৈরির ক্ষমতা দিয়ে বিচার করেন। অর্থাৎ মনে নানা ছবি তৈরি করা, উত্তর H।","mental pictures = images in their minds।"),
"12":("শিশুদের অন্তর্দৃষ্টি কীসে গুরুত্বপূর্ণ?","প্যাসেজে আছে ছাপা সাহিত্য সাহিত্যিক সংস্কৃতির একটি অংশ মাত্র—এটি বোঝার ক্ষেত্রে শিশুদের অন্তর্দৃষ্টি আরও গুরুত্বপূর্ণ। অর্থাৎ সাহিত্য আজ নানা রূপে আছে তা মেনে নেওয়া, উত্তর A।","one aspect of literary culture = সাহিত্য নানা রূপে বিদ্যমান।"),
"13":("বড়রা যখন ডিজিটাল গেমের চেয়ে বই সহজে পড়তে পারেন, তা শুধু কী নির্দেশ করে?","লেখক বলেছেন এর মানে বই ভালো তা নয়, বরং একটি বিশেষ দক্ষতার সেট অনুপস্থিত (absent)। অর্থাৎ নির্দিষ্ট কিছু সক্ষমতার অভাব, উত্তর E।","skills is absent = the lack of some specific abilities।"),
"14":("এই লেখাটি লেখার লেখকের মূল উদ্দেশ্য কী?","লেখক শুরুতে শিশুসাহিত্য গবেষণার নানা জটিলতা (প্রাপ্তবয়স্কদের প্রভাব, শিক্ষা, বাণিজ্য, নতুন মিডিয়া, বিভিন্ন বিষয়) তুলে ধরেছেন। পরে ‘one route through this maze’ বলে শিশুদের মতামত জানার পথ দেখিয়েছেন। তাই উদ্দেশ্য সমস্যাগুলো পর্যালোচনা করা ও এগোনোর পথ বলা, উত্তর C।","শুরুতে challenges, শেষে way forward—এই কাঠামো দেখে উদ্দেশ্য ধরুন।")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-childrens-literature","title":"Children's Literature","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/childrens-literature.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
for p in P:print(p[:70],'...',p[-40:])
