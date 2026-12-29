# Generates original illustrated cards for single reading tests (www/reading/cards/single)
import re,math,random,colorsys,os
from PIL import Image,ImageDraw,ImageFont
R=os.path.join(os.path.dirname(__file__),'..','www','reading')
t=open(R+'/data/single.js').read()
items=[(int(n),s) for n,s in re.findall(r'n: (\d+), t: "([^"]+)"',t)]
FB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf';FS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1200,800
M={}
def reg(sc,ns):
    for n in ns:M[n]=sc
reg('sea',[2,7,28,30,75,19])
reg('whale',[89])
reg('brain',[6,36,40,47,64,73,71,38,70,22,45,82,69,18,1,59,79,91])
reg('music',[17,46,34,90])
reg('forest',[92,10,11,39,58,86,24,26,62])
reg('mammoth',[31,80,44,85])
reg('lizard',[49,88,13,51,65])
reg('bird',[14,77,53,54,52])
reg('space',[84,61,12])
reg('city',[55,56,72,25,76,74,87,3,5,63,67,60,66,35])
reg('book',[4,9,15,21,23,27,29,37,41,68,78,81,16,57,8,33])
reg('food',[42,48,50,83])
reg('factory',[20,32])
reg('stage',[43])
reg('sport',[94])
reg('book',[93])
reg('brain',[95])
reg('food',[98])
reg('forest',[96,106]);reg('stage',[97,113,117,121]);reg('city',[99,102,105]);reg('mammoth',[100,104]);reg('brain',[101,111,112,119])
reg('book',[103,107,109,120,125]);reg('sea',[108,115,116,123]);reg('food',[110,114,118]);reg('music',[122,124])
reg('sea',[126,129,140]);reg('city',[127,135,136]);reg('brain',[128,131,134,137]);reg('book',[130,139]);reg('factory',[132]);reg('sport',[133]);reg('forest',[138])
def hsv(h,s,v):return tuple(int(c*255) for c in colorsys.hsv_to_rgb(h%1,s,v))
def grad(top,bot):
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        k=y/H;d.line((0,y,W,y),fill=tuple(int(top[i]+(bot[i]-top[i])*k) for i in range(3)))
    return im
def circ(d,x,y,r,f):d.ellipse((x-r,y-r,x+r,y+r),fill=f)
def stars(d,r,n=60,y1=H*.6):
    for _ in range(n):
        x,y=r.randint(0,W),r.randint(0,int(y1));circ(d,x,y,r.randint(2,4),(255,255,255))
def hills(d,r,base,col,amp=80,y0=520):
    pts=[(0,H)]
    ph=r.random()*6
    for x in range(0,W+20,20):pts.append((x,y0+base+amp*math.sin(x/190+ph)+amp/2*math.sin(x/70+ph*2)))
    pts.append((W,H));d.polygon(pts,fill=col)
def tree(d,x,y,s,c1,c2=(90,60,40)):
    d.rectangle((x-6*s,y-20*s,x+6*s,y),fill=c2)
    for i in range(3):d.polygon([(x,y-170*s+i*45*s),(x-60*s+i*8*s,y-60*s+i*45*s-45*s+45*s),(x+60*s-i*8*s,y-60*s+i*45*s-45*s+45*s)],fill=c1)
def sun(d,x,y,r,c):
    for k in (2.2,1.6,1.25):
        pass
    circ(d,x,y,r,c)
def bird(d,x,y,s,col,wing=1):
    d.ellipse((x-60*s,y-25*s,x+50*s,y+25*s),fill=col)
    circ(d,x+55*s,y-18*s,20*s,col);d.polygon([(x+72*s,y-22*s),(x+105*s,y-12*s),(x+72*s,y-8*s)],fill=(250,190,60))
    d.polygon([(x-60*s,y),(x-130*s,y+15*s*wing),(x-60*s,y+20*s)],fill=col)
    d.polygon([(x-20*s,y-10*s),(x+20*s,y-120*s*wing),(x+50*s,y-10*s)],fill=tuple(max(0,c-30) for c in col))
    circ(d,x+60*s,y-22*s,4*s,(255,255,255))
SC={}
def sc(f):SC[f.__name__]=f;return f
@sc
def sea(r):
    h=r.choice([.55,.5,.58]);im=grad(hsv(h-.05,.5,.95),hsv(h,.35,1));d=ImageDraw.Draw(im)
    circ(d,880,300,90,(255,230,150))
    for i,c in enumerate([hsv(h,.7,.75),hsv(h,.8,.6),hsv(h,.9,.45)]):
        pts=[(0,H)]
        for x in range(0,W+20,20):pts.append((x,470+i*90+25*math.sin(x/80+i*2)))
        pts.append((W,H));d.polygon(pts,fill=c)
    # boat
    d.polygon([(380,470),(620,470),(570,525),(430,525)],fill=(120,60,40));d.rectangle((495,300,503,470),fill=(70,40,30))
    d.polygon([(505,305),(505,455),(590,455)],fill=(250,250,250));d.polygon([(493,330),(493,455),(430,455)],fill=(240,200,190))
    return im
@sc
def whale(r):
    im=grad(hsv(.55,.6,.8),hsv(.62,.8,.35));d=ImageDraw.Draw(im)
    for i in range(30):circ(d,r.randint(0,W),r.randint(0,H),r.randint(4,14),(255,255,255))
    d.ellipse((260,330,860,610),fill=(40,70,120));d.polygon([(820,470),(1000,360),(1020,400),(930,470),(1030,540),(1000,580)],fill=(40,70,120))
    d.ellipse((300,470,800,620),fill=(200,215,235));circ(d,380,450,10,(255,255,255));circ(d,383,450,5,(20,20,40))
    for a in (-30,0,30):d.line((470,330,470+a,230),fill=(190,220,250),width=10)
    return im
@sc
def brain(r):
    h=r.choice([.72,.8,.9]);im=grad(hsv(h,.5,.35),hsv(h+.05,.6,.15));d=ImageDraw.Draw(im)
    for _ in range(40):circ(d,r.randint(0,W),r.randint(0,H),r.randint(2,5),hsv(h,.2,1))
    for x,y,rr in [(480,330,150),(620,300,160),(740,340,140),(540,450,150),(680,450,150),(420,440,110),(800,450,100)]:circ(d,x,y,rr,hsv(h+.08,.45,.95))
    for x,y,rr in [(480,330,150),(620,300,160),(740,340,140),(540,450,150),(680,450,150)]:d.arc((x-rr+30,y-rr+30,x+rr-30,y+rr-30),200,320,fill=hsv(h+.08,.7,.65),width=8)
    d.line((610,200,610,540),fill=hsv(h+.08,.7,.6),width=6)
    for a in range(0,360,45):
        x,y=1000+150*math.cos(math.radians(a)),230+0*a
    for a in range(8):
        ang=math.radians(a*45);d.line((1000,230,1000+60*math.cos(ang),230+60*math.sin(ang)),fill=hsv(h,.2,1),width=16)
    circ(d,1000,230,45,hsv(h,.2,1));circ(d,1000,230,20,hsv(h,.5,.25))
    return im
@sc
def music(r):
    im=grad((250,200,120),(190,70,90));d=ImageDraw.Draw(im)
    for i in range(5):d.line((0,250+i*26,W,250+i*26),fill=(255,255,255,),width=3)
    for x,y in [(240,328),(420,276),(600,354),(780,302),(960,250)]:
        d.ellipse((x-34,y-24,x+34,y+24),fill=(60,20,50));d.rectangle((x+28,y-190,x+36,y),fill=(60,20,50))
    d.polygon([(280,150),(280,185),(790,140),(790,105)],fill=(60,20,50))
    # guitar
    d.ellipse((600,520,880,740),fill=(150,80,40));d.ellipse((520,570,740,780),fill=(170,95,50));circ(d,650,650,32,(40,20,10))
    d.polygon([(800,560),(1100,380),(1120,410),(840,610)],fill=(100,55,30))
    return im
@sc
def forest(r):
    h=r.choice([.3,.35,.25]);im=grad(hsv(.12,.3,1),hsv(.1,.15,1));d=ImageDraw.Draw(im)
    circ(d,950,220,100,(255,225,140))
    hills(d,r,-60,hsv(h,.35,.7),80);hills(d,r,40,hsv(h,.5,.55),70);hills(d,r,120,hsv(h,.65,.38),60)
    for i in range(9):tree(d,100+i*125+r.randint(-30,30),H-100+r.randint(-30,40),r.uniform(1.2,2),hsv(h,.7,.3+r.random()*.2))
    return im
@sc
def mammoth(r):
    im=grad((190,225,250),(235,245,255));d=ImageDraw.Draw(im)
    d.polygon([(0,520),(250,230),(420,430),(600,250),(850,520)],fill=(215,230,245));d.polygon([(500,520),(820,300),(1050,200),(1200,430),(1200,520)],fill=(200,220,240))
    d.rectangle((0,520,W,H),fill=(245,250,255))
    c=(90,60,50);d.ellipse((330,370,830,640),fill=c);d.ellipse((260,400,520,640),fill=c)
    for x in (380,470,700,780):d.rectangle((x-25,560,x+25,730),fill=(70,45,40))
    d.polygon([(280,480),(180,600),(150,740),(210,740),(250,620),(330,560)],fill=c)
    d.arc((120,520,280,720),90,200,fill=(255,250,235),width=18);d.arc((200,540,340,720),100,190,fill=(255,250,235),width=16)
    circ(d,325,450,8,(255,255,255));d.polygon([(780,420),(850,440),(800,500)],fill=c)
    return im
@sc
def lizard(r):
    im=grad((240,215,160),(205,150,90));d=ImageDraw.Draw(im)
    circ(d,950,200,90,(255,240,190));hills(d,r,40,(150,110,70),50,560)
    c=(70,120,70);d.ellipse((330,460,800,590),fill=c);d.ellipse((730,470,900,570),fill=c)
    d.polygon([(330,520),(120,600),(80,640),(160,620),(340,570)],fill=c)
    for x in (430,700):d.polygon([(x,550),(x-70,640),(x-30,650),(x+30,590)],fill=(55,100,55))
    for x in range(380,800,35):d.polygon([(x,462),(x+15,430),(x+30,462)],fill=(40,80,40))
    circ(d,850,505,10,(255,230,80));circ(d,852,505,4,(0,0,0))
    for x,y in [(150,700),(980,690),(1050,640)]:d.ellipse((x-90,y-30,x+90,y+30),fill=(120,160,80))
    return im
@sc
def bird_(r):
    im=grad(hsv(.55,.5,1),hsv(.5,.2,1));d=ImageDraw.Draw(im)
    for x,y,s in [(250,220,70),(850,180,90)]:
        d.ellipse((x-s,y-s//3,x+s*2,y+s//3+10),fill=(255,255,255));d.ellipse((x+s//2,y-s//2,x+s*2,y+s//3),fill=(255,255,255))
    bird(d,520,380,3.0,(200,60,60),1)
    bird(d,950,560,1.6,(60,140,200),.8);bird(d,200,600,1.3,(240,170,40),.7)
    hills(d,r,150,(80,150,90),70,640)
    return im
SC['bird']=bird_
@sc
def space(r):
    im=grad((20,15,50),(70,30,90));d=ImageDraw.Draw(im);stars(d,r,120,H)
    circ(d,430,420,230,(210,100,60));circ(d,360,340,40,(180,75,45));circ(d,520,520,55,(180,75,45));circ(d,330,500,25,(180,75,45))
    d.arc((120,330,1000,520),200,340,fill=(240,200,150),width=8)
    circ(d,950,200,70,(240,220,170));circ(d,925,185,18,(220,195,140))
    d.polygon([(800,600),(900,540),(1060,540),(1130,600),(1100,640),(840,640)],fill=(210,215,225));circ(d,980,580,30,(120,200,240))
    return im
@sc
def city(r):
    h=r.choice([.6,.7,.55]);im=grad(hsv(h,.6,.6),hsv(h-.1,.5,1));d=ImageDraw.Draw(im)
    circ(d,950,250,110,(255,230,170))
    for layer,(col,y0) in enumerate([(hsv(h,.5,.4),420),(hsv(h,.6,.25),520)]):
        x=-20
        while x<W:
            w=r.randint(90,170);top=y0+r.randint(-120,100);d.rectangle((x,top,x+w,H),fill=col)
            for wy in range(top+20,H,40):
                for wx in range(x+14,x+w-20,32):
                    if r.random()<.55:d.rectangle((wx,wy,wx+14,wy+20),fill=(255,225,130))
            x+=w+r.randint(0,10)
    return im
@sc
def book(r):
    h=r.choice([.08,.1,.05]);im=grad(hsv(h,.35,1),hsv(h,.2,.92));d=ImageDraw.Draw(im)
    for x in (130,1070):
        d.rectangle((x-45,200,x+45,700),fill=(245,235,215));d.rectangle((x-65,180,x+65,215),fill=(230,215,190));d.rectangle((x-65,690,x+65,730),fill=(230,215,190))
        for k in (-25,0,25):d.line((x+k,225,x+k,680),fill=(215,200,175),width=4)
    d.polygon([(300,330),(600,380),(600,690),(300,640)],fill=(250,248,240),outline=hsv(h,.6,.5));d.polygon([(900,330),(600,380),(600,690),(900,640)],fill=(255,252,245),outline=hsv(h,.6,.5))
    d.polygon([(280,650),(600,705),(920,650),(920,675),(600,730),(280,675)],fill=hsv(h,.6,.45))
    for i in range(6):
        y=410+i*38;d.line((340,y-18+i*3,560,y+8),fill=(180,170,150),width=6);d.line((640,y+8,860,y-18+i*3),fill=(180,170,150),width=6)
    circ(d,600,190,70,hsv(h,.6,.9));circ(d,600,190,40,(255,240,200))
    return im
@sc
def food(r):
    im=grad((255,225,190),(250,190,150));d=ImageDraw.Draw(im)
    d.ellipse((200,520,1000,720),fill=(240,240,245));d.ellipse((260,540,940,700),fill=(255,255,255))
    d.polygon([(420,330),(780,330),(740,560),(460,560)],fill=(250,250,250),outline=(200,200,210));d.rectangle((440,345,760,410),fill=(190,110,50))
    d.arc((740,370,860,500),270,90,fill=(230,230,235),width=18)
    for x in (520,600,680):d.line((x,310,x+20,210),fill=(255,255,255),width=10)
    for x,y in [(150,260),(1030,300),(240,430),(990,470)]:d.ellipse((x-60,y-24,x+60,y+24),fill=(90,160,80));d.line((x-60,y,x+60,y),fill=(60,120,50),width=4)
    return im
@sc
def factory(r):
    im=grad((160,190,215),(235,240,245));d=ImageDraw.Draw(im)
    d.rectangle((0,600,W,H),fill=(90,100,110));d.rectangle((200,420,900,620),fill=(120,130,145))
    for x in (260,440):d.rectangle((x,220,x+70,420),fill=(150,95,80))
    for x,y,s in [(300,190,60),(350,120,80),(480,170,70),(560,90,90)]:circ(d,x,y,s,(255,255,255))
    for x in range(250,880,110):d.rectangle((x,470,x+70,540),fill=(250,230,150))
    for k in range(3):
        a=math.radians(k*120+90);cx,cy=1000+0,300
        pts=[(cx+120*math.cos(a+j*.4),cy+120*math.sin(a+j*.4)) for j in range(-2,3)]
        d.line(pts,fill=(60,170,90),width=24)
        e=pts[-1];d.polygon([e,(e[0]+30*math.cos(a+1.2),e[1]+30*math.sin(a+1.2)),(e[0]+30*math.cos(a-.2),e[1]+30*math.sin(a-.2))],fill=(60,170,90))
    return im
@sc
def stage(r):
    im=grad((90,20,50),(40,10,30));d=ImageDraw.Draw(im)
    d.polygon([(0,0),(330,0),(180,800),(0,800)],fill=(150,30,60));d.polygon([(1200,0),(870,0),(1020,800),(1200,800)],fill=(150,30,60))
    d.polygon([(600,0),(350,720),(850,720)],fill=(255,240,200,));d.rectangle((0,700,W,H),fill=(120,70,40))
    d.ellipse((350,650,850,760),fill=(255,230,170))
    d.ellipse((560,300,640,340),fill=(40,20,30))
    circ(d,600,290,26,(255,225,205));d.polygon([(600,320),(540,450),(660,450)],fill=(255,190,210));d.line((600,450,560,620),fill=(255,205,220),width=14);d.line((600,450,680,540),fill=(255,205,220),width=14)
    d.polygon([(540,450),(660,450),(760,480),(440,480)],fill=(255,190,210))
    return im
SC['stage']=stage
@sc
def sport(r):
    im=grad((120,200,250),(200,235,255));d=ImageDraw.Draw(im)
    d.rectangle((0,470,W,H),fill=(40,150,70))
    for i in range(0,W,150):d.rectangle((i,470,i+75,H),fill=(48,165,80))
    d.line((0,560,W,560),fill=(255,255,255),width=6);circ(d,600,650,70,(255,255,255),)
    d.rectangle((820,250,1120,480),outline=(255,255,255),width=10)
    for x in range(840,1120,40):d.line((x,260,x,470),fill=(235,240,245),width=3)
    for y in range(280,470,40):d.line((830,y,1110,y),fill=(235,240,245),width=3)
    circ(d,420,520,70,(255,255,255));
    for a in range(0,360,72):
        x=420+36*math.cos(math.radians(a));y=520+36*math.sin(math.radians(a));circ(d,int(x),int(y),14,(30,30,40))
    circ(d,420,520,16,(30,30,40))
    circ(d,200,230,60,(255,235,150));circ(d,200,230,60,(255,235,150))
    return im

@sc
def desert(r):
    h=r.choice([.09,.1,.07]);im=grad(hsv(h-.02,.4,1),hsv(h,.3,.97));d=ImageDraw.Draw(im)
    circ(d,880,240,100,(255,240,190))
    for i,c in enumerate([hsv(h,.5,.9),hsv(h,.6,.78),hsv(h,.7,.62)]):hills(d,r,i*70,c,amp=70,y0=470)
    x=250;d.rounded_rectangle((x-14,330,x+14,560),radius=14,fill=(60,130,80));d.rounded_rectangle((x-60,400,x-40,470),radius=10,fill=(60,130,80));d.rectangle((x-60,455,x-14,475),fill=(60,130,80));d.rounded_rectangle((x+40,380,x+60,450),radius=10,fill=(60,130,80));d.rectangle((x+14,440,x+60,460),fill=(60,130,80))
    return im
@sc
def coral(r):
    im=grad((20,120,170),(5,40,100));d=ImageDraw.Draw(im)
    for x in range(0,W,26):d.line((x,0,x+40,H),fill=(255,255,255,0))
    for _ in range(40):circ(d,r.randint(0,W),r.randint(0,H),r.randint(3,9),(150,210,235))
    d.rectangle((0,640,W,H),fill=(190,160,110))
    for x in range(60,W,110):
        col=r.choice([(250,110,120),(250,170,60),(200,90,200),(255,130,80)])
        for k in range(r.randint(3,5)):
            a=r.uniform(-.5,.5);d.line((x,680,x+a*200+r.randint(-20,20),680-r.randint(120,260)),fill=col,width=r.randint(14,24))
    for fx,fy,c in [(300,300,(255,170,40)),(800,250,(255,255,255)),(980,430,(255,120,60))]:
        d.ellipse((fx-50,fy-22,fx+50,fy+22),fill=c);d.polygon([(fx-45,fy),(fx-90,fy-28),(fx-90,fy+28)],fill=c);circ(d,fx+30,fy-5,5,(20,20,20))
    return im
@sc
def tablet(r):
    im=grad((235,215,175),(205,175,130));d=ImageDraw.Draw(im)
    d.rounded_rectangle((260,170,940,650),radius=40,fill=(190,140,95),outline=(130,90,55),width=8)
    for row in range(7):
        for k in range(r.randint(8,14)):
            x=310+k*46;y=230+row*58
            for j in range(r.randint(1,3)):d.polygon([(x+j*14,y),(x+j*14+10,y+4),(x+j*14+3,y+36)],fill=(120,80,45))
    return im
@sc
def plant(r):
    h=r.choice([.3,.33,.27]);im=grad(hsv(h,.35,1),hsv(h,.5,.8));d=ImageDraw.Draw(im)
    circ(d,950,200,90,(255,245,190));d.rectangle((0,640,W,H),fill=(110,80,50))
    d.line((600,640,600,330),fill=(50,120,50),width=18)
    for sgn in (-1,1):
        for k,(dx,dy,ln) in enumerate([(130,380,230),(210,470,260),(100,560,190)]):
            cx=600+sgn*dx;cy=dy;d.ellipse((cx-ln//2,cy-45,cx+ln//2,cy+45),fill=hsv(h,.7,.55+k*.08))
            d.line((600,640-k*90-90,cx,cy),fill=(40,100,40),width=6)
    for x in range(40,W,90):d.polygon([(x,640),(x-10,590),(x+4,600),(x+14,580),(x+12,640)],fill=(70,150,70))
    return im
@sc
def headphones(r):
    h=r.choice([.72,.78,.65]);im=grad(hsv(h,.5,.6),hsv(h-.08,.6,.95));d=ImageDraw.Draw(im)
    d.arc((330,160,870,700),180,360,fill=(250,250,255),width=36)
    for x in (320,880):d.rounded_rectangle((x-70,420,x+70,650),radius=60,fill=(250,250,255));d.rounded_rectangle((x-45,450,x+45,620),radius=40,fill=hsv(h,.7,.45))
    for k in range(4):d.arc((600-70-k*55,300-70-k*55,600+70+k*55,300+70+k*55),-40,40,fill=(255,255,255),width=6)
    return im
@sc
def water(r):
    im=grad((190,230,250),(120,190,140));d=ImageDraw.Draw(im)
    circ(d,200,200,80,(255,240,170));d.rectangle((0,520,W,H),fill=(150,110,70))
    for y in (560,640,720):d.rectangle((0,y,W,y+22),fill=(60,160,220))
    for x in range(100,W,200):d.polygon([(x,520),(x-30,420),(x+30,420)],fill=(70,150,70));d.polygon([(x,520),(x+60,430),(x+20,520)],fill=(90,170,80))
    for x,y in [(800,200),(900,300),(700,320)]:d.polygon([(x,y-50),(x-30,y+10),(x+30,y+10)],fill=(60,160,220));circ(d,x,y+10,30,(60,160,220))
    d.rectangle((600,470,640,530),fill=(90,90,100));d.rectangle((560,455,720,478),fill=(90,90,100))
    return im
@sc
def speech(r):
    h=r.choice([.55,.1,.95]);im=grad(hsv(h,.35,1),hsv(h,.5,.85));d=ImageDraw.Draw(im)
    d.rounded_rectangle((140,180,640,460),radius=70,fill=(255,255,255));d.polygon([(220,450),(190,560),(330,455)],fill=(255,255,255))
    d.rounded_rectangle((560,300,1060,580),radius=70,fill=hsv(h,.7,.55));d.polygon([(960,570),(990,670),(860,575)],fill=hsv(h,.7,.55))
    for i in range(3):circ(d,280+i*100,320,22,hsv(h,.6,.8));circ(d,720+i*100,440,22,(255,255,255))
    return im
@sc
def chart(r):
    h=r.choice([.58,.5,.62]);im=grad(hsv(h,.2,1),hsv(h,.3,.9));d=ImageDraw.Draw(im)
    d.line((180,200,180,640),fill=(60,70,90),width=6);d.line((180,640,1040,640),fill=(60,70,90),width=6)
    for i,v in enumerate([150,230,190,320,400]):d.rectangle((250+i*150,640-v,340+i*150,640),fill=hsv(h,.7,.4+i*.1))
    d.line([(250,520),(430,430),(580,470),(730,340),(880,260)],fill=(250,110,60),width=12)
    circ(d,880,260,18,(250,110,60));return im
@sc
def savanna(r):
    im=grad((255,200,130),(255,235,190));d=ImageDraw.Draw(im)
    circ(d,260,300,110,(255,170,90));d.rectangle((0,580,W,H),fill=(190,150,70));hills(d,r,0,(160,130,60),amp=30,y0=560)
    d.rectangle((900,330,916,590),fill=(80,55,35));d.ellipse((780,260,1040,350),fill=(70,120,60))
    d.rectangle((560,420,580,600),fill=(215,160,60));d.rectangle((620,420,640,600),fill=(215,160,60));d.ellipse((540,360,700,450),fill=(225,170,60))
    d.polygon([(540,395),(570,395),(520,230),(500,240)],fill=(225,170,60));d.ellipse((470,205,540,255),fill=(225,170,60))
    for _ in range(14):x,y=r.randint(555,690),r.randint(375,435);circ(d,x,y,9,(150,90,30))
    return im
@sc
def mountain(r):
    h=r.choice([.6,.55,.65]);im=grad(hsv(h,.3,1),hsv(h,.2,.95));d=ImageDraw.Draw(im)
    circ(d,900,220,85,(255,245,200))
    d.polygon([(0,700),(250,320),(450,700)],fill=hsv(h,.5,.55));d.polygon([(300,700),(620,240),(960,700)],fill=hsv(h,.6,.42));d.polygon([(620,240),(560,340),(620,320),(680,350)],fill=(255,255,255))
    d.polygon([(700,700),(1000,380),(1200,700)],fill=hsv(h,.5,.5));d.rectangle((0,680,W,H),fill=(60,110,80))
    pts=[(300,770),(500,700),(520,740),(760,690),(900,730)];d.line(pts,fill=(255,240,200),width=8)
    for x,y in pts:circ(d,x,y,12,(250,110,60))
    return im
@sc
def web(r):
    im=grad((30,40,70),(60,90,130));d=ImageDraw.Draw(im)
    c=(600,400)
    for k in range(12):a=k*math.pi/6;d.line((c[0],c[1],c[0]+560*math.cos(a),c[1]+560*math.sin(a)),fill=(235,240,250),width=3)
    for rad in range(60,420,60):
        pts=[(c[0]+rad*math.cos(k*math.pi/6),c[1]+rad*math.sin(k*math.pi/6)) for k in range(13)];d.line(pts,fill=(235,240,250),width=3)
    for x,y in [(350,350),(760,520),(620,250)]:circ(d,x,y,6,(255,255,255))
    d.ellipse((580,380,620,420),fill=(20,20,30))
    return im
def title_wrap(d,txt,ft,mw):
    c='';L=[]
    for w in txt.split():
        x=(c+' '+w).strip()
        if d.textlength(x,font=ft)<=mw:c=x
        else:L.append(c);c=w
    L.append(c);return L

reg('forest',[141,148,150]);reg('city',[142,145]);reg('book',[143,146]);reg('sea',[144,147]);reg('brain',[149]);reg('food',[151])
reg('chart',[152,174,168]);reg('brain',[153,175,180]);reg('speech',[154,157,186]);reg('factory',[155,181]);reg('stage',[156]);reg('space',[158]);reg('mammoth',[159]);reg('desert',[160,176]);reg('book',[161,162]);reg('mountain',[163,169]);reg('forest',[164]);reg('food',[165]);reg('savanna',[166,167]);reg('plant',[170,179]);reg('bird',[171]);reg('coral',[172]);reg('tablet',[173]);reg('headphones',[177]);reg('music',[178,183]);reg('web',[182]);reg('water',[26]);reg('sport',[27]);reg('desert',[187]);reg('brain',[188]);reg('plant',[189]);reg('city',[190]);reg('book',[191]);reg('savanna',[192])
reg('space',[198,203]);reg('factory',[201]);reg('city',[202]);reg('factory',[199]);reg('brain',[200]);reg('city',[193]);reg('mountain',[194]);reg('coral',[195]);reg('speech',[196]);reg('music',[197])
os.makedirs(R+'/cards/single',exist_ok=True)
for n,title in items:
    if os.path.exists(R+'/cards/single/test-%02d.jpg'%n) and not os.environ.get('ALL'):continue
    r=random.Random(n*131);im=SC[M.get(n,'city')](r).convert('RGBA')
    ov=Image.new('RGBA',(W,H),(0,0,0,0));od=ImageDraw.Draw(ov)
    for y in range(int(H*.58),H):od.line((0,y,W,y),fill=(8,15,35,int(240*((y-H*.58)/(H*.42))**1.0)))
    im=Image.alpha_composite(im,ov);d=ImageDraw.Draw(im)
    tag='IELTS READING PASSAGE'
    ft=ImageFont.truetype(FS,34);tw=d.textlength(tag,font=ft)
    d.rounded_rectangle((36,36,36+tw+44,100),radius=32,fill=(255,255,255,235));d.text((58,48),tag,font=ft,fill=(30,64,175))
    sz=70
    while True:
        f=ImageFont.truetype(FB,sz);L=title_wrap(d,title,f,W-100)
        if len(L)<=3 and len(L)*sz*1.15<=240:break
        sz-=4
    y=H-60-int(len(L)*sz*1.15)
    for l in L:
        d.text((52,y+3),l,font=f,fill=(0,0,0,150));d.text((50,y),l,font=f,fill=(255,255,255));y+=int(sz*1.15)
    im.convert('RGB').resize((600,400),Image.LANCZOS).save(R+'/cards/single/test-%02d.jpg'%n,quality=86,optimize=True)

reg('book',[152,161,162]);reg('brain',[153,154,157]);reg('factory',[155]);reg('stage',[156]);reg('space',[158]);reg('forest',[159,164,166,167,170]);reg('sea',[160]);reg('city',[163,168,169]);reg('food',[165])
reg('mammoth',[204,205]);reg('food',[206,207,209,213]);reg('brain',[208,212,217,218,221,229,230]);reg('sea',[210,223]);reg('mountain',[211,226,227]);reg('city',[214,215,231]);reg('stage',[216,222]);reg('factory',[219,225,224]);reg('forest',[220])
reg('sea',[232]);reg('space',[233,235]);reg('city',[234]);reg('brain',[236])
reg('stage',[237,240]);reg('book',[238,242]);reg('food',[239,241]);reg('brain',[243]);reg('space',[244])
