from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#109'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import math
def tile(dd,x,y,w,h,txt,col,fs=14,fill=CARD,tc=None):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,tc or col,align='c')
def stairs(dd,x0,yb,n,w,h,col=CYAN,k=None,hl=None):
    for i in range(n if k is None else min(n,k)):
        c=GOLD if hl==i else col
        box(dd,x0+i*w,yb-(i+1)*h,w,(i+1)*h,fill=CARD,border=c,bw=2)
FIB=[1,2,3,5,8,13,21,34,55,89]
def fibgrid(dd,y0,k,hl=None):
    for i in range(min(10,k)):
        x=14+(i%5)*58; y=y0+(i//5)*52
        tile(dd,x,y,52,42,str(FIB[i]),GOLD if hl==i else (CYAN if i<3 else CORAL),15)
def sumrow(dd,y,seq):
    w=27; x0=SW/2-len(seq)*w/2
    for i,v in enumerate(seq):
        tile(dd,x0+i*w,y,w-3,30,str(v),CYAN if v==1 else CORAL,13)
HEADS_={'s1':[('Un escalier ',CREAM),('de 10 marches',GOLD)],
 's2':[('Un pas = ',CREAM),('1 ou 2 marches',CYAN)],
 's3':[('De combien de ',CREAM),('façons',GOLD),(' monter',CREAM),(NB+'?',CREAM)],
 'q':[('Combien de ',CREAM),('façons',GOLD),(NB+'?',CREAM)],
 'r0':[('89 ',GOLD),('façons',CREAM),(NB+'!',CREAM)],
 'r1':[('Petits escaliers\u00a0: ',CREAM),('on compte',CYAN)],
 'r2':[('Le dernier pas\u00a0: ',CREAM),('1 ou 2 marches',GOLD)],
 'r3':[('Chaque nombre\u00a0: ',CREAM),('somme des deux d’avant',CORAL)],
 'r4':[('Dix marches\u00a0: ',CREAM),('89 façons',GOLD)],
 'r5':[('La suite de ',CREAM),('Fibonacci',CYAN)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            stairs(dd,21,312,10,27,15,CYAN,k=int(1+lt*6))
            if lt>1.5: lbl(dd,cx,128,'10 MARCHES',CREAM,11)
            tagc(dd,cx,364,'UN ESCALIER DE 10 MARCHES',GOLD)
        elif key=='s2':
            tile(dd,40,150,100,70,'1',CYAN,36); tile(dd,172,150,100,70,'2',CORAL,36)
            lbl(dd,90,244,'MARCHE',CYAN,11); lbl(dd,222,244,'MARCHES',CORAL,11)
            T(dd,'OU',cx,178,20,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'UN PAS = 1 OU 2 MARCHES',CYAN)
        elif key=='s3':
            rows=[[2,2,2,2,2],[1,2,2,2,2,1],[1,1,1,1,1,1,1,1,1,1]]
            for i,r in enumerate(rows):
                if lt>0.3+i*0.6: sumrow(dd,126+i*52,r)
            if lt>1.9 and blink(t): qm(dd,cx,290,t,CORAL,30)
            tagc(dd,cx,364,'DE COMBIEN DE FAÇONS ?',GOLD)
        elif key=='q':
            stairs(dd,86,176,10,14,9,CYAN)
            for i,(l,txt,col) in enumerate((('A','20 FAÇONS',CORAL),('B','55 FAÇONS',GOLD),('C','89 FAÇONS',CYAN))):
                if lt>[0.3,1.3,2.8][i]:
                    y=190+i*46-0
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+12,16,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'89',cx,128,110,'press',80,GOLD,align='c',shadow=(5,5,BLACK))
            T(dd,'FAÇONS',cx,222,30,'press',20,CREAM,align='c')
            if lt>0.4: stamp(dd,cx,276,'RÉPONSE C',CYAN,15)
            tagc(dd,cx,364,'89 FAÇONS DE MONTER',GOLD)
        elif key=='r1':
            for i,(a,b) in enumerate(((1,1),(2,2),(3,3))):
                if lt>[0.0,1.6,3.3][i]:
                    y=126+i*62
                    stairs(dd,40,y+44,a,18,12,CYAN)
                    T(dd,'%d MARCHE%s'%(a,'S' if a>1 else ''),150,y+8,14,'press',10,CREAM)
                    T(dd,'= %d FAÇON%s'%(b,'S' if b>1 else ''),150,y+24,14,'press',10,GOLD)
            tagc(dd,cx,364,'1, 2, 3 FAÇONS',CYAN)
        elif key=='r2':
            tile(dd,30,134,110,46,'+1 MARCHE',CYAN,9) if lt>0.0 else None
            if lt>1.0: tile(dd,172,134,110,46,'+2 MARCHES',CORAL,9)
            if lt>2.2:
                tile(dd,36,214,56,46,'3',CYAN,20); T(dd,'+',110,229,24,'press',20,CREAM,align='c')
                tile(dd,130,214,56,46,'2',CORAL,20); T(dd,'=',208,229,24,'press',20,CREAM,align='c')
                if lt>3.0: tile(dd,226,214,56,46,'5',GOLD,20)
                lbl(dd,cx,284,'POUR 4 MARCHES',CREAM,10)
            tagc(dd,cx,364,'ON ADDITIONE LES DEUX CAS',GOLD)
        elif key=='r3':
            ths=[0,0.55,1.1,1.8,2.4,3.1]
            k=3+sum(1 for x in ths if lt>=x)
            fibgrid(dd,128,k)
            tagc(dd,cx,364,'SOMME DES DEUX D’AVANT',CORAL)
        elif key=='r4':
            fibgrid(dd,128,10,hl=9)
            if lt>0.3: stamp(dd,cx,262,'10 MARCHES = 89',GOLD,13)
            tagc(dd,cx,364,'DIX MARCHES : 89 FAÇONS',GOLD)
        elif key=='r5':
            numcard(dd,cx,146,'FIBONACCI',CYAN,24)
            for i,v in enumerate((1,1,2,3,5,8)):
                tile(dd,24+i*44,214,40,38,str(v),CORAL,14)
            if lt>0.6: lbl(dd,cx,290,'1 · 1 · 2 · 3 · 5 · 8 · 13 …',CREAM,10)
            tagc(dd,cx,364,'LA SUITE DE FIBONACCI',CYAN)
        elif key=='r8':
            x=cx-38; y=120
            poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#109'
    def fn(lay,dd):
        T(dd,'ESCALIER DE 10 MARCHES',SW/2,8,40,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMBIEN DE FAÇONS ?',SW/2,48,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        stairs(dd,21,300,10,27,17,CYAN)
        tile(dd,34,112,36,34,'1',CYAN,14); T(dd,'OU',90,122,16,'press',11,CREAM,align='c'); tile(dd,112,112,36,34,'2',CORAL,14)
        qm(dd,SW/2+4,150,t,CORAL,30)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="UN OU DEUX PAS À LA FOIS"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#110','ENREGISTRE CETTE ÉNIGME')
