import sys,json
sys.path.insert(0,'tools')
from listening_helpers import *
IMG=imgurl('/tmp/t15/img-000.png')
p1=title('Questions 1–10')+BADGE+INS('Complete the form below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Client Claim Form</div>'+\
 sub('Client details')+line('Client Name: Greg Williams')+line('Policy reference: %s'%blank(1))+line('Address: 102 %s Street, Northbridge'%blank(2))+line('Phone number: %s'%blank(3))+\
 sub('Description of damage')+line('Date of incident: Sunday, 17th June')+line('Cause of incident: The house was damaged during a %s.'%blank(4))+\
 sub('Items claimed')+line('• A pair of child\'s %s'%blank(5))+line('• A new %s'%blank(6))+line('• A torn %s'%blank(7))+line('• Repairs to the door of the %s'%blank(8))+\
 sub('Builder dealing with damage')+line('Full Name: Steven %s'%blank(9))+line('Client to send in photographs of damaged %s before building work starts.'%blank(10))+'</div>'
p2=title('Questions 11–15')+BADGE+INS('Label the plan below.<br>Write the correct letter, <strong>A–H</strong>, next to Questions 11–15.')+'<div class="notes-card"><div class="map-wrap"><img src="%s" alt="Home Improvement Store plan"></div>'%IMG+\
 ''.join(letterrow(q,l,'ABCDEFGH') for q,l in [(11,'Paint'),(12,'Kitchen'),(13,"Children's play area"),(14,'Shower and bath'),(15,'Garden')])+'</div>'+\
 title('Questions 16–20',' style="margin-top:22px"')+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(16,'What makes the Home Improvement Store special?',[('A','Their low prices'),('B','Their wide range of products'),('C','Their customer service')])+\
 mcq(17,'What should staff promote to customers?',[('A','The catalogue'),('B','The magazine'),('C','The website')])+\
 mcq(18,'What do the current staff like best about working in the store?',[('A','The general staff discounts'),('B','The good atmosphere'),('C','The flexible working time')])+\
 mcq(19,'What will the next workshop be about?',[('A','How to grow plants'),('B','How to fix a fence'),('C','How to paint a room')])+\
 mcq(20,'What special deal does the company offer when people buy a new kitchen?',[('A','Free appliance'),('B','Free delivery'),('C','Free installation')])
p3=title('Questions 21–25')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(21,'What was the most difficult problem when the company was founded?',[('A','No clear objectives'),('B','No formal structures'),('C','No perfect premises')])+\
 mcq(22,'What is the staff unsatisfied with?',[('A','The type of work'),('B','The work assignment'),('C','The feeling of appreciation')])+\
 mcq(23,'What was the problem of the manager?',[('A','He had a lot of tasks to do.'),('B','He employed too many people and let them go then.'),('C','He always made decisions by himself.')])+\
 mcq(24,'What does the staff think of the new manager of the company?',[('A','They are delighted to see that the meeting time is shorter.'),('B','They feel annoyed toward him.'),('C','They are amazed that he has done it well.')])+\
 mcq(25,'What achievement has the organization made already?',[('A','Children were involved in painting the entrance area.'),('B','There was no particular achievement.'),('C','It built a local primary school.')])+\
 title('Questions 26–30',' style="margin-top:22px"')+INS('Complete the summary below.<br>Write <strong>NO MORE THAN THREE WORDS</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Major Problems of a Company</div>'+\
 line('Since the company opened, there have been many problems with employment, but there is no %s.'%blank(26))+\
 line('He needs to find a venue for financial training. It is very hard to run an organization and the %s is of great importance to staying organized.'%blank(27))+\
 line('To enhance the organization skills, there is a section on %s in the library where some valuable books can be found.'%blank(28))+\
 line('In addition, the library contains some useful resources, such as a collection of documentaries on personal organization, the literature on %s, and the articles on the %s.'%(blank(29),blank(30)))+'</div>'
TD='style="border:1px solid var(--gray-200,#cbd5e1);padding:8px 10px;vertical-align:top"'
TH='style="border:1px solid var(--gray-200,#cbd5e1);padding:8px 10px;text-align:left;background:var(--gray-50,#f1f5f9)"'
tbl='<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%%;font-size:15px"><tr><th %s>Years/Time</th><th %s>Feature</th><th %s>Advantage</th><th %s>Disadvantage</th></tr>'%(TH,TH,TH,TH)+\
 '<tr><td %s>1830s</td><td %s>Wooden wheels covered with metal</td><td %s>Need %s than walking</td><td %s>Quite %s</td></tr>'%(TD,TD,TD,blank(31),TD,blank(32))+\
 '<tr><td %s>%s</td><td %s>Chain and sprocket are %s</td><td %s>Ride more easily and %s</td><td %s>Harder to balance</td></tr>'%(TD,blank(33),TD,blank(34),TD,blank(35),TD)+\
 '<tr><td %s>1880s</td><td %s>Use %s</td><td %s>More comfortable</td><td %s>The faster you go, the more you feel every bump.</td></tr>'%(TD,TD,blank(36),TD,TD)+\
 '<tr><td %s>1890s</td><td %s>Equal-sized wheels</td><td %s>%s</td><td %s>Dangerous before brakes appeared</td></tr></table></div>'%(TD,TD,TD,blank(37),TD)
p4=title('Questions 31–37')+BADGE+INS('Complete the table below.<br>Write <strong>NO MORE THAN TWO WORDS AND/OR A NUMBER</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">History of Bicycles</div>'+tbl+'</div>'+\
 title('Questions 38–40',' style="margin-top:22px"')+INS('Choose <strong>THREE</strong> letters, <strong>A–F</strong>.')+\
 multi('38-40',38,40,'The invention of different gears on a bicycle affected which <strong>THREE</strong> of the following?',[('A','Wheel size'),('B','Balance'),('C','Rate of speed'),('D','The back wheel'),('E','Safety'),('F','Downhill travel')])
ans={1:['05443','05443CHI771','05443 CHI 771'],2:['Market'],3:['018 669 925'],4:['storm'],5:['glasses'],6:['carpet'],7:['curtain','curtains'],8:['garage'],9:['Honeywell'],10:['fence'],
11:['H'],12:['C'],13:['G'],14:['E'],15:['D'],16:['A'],17:['B'],18:['C'],19:['B'],20:['C'],21:['B'],22:['B'],23:['C'],24:['C'],25:['A'],
26:['solution'],27:['motivation'],28:['culture'],29:['change'],30:['volunteering'],
31:['less effort'],32:['uncomfortable'],33:['1860s','1860'],34:['connected'],35:['smoothly'],36:['rubber wheels','rubber'],37:['safer'],'38-40':['C','D','F']}
ans={str(k):v for k,v in ans.items()}
ev={1:['double four','05443'],2:['Market Street','Market'],3:['018|zero one eight|oh one eight','018'],4:['storm','storm'],5:['glasses','glasses'],6:['carpet','carpet'],7:['curtain','curtain'],8:['garage','garage'],9:['Honeywell','Honeywell'],10:['fence','fence']}
json.dump({'title':'October 2026 Test 15','panels':[p1,p2,p3,p4],'answers':ans,'groups':[['38-40',38,40]],'maps':[11,12,13,14,15],'trstart':'Complete Audio Script','evwords':{str(k):v for k,v in ev.items()}},open('/tmp/cfg15.json','w'),ensure_ascii=False)
