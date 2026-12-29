# Illustrated cards for Listening tests -> www/listening/cards/test-NN.jpg
import os,math,random
src=open(os.path.join(os.path.dirname(__file__),'make_cards.py')).read()
exec(src[:src.index('def title_wrap')])
from PIL import ImageFilter
OUT=os.path.join(os.path.dirname(__file__),'..','www','listening','cards');os.makedirs(OUT,exist_ok=True)
SCS=['city','sea','forest','space','music','book','food','stage','sport','mammoth','bird','lizard']
def month(n):return 'October 2026' if n<=15 else 'September 2026' if n<=22 else 'August 2026' if n<=26 else 'July 2026'
def headphones(im,cx,cy,s):
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov);c=(255,255,255,235);sh=(0,0,0,70)
    for off,col in((8,sh),(0,c)):
        d.arc((cx-s+off,cy-s+off,cx+s+off,cy+s+off),180,360,fill=col,width=int(s*.16))
        for sx in(-1,1):
            x=cx+sx*s+off;d.rounded_rectangle((x-s*.2,cy-s*.05+off,x+s*.2,cy+s*.6+off),radius=int(s*.14),fill=col)
    d2=ImageDraw.Draw(ov)
    for sx in(-1,1):
        x=cx+sx*s;d2.rounded_rectangle((x-s*.11,cy+s*.08,x+s*.11,cy+s*.47),radius=int(s*.08),fill=(37,99,235,255))
    return Image.alpha_composite(im,ov)
def waves(im,x0,y0,n,col):
    ov=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(ov);r=random.Random(5)
    for i in range(n):
        h=30+int(70*abs(math.sin(i*.55))+r.randint(0,18));x=x0+i*26
        d.rounded_rectangle((x,y0-h//2,x+14,y0+h//2),radius=7,fill=col)
    return Image.alpha_composite(im,ov)
def card(scene,tag,lines,sub,out,seed):
    r=random.Random(seed);im=SC[scene](r).convert('RGBA')
    ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov)
    od.rectangle((0,0,W,H),fill=(20,30,90,70))
    for y in range(int(H*.52),H):od.line((0,y,W,y),fill=(8,15,45,int(235*((y-H*.52)/(H*.48)))))
    im=Image.alpha_composite(im,ov)
    im=headphones(im,820,330,150);im=waves(im,80,300,14,(255,255,255,170))
    d=ImageDraw.Draw(im)
    ft=ImageFont.truetype(FS,34);tw=d.textlength(tag,font=ft)
    d.rounded_rectangle((36,36,36+tw+44,100),radius=32,fill=(255,255,255,235));d.text((58,48),tag,font=ft,fill=(15,118,110))
    sz=92 if len(lines)==1 else 72
    f=ImageFont.truetype(FB,sz);y=H-95-int(len(lines)*sz*1.12)-10
    for l in lines:
        d.text((52,y+4),l,font=f,fill=(0,0,0,150));d.text((50,y),l,font=f,fill=(255,255,255));y+=int(sz*1.12)
    f2=ImageFont.truetype(FS,44);d.text((52,H-95),sub,font=f2,fill=(220,235,255))
    im.convert('RGB').resize((600,400),Image.LANCZOS).save(OUT+'/'+out,quality=86,optimize=True)
for n in range(1,28):
    card(SCS[(n*5)%len(SCS)],'IELTS LISTENING',['Listening Test %d'%n],('Mock Test %d  ·  '%n if n<=15 else 'Recent Exam  ·  ')+month(n),'test-%02d.jpg'%n,n*977)
card('city','IELTS LISTENING',['Recent Exam Tests'],'12 tests  ·  16 to 27','cat-recent.jpg',11)
card('space','IELTS LISTENING',['Mock Tests'],'15 tests  ·  with Full Mock','cat-mock.jpg',12)
card('book','IELTS LISTENING',['IELTS Recent Actual','Tests Academic'],'4 separate audio files','cat-actual.jpg',13)
def ratinfo(n):
    if n==101:return 6,5
    if n==102:return 6,6
    if n<=132:return 1+(n-103)//6,1+(n-103)%6
    return 6,n-132
for n in [101,102]+list(range(103,137)):
    x,y=ratinfo(n)
    card(['forest','sea','city','space','music','book','food','stage','sport','bird'][(n*3)%10] if n>102 else ('forest' if n==101 else 'sea'),'IELTS RECENT ACTUAL TEST %d'%x,['Academic Listening','Test %d'%y],'Part-by-part audio','actual-%d.jpg'%n,n)
VOLS=[[1, 2], [1, 4], [1, 6], [2, 4], [2, 7], [2, 8], [2, 10], [3, 1], [3, 4], [3, 5], [3, 8], [3, 9], [3, 10], [4, 1], [4, 2], [4, 3], [4, 4], [4, 5], [4, 6], [4, 7], [4, 8], [4, 9], [4, 10], [5, 2], [5, 3], [5, 4], [5, 5], [5, 6], [5, 8], [5, 9], [5, 10], [6, 2], [6, 3], [6, 6], [7, 1], [7, 2], [7, 4], [7, 6], [7, 8], [7, 10], [8, 1], [8, 2], [8, 3], [8, 4], [8, 5], [8, 6], [8, 7], [8, 8], [9, 1], [9, 3], [9, 4], [9, 5], [9, 7], [9, 9]]+[[1, 1], [1, 3], [1, 5], [1, 7], [1, 8], [1, 9], [1, 10], [2, 1], [2, 2], [2, 3], [2, 5], [2, 6], [2, 9], [3, 2], [3, 3], [3, 6], [3, 7], [5, 1], [5, 7], [6, 1], [6, 4], [6, 5], [7, 3], [7, 5], [7, 7], [7, 9], [7, 11], [9, 2], [9, 6], [9, 8]]
for i,(x,y) in enumerate(VOLS):
    card(['sea','forest','city','space','music','book','food','stage','sport','bird'][(i*7+x)%10],'RECENT EXAM TEST',['Test %d'%(i+1)],'4 audio parts','vol-%d.jpg'%(401+i),900+i)
print('ok')
