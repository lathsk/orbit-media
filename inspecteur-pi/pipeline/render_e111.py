from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#111'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import math
GRN=rgb('#8FE3A0')
def tile(dd,x,y,w,h,txt,col,fs=14,fill=CARD,tc=None):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,tc or col,align='c')
def coin(dd,cx,cy,r,letter,col=GOLD):
    disc(dd,cx,cy,r,col,DARK,3); disc(dd,cx,cy,r-6,None,DARK,2)
    T(dd,letter,cx,cy-r*0.36,int(r*0.9),'press',int(r*0.7),DARK,align='c')
def arrow_h(dd,x,y,w,col):
    arrow_r(dd,x,y,w,col)
HEADS_={'s1':[('Tu reçois ',CREAM),('100\u00a0€',GOLD)],
 's2':[('Pile\u00a0: ',CREAM),('+ 50\u00a0%',GRN)],
 's3':[('Face\u00a0: ',CREAM),('- 40\u00a0%',CORAL)],
 's4':[('Tu rejoues ',CREAM),('100 fois',CYAN)],
 'q':[('Que devient ',CREAM),('ton argent',GOLD),(NB+'?',CREAM)],
 'r0':[('Tu perds ',CREAM),('presque toujours',GOLD),(NB+'!',CREAM)],
 'r1':[('Pile + face\u00a0: ',CREAM),('90\u00a0€',GOLD)],
 'r2':[('1,5 x 0,6 ',CREAM),('= 0,9',GOLD)],
 'r3':[('Chaque paire\u00a0: ',CREAM),('- 10\u00a0%',CORAL)],
 'r4':[('Après ',CREAM),('100 lancers',CYAN)],
 'r5':[('En ',CREAM),('moyenne',GOLD),(', ça monte',CREAM)],
 'r6':[('Quelques ',CREAM),('chanceux',CORAL)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def chain(dd,y,seq,cols,lt,t0):
    # seq: [(label,val,col)], tuiles 100 -> x -> y
    pass
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            numcard(dd,cx,140,'100 €',GOLD,40)
            coin(dd,cx-60,262,30,'P',GOLD); coin(dd,cx+60,262,30,'F',CREAM)
            tagc(dd,cx,364,'TU REÇOIS 100 €',GOLD)
        elif key=='s2':
            coin(dd,cx,158,44,'P',GOLD)
            tile(dd,28,236,100,50,'100 €',CREAM,16)
            arrow_h(dd,140,260,34,GRN)
            if lt>0.5: tile(dd,184,236,100,50,'150 €',GRN,16)
            if lt>0.5: lbl(dd,cx,300,'+ 50 %',GRN,11)
            tagc(dd,cx,364,'PILE : + 50 %',GRN)
        elif key=='s3':
            coin(dd,cx,158,44,'F',CREAM)
            tile(dd,28,236,100,50,'100 €',CREAM,16)
            arrow_h(dd,140,260,34,CORAL)
            if lt>0.9: tile(dd,184,236,100,50,'60 €',CORAL,16)
            if lt>0.9: lbl(dd,cx,300,'- 40 %',CORAL,11)
            tagc(dd,cx,364,'FACE : - 40 %',CORAL)
        elif key=='s4':
            for i in range(10):
                if lt>i*0.14:
                    coin(dd,34+i*27.5,150+(i%2)*14,11,'P' if i%2==0 else 'F',GOLD if i%2==0 else CREAM)
            if lt>0.8: numcard(dd,cx,214,'x 100',CYAN,36)
            if lt>1.3: lbl(dd,cx,300,'TOUT L’ARGENT REMIS EN JEU',CREAM,8)
            tagc(dd,cx,364,'100 LANCERS DE SUITE',CYAN)
        elif key=='q':
            tile(dd,28,118,76,36,'100 €',GOLD,13)
            T(dd,'x100',cx+30,126,20,'press',14,CYAN,align='c')
            qm(dd,262,121,t,CORAL,24)
            arrow_h(dd,112,134,32,CREAM)
            for i,(l,txt,col,fs) in enumerate((('A','TU DEVIENS RICHE',GRN,11),('B','TU PERDS PRESQUE TOUJOURS',CORAL,9),('C','ÇA S’ÉQUILIBRE',CYAN,11))):
                if lt>[0.1,1.3,3.1][i]:
                    y=176+i*46
                    box(dd,16,y,280,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,16,y,38,38,fill=col); T(dd,l,35,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,175,y+13,16,'press',fs,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'B',GOLD,48)
            if lt>0.4: stamp(dd,cx,254,'PRESQUE TOUJOURS',CORAL,11)
            tagc(dd,cx,364,'RÉPONSE B',GOLD)
        elif key=='r1':
            def row(y,ops,col1,col2,fin_lt):
                tile(dd,16,y,76,46,'100 €',CREAM,13) if lt>1.9 else None
                for j,(txt,val,c) in enumerate(ops):
                    xg=92+j*110
                    if lt>1.9+0.45*(j+1)-(0 if j==0 else 0.1):
                        T(dd,txt,xg+17,y+17,12,'press',8,c,align='c')
                        arrow_h(dd,xg+2,y+23,30,c)
                    xt=124+j*110 if j==0 else 234
                tile(dd,16,y,76,46,'100 €',CREAM,13) if lt<=1.9 and False else None
            # ligne 1 : pile puis face ; ligne 2 : face puis pile
            rows=[(130,'PILE','FACE',('+50%',GRN),('-40%',CORAL),'150 €',GRN),(220,'FACE','PILE',('-40%',CORAL),('+50%',GRN),'60 €',CORAL)]
            for (y,a_,b_,o1,o2,mid,mc) in rows:
                if lt>0.0: lbl(dd,cx,y-20,a_+' PUIS '+b_,CREAM,8)
                if lt>2.5: tile(dd,10,y,74,46,'100 €',CREAM,12)
                if lt>2.7: T(dd,o1[0],101,y+8,10,'press',7,o1[1],align='c'); arrow_h(dd,86,y+26,30,o1[1])
                if lt>3.0: tile(dd,118,y,74,46,mid,mc,12)
                if lt>3.4: T(dd,o2[0],211,y+8,10,'press',7,o2[1],align='c'); arrow_h(dd,196,y+26,30,o2[1])
                if lt>3.9: tile(dd,228,y,74,46,'90 €',GOLD,12)
            if lt>4.3: lbl(dd,cx,296,'MÊME RÉSULTAT : 90 €',GOLD,9)
            tagc(dd,cx,364,'DANS N’IMPORTE QUEL ORDRE',GOLD)
        elif key=='r2':
            if lt>0.1: tile(dd,8,150,82,56,'x 1,5',GRN,13)
            if lt>0.9: tile(dd,115,150,82,56,'x 0,6',CORAL,13)
            if lt>2.4: tile(dd,222,150,82,56,'x 0,9',GOLD,13)
            if lt>0.8: T(dd,'x',102,168,16,'press',12,CREAM,align='c')
            if lt>2.0: T(dd,'=',209,168,16,'press',12,CREAM,align='c')
            if lt>3.0: lbl(dd,cx,240,'100 € x 0,9 = 90 €',CREAM,10)
            tagc(dd,cx,364,'0,9 : MOINS DE 1',GOLD)
        elif key=='r3':
            coin(dd,cx-50,168,32,'P',GOLD); coin(dd,cx+50,168,32,'F',CREAM)
            T(dd,'+',cx,160,24,'press',20,CREAM,align='c')
            if lt>0.4: numcard(dd,cx,232,'- 10 %',CORAL,36)
            tagc(dd,cx,364,'CHAQUE PAIRE : - 10 %',CORAL)
        elif key=='r4':
            for i in range(100):
                x=36+(i%10)*24; y=120+(i//10)*19
                if lt<1.4: c=CREAM if lt>i*0.012 else None
                else: c=CORAL if i<86 else CYAN
                if c: box(dd,x,y,20,15,fill=c,border=DARK,bw=1)
            if lt>1.4: lbl(dd,cx,326,'86 PERDENT SUR 100',CORAL,9)
            tagc(dd,cx,364,'ILS ONT MOINS DE 100 €',CORAL)
        elif key=='r5':
            numcard(dd,cx,170,'+ 5 %',GRN,40)
            if blink(t): arrow_d(dd,cx,128,36,GRN) if False else None
            poly(dd,[(cx-26,150),(cx,114),(cx+26,150)],GRN,DARK) if blink(t) else poly(dd,[(cx-26,146),(cx,110),(cx+26,146)],GRN,DARK)
            if lt>0.6: lbl(dd,cx,264,'EN MOYENNE',CREAM,10)
            tagc(dd,cx,364,'LA MOYENNE MONTE',GRN)
        elif key=='r6':
            hs=[6,4,9,5,7,4,170,6,8,5,4,7]
            for i,h in enumerate(hs):
                x=22+i*23; y0=308
                if h>100:
                    hh=max(10,h*min(1,lt/1.0))
                    box(dd,x,y0-hh,19,hh,fill=GOLD,border=DARK,bw=2)
                else: box(dd,x,y0-h,19,h,fill=CORAL)
            box(dd,14,310,284,3,fill=DIM)
            if lt>1.0:
                for i in range(12): box(dd,14+i*24,274,14,3,fill=GRN)
                lbl(dd,70,246,'MOYENNE',GRN,8)
            if lt>0.9: lbl(dd,cx+30,128,'QUELQUES CHANCEUX',GOLD,8)
            tagc(dd,cx,364,'TIRÉE PAR QUELQUES CHANCEUX',CORAL)
        elif key=='r8':
            x=cx-38; y=120
            poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#111'
    def fn(lay,dd):
        T(dd,'CE PARI TE REND',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'RICHE, OU PAS ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        coin(dd,SW/2-62,170,40,'P',GOLD); coin(dd,SW/2+62,170,40,'F',CREAM)
        T(dd,'+50 %',SW/2-62,222,18,'press',12,GRN,align='c'); T(dd,'-40 %',SW/2+62,222,18,'press',12,CORAL,align='c')
        qm(dd,SW/2,128,t,CORAL,26)
        numcard(dd,SW/2,262,'100 €',GOLD,22)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="100 FOIS DE SUITE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#112','ENREGISTRE CETTE ÉNIGME')
