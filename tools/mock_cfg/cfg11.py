import sys,json
sys.path.insert(0,'tools')
from listening_helpers import *
TD='style="border:1px solid var(--gray-200,#cbd5e1);padding:8px 10px;vertical-align:top"'
TH='style="border:1px solid var(--gray-200,#cbd5e1);padding:8px 10px;text-align:left;background:var(--gray-50,#f1f5f9)"'
def tbl(head,rows):
    h='<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-size:15px"><tr>'+''.join('<th %s>%s</th>'%(TH,x) for x in head)+'</tr>'
    for r in rows: h+='<tr>'+''.join('<td %s>%s</td>'%(TD,x) for x in r)+'</tr>'
    return h+'</table></div>'
t1=tbl(['Apartments','Facilities','Other information','Cost'],[
 ['Rose Garden Apartments','Studio flat','Entertainment programme: Greek dancing','£219'],
 ['Blue Bay Apartments','Large salt-water swimming pool','Just %s meters from beach; near shops'%blank(1),'£275'],
 ['%s Apartments'%blank(2),'Terrace','Watersports','£490'],
 ['The Grand','Greek paintings; %s'%blank(3),'Overlooking %s; near a supermarket and a disco'%blank(4),'£ %s'%blank(5)]])
t2=tbl(['Insurance benefits','Maximum amount / Details'],[
 ['Cancellation','£ %s'%blank(6)],
 ['Hospital','£600. Additional benefit allows a %s to travel to resort'%blank(7)],
 ['%s departure'%blank(8),'Up to £1000. Depends on reason'],
 ['Personal belongings','Up to £3000; £500 for one %s'%blank(9)],
 ['Name of Assistant Manager','Ben %s'%blank(10)],
 ['Direct phone line','081260 543216']])
p1=title('Questions 1–5')+BADGE+INS('Complete the table below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Holiday Apartments Inquiry</div>'+t1+'</div>'+\
 title('Questions 6–10',' style="margin-top:22px"')+INS('Complete the table below.<br>Write <strong>ONE WORD AND/OR A NUMBER</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">GREEK ISLAND HOLIDAYS</div>'+t2+'</div>'
P3o=[('A','Hamish: a musician'),('B','Juliette: an interviewer'),('C','Ray Rogers: a music show host')]
p2=title('Questions 11–14')+BADGE+INS('Which person does each of the following statements apply to?<br>Choose the correct letter, <strong>A, B or C</strong>. <em>You may use any letter more than once.</em>')+\
 mcq(11,'Paying a visit to a rock concert as a teenager',P3o)+mcq(12,'Crying on the radio',P3o)+mcq(13,'Very nervous about performing in public',P3o)+mcq(14,'Work adversely affected private life',P3o)+\
 title('Questions 15–18',' style="margin-top:22px"')+INS('Complete the flow-chart below.<br>Write <strong>NO MORE THAN TWO WORDS</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">A process of making an acoustic guitar</div>'+\
 sub('Stage 1')+line('Mahogany is used for the neck as it can endure changes in %s and humidity.'%blank(15))+\
 sub('Stage 2')+line('Braces are glued onto the top and back to improve %s and reflect sound waves.'%blank(16))+\
 sub('Stage 3')+line('Wet wooden strips are placed into a curved mold.')+\
 sub('Stage 4')+line('The neck is carved from a single piece of wood, and a metal rod is driven into it for %s.'%blank(17))+\
 sub('Stage 5')+line('The back, sides, top, and neck are glued and clamped together for %s.'%blank(18))+'</div>'+\
 title('Questions 19–20',' style="margin-top:22px"')+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(19,'Why does Hamish enjoy making guitars?',[('A','Because he enjoys careful woodwork'),('B','Because his mental health has benefited'),('C','Because he also likes to play them')])+\
 mcq(20,'How is the name of Hamish’s old band spelt?',[('A','Sound Whole'),('B','Sound Wall'),('C','Sound Hole')])
p3=title('Questions 21–26')+BADGE+INS('Choose the correct letter, <strong>A, B or C</strong>.')+\
 mcq(21,"John and Cath's presentation plans are different in",[('A','the examples used.'),('B','the order of information.'),('C','the main points made.')])+\
 mcq(22,'What do the students agree about the anatomy section of their presentation?',[('A','It would be better if Cath spoke about it.'),('B','It should be kept quite short.'),('C','It should be based on information from the internet.')])+\
 mcq(23,'What do the students agree to include in the last section?',[('A','visuals of injuries'),('B','demonstrations of treatment'),('C','interviews with patients')])+\
 mcq(24,'What is said about the different types of heel injury?',[('A','Diagnosis is straightforward.'),('B','They are expensive to treat.'),('C','Some are more serious than others.')])+\
 mcq(25,'On the subject of causes of heel injuries, the students agree to',[('A','focus on a single reason.'),('B','reject certain approaches.'),('C','use a source written by their professor.')])+\
 mcq(26,'What does Cath say about stretching as a treatment?',[('A','It is potentially risky.'),('B','It is commonly confused with balance exercises.'),('C','It is the least effective part of treatment.')])+\
 title('Questions 27–28',' style="margin-top:22px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('27-28',27,28,'Which <strong>TWO</strong> treatment techniques did the female runner find useful for her swollen heel?',[('A','massage'),('B','ultrasound'),('C','rest'),('D','balancing exercises'),('E','ice')])+\
 title('Questions 29–30',' style="margin-top:22px"')+INS('Choose <strong>TWO</strong> letters, <strong>A–E</strong>.')+\
 multi('29-30',29,30,'Which <strong>TWO</strong> sports did the male sprinter find most effective during his rehabilitation programme?',[('A','swimming'),('B','weight-training'),('C','running on grass'),('D','cycling'),('E','jumping')])
p4=title('Questions 31–40')+BADGE+INS('Complete the notes below.<br>Write <strong>ONE WORD ONLY</strong> for each answer.')+'<div class="notes-card markable"><div class="heading">Early gold mining in the Otago region, New Zealand</div>'+\
 sub('Background')+line('• 1852: There was a brief gold rush.')+line('• Late 1850s: Local governments offered a %s to experienced gold prospectors.'%blank(31))+line('• May 1861: Miner Gabriel Read found gold in a %s.'%blank(32))+\
 sub('Who took part in the gold rush?')+line('• Mainly young single men or men leaving families at home.')+line('• Women opened %s for the miners.'%blank(33))+line('• Businessmen offered services, e.g. hardware stores and %s.'%blank(34))+\
 sub('What were early mining towns like?')+line('• At first, the buildings were made of canvas and timber, and later %s.'%blank(35))+\
 sub('What difficulties did miners face at the gold fields?')+line('• The freezing temperatures and unexpected %s.'%blank(36))+line('• A poor diet of tea and %s.'%blank(37))+\
 sub('What benefits and problems did gold bring to the Otago region?')+line('Growth of the Otago town of Dunedin led to complaints about:')+line('• The increasing price of %s.'%blank(38))+line('• Problems with sanitation.')+line('The gold also resulted in:')+line('• Investment in shipping.')+line('• The first New Zealand %s.'%blank(39))+line('• The need for experienced workers, in particular %s.'%blank(40))+'</div>'
ans={1:['300','three hundred'],2:['Sunshade'],3:['balcony'],4:['forests','forest'],5:['319','three hundred and nineteen'],6:['10000','10,000','ten thousand'],7:['relative'],8:['missed'],9:['item'],10:['Ludlow'],
11:['B'],12:['C'],13:['A'],14:['A'],15:['temperature'],16:['tone'],17:['reinforcement'],18:['several days'],19:['B'],20:['A'],21:['A'],22:['B'],23:['B'],24:['C'],25:['A'],26:['A'],'27-28':['A','C'],'29-30':['B','D'],
31:['reward'],32:['river'],33:['hotels'],34:['banks'],35:['concrete'],36:['flooding'],37:['flour'],38:['land'],39:['university'],40:['engineers']}
ans={str(k):v for k,v in ans.items()}
ev={1:['three hundred meters','three hundred'],2:['Sunshade','Sunshade'],3:['balcony','balcony'],4:['forests?','forests'],5:['three hundred and nineteen','three hundred and nineteen'],6:['ten thousand','ten thousand'],7:['relative','relative'],8:['missed','missed'],9:['item','item'],10:['Ludlow','Ludlow'],
15:['temperature','temperature'],16:['tone','tone'],17:['reinforcement','reinforcement'],18:['several days','several days'],31:['reward','reward'],32:['river','river'],33:['hotels','hotels'],34:['banks','banks'],35:['concrete','concrete'],36:['flooding','flooding'],37:['flour','flour'],38:['land','land'],39:['university','university'],40:['engineers','engineers']}
json.dump({'title':'October 2026 Test 11','panels':[p1,p2,p3,p4],'answers':ans,'groups':[['27-28',27,28],['29-30',29,30]],'maps':[],'trstart':'FULL AUDIO SCRIPT','evwords':{str(k):v for k,v in ev.items()}},open('/tmp/cfg11.json','w'),ensure_ascii=False)
