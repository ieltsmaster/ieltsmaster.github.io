import sys,json
sys.path.insert(0,'tools')
from listening_helpers import *
IMG=imgurl('/tmp/t13/img-000.png')
p1=title('Questions 1–10')+BADGE+INS('Complete the notes below.<br>Write <strong>NO MORE THAN TWO WORDS</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Horseback-trip</div>'+\
 line('• Length of trip: two days')+line('• Best month to go: September')+line('• Might see large numbers of %s'%blank(1))+line('• Type of accommodation: a %s'%blank(2))+\
 sub('Day one')+line('• Final destination: %s'%blank(3))+line('• Evening activity: chance to have a %s'%blank(4))+\
 sub('Day two')+line('• Explore the valley and have lunch by a %s'%blank(5))+line('• Afternoon trip to a %s'%blank(6))+\
 sub('Tips for the holiday')+line('• Unsuitable if you have %s problems'%blank(7))+line('• Rocky paths so take %s'%blank(8))+\
 sub('Booking details')+line('• Book online to get a %s'%blank(9))+line('• Inform your %s company about the type of holiday booked'%blank(10))+'</div>'
p2=title('Questions 11–14')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(11,'The supervisor starts her talk by explaining that employees have to',[('A','be aware of the importance of teamwork.'),('B','be flexible in terms of their availability.'),('C','be capable of lifting heavy loads.')])+\
 mcq(12,'The supervisor says that when the supermarket is very busy, employees must',[('A','decide for themselves what needs doing.'),('B','postpone their scheduled break.'),('C','report minor accidents quickly.')])+\
 mcq(13,'The supervisor explains that when employees have a positive attitude, it',[('A','helps everyone in the supermarket to relax.'),('B','encourages customers to spend more.'),('C','improves work effectiveness.')])+\
 mcq(14,'The supervisor says it is essential to stay calm when a customer',[('A','reports an employee to the manager.'),('B','delays other shoppers.'),('C','refuses to wait their turn.')])+\
 title('Questions 15–20',' style="margin-top:22px"')+INS('Label the map below.<br>Write the correct letter, <strong>A–J</strong>, next to Questions 15–20.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="Map of Hollies supermarket"></div>'%IMG+\
 ''.join(letterrow(q,l,'ABCDEFGHIJ') for q,l in [(15,'Staff entrance'),(16,'Manager\'s office'),(17,'Storage and unpacking'),(18,'Kitchen'),(19,'Cleaning equipment'),(20,'Staff relaxation area')])+'</div>'
OPTS=[('A','information is not freely accessible'),('B','too detailed for their purposes'),('C','contains a useful tool for users'),('D','convenient format'),('E','up-to-date information'),('F','difficult to navigate'),('G','some information is missing'),('H','useful historical information')]
p3=title('Questions 21–26')+BADGE+INS('What do the students say about each of the following websites?<br>Choose <strong>SIX</strong> answers from the box and write the correct letter, <strong>A–H</strong>, next to Questions 21–26.')+\
 matchblock('m1',[(21,'National Geographic'),(22,'United Nations'),(23,'Energy Information Administration'),(24,'British Petroleum'),(25,'Central Intelligence Agency'),(26,'World Bank')],OPTS)+\
 title('Questions 27–28',' style="margin-top:22px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('27-28',27,28,'Which <strong>TWO</strong> decisions do the students reach about the subject matter of their assignment?',[('A','They will keep the assessment criteria in mind.'),('B','They will limit the scale of their investigation.'),('C','They will select countries from all over the world.'),('D','They will collect data about two groups of countries.'),('E','They will find figures for wind and nuclear power.')])+\
 title('Questions 29–30',' style="margin-top:22px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('29-30',29,30,'Which <strong>TWO</strong> tasks will Charley be responsible for?',[('A','reviewing the final draft'),('B','collecting basic figures'),('C','producing the graphics'),('D','processing the raw data'),('E','drafting the written sections')])
p4=title('Questions 31–40')+BADGE+INS('Complete the sentences below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">History of Bags and Purses</div>'+\
 sub('BC')+line('• Oldest bag preserved in ancient Egypt')+\
 sub('14th and 16th Century')+line('• Purses emerged to carry %s'%blank(31))+\
 sub('16th and 17th Century')+line('• Priests used decorated purses to symbolize their %s'%blank(32))+line('• All bags and purses were attached to the %s'%blank(33))+line('• Women kept bags under their %s'%blank(34))+\
 sub('Medieval age')+line('• Purses were associated with %s'%blank(35))+line('• Under poor hygiene condition, bags were full of %s to avoid bad smell'%blank(36))+line('• Purses were used to package %s, such as money or perfume'%blank(37))+\
 sub('1930s–1960s')+line('• New materials such as plastic and %s were introduced'%blank(38))+line('• 1960s bags witnessed an age of %s'%blank(39))+\
 sub('1980s–1990s')+line('• It was very popular that bags used for %s to fit certain purposes of shoes'%blank(40))+'</div>'
ans={1:['birds'],2:['tent'],3:['mountains'],4:['swim'],5:['waterfall'],6:['cave'],7:['back'],8:['walking boots','boots'],9:['discount'],10:['insurance'],
11:['B'],12:['A'],13:['C'],14:['B'],15:['A'],16:['D'],17:['B'],18:['E'],19:['G'],20:['C'],
21:['C'],22:['A'],23:['G'],24:['B'],25:['E'],26:['H'],'27-28':['B','D'],'29-30':['B','E'],
31:['coins'],32:['status'],33:['belt'],34:['skirt'],35:['marriage'],36:['spices'],37:['gifts'],38:['zippers','zipper','zips'],39:['feminism'],40:['sports']}
ans={str(k):v for k,v in ans.items()}
evw={1:['birds','birds'],2:['tent','tent'],3:['mountains','mountains'],4:['swim','swim'],5:['waterfall','waterfall'],6:['cave','cave'],7:['back','back'],8:['boots','boots'],9:['discount','discount'],10:['insurance','insurance'],
31:['coins','coins'],32:['status','status'],33:['belt','belt'],34:['skirt','skirt'],35:['marriage','marriage'],36:['spices','spices'],37:['gifts','gifts'],38:['zip','zippers'],39:['feminis','feminism'],40:['sports','sports']}
cfg={'title':'October 2026 Test 13','panels':[p1,p2,p3,p4],'answers':ans,'groups':[['27-28',27,28],['29-30',29,30]],'maps':[15,16,17,18,19,20],'trstart':'Full Audio Transcript','evwords':{str(k):v for k,v in evw.items()}}
json.dump(cfg,open('/tmp/cfg13.json','w'),ensure_ascii=False)
