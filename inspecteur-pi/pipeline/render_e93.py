from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#093'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
SKIN=rgb('#F1C39B'); SACK=rgb('#9C7A4A'); PAPER=rgb('#F3E6CF'); LCD=rgb('#06170C'); LCDG=rgb('#7CFF9B')
def frac(dd,cx,y,a,b,col,size=20):
    T(dd,a,cx,y,size+3,'press',size,col,align='c')
    w=max(len(a),len(b))*size+8
    box(dd,cx-w/2,y+size+5,w,3,fill=col)
    T(dd,b,cx,y+size+10,size+3,'press',size,col,align='c')

def lcd(dd,cx,y,txt,col=LCDG,size=18):
    w=len(txt)*size+30; h=size+26
    box(dd,cx-w/2,y,w,h,fill=LCD,border=CREAM,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-w/2+4,y+4,w-8,h-8,fill=LCD,border=rgb('#1E5A33'),bw=1)
    T(dd,txt,cx,y+13,size+3,'press',size,col,align='c')
    return h
def sunmoon(dd,t):
    disc(dd,62,166,18,GOLD,DARK,2)
    for i in range(8):
        a=i*math.pi/4+t; box(dd,62+math.cos(a)*27-2,166+math.sin(a)*27-2,5,5,fill=GOLD)
    disc(dd,250,166,18,rgb('#DDE6FF'),DARK,2); disc(dd,258,160,15,rgb('#0B1022'))
def warn(dd,cx,y,k=1.0):
    dd.polygon([((cx)*S,(y)*S),((cx+44*k)*S,(y+76*k)*S),((cx-44*k)*S,(y+76*k)*S)],fill=GOLD,outline=DARK,width=3*S)
    T(dd,'!',cx,y+26*k,40*k,'press',int(36*k),DARK,align='c')
HEADS_={'s1':[('Un compteur avance ',CREAM),('seconde par seconde',GOLD)],
 's2':[('Il affiche ',CREAM),('un million',GOLD),(' : combien de jours',CREAM),(NB+'?',CREAM)],
 's3':[('Il affiche ',CREAM),('un milliard',CORAL),(' : combien d’années',CREAM),(NB+'?',CREAM)],
 's4':[('Ton ',CREAM),('instinct',GOLD),(' va te piéger',CREAM)],
 'q':[('Alors, ',CREAM),('c’est combien',GOLD),(NB+'?',CREAM)],
 'r0':[('La ',CREAM),('réponse',GOLD),(NB+'!',CREAM)],
 'r1':[('Un jour : ',CREAM),('86 400 secondes',GOLD)],
 'r2':[('Un million : ',CREAM),('11 jours et demi',GOLD)],
 'r3':[('Un milliard : ',CREAM),('1 000 fois plus',CORAL)],
 'r4':[('Mille milliards : ',CREAM),('31 000 ans',GOLD)],
 'r5':[('Mille fois plus, ',CREAM),('pas un peu plus',GOLD),(NB+'!',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            n=int(lt*1.1)+1
            lcd(dd,cx,112,'0 000 %03d'%n,LCDG,20)
            lbl(dd,cx,176,'SECONDES',CREAM,11)
            insp(dd,cx,346,t,3.8)
            tagc(dd,cx,364,'UNE SECONDE À LA FOIS',GOLD)
        elif key=='s2':
            lcd(dd,cx,106,'1 000 000',GOLD,20)
            stamp(dd,cx,192,'COMBIEN DE JOURS ?',CREAM,13)
            numcard(dd,cx,226,'UNE SEMAINE ?',CYAN,12)
            numcard(dd,cx,278,'UN MOIS ?',CORAL,12)
            tagc(dd,cx,364,'UN MILLION DE SECONDES',GOLD)
        elif key=='s3':
            lcd(dd,cx,106,'1 000 000 000',CORAL,16)
            stamp(dd,cx,192,'COMBIEN D’ANNÉES ?',CREAM,12)
            numcard(dd,cx,226,'UNE SEULE ?',CYAN,12)
            numcard(dd,cx,278,'DIX ?',GOLD,12)
            tagc(dd,cx,364,'UN MILLIARD DE SECONDES',CORAL)
        elif key=='s4':
            warn(dd,cx,104,1.6)
            if blink(t): star(dd,48,150,t,5); star(dd,266,150,t+1,5)
            insp(dd,cx,350,t,3.2)
            tagc(dd,cx,364,'ATTENTION AU PIÈGE',RED)
        elif key=='q':
            qm(dd,cx,92,t,GOLD,34)
            numcard(dd,cx,148,'1 MILLION = ? JOURS',GOLD,11)
            numcard(dd,cx,198,'1 MILLIARD = ? ANS',CORAL,11)
            insp(dd,cx,350,t,3.4)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,94,1.3)
            numcard(dd,cx,184,'11 JOURS ET DEMI',GOLD,14)
            numcard(dd,cx,240,'PRESQUE 32 ANS',CORAL,14)
            if blink(t): star(dd,40,210,t,5); star(dd,274,210,t+1,5)
            tagc(dd,cx,364,'MILLION, PUIS MILLIARD',GOLD)
        elif key=='r1':
            box(dd,cx-62,104,124,118,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            box(dd,cx-62,104,124,26,fill=CORAL,border=DARK,bw=3)
            T(dd,'1 JOUR',cx,112,16,'press',12,CREAM,align='c')
            T(dd,'24 H',cx,152,30,'press',24,DARK,align='c')
            sunmoon(dd,t)
            numcard(dd,cx,248,'86 400 S',GOLD,22)
            tagc(dd,cx,364,'UN JOUR = 86 400 SECONDES',GOLD)
        elif key=='r2':
            numcard(dd,cx,104,'1 000 000 S',CORAL,17)
            arrow_d(dd,cx,150,18,CREAM)
            numcard(dd,cx,172,'÷ 86 400',CYAN,14)
            arrow_d(dd,cx,212,18,CREAM)
            if lt>0.6:
                numcard(dd,cx,234,'11 JOURS ET DEMI',GOLD,13)
            for i in range(12):
                x=cx-132+i*22
                full=i<11
                box(dd,x,296,18,18,fill=GOLD if full else CARD,border=DARK,bw=2)
                if i==11 and lt>0.6: box(dd,x+2,298,7,14,fill=GOLD)
            tagc(dd,cx,364,'UN PEU PLUS DE 11 JOURS',GOLD)
        elif key=='r3':
            numcard(dd,cx,104,'1 MILLIARD S',CORAL,17)
            arrow_d(dd,cx,150,18,CREAM)
            if lt>0.4: lbl(dd,cx+72,151,'x 1 000',GOLD,11)
            numcard(dd,cx,172,'11 574 JOURS',GOLD,17)
            arrow_d(dd,cx,216,18,CREAM)
            if lt>1.0: numcard(dd,cx,238,'PRESQUE 32 ANS',CORAL,15)
            tagc(dd,cx,364,'UNE VIE ENTIÈRE DE SECONDES',CORAL)
        elif key=='r4':
            numcard(dd,cx,108,'1 000 000 000 000 S',CORAL,11)
            arrow_d(dd,cx,152,18,CREAM)
            if lt>0.5: numcard(dd,cx,176,'PLUS DE 31 000 ANS',GOLD,14)
            lbl(dd,cx,262,'BIEN AVANT LES PYRAMIDES',CREAM,10)
            if blink(t): star(dd,44,230,t,5); star(dd,270,230,t+1,5)
            tagc(dd,cx,364,'MILLE MILLIARDS DE SECONDES',GOLD)
        elif key=='r5':
            barrow(dd,0,'UN MILLION DE SECONDES','11 JOURS',0.012,GOLD,True)
            barrow(dd,1,'UN MILLIARD DE SECONDES','32 ANS',ease(min(1,lt/1.2)),CORAL)
            if lt>1.3: stamp(dd,cx,236,'1 000 FOIS PLUS',GOLD,14)
            insp(dd,cx,350,t,3.0)
            tagc(dd,cx,364,'PAS UN PEU PLUS',CORAL)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#093'
    def fn(lay,dd):
        T(dd,'UN MILLIARD',SW/2,6,50,'anton',44,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DE SECONDES = ? ANS',SW/2,56,40,'anton',31,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        lcd(dd,SW/2,128,'1 000 000 000',LCDG,16)
        numcard(dd,SW/2,194,'COMBIEN D’ANNÉES ?',CORAL,12)
        insp(dd,SW/2,350,t,4.0)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TON INSTINCT VA SE TROMPER"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#094','ENREGISTRE L’ÉNIGME')
