import sys,json
sys.path.insert(0,'tools')
from listening_helpers import *
IMG=imgurl('/tmp/t12/gym.jpg')
p1=title('Questions 1–10')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Holiday Job</div>'+\
 line('Location: %s Island'%blank(1))+line('Start date: %s'%blank(2))+sub('Available jobs')+sub('Vacancy 1: Calypso Bistro')+line('• Working as a %s'%blank(3))+line('• No experience needed')+\
 sub('Vacancy 2: Guest Liaison')+line('• Must be able to %s'%blank(4))+sub('Vacancy 3: Activities staff')+line('• Help with games and water sports')+line('• Need experience with %s'%blank(5))+\
 sub('Vacancy 4: In reception')+line('• As a porter')+line('• Must be able to %s'%blank(6))+sub('Benefits')+line('For all jobs:')+line('• There is free %s'%blank(7))+line('• %s are provided'%blank(8))+\
 sub('Interview')+line('• To be held on %s at 2 pm'%blank(9))+line('• Bring a CV and a %s'%blank(10))+'</div>'
p2=title('Questions 11–12')+BADGE+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('11-12',11,12,'Which <strong>TWO</strong> parts of the gym are closed for part of the day?',[('A','The cafe'),('B','The weights room'),('C','The reception desk'),('D','The childcare centre'),('E','The shop')])+\
 title('Questions 13–14',' style="margin-top:22px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('13-14',13,14,'Which <strong>TWO</strong> facilities have recently been updated?',[('A','The change rooms'),('B','The sauna'),('C','The treadmills'),('D','The car park'),('E','The yoga studio')])+\
 title('Questions 15–20',' style="margin-top:22px"')+INS('Label the map below.<br>Write the correct letter, <strong>A–J</strong>, next to Questions 15–20.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="Plan of the gym"></div>'%IMG+\
 ''.join(letterrow(q,l,'ABCDEFGHIJ') for q,l in [(15,"Personal trainers' office"),(16,'Pool'),(17,'Stretch area'),(18,"Men's changing room"),(19,'Weights room'),(20,'Café')])+'</div>'
OPTS=[('A','export routes'),('B','future'),('C','talk'),('D','homework'),('E','worksheet'),('F','history'),('G','producers'),('H','methods of transport')]
p3=title('Questions 21–22')+BADGE+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('21-22',21,22,'Which <strong>TWO</strong> topics were the aims of the geography lesson related to?',[('A','global interdependency'),('B','manufacturing method'),('C','the environmental impact of trade'),('D','transport systems'),('E','the development of writing tools')])+\
 title('Questions 23–24',' style="margin-top:22px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('23-24',23,24,'Which <strong>TWO</strong> problems do Dean and Hannah identify in their lesson?',[('A','the materials'),('B','the student grouping'),('C','the lesson structure'),('D','the teacher coordination'),('E','the timing')])+\
 title('Questions 25–30',' style="margin-top:22px"')+INS('Complete the flow-chart below.<br>Choose <strong>SIX</strong> answers from the box and write the correct letter, <strong>A–H</strong>, next to Questions 25–30.')+\
 matchblock('m1',[(25,'Locate the top … on a world map.'),(26,'Discuss the pros and cons of different …'),(27,"In groups, discuss countries' possible … to the USA."),(28,'Complete a … about pencil distribution within the USA.'),(29,'Share ideas about the … of pencils.'),(30,'Prepare a …')],OPTS)
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Geography 331 field trip</div>'+\
 sub('The James Bay Road')+line('• At the starting point of the road, everyone must stop for %s.'%blank(31))+line('• For safety reasons, there are %s on the highway.'%blank(32))+\
 sub('Radisson Research Centre')+line("• The Centre works with other institutes to research the region's %s."%blank(33))+line('• Security is the responsibility of Hydro Quebec.')+line('• Lectures will discuss the effect of %s on the land.'%blank(34))+line('• Outpost stations gather and publish research related to variations in the %s.'%blank(35))+\
 sub('The Trans-Taiga Road')+line('• The road is unpaved.')+line('• Breakdowns are serious as car %s are expensive.'%blank(36))+line('• At hydro stations, engineers will discuss hydro production and the impact of rainfall.')+\
 sub('The Taiga')+line('• There are not many types of %s, but a good range of wildlife.'%blank(37))+line('• The area known as Muskeg is dangerous as it has hidden %s.'%blank(38))+line('• Photographs of birds should be taken for future %s.'%blank(39))+line('• Water samples will be checked for %s.'%blank(40))+'</div>'
ans={1:['Jameson'],2:['11th of July','11 July','July 11','11th July','July 11th','11th'],3:['waiter'],4:['sing'],5:['children'],6:['drive'],7:['transport'],8:['meals'],9:['Thursday'],10:['photo'],
'11-12':['D','E'],'13-14':['A','C'],15:['F'],16:['G'],17:['C'],18:['H'],19:['B'],20:['A'],'21-22':['A','D'],'23-24':['B','E'],
25:['G'],26:['H'],27:['A'],28:['E'],29:['B'],30:['C'],31:['registration'],32:['telephones','phones'],33:['ecology'],34:['insects'],35:['climate'],36:['repairs'],37:['plant','plants'],38:['pools'],39:['documentation'],40:['pollution']}
ans={str(k):v for k,v in ans.items()}
ev={1:['Jameson','Jameson'],2:['July','July'],3:['waiter','waiter'],4:['sing','sing'],5:['children','children'],6:['drive','drive'],7:['transport','transport'],8:['meals','meals'],9:['Thursday','Thursday'],10:['photo','photo'],
31:['registration','registration'],32:['telephone','telephones'],33:['ecology','ecology'],34:['insects','insects'],35:['climate','climate'],36:['repairs','repairs'],37:['plant','plant'],38:['pools','pools'],39:['documentation','documentation'],40:['pollution','pollution']}
json.dump({'title':'October 2026 Test 12','panels':[p1,p2,p3,p4],'answers':ans,'groups':[['11-12',11,12],['13-14',13,14],['21-22',21,22],['23-24',23,24]],'maps':[15,16,17,18,19,20],'trstart':'FULL AUDIO SCRIPT','evwords':{str(k):v for k,v in ev.items()}},open('/tmp/cfg12.json','w'),ensure_ascii=False)
