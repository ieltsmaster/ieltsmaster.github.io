import json,subprocess,re
pdf='new_pdfs/_new/Shadow Puppet Theatre.pdf'
txt=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
s=txt.index('In many cultures today')
e=txt.index('Questions 1–5',s)
body=txt[s:e]
lines=[l for l in body.split('\n') if 'Dhaka English Lab' not in l]
body='\n'.join(lines).replace('vows.\nThe plays','vows.\n\nThe plays')
P=[]
for blk in re.split(r'\n\s*\n',body):
    t=''
    for l in blk.split('\n'):
        l=l.strip()
        if not l:continue
        t+=l if t.endswith('-') else (' ' if t else '')+l
    if t:P.append(t)
assert len(P)==7,len(P)
for p in P:
    assert not any(k in p for k in ('Questions','Choose','Complete the')),p
TITLE="Shadow Puppet Theatre in Southeast Asia"
TF="Do the following statements agree with the information given in Reading Passage 1?\nIn boxes 1–5 on your answer sheet, write\nTRUE if the statement agrees with the information\nFALSE if the statement contradicts the information\nNOT GIVEN if there is no information on this"
O=[{"letter":x,"text":x} for x in ["TRUE","FALSE","NOT GIVEN"]]
def tf(n,t,a,ev):return {"number":n,"text":t,"options":O,"type":"tfng","answer":a,"ngNote":a=="NOT GIVEN","evidence":ev}
def co(n,t,a,ev):return {"number":n,"text":t,"options":[],"type":"completion","answer":a,"ngNote":False,"evidence":ev}
Q=[tf(1,"In Southeast Asia, shadow-puppet theatre attracts a wide audience.","TRUE","people of all ages and from all walks of life watch"),
tf(2,"Audiences can learn something about the character of each shadow puppet from its relative position on the screen.","TRUE","puppets are arranged with the honourable characters on the right of the screen, and more negative characters on the left"),
tf(3,"There are certain customs about the correct storage of Thai shadow puppets between performances.","TRUE","When placed in a travelling case, Thai puppets are traditionally organised with the animals and scenery on the bottom, and the sacred and royal figures on the top"),
tf(4,"Weddings are an area of growing success for shadow-puppet theatre.","NOT GIVEN",""),
tf(5,"Puppet performers follow a fixed storyline during their shows.","FALSE","and often improvise during shows, inventing extra material as they go along"),
co(6,"6. Create the puppet's basic 6. ---------- before cutting it out.","shape","The shape of the puppet is first drawn onto the skin and then cut out"),
co(7,"7. Make a series of 7. ---------- to add detail.","holes","Holes are punched all over the puppet"),
co(8,"8. Add 8. ---------- to the puppet.","rods","the puppets are fitted with the rods the puppeteers use to move them"),
co(9,"9. Technical changes: 9. ---------- is widely used as a source of light in puppet theatre.","electricity","Electricity is now widely used to illuminate the screens"),
co(10,"10. Regional popularity: Notable decline in audiences in 10. ----------.","Malaysia","in Malaysia public performances have declined dramatically since the 1930s"),
co(11,"11. Costumes: Clear influence of the 11. ---------- of the time.","fashion","Others obviously reflect the fashion of the era"),
co(12,"12. Commercial use: Shadow-puppet imagery is used in 12. ---------- in Thailand.","advertising","are used in advertising campaigns"),
co(13,"13. New media: Puppet theatre can now be watched 13. ----------.","online","performances are now broadcast online")]
G=[{"start":1,"end":5,"title":"Questions 1–5","questionType":"true_false_not_given","instructionSource":"source-pdf","instruction":TF},
{"start":6,"end":8,"title":"Questions 6–8","questionType":"flow_chart_completion","instructionSource":"source-pdf","instruction":"Complete the flow chart below.\nChoose ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 6–8 on your answer sheet.","summaryTitle":"Making Shadow Puppets","summaryTitleStyle":"center-bold",
"summaryText":"1. Prepare the chosen type of animal skin for use.\n↓\n2. Create the puppet's basic {{6}} before cutting it out.\n↓\n3. Make a series of {{7}} to add detail.\n↓\n4. Paint the shadow puppet.\n↓\n5. Add {{8}} to the puppet."},
{"start":9,"end":13,"title":"Questions 9–13","questionType":"note_completion","instructionSource":"source-pdf","instruction":"Complete the notes below.\nChoose ONE WORD ONLY from the passage for each answer.\nWrite your answers in boxes 9–13 on your answer sheet.","summaryTitle":"20th-Century Developments in Shadow-Puppet Theatre","summaryTitleStyle":"center-bold",
"summaryText":"• Technical changes: {{9}} is widely used as a source of light in puppet theatre.\n• Regional popularity: Notable decline in audiences in {{10}}.\n• Costumes: Clear influence of the {{11}} of the time.\n• Commercial use: Shadow-puppet imagery is used in {{12}} in Thailand.\n• New media: Puppet theatre can now be watched {{13}}."}]
E={
"1":("দক্ষিণ-পূর্ব এশিয়ায় ছায়া-পুতুলের নাটক বিস্তৃত দর্শকগোষ্ঠীকে আকর্ষণ করে।","প্রথম প্যারাগ্রাফে বলা আছে, ‘people of all ages and from all walks of life watch’। মানে সব বয়সের ও সব পেশার মানুষ এই নাটক দেখে। তাই দর্শকগোষ্ঠী বিস্তৃত, উত্তর TRUE।","wide audience মানে নানা ধরনের দর্শক।"),
"2":("পর্দায় আপেক্ষিক অবস্থান দেখে দর্শকেরা প্রতিটি পুতুলের চরিত্র সম্পর্কে কিছু জানতে পারে।","তৃতীয় প্যারাগ্রাফে আছে, সম্মানিত চরিত্র পর্দার ডানে, নেতিবাচক চরিত্র বামে থাকে; আর মহৎ চরিত্র পর্দার কাছে, সাধারণ চরিত্র দূরে থাকে। তাই অবস্থান দেখে চরিত্র বোঝা যায়। উত্তর TRUE।","relative position মানে অন্যদের তুলনায় অবস্থান।"),
"3":("থাই ছায়া-পুতুল পরিবেশনার মাঝে সংরক্ষণের ক্ষেত্রে কিছু নির্দিষ্ট রীতি আছে।","তৃতীয় প্যারাগ্রাফে বলা আছে, ভ্রমণের বাক্সে থাই পুতুল ঐতিহ্যগতভাবে সাজানো হয়: নিচে পশু ও দৃশ্যপট, উপরে পবিত্র ও রাজকীয় চরিত্র। এটাই একটি রীতি। উত্তর TRUE।","customs মানে প্রচলিত রীতি।"),
"4":("বিয়ের অনুষ্ঠান ছায়া-পুতুল নাটকের জন্য ক্রমবর্ধমান সাফল্যের ক্ষেত্র।","প্যাসেজে বলা আছে বিয়ের মতো জীবনের বড় পরিবর্তনের সময় মানুষ এই নাটকের আয়োজন করে। কিন্তু এতে সাফল্য বাড়ছে কি না, সে তথ্য নেই। তাই NOT GIVEN।","আয়োজন হয় আর সাফল্য বাড়ছে, এক কথা নয়।"),
"5":("পুতুল শিল্পীরা পরিবেশনার সময় একটি নির্দিষ্ট কাহিনি অনুসরণ করেন।","চতুর্থ প্যারাগ্রাফে আছে, শিল্পীরা লিখিত স্ক্রিপ্ট ব্যবহার করেন না, বরং ‘improvise’ করেন এবং নতুন বিষয় যোগ করেন। তাই কাহিনি স্থির নয়। উত্তর FALSE।","fixed মানে স্থির, অপরিবর্তিত।"),
"6":("কাটার আগে পুতুলের মৌলিক _____ তৈরি করা হয়।","দ্বিতীয় প্যারাগ্রাফে আছে ‘The shape of the puppet is first drawn onto the skin and then cut out’। কাটার আগে চামড়ায় আঁকা হয় পুতুলের shape (আকৃতি)। উত্তর shape।",""),
"7":("বিস্তারিত রূপ দিতে একসারি _____ করা হয়।","দ্বিতীয় প্যারাগ্রাফে আছে ‘Holes are punched all over the puppet’ পোশাকের গড়ন ফোটাতে। series of এর পরে বহুবচন দরকার, তাই holes।","a series of এর পরে বহুবচন শব্দ বসে।"),
"8":("পুতুলের সঙ্গে _____ যুক্ত করা হয়।","দ্বিতীয় প্যারাগ্রাফে আছে ‘the puppets are fitted with the rods’, যা দিয়ে শিল্পীরা পুতুল নাড়ান। fitted with = add করা। উত্তর rods।",""),
"9":("প্রযুক্তিগত পরিবর্তন: পুতুল নাটকে আলোর উৎস হিসেবে ব্যাপকভাবে _____ ব্যবহৃত হয়।","চতুর্থ প্যারাগ্রাফে আছে ‘Electricity is now widely used to illuminate the screens’। মোমবাতি ও তেলের বাতির জায়গায় বিদ্যুৎ এসেছে। উত্তর electricity।",""),
"10":("আঞ্চলিক জনপ্রিয়তা: _____ এ দর্শক উল্লেখযোগ্যভাবে কমেছে।","চতুর্থ প্যারাগ্রাফে আছে ‘in Malaysia public performances have declined dramatically since the 1930s’। declined = কমেছে। উত্তর Malaysia।",""),
"11":("পোশাক: সেই সময়ের _____ এর স্পষ্ট প্রভাব।","পঞ্চম প্যারাগ্রাফে আছে কিছু পুতুল ‘reflect the fashion of the era’, যেমন ১৯৭০-এর ফ্লেয়ার্ড ট্রাউজার ও হাইহিল জুতা পরা পুতুল। of the time = of the era। উত্তর fashion।",""),
"12":("বাণিজ্যিক ব্যবহার: থাইল্যান্ডে ছায়া-পুতুলের ছবি _____ এ ব্যবহৃত হয়।","শেষ দিকের প্যারাগ্রাফে আছে থাইল্যান্ডের বিখ্যাত clown puppet ‘used in advertising campaigns’। উত্তর advertising।",""),
"13":("নতুন মাধ্যম: এখন পুতুল নাটক _____ দেখা যায়।","শেষ প্যারাগ্রাফে আছে ‘performances are now broadcast online’। broadcast = সম্প্রচার, watched = দেখা। উত্তর online।","")}
ex={k:{"ans":[q for q in Q if str(q['number'])==k][0]['answer'],"question":v[0],"explanation":v[1],**({"tip":v[2]} if v[2] else {})} for k,v in E.items()}
S={"id":"pdf-shadow-puppet-theatre","title":TITLE,"passage":P,"questions":Q,"groups":G,"explain":ex}
json.dump(S,open('new_tests/shadow-puppet-theatre.json','w'),ensure_ascii=False,indent=1)
print(len(P),len(Q))
