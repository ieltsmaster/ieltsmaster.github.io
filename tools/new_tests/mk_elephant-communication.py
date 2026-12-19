import json,subprocess,re
pdf='new_pdfs/Elephant Communication.pdf'
txt=subprocess.run(['pdftotext','-layout','-f','1','-l','3',pdf,'-'],capture_output=True,text=True).stdout
body=txt.split('IELTS Reading Question Set')[0].split('Elephant Communication',1)[1]
lines=[l.strip() for l in body.split('\n')]
lines=[l for l in lines if l and 'Dhaka English Lab' not in l]
full=' '.join(lines).replace('Edc Even','Even')
full=re.sub(r'\s+',' ',full)
starts=["O'Connell-Rodwell, a postdoctoral","As might be expected","Other aspects of elephant","It remains unclear","It has been well-known","Scientists have confirmed","We now know","Last year, an experiment"]
idx=[full.index(s) for s in starts]+[len(full)]
P=[full[idx[i]:idx[i+1]].strip() for i in range(len(starts))]
P=[re.sub(r'(\w)- (\w)',lambda m:m.group(1)+'-'+m.group(2),x) for x in P]
def co(n,t,a,ev,acc=None):
    q={"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
    if acc:q["acceptedAnswers"]=acc
    return q
def mc(n,t,o,a,ev):return {"number":n,"text":t,"options":[{"letter":l,"text":x} for l,x in zip("ABCD",o)],"type":"mcq","answer":a,"ngNote":False,"evidence":ev}
Q=[co(28,"28. __________ bones in inner ear","hammer","The hammer bone in an elephant's inner ear is proportionally huge for a mammal"),
co(29,"an extremely large 29. __________","body","their massive bodies, which enable them to give out low-frequency sounds"),
co(30,"toe and fatty 30. __________","pads","the elephant's toe bones are set on a fatty pad"),
co(31,"big sized brain skull with many 31. __________","sinus cavities","The front of the skull is riddled with sinus cavities"),
co(32,"elephants are 'listening' with their 32. __________","trunks and feet","'listening' with their trunks and feet instead of their ears"),
co(33,"two kinds of nerve endings that respond to vibrations with both 33. __________ frequency and slightly higher frequencies","infrasonic","one detects infrasonic vibration"),
co(34,"O'Connell-Rodwell's work is at the combination of geophysics, neurophysiology and 34. __________","ecology","interface of geophysics, neurophysiology and ecology"),
co(35,"a large land animal would send and receive 35. __________ too","seismic signals","a giant land animal is also sending and receiving seismic signals"),
co(36,"other communicative approaches besides 36. __________","auditory communication","perhaps auditory communication is not the only thing that is going on"),
co(37,"when elephant herds are finding a 37. __________","mate","It is already difficult for an elephant to find a mate in such a vast wild land"),
co(38,"elephants could detect warning calls through the 38. __________","ground","elephants could indeed sense warning signals through the ground"),
mc(39,"According to the passage, it is determined that an elephant needs to communicate over long distances for its survival",["when a threatening predator appears.","when young elephants meet humans.","when older members of the herd want to flee from the group.","when a male elephant is in estrus."],"A","Breeding herds also adopt low-frequency sounds to send alerts regarding predators."),
mc(40,"What is the author's attitude toward the experiment by using three different recordings in the last paragraph?",["The outcome is definitely out of the original expectation.","The data cannot be very clearly obtained.","The result can be somewhat undecided or inaccurate.","The result can be unfamiliar to the public."],"A","I didn't expect the results to be that clear-cut.")]
G=[{"start":28,"end":31,"image":"img/elephant-diagram.jpg","title":"Questions 28–31","questionType":"diagram_label_completion","instructionSource":"source-pdf","instruction":"Label the diagram below.\nChoose NO MORE THAN TWO WORDS from the passage for each answer."},
{"start":32,"end":38,"title":"Questions 32–38","questionType":"summary_completion","instructionSource":"source-pdf","instruction":"Complete the summary below.\nChoose NO MORE THAN THREE WORDS from the passage for each answer.","summaryTitle":"How Elephants Sense Sound Vibrations","summaryTitleStyle":"center-bold",
"summaryText":"How the elephants sense these sound vibrations is still unknown, but O'Connell-Rodwell, a postdoctoral researcher at Stanford University, proposes that elephants are 'listening' with their {{32}} by two kinds of nerve endings that respond to vibrations with both {{33}} frequency and slightly higher frequencies. O'Connell-Rodwell's work is at the combination of geophysics, neurophysiology and {{34}}.\nIt was known that seismic communication existed extensively within small animals, but O'Connell-Rodwell was the first person to indicate that a large land animal would send and receive {{35}} too. Also, she noticed the freezing behaviour by putting a male planthopper on a stem and playing back a female call, which might prove the existence of other communicative approaches besides {{36}}.\nScientists have determined that an elephant's ability to communicate over long distances is essential, especially, when elephant herds are finding a {{37}}, or are warning of predators. Finally, the results of our 2002 study showed us that elephants could detect warning calls through the {{38}}.","renderMode":"numbered_tokens"},
{"start":39,"end":40,"title":"Questions 39–40","questionType":"multiple_choice","instructionSource":"source-pdf","instruction":"Choose the correct letter, A, B, C or D."}]
E={
28:("হাতির অন্তর্কর্ণের _____ হাড়।","প্যারাগ্রাফ ২-এ বলা আছে, হাতির অন্তর্কর্ণের hammer bone অন্য স্তন্যপায়ী প্রাণীর তুলনায় আনুপাতিকভাবে অনেক বড়। ডায়াগ্রামে inner ear-এর হাড়ের নাম চাওয়া হয়েছে, তাই উত্তর hammer।","ডায়াগ্রামে শরীরের অংশের নাম থাকলে প্যাসেজে সেই অংশের শব্দ স্ক্যান করুন।"),
29:("একটি অত্যন্ত বড় _____।","প্যারাগ্রাফ ৩-এ বলা আছে, হাতির বিশাল শরীর (massive bodies) জেট বিমানের মতো শক্তিশালী নিম্ন কম্পাঙ্কের শব্দ তৈরি করতে পারে। তাই ‘an extremely large body’, উত্তর body।",""),
30:("পায়ের আঙুলের হাড় ও চর্বিযুক্ত _____।","প্যারাগ্রাফ ৩-এ আছে, হাতির toe bones একটি fatty pad-এর ওপর বসানো। ডায়াগ্রামে একাধিক জিনিস বোঝানো হয়েছে বলে বহুবচন pads লিখতে হবে।","ডায়াগ্রামের বাক্যের গঠন দেখে বহুবচন বা একবচন ঠিক করুন।"),
31:("বড় মস্তিষ্কসহ খুলির সামনের অংশে অনেক _____।","প্যারাগ্রাফ ৩-এর শেষে আছে, খুলির সামনের অংশ sinus cavities দিয়ে ভরা (riddled with), যা মাটির কম্পনের জন্য অনুরণন কক্ষের মতো কাজ করতে পারে। তাই উত্তর sinus cavities।","many = riddled with, অর্থাৎ অনেকগুলো।"),
32:("হাতিরা তাদের _____ দিয়ে ‘শোনে’।","প্যারাগ্রাফ ৪-এ O'Connell-Rodwell বলেন হাতিরা কান দিয়ে নয়, বরং trunks and feet (শুঁড় ও পা) দিয়ে ‘শোনে’। উত্তর তিন শব্দের মধ্যে trunks and feet।",""),
33:("দুই ধরনের স্নায়ুপ্রান্ত _____ কম্পাঙ্ক ও কিছুটা বেশি কম্পাঙ্কের কম্পনে সাড়া দেয়।","প্যারাগ্রাফ ৪-এ আছে, একটি স্নায়ুপ্রান্ত infrasonic vibration শনাক্ত করে এবং অন্যটি বেশি কম্পাঙ্কের কম্পনে সাড়া দেয়। তাই উত্তর infrasonic।","frequency শব্দটি দেখে প্যাসেজে infrasonic বা low-frequency খুঁজুন।"),
34:("তাঁর কাজ ভূপদার্থবিজ্ঞান, স্নায়ুবিজ্ঞানীয় শারীরবৃত্ত এবং _____ এর সংযোগস্থলে।","প্যারাগ্রাফ ৪-এ তিনি বলেন তাঁর কাজ geophysics, neurophysiology এবং ecology-র interface-এ। তালিকার তৃতীয় বিষয় ecology।","তালিকার প্রথম দুটি দেওয়া থাকলে প্যাসেজে একই তালিকার শেষটি খুঁজুন।"),
35:("ছোট প্রাণীদের পাশাপাশি বড় স্থলচর প্রাণীও _____ পাঠাতে ও গ্রহণ করতে পারে।","প্যারাগ্রাফ ৫-এ আছে ছোট প্রাণীরা seismic communication ব্যবহার করে, কিন্তু O'Connell-Rodwell প্রথম বলেন যে বিশাল স্থলচর প্রাণীও seismic signals পাঠায় ও গ্রহণ করে। উত্তর seismic signals।","sending and receiving = send and receive।"),
36:("_____ ছাড়াও যোগাযোগের অন্য উপায় থাকতে পারে।","প্যারাগ্রাফ ৫-এ planthopper-এর আচরণ দেখে তিনি ভাবেন, শুধু auditory communication (শ্রবণনির্ভর যোগাযোগ) একমাত্র বিষয় নয়। তাই ‘besides’ = ‘not the only thing’, উত্তর auditory communication।","besides মানে ‘ছাড়াও’, প্যাসেজে ‘not the only’ ধরনের শব্দ খুঁজুন।"),
37:("হাতির পাল যখন একটি _____ খুঁজছে।","প্যারাগ্রাফ ৬-এ আছে, এত বিশাল বনভূমিতে হাতির জন্য mate (সঙ্গী) খুঁজে পাওয়াই কঠিন, তাই দীর্ঘ দূরত্বে যোগাযোগ জরুরি। উত্তর mate।",""),
38:("২০০২ সালের গবেষণায় দেখা গেছে হাতিরা _____ এর মধ্য দিয়ে সতর্কবার্তা শনাক্ত করতে পারে।","প্যারাগ্রাফ ৭-এ আছে ২০০২ সালের গবেষণায় প্রমাণ হয় হাতিরা ground (মাটি) দিয়ে পাঠানো সতর্কসংকেত অনুভব করতে পারে। উত্তর ground।","সাল দেওয়া থাকলে প্যাসেজে সেই সাল স্ক্যান করুন।"),
39:("প্যাসেজ অনুযায়ী টিকে থাকার জন্য হাতির কখন দীর্ঘ দূরত্বে যোগাযোগ করা দরকার?","প্যারাগ্রাফ ৬-এ বলা আছে প্রজননক্ষম পাল শিকারি প্রাণী সম্পর্কে সতর্কবার্তা পাঠাতে নিম্ন কম্পাঙ্কের শব্দ ব্যবহার করে। তাই A সঠিক। B ভুল, কারণ মানুষের সঙ্গে বাচ্চা হাতির দেখা হওয়ার কথা নেই। C ভুল, কারণ বড় হাতিরা একসঙ্গে জড়ো হয়ে সুরক্ষা তৈরি করে, শুধু পালিয়ে যায় না। D ভুল, কারণ estrus-এর কথা বলা হয়নি।","predator = threatening predator, এটাই মূল সংকেত।"),
40:("শেষ প্যারাগ্রাফে তিন ধরনের রেকর্ডিং ব্যবহার করা পরীক্ষা সম্পর্কে লেখকের মনোভাব কী?","শেষ প্যারাগ্রাফে গবেষক বলেন, অপরিচিত কেনিয়ার ডাক শুনেও হাতিরা জড়ো হয় ও গর্জন করে, এবং ‘I didn't expect the results to be that clear-cut’। অর্থাৎ ফল তাঁর প্রত্যাশার বাইরে ছিল, তাই A। B, C ও D-তে বর্ণিত অস্পষ্টতা বা অনিশ্চয়তার কথা প্যাসেজে নেই।","didn't expect শব্দগুলো প্রত্যাশার বাইরে ফল বোঝায়।")}
ex={str(k):{"ans":[q for q in Q if q['number']==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-elephant-communication","title":"Elephant Communication","passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/elephant-communication.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q)); [print(i,p[:50],'|',p[-40:]) for i,p in enumerate(P)]
