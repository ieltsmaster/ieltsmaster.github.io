import json,subprocess,re
pdf='new_pdfs/_new/Traditional Maori Fishing Hooks.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('Questions 1–8')[0]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l and l!='Traditional Māori Fishing Hooks']
secs=[];cur=None
for l in lines:
    if re.match(r'^Paragraph \d+$',l):
        cur=[];secs.append(cur)
    else:cur.append(l)
P=[' '.join(s).replace('EuropeAns','Europeans') for s in secs]
assert len(P)==7,len(P)
for p in P:
    assert not re.search(r'Questions|Choose|Complete the|TRUE|YES\b',p),p[:50]
TF="Do the following statements agree with the information given in the passage?\nWrite\nTRUE if the statement agrees with the information.\nFALSE if the statement contradicts the information.\nNOT GIVEN if there is no information on this."
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[tf(1,"People have mistaken opinions about fishing hooks' functions.","TRUE","their true purpose was misunderstood by researchers and collectors alike"),
tf(2,"Fishing is more difficult in New Zealand than in the Pacific Islands.","NOT GIVEN",""),
tf(3,"Māori people used new materials to make fishing hooks immediately after arriving in New Zealand.","FALSE","They quickly adapted by using familiar materials such as bones and stones to make their fishing hooks"),
tf(4,"Māori fishing hooks were limited in shape because of the limitations of the materials used to make them.","TRUE","their form was somewhat limited. This was because the materials they had access to could not be forged or bent like metal"),
tf(5,"Māori fishing lines and nets were weaker than those used by Europeans.","FALSE","proved just as strong—if not stronger—than those used by Europeans"),
tf(6,"Europeans received fishing hooks as gifts from local Māori people.","NOT GIVEN",""),
tf(7,"According to William Anderson, Māori people had already developed advanced methods of crop cultivation.","TRUE","the Maori had already developed advanced methods of intensive farming"),
tf(8,"Māori fishing hooks functioned in the same way as European fishing hooks.","FALSE","Maori fishing hooks functioned quite differently from those used by Europeans"),
co(9,"9. Some valuable hooks made from ivory or greenstone were sold as 9. ----------","jewelry","crafting hooks that were later taken into luxury markets and sold as jewelry"),
co(10,"10. The difficulty of manipulating materials such as 10. ---------- and other metals contributed to the decline in traditional hook production.","nails","the production of traditional Maori hooks declined due to the nails and other metallic materials required, which were difficult to manipulate"),
co(11,"11. Some 11. ---------- became interested in original Māori fishing hooks again.","collectors","collectors began to seek out original Maori fishing hooks once again"),
co(12,"12. Many hooks available on the market today are 12. ---------- and can usually be identified by their inconsistent designs and materials.","fake","many of the hooks appearing on the market today are fake, though they can usually be identified by their inconsistent design and materials"),
co(13,"13. Traditional Māori hook designs can still be found on 13. ---------- in New Zealand today.","boats","many hooks found on boats in New Zealand today still bear a striking resemblance to the ancient forms")]
G=[{"start":1,"end":8,"title":"Questions 1–8","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":TF},
{"start":9,"end":13,"title":"Questions 9–13","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the notes below.\nChoose ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 9–13 on your answer sheet.","summaryTitle":"How Hooks Changed After Europeans Arrived","summaryTitleStyle":"center-bold","renderMode":"numbered_tokens",
"summaryText":"After the 1700s\n• Māori craftsmen began using new materials introduced by Europeans, such as metals.\n• They did not abandon their traditional designs.\n• Some valuable hooks made from ivory or greenstone were sold as {{9}}.\nAfter the 1800s\n• Mass-produced European hooks became cheaper and increasingly popular.\n• The difficulty of manipulating materials such as {{10}} and other metals contributed to the decline in traditional hook production.\nAfter the early 1900s\n• Some {{11}} became interested in original Māori fishing hooks again.\n• Many hooks available on the market today are {{12}} and can usually be identified by their inconsistent designs and materials.\nConclusion\n• Traditional Māori hook designs can still be found on {{13}} in New Zealand today."}]
E={
1:("মাছ ধরার বড়শির কাজ সম্পর্কে মানুষের ভুল ধারণা আছে।","অনুচ্ছেদ ১-এ বলা হয়েছে গবেষক ও সংগ্রাহকেরা দীর্ঘদিন বড়শিগুলোর আসল উদ্দেশ্য ভুল বুঝেছিলেন এবং ভেবেছিলেন এগুলো শুধু সাজসজ্জা বা ধর্মীয় আচারের জন্য। mistaken opinions = misunderstood, তাই উত্তর TRUE।","mistaken opinions ও misunderstood সমার্থক।"),
2:("প্রশান্ত মহাসাগরীয় দ্বীপপুঞ্জের চেয়ে নিউজিল্যান্ডে মাছ ধরা বেশি কঠিন।","অনুচ্ছেদ ২-এ শুধু বলা আছে নিউজিল্যান্ডে মাওরিরা প্রাকৃতিক সম্পদে সমৃদ্ধ পরিবেশ পেয়েছিল। দুই জায়গায় মাছ ধরার কাঠিন্যের তুলনা নেই, তাই NOT GIVEN।","দুই জায়গার নাম একসঙ্গে থাকলেই তুলনা আছে ধরে নেওয়া যাবে না।"),
3:("নিউজিল্যান্ডে পৌঁছানোর সঙ্গে সঙ্গেই মাওরিরা বড়শি বানাতে নতুন উপকরণ ব্যবহার করেছিল।","অনুচ্ছেদ ২-এ আছে তারা পরিচিত উপকরণ (হাড় ও পাথর) দিয়ে বড়শি বানাত। নতুন উপকরণ (ধাতু) ব্যবহার শুরু হয় ইউরোপীয়দের আগমনের পর (অনুচ্ছেদ ৫)। তাই উত্তর FALSE।","familiar materials আর new materials-এর পার্থক্য লক্ষ করুন।"),
4:("বড়শি বানানোর উপকরণের সীমাবদ্ধতার কারণে মাওরি বড়শির আকৃতি সীমিত ছিল।","অনুচ্ছেদ ২-এ বলা হয়েছে উপকরণ ধাতুর মতো গলিয়ে বা বাঁকিয়ে আকার দেওয়া যেত না, ফলে আকৃতির বৈচিত্র্য সীমিত ছিল। তাই উত্তর TRUE।","This was because = because of।"),
5:("মাওরিদের মাছ ধরার সুতা ও জাল ইউরোপীয়দের তুলনায় দুর্বল ছিল।","অনুচ্ছেদ ২-এ বলা হয়েছে ফ্ল্যাক্স ও ক্যাবেজ গাছ থেকে তৈরি সুতা ও জাল ইউরোপীয়দের মতোই শক্ত, এমনকি আরও শক্ত ছিল। প্রশ্নের বক্তব্য উল্টো, তাই FALSE।","just as strong—if not stronger মানে weaker নয়।"),
6:("ইউরোপীয়রা স্থানীয় মাওরিদের কাছ থেকে উপহার হিসেবে বড়শি পেয়েছিল।","অনুচ্ছেদ ৩-এ আছে ইউরোপীয়রা স্থানীয় মাছ ধরার সরঞ্জামের সন্ধান পায় (came across)। উপহার পাওয়ার কোনো তথ্য নেই, তাই NOT GIVEN।","came across মানে হঠাৎ পাওয়া বা দেখা, উপহার পাওয়া নয়।"),
7:("উইলিয়াম অ্যান্ডারসনের মতে মাওরিরা ইতিমধ্যে ফসল চাষের উন্নত পদ্ধতি গড়ে তুলেছিল।","অনুচ্ছেদ ৩-এ বলা আছে ১৭৭৭ সালে অ্যান্ডারসন লক্ষ করেন মাওরিরা ইতিমধ্যে ‘advanced methods of intensive farming’ গড়ে তুলেছিল। crop cultivation = farming, তাই TRUE।","crop cultivation = farming।"),
8:("মাওরি বড়শি ইউরোপীয় বড়শির মতো একইভাবে কাজ করত।","অনুচ্ছেদ ৪-এ স্পষ্ট বলা হয়েছে মাওরি বড়শি ইউরোপীয়দের বড়শি থেকে ‘quite differently’ কাজ করত। তাই উত্তর FALSE।","same way বনাম differently সরাসরি বিপরীত।"),
9:("হাতির দাঁত বা গ্রিনস্টোনের তৈরি কিছু মূল্যবান বড়শি _____ হিসেবে বিক্রি হতো।","অনুচ্ছেদ ৫-এ আছে এই বড়শি বিলাসবহুল বাজারে গিয়ে ‘sold as jewelry’ (গহনা হিসেবে) বিক্রি হতো। তাই উত্তর jewelry।","ONE WORD ONLY, তাই শুধু jewelry।"),
10:("_____ এবং অন্যান্য ধাতুর মতো উপকরণ নাড়াচাড়া করার অসুবিধা ঐতিহ্যবাহী বড়শি উৎপাদন কমিয়ে দিয়েছিল।","অনুচ্ছেদ ৬-এ আছে প্রয়োজনীয় nails ও অন্যান্য ধাতব উপকরণ বিশেষ যন্ত্র ছাড়া আকার দেওয়া কঠিন ছিল, তাই উৎপাদন কমে যায়। manipulate = আকার দেওয়া। উত্তর nails।",""),
11:("কিছু _____ আবার আসল মাওরি বড়শিতে আগ্রহী হয়ে ওঠে।","অনুচ্ছেদ ৬-এ বলা আছে বিশ শতকের শুরুতে collectors আবার আসল মাওরি বড়শি খুঁজতে শুরু করে। became interested = began to seek out। উত্তর collectors।",""),
12:("বাজারে পাওয়া অনেক বড়শি _____ এবং অসংগত নকশা ও উপকরণ দেখে সাধারণত চেনা যায়।","অনুচ্ছেদ ৬-এ আছে বাজারের অনেক বড়শিই ‘fake’ (নকল), যা অসংগত নকশা ও উপকরণ দেখে চেনা যায়। তাই উত্তর fake।",""),
13:("নিউজিল্যান্ডে আজও ঐতিহ্যবাহী মাওরি বড়শির নকশা _____ এর ওপর দেখা যায়।","অনুচ্ছেদ ৭-এর শেষে বলা হয়েছে আজ নিউজিল্যান্ডের boats-এ পাওয়া অনেক বড়শি শত শত বছর আগের প্রাচীন আকৃতির সঙ্গে অদ্ভুত মিল রাখে। তাই উত্তর boats।","found on-এর পর noun খুঁজুন।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-maori-fishing-hooks","title":"Traditional Māori Fishing Hooks","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/maori-fishing-hooks.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
