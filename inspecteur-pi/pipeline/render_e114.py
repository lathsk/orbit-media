from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#114'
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

SEQ=[27, 82, 41, 124, 62, 31, 94, 47, 142, 71, 214, 107, 322, 161, 484, 242, 121, 364, 182, 91, 274, 137, 412, 206, 103, 310, 155, 466, 233, 700, 350, 175, 526, 263, 790, 395, 1186, 593, 1780, 890, 445, 1336, 668, 334, 167, 502, 251, 754, 377, 1132, 566, 283, 850, 425, 1276, 638, 319, 958, 479, 1438, 719, 2158, 1079, 3238, 1619, 4858, 2429, 7288, 3644, 1822, 911, 2734, 1367, 4102, 2051, 6154, 3077, 9232, 4616, 2308, 1154, 577, 1732, 866, 433, 1300, 650, 325, 976, 488, 244, 122, 61, 184, 92, 46, 23, 70, 35, 106, 53, 160, 80, 40, 20, 10, 5, 16, 8, 4, 2, 1]
PEAK=max(SEQ); NST=len(SEQ)-1
CX0,CX1,CY0,CY1=24,288,320,140
def cpt(i,v): return (CX0+(CX1-CX0)*i/NST, CY0-(CY0-CY1)*v/PEAK)
def chart(dd,upto,col=CYAN,fall_col=None,w=3):
    pts=[cpt(i,SEQ[i]) for i in range(int(upto)+1)]
    if upto<NST and int(upto)<NST:
        f=upto-int(upto); a=cpt(int(upto),SEQ[int(upto)]); b=cpt(int(upto)+1,SEQ[int(upto)+1]); pts.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f))
    pk=SEQ.index(PEAK)
    for i in range(len(pts)-1):
        c=col if (fall_col is None or i<pk) else fall_col
        line(dd,pts[i],pts[i+1],c,w)
    return pts[-1]
def axes(dd):
    box(dd,CX0-4,CY0+2,CX1-CX0+8,3,fill=DIM); box(dd,CX0-4,CY1-6,3,CY0-CY1+8,fill=DIM)
HEADS_={'s1':[('On part de ',CREAM),('27',GOLD)],
 's2':[('Pair\u00a0? ',CREAM),('÷ 2',CYAN)],
 's3':[('Impair\u00a0? ',CREAM),('x 3, puis + 1',CORAL)],
 's4':[('On recommence ',CREAM),('jusqu’à 1',GOLD)],
 'q':[('Combien ',CREAM),('d’étapes',GOLD),(NB+'?',CREAM)],
 'r0':[('Plus de cent',GOLD),(NB+'!',CREAM)],
 'r1':[('Il grimpe jusqu’à ',CREAM),('9 232',CORAL)],
 'r2':[('Plus de ',CREAM),('300 fois',GOLD),(' plus haut',CREAM)],
 'r3':[('Puis il ',CREAM),('retombe à 1',CYAN)],
 'r4':[('La suite de ',CREAM),('Syracuse',GOLD)],
 'r5':[('Plus d’un ',CREAM),('milliard de milliards',GOLD)],
 'r6':[('Prouvée\u00a0? ',CREAM),('Par personne',CORAL)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            tile(dd,cx-70,150,140,100,'27',GOLD,64)
            if lt>0.6: lbl(dd,cx,284,'UN PETIT NOMBRE',CREAM,10)
            tagc(dd,cx,364,'ON PART DE 27',GOLD)
        elif key=='s2':
            tile(dd,28,170,100,64,'10',CREAM,28); arrow_h(dd,140,198,40,CYAN)
            T(dd,'÷ 2',160,178,16,'press',12,CYAN,align='c') if False else None
            if lt>0.5:
                T(dd,'÷ 2',160,164,16,'press',12,CYAN,align='c'); tile(dd,188,170,96,64,'5',CYAN,28)
            lbl(dd,cx,286,'PAIR : ON DIVISE PAR 2',CYAN,10)
            tagc(dd,cx,364,'SI C’EST PAIR : ÷ 2',CYAN)
        elif key=='s3':
            tile(dd,28,170,100,64,'5',CREAM,28); arrow_h(dd,140,198,40,CORAL)
            if lt>0.6:
                T(dd,'x3 +1',160,164,16,'press',10,CORAL,align='c'); tile(dd,188,170,96,64,'16',CORAL,28)
            lbl(dd,cx,286,'IMPAIR : X 3, PUIS + 1',CORAL,10)
            tagc(dd,cx,364,'SI C’EST IMPAIR : X 3 + 1',CORAL)
        elif key=='s4':
            vals=['27','82','41','124','...','1']
            cols=[GOLD,CREAM,CREAM,CREAM,DIM,GRN]
            for i,(v,c) in enumerate(zip(vals,cols)):
                if lt>i*0.35:
                    x=10+i*50
                    tile(dd,x,176,44,44,v,c,10 if len(v)<4 else 9)
                    if i<5 and lt>i*0.35+0.15 : T(dd,'>',x+47,189,14,'press',10,DIM,align='c')
            if lt>2.2: lbl(dd,cx,262,'JUSQU’À ARRIVER À 1',GRN,10)
            tagc(dd,cx,364,'ON RECOMMENCE JUSQU’À 1',GRN)
        elif key=='q':
            tile(dd,28,124,84,44,'27',GOLD,22); arrow_h(dd,120,140,40,CREAM)
            tile(dd,168,124,116,44,'? ÉTAPES',CORAL,13)
            if lt>0.5: opt(dd,184,'A','UNE VINGTAINE',CORAL,12)
            if lt>1.9: opt(dd,230,'B','UNE CINQUANTAINE',CYAN,10)
            if lt>3.5: opt(dd,276,'C','PLUS DE 100',GOLD,12)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'C',GOLD,48)
            if lt>0.4: stamp(dd,cx,254,'111 ÉTAPES',GOLD,14)
            tagc(dd,cx,364,'RÉPONSE C',GOLD)
        elif key=='r1':
            axes(dd)
            g=min(1,lt/1.9); end=chart(dd,NST*g*0.69+0.0 if False else min(SEQ.index(PEAK),NST)*g,CYAN)
            disc(dd,end[0],end[1],5,GOLD,DARK,2)
            if g>=1: lbl(dd,end[0]-6,end[1]-18,'9 232',CORAL,11)
            lbl(dd,CX0+16,CY0+22,'27',GOLD,9)
            tagc(dd,cx,364,'IL GRIMPE JUSQU’À 9 232',CORAL)
        elif key=='r2':
            box(dd,70,300,60,6,fill=DIM)
            box(dd,92,292,16,8,fill=GOLD,border=DARK,bw=1)
            h=max(6,min(1,lt/1.0)*172)
            box(dd,190,300-h,44,h,fill=CORAL,border=DARK,bw=2)
            lbl(dd,100,318,'27',GOLD,10); lbl(dd,212,318,'9 232',CORAL,10)
            if lt>1.2: stamp(dd,92,170,'x 342',GOLD,16)
            tagc(dd,cx,364,'PLUS DE 300 FOIS PLUS HAUT',GOLD)
        elif key=='r3':
            axes(dd)
            chart(dd,NST,CYAN,CORAL)
            pk=cpt(SEQ.index(PEAK),PEAK); disc(dd,pk[0],pk[1],5,GOLD,DARK,2)
            if lt>0.5:
                e=cpt(NST,1); disc(dd,e[0],e[1],6,GRN,DARK,2); lbl(dd,e[0]-4,e[1]-22,'1',GRN,12)
            tagc(dd,cx,364,'PUIS IL RETOMBE À 1',CYAN)
        elif key=='r4':
            vals=['27','...','9232','...','1']
            cols=[GOLD,DIM,CORAL,DIM,GRN]
            for i,(v,c) in enumerate(zip(vals,cols)):
                x=12+i*58
                if lt>i*0.3: tile(dd,x,170,52,46,v,c,10 if len(v)<4 else 8)
            if lt>1.4: stamp(dd,cx,262,'SUITE DE SYRACUSE',GOLD,11)
            tagc(dd,cx,364,'LA SUITE DE SYRACUSE',GOLD)
        elif key=='r5':
            box(dd,52,130,208,134,fill=CARD,border=CYAN,bw=3,shadow=(3,3,BLACK)); box(dd,64,142,184,100,fill=rgb('#0B1230'),border=EDGE,bw=2)
            box(dd,120,264,72,10,fill=DIM)
            if lt>0.3: T(dd,'1 000 000 000',cx,158,14,'press',11,GRN,align='c')
            if lt>0.6: T(dd,'000 000 000 +',cx,184,14,'press',11,GRN,align='c')
            if lt>1.2: T(dd,'TOUS > 1',cx,212,14,'press',12,CREAM,align='c')
            if lt>1.6: check(dd,cx,306,16,6,GRN)
            tagc(dd,cx,364,'TESTÉ PAR ORDINATEUR',CYAN)
        elif key=='r6':
            T(dd,'?',cx,130,100,'press',74,CORAL,align='c',shadow=(5,5,BLACK))
            if lt>0.5: stamp(dd,cx,254,'PAS DE PREUVE',CORAL,12)
            tagc(dd,cx,364,'PERSONNE NE SAIT LE PROUVER',CORAL)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#114'
    def fn(lay,dd):
        T(dd,'CE CALCUL SIMPLE',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'FINIT-IL VITE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        tile(dd,SW/2-52,120,104,76,'27',GOLD,46)
        T(dd,'PAIR : ÷ 2',SW/2,214,16,'press',11,CYAN,align='c'); T(dd,'IMPAIR : x 3 + 1',SW/2,236,16,'press',11,CORAL,align='c')
        qm(dd,SW/2,266,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="COMBIEN D’ÉTAPES JUSQU’À 1 ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#115','ENVOIE-LA À QUELQU’UN')
