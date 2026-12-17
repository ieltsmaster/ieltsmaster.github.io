import sys,json
sys.path.insert(0,'tools')
from listening_helpers import *
IMG=imgurl('/tmp/t14/img-000.png')
p1=title('Questions 1–10')+BADGE+INS('Complete the notes below.<br>Write <strong>NO MORE THAN TWO WORDS AND/OR A NUMBER</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">House Rental Inquiry</div>'+\
 line('Name: Mary Collins')+line('• Facility available: %s pool'%blank(1))+sub('General layout')+line('• Upstairs: living room, bedrooms')+line('• Downstairs: %s'%blank(2))+line('• Car park: availability of a large %s'%blank(3))+line('• Shopping: at the %s'%blank(4))+line('• Place for children playing: %s'%blank(5))+line('• Education resources: a %s in the community'%blank(6))+\
 sub('Rent')+line('• $980 a month (including the maintenance fees of the %s)'%blank(7))+line('• Date house available: %s'%blank(8))+line('• Viewing arrangement (time): meet at %s'%blank(9))+line('• Postcode: GA58ER')+line('• Address: 8 %s'%blank(10))+'</div>'
p2=title('Questions 11–12')+BADGE+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('11-12',11,12,'Why does the speaker recommend the first house?',[('A','good location'),('B','trendy design'),('C','low price'),('D','newly decorated'),('E','suitable for family with children')])+\
 title('Question 13',' style="margin-top:22px"')+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(13,'When could potential buyers visit the first house?',[('A','Wednesday lunchtime'),('B','Every afternoon'),('C','All weekends')])+\
 title('Questions 14–16',' style="margin-top:22px"')+INS('Label the plan below.<br>Write the correct letter, <strong>A–F</strong>, next to Questions 14–16.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="House plan"></div>'%IMG+\
 ''.join(letterrow(q,l,'ABCDEF') for q,l in [(14,'Master room'),(15,'Bathroom'),(16,'Guest room')])+'</div>'+\
 title('Questions 17–20',' style="margin-top:22px"')+INS('Complete the notes below.<br>Write <strong>NO MORE THAN TWO WORDS</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">The second house</div>'+sub('Advantages')+line('• Has a large %s'%blank(17))+line('• Convenient for its %s'%blank(18))+sub('Disadvantages')+line('• Only has %s'%blank(19))+line('• No %s'%blank(20))+'</div>'
OPTS=[('A','make business contacts'),('B','understand customer relations'),('C','learn time management'),('D','use a foreign language'),('E','travel to another country'),('F','receive financial training'),('G','learn project management')]
p3=title('Questions 21–25')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(21,'What skills does Peter want to learn?',[('A','how to organise ideas'),('B','how to handle data'),('C','how to write a business proposal')])+\
 mcq(22,"What is Peter's main strength?",[('A','He is a good leader.'),('B','He can work long hours.'),('C','He can communicate well with many people.')])+\
 mcq(23,'What will the careers officer help Peter with?',[('A','CV'),('B','personal statement'),('C','school application form')])+\
 mcq(24,'Why did Peter choose the IT business?',[('A','to update his knowledge in the area'),('B','to be good at presentations'),('C','to prepare himself for lectures')])+\
 mcq(25,'What will Peter do for the next term?',[('A','continue with the same language'),('B','change to another language'),('C','discontinue the language course')])+\
 title('Questions 26–30',' style="margin-top:22px"')+INS('What job opportunities are the following companies offering?<br>Choose <strong>FIVE</strong> answers from the box and write the correct letter, <strong>A–G</strong>, next to Questions 26–30.')+\
 matchblock('m1',[(26,'SAIC'),(27,'Gemini Technologies'),(28,'Deloitte'),(29,'Kearney'),(30,'Vortex')],OPTS)
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">History of Paint</div>'+\
 sub('Prehistoric era')+line('• The first colours were made from clay and probably put on the %s'%blank(31))+line('• Coloured drawings in Australia were discovered in caves.')+line('• Colour was produced using substances such as charcoal.')+line('• Colours were temporary until the addition of animal fats and %s'%blank(32))+line('• Permanent colours were transportable and possibly used as a form of %s'%blank(33))+\
 sub('Ancient Egyptian era')+line('• The creation of new monuments and %s resulted in different paints.'%blank(34))+line('• One problem was that many paints at this time were %s'%blank(35))+\
 sub('Egyptian Blue')+line('• Was probably the first colour produced that is not found in %s'%blank(36))+line('• Was made from %s which had been broken up into tiny pieces'%blank(37))+line('• Was used on rich people\'s tombs as decoration.')+\
 sub('Red Earth')+line('• Red minerals were turned into %s, which was used to make paint.'%blank(38))+\
 sub('Roman era')+line('• Artists used plants to make a range of colours.')+\
 sub("Dragon's Blood")+line('• People believed it was a mixture of blood from dragons and %s'%blank(39))+line('• It was actually the %s from tree trunks.'%blank(40))+'</div>'
ans={1:['swimming','swim'],2:['dining room'],3:['garage'],4:['local supermarket','supermarket'],5:['park'],6:['primary school'],7:['garden'],
8:['23rd of April','23 April','April 23','23rd April','April 23rd','23rd of April'],9:['10:15','10.15','ten fifteen','1015'],10:['Spring Street','Spring St'],
'11-12':['A','E'],13:['A'],14:['C'],15:['A'],16:['D'],17:['parking lot','car park','parking'],18:['central location','location'],19:['two bedrooms','2 bedrooms'],20:['garage'],
21:['B'],22:['B'],23:['B'],24:['A'],25:['B'],26:['B'],27:['C'],28:['F'],29:['A'],30:['D'],
31:['face'],32:['honey'],33:['money'],34:['temples'],35:['toxic'],36:['nature'],37:['glass'],38:['powder'],39:['elephants'],40:['gum']}
ans={str(k):v for k,v in ans.items()}
ev={1:['swimming','swimming'],2:['dining room','dining room'],3:['garage','garage'],4:['local supermarket','local supermarket'],5:['park near','park'],6:['primary school','primary school'],7:['maintenance fees','garden'],8:['twenty-third','twenty-third of April'],9:['ten fifteen','ten fifteen'],10:['Spring Street','Spring Street'],
17:['parking lot','parking lot'],18:['central location','central location'],19:['only two bedrooms','two bedrooms'],20:['lacks a garage','garage'],
31:['face','face'],32:['honey','honey'],33:['money','money'],34:['temples','temples'],35:['toxic','toxic'],36:['nature','nature'],37:['glass','glass'],38:['powder','powder'],39:['elephant','elephants'],40:['gum','gum']}
json.dump({'title':'October 2026 Test 14','panels':[p1,p2,p3,p4],'answers':ans,'groups':[['11-12',11,12]],'maps':[14,15,16],'trstart':'Full Audio Transcript','evwords':{str(k):v for k,v in ev.items()}},open('/tmp/cfg14.json','w'),ensure_ascii=False)
