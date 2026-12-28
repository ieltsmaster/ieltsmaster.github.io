import sys,json,re
sys.path.insert(0,'tools')
import apply_explanations as A
def exload(t):
    j=t.index('window.EXPLAIN_DATA=')+len('window.EXPLAIN_DATA=');d,e=json.JSONDecoder().raw_decode(t[j:]);return d,j,j+e
def edit(path,fn):
    t,i,end,data,kw=A.load(path);T=data[0];ex,a,b=exload(t) if 'window.EXPLAIN_DATA=' in t else (None,0,0)
    fn(T,ex)
    # write explain first (later in file) then data
    t2=t[:a]+json.dumps(ex,ensure_ascii=False)+t[b:]
    t2=t2[:i]+json.dumps(data,**kw)+t2[i+end:]
    open(path,'w',encoding='utf-8').write(t2)
def raw(T,start,endwords):
    P='\n'.join(T['passage']);w=re.escape(start).replace('\\ ',r'\s+')
    m=re.search(w+r'.*?'+re.escape(endwords).replace('\\ ',r'\s+'),P,re.S);assert m,start;return m.group(0)
def Q(T,n):return [q for q in T['questions'] if q['number']==n][0]
# ---- 47
def f47(T,ex):
    g=[g for g in T['groups'] if g['start']==14][0];g['instruction']=g['instruction'].replace('six sections, A–F','six sections, B–G')
    for n,L in zip(range(14,20),'BCDEFG'):
        q=Q(T,n);q['text']='Section %s → ...............'%L
    ans={14:'iv',15:'iii',16:'vi',17:'v',18:'i',19:'vii'}
    ev={14:raw(T,'It is true that you can check','while walking.'),15:raw(T,'Take the classic multi-tasking','mastered.'),
        16:raw(T,'Neuroscientist Etienne Koechlin says','two frontal lobes'),17:raw(T,"To the question of whether there is a difference between the sexes","men or women"),
        18:raw(T,'Strayer thinks that pilots','super-taskers.'),19:raw(T,'The ability to multi-task probably comes','to a large extent')}
    exp={14:'Section B-তে বলা হয়েছে হাঁটা, চিবানো, শ্বাস নেওয়ার মতো কাজ একসাথে করা যায়, কিন্তু পড়া বা গাড়ি চালানোর মতো কাজে মনোযোগ লাগে। অর্থাৎ প্রকৃত multi-tasking প্রায় অসম্ভব। তাই উত্তর iv।',
      15:'Section C-তে গাড়ি চালানোর সময় ফোনে কথা বলার উদাহরণে দেখানো হয়েছে কোন পরিস্থিতিতে multi-task করা যায় আর কোনটাতে যায় না। তাই উত্তর iii।',
      16:'Section D-তে বলা হয়েছে prefrontal cortex-এর দুটি frontal lobe-এর কারণে দুটির বেশি কাজ একসাথে করতে গেলে আমরা সমস্যায় পড়ি। এটাই multi-tasking-এ ব্যর্থতার স্নায়বিক কারণ। তাই উত্তর vi।',
      17:'Section E-তে নারী-পুরুষের মধ্যে task বদলানোর ক্ষমতায় পার্থক্য আছে কি না তা আলোচনা করা হয়েছে। তাই heading v "Multi-tasking and gender"।',
      18:'Section F-তে pilot, chef ও doctor-এর মতো পেশায় super-tasker পাওয়ার সম্ভাবনার কথা বলা হয়েছে। তাই উত্তর i।',
      19:'Section G-তে বলা হয়েছে multi-tasking-এর ক্ষমতা অনেকটাই পিতামাতার কাছ থেকে পাওয়া DNA-র উপর নির্ভর করে। তাই উত্তর vii।'}
    for n in ans:
        q=Q(T,n);q['answer']=ans[n];q['evidence']=ev[n]
        e=ex[str(n)];e['ans']=ans[n];e['question']='Section %s-এর heading কোনটি।'%'BCDEFG'[n-14];e['explanation']=exp[n]
# ---- 58
def f58(T,ex):
    ex['6']['ans']='NOT GIVEN';ex['6']['explanation']='Passage-এ Yearbook-এর বিষয়বস্তু বর্ণনা করা হয়েছে (page after page of exotic beans, garlic, potatoes...), কিন্তু বীজগুলো বর্ণানুক্রমে সাজানো কি না তা বলা নেই। তাই উত্তর NOT GIVEN।'
# ---- 74
def f74(T,ex):
    for g in T['groups']:
        if g.get('summaryText'):g['summaryText']=g['summaryText'].replace('6. __________ speed of checkouts','6. __________ of checkouts')
    q=Q(T,6);q['text']=q['text'].replace('__________ speed of','__________ of');q['answer']='speed'
    q['evidence']=raw(T,'These included checking out','shorter lines.')
    e=ex['6'];e['ans']='speed';e['question']='Checkout-এ কী বেড়েছে?';e['explanation']='Paragraph F-এ বলা হয়েছে bar code-এর সাহায্যে items আগের চেয়ে দ্বিগুণ speed-এ check out করা যেত, ফলে লাইন ছোট হতো। তাই উত্তর speed।'
# ---- 36
def f36(T,ex):
    q=Q(T,24);q['answer']='color';ex['24']['ans']='color';ex['24']['explanation']=ex['24']['explanation'].replace('color (colour)','color')
edit('www/reading/test-47.html',f47);edit('www/reading/test-58.html',f58);edit('www/reading/test-74.html',f74);edit('www/reading/test-36.html',f36)
print('done')
