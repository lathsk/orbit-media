from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#113'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import math
GRN=rgb('#8FE3A0')
ANTC=rgb('#E8864A'); ROPEC=rgb('#FF7A59'); ROPEL=rgb('#FFB59E')
def tile(dd,x,y,w,h,txt,col,fs=14,fill=CARD,tc=None):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,tc or col,align='c')
def opt(dd,y,l,txt,col,fs=11):
    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
    T(dd,txt,180,y+13,16,'press',fs,CREAM,align='c')
def arrow_h(dd,x,y,w,col): arrow_r(dd,x,y,w,col)
def sendicon(dd,cx):
    bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
def savicon(dd,cx):
    x=cx-38; y=120
    poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)

def ant(dd,x,y,t,k=1.0,col=ANTC,walk=True):
    ph=math.sin(t*9)*2.0*k if walk else 0
    for i,dx in enumerate((-4,1,6)):
        s=1 if (i%2==0) else -1
        line(dd,(x+dx*k,y-6*k),(x+(dx+s*3)*k+ph*0.5*s,y),DARK,3)
    disc(dd,x-9*k,y-8*k,6*k,col,DARK,2); disc(dd,x,y-9*k,4.2*k,col,DARK,2); disc(dd,x+8*k,y-11*k,4.4*k,col,DARK,2)
    line(dd,(x+10*k,y-14*k),(x+15*k,y-20*k),DARK,2); line(dd,(x+8*k,y-15*k),(x+10*k,y-22*k),DARK,2)
    disc(dd,x+10*k,y-11.5*k,1.3*k,CREAM)
def rope(dd,x0,x1,y,fill_to=None,col=ROPEC):
    box(dd,x0,y,x1-x0,9,fill=col,border=DARK,bw=2)
    xx=x0+8
    while xx<x1-4:
        box(dd,xx,y+2,3,5,fill=ROPEL); xx+=14
    if fill_to is not None and fill_to>x0:
        box(dd,x0,y,fill_to-x0,9,fill=CYAN,border=DARK,bw=2)
        xx=x0+8
        while xx<fill_to-4:
            box(dd,xx,y+2,3,5,fill=rgb('#C9F3FF')); xx+=14
def flagpole(dd,x,y,col=GOLD):
    box(dd,x,y-34,4,44,fill=CREAM,border=DARK,bw=1); poly(dd,[(x+4,y-34),(x+24,y-26),(x+4,y-18)],col,DARK)
def post(dd,x,y): box(dd,x-3,y-14,6,36,fill=CREAM,border=DARK,bw=2)
RX0,RX1=22,286
HEADS_={'s1':[('Une fourmi, une corde ',CREAM),('élastique',GOLD)],
 's2':[('Elle avance de ',CREAM),('1 cm par seconde',CYAN)],
 's3':[('Chaque seconde, ',CREAM),('+ 1 km',CORAL),(' de corde',CREAM)],
 'q':[('Va-t-elle ',CREAM),('arriver',GOLD),(NB+'?',CREAM)],
 'r0':[('Oui, ',CREAM),('elle arrive',GOLD),(NB+'!',CREAM)],
 'r1':[('La corde s’étire ',CREAM),('plus vite',CORAL)],
 'r2':[('La corde ',CREAM),('l’emporte',CYAN),(' avec elle',CREAM)],
 'r3':[('La ',CREAM),('première seconde',GOLD)],
 'r4':[('Puis ',CREAM),('la moitié',GOLD),(', un tiers…',CREAM)],
 'r5':[('Une somme ',CREAM),('sans fin',GOLD)],
 'r6':[('Plus de ',CREAM),('43 000 chiffres',CORAL)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            rope(dd,RX0,RX1,226); post(dd,RX0,226); flagpole(dd,RX1-2,226)
            ant(dd,RX0+22,226,t,1.6,walk=False)
            if lt>0.8: lbl(dd,cx,270,'1 KILOMÈTRE',GOLD,12)
            if lt>0.3: lbl(dd,RX1-6,176,'BOUT',GOLD,8)
            tagc(dd,cx,364,'UNE CORDE DE 1 KILOMÈTRE',GOLD)
        elif key=='s2':
            rope(dd,RX0,RX1,226); post(dd,RX0,226); flagpole(dd,RX1-2,226)
            ant(dd,RX0+22+lt*3,226,t,1.6)
            arrow_h(dd,RX0+60,170,50,CYAN)
            lbl(dd,cx,276,'1 CM / SECONDE',CYAN,12)
            tagc(dd,cx,364,'UN CENTIMÈTRE PAR SECONDE',CYAN)
        elif key=='s3':
            rows=[(130,86,'1 KM'),(196,172,'2 KM'),(262,264,'3 KM')]
            for i,(y,w,lab) in enumerate(rows):
                if lt>i*1.0+0.1:
                    rope(dd,RX0,RX0+w,y); post(dd,RX0,y)
                    ant(dd,RX0+14+i*6,y,t,1.0,walk=False)
                    lbl(dd,RX0+w+(18 if w<200 else -2),y-(0 if w<200 else 22),lab,CORAL,9) if w<200 else lbl(dd,RX0+w-24,y-22,lab,CORAL,9)
            if lt>2.2: stamp(dd,cx,336,'+ 1 KM CHAQUE SECONDE',CORAL,9)
            tagc(dd,cx,364,'ELLE S’ÉTIRE SANS ARRÊT',CORAL)
        elif key=='q':
            rope(dd,36,276,138); post(dd,36,138); flagpole(dd,272,138)
            ant(dd,56,138,t,1.0)
            if blink(t): qm(dd,cx,150,t,CORAL,18)
            if lt>0.2: opt(dd,206,'A','JAMAIS',CORAL,13)
            if lt>0.9: opt(dd,258,'B','OUI, UN JOUR',CYAN,12)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'B',cx,126,100,'press',74,CYAN,align='c',shadow=(5,5,BLACK))
            if lt>0.4: stamp(dd,cx,252,'ELLE ARRIVE AU BOUT',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key=='r1':
            lbl(dd,cx,128,'LA CORDE',CORAL,10)
            L=min(1,lt/1.2)
            box(dd,RX0,146,int(10+250*L),12,fill=CORAL,border=DARK,bw=2)
            if L>0.9: T(dd,'+ 1 KM / S',cx,166,16,'press',12,CORAL,align='c')
            lbl(dd,cx,218,'LA FOURMI',CYAN,10)
            box(dd,RX0,236,3,12,fill=CYAN,border=DARK,bw=1)
            if lt>1.3: T(dd,'1 CM / S',cx-80,256,16,'press',12,CYAN,align='c')
            if lt>2.2: stamp(dd,cx,318,'LA CORDE GAGNE',GOLD,10)
            tagc(dd,cx,364,'LA CORDE S’ÉTIRE PLUS VITE',CORAL)
        elif key=='r2':
            g=min(1,max(0,(lt-0.5)/2.2)); w=100+170*g
            f=0.30
            rope(dd,RX0,RX0+w,236,fill_to=RX0+f*w); post(dd,RX0,236)
            ant(dd,RX0+f*w,236,t,1.5,walk=False)
            if lt>0.1: lbl(dd,cx,136,'LA PART PARCOURUE',CYAN,10)
            if lt>0.2: lbl(dd,cx,162,'RESTE LA MÊME',CYAN,10)
            if g>0.9: lbl(dd,cx,288,'ELLE NE RÉTRÉCIT JAMAIS',GOLD,9)
            tagc(dd,cx,364,'LA FOURMI EST EMPORTÉE',CYAN)
        elif key=='r3':
            rope(dd,RX0,RX1,200); post(dd,RX0,200)
            box(dd,RX0,200,5,9,fill=CYAN)
            ant(dd,RX0+14,200,t,1.3,walk=False)
            tile(dd,cx-110,246,220,48,'1 / 100 000',GOLD,16)
            if lt>0.5: lbl(dd,cx,314,'DE LA CORDE',CREAM,9)
            tagc(dd,cx,364,'PREMIÈRE SECONDE',GOLD)
        elif key=='r4':
            rowsv=[('SEC. 1','1 / 100 000',0.0,GOLD),('SEC. 2','1 / 200 000',0.3,CREAM),('SEC. 3','1 / 300 000',1.7,CREAM),('SEC. 4','1 / 400 000',2.6,CREAM)]
            for i,(a,b,th,c) in enumerate(rowsv):
                if lt>th:
                    y=122+i*48
                    box(dd,24,y,264,40,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
                    T(dd,a,60,y+13,16,'press',10,DIM if False else CYAN,align='c'); T(dd,b,198,y+13,16,'press',12,c,align='c')
            tagc(dd,cx,364,'1/100 000 x (1, 1/2, 1/3, 1/4…)',GOLD) if False else tagc(dd,cx,364,'PUIS LA MOITIÉ, UN TIERS...',GOLD)
        elif key=='r5':
            lbl(dd,cx,138,'1 + 1/2 + 1/3 + 1/4 + ...',CREAM,9)
            g=min(1,lt/3.4)
            box(dd,24,200,264,34,fill=CARD,border=EDGE,bw=3)
            box(dd,26,202,int(260*g),30,fill=GRN)
            for p in (0.25,0.5,0.75): box(dd,24+264*p-1,236,2,8,fill=DIM)
            lbl(dd,24+20,256,'0',CREAM,9); lbl(dd,24+264-26,256,'100 %',GOLD,9)
            if lt>3.3: stamp(dd,cx,308,'ELLE ARRIVE : 100 %',GRN,10)
            tagc(dd,cx,364,'UNE SOMME SANS FIN',GRN)
        elif key=='r6':
            tile(dd,cx-130,150,260,62,'43 000+',CORAL,30)
            if lt>0.6: lbl(dd,cx,236,'CHIFFRES, EN SECONDES',CREAM,10)
            if lt>1.8: lbl(dd,cx,284,'L’UNIVERS N’Y SUFFIRAIT PAS',GOLD,8)
            tagc(dd,cx,364,'DES SECONDES, À PERTE DE VUE',CORAL)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#113'
    def fn(lay,dd):
        T(dd,'CETTE FOURMI',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ARRIVERA-T-ELLE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        rope(dd,26,282,240); post(dd,26,240); flagpole(dd,278,240)
        ant(dd,50,240,t,1.9)
        arrow_r(dd,170,180,60,CORAL); lbl(dd,200,152,'+ 1 KM / S',CORAL,9)
        qm(dd,SW/2,276,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="ELLE AVANCE, LA CORDE S’ÉTIRE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^(\u00a0[?!]|,)',tx)
        if m and out:
            out[-1]=(out[-1][0]+m.group(1),out[-1][1]); tx=tx[m.end():]
        if tx: out.append((tx,c))
    return out
HEADS={k:_glue(v) for k,v in HEADS_.items()}
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def make_decide2():
    ns=dict(vars(R14))
    src=inspect.getsource(R14.decide).replace('COMMENTE TON PLAN','RÉPONDS EN COMMENTAIRE').replace("[('Écris ton idée en ',CREAM),('commentaire',CORAL),(' !',CREAM)]","[('Écris ta ',CREAM),('réponse',CORAL),(' en commentaire !',CREAM)]").replace('def decide','def decide_')
    exec(src,ns)
    return lambda n,t,ft=None: ns['decide_'](n,t,ft)
def make_end2(num_next,pill):
    ns=dict(vars(R14))
    src=inspect.getsource(R14.end).replace("bulb(d,262,150,True,k=1.3,t=t,gk=1.0)","star(d,262,176,t,8)").replace("'#010 >>'","'%s >>'"%num_next).replace("'PARTAGE LA VIDÉO À UN AMI'",repr(pill)).replace('def end','def end_')
    ns['star']=star
    exec(src,ns)
    return lambda level,t: ns['end_'](level,t)
decide=make_decide2()
end=make_end2('#114','ENREGISTRE CETTE ÉNIGME')
