from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#101'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB=' '
def nlbl(dd,x,y,txt,col=CREAM,size=9):
    f=F('press',size); w=tw(txt,f,0)+12; box(dd,x-w/2,y,w,18,fill=CARD,border=col,bw=2); T(dd,txt,x-w/2+6,y+4,size+3,'press',size,col)
def hands(dd,cx,cy,r,hh,mm,col=CREAM,mcol=CORAL):
    disc(dd,cx,cy,r+4,DARK); disc(dd,cx,cy,r,col)
    for i in range(12):
        a=i*math.pi/6; dd.line([((cx+(r-6)*math.sin(a))*S,(cy-(r-6)*math.cos(a))*S),((cx+(r-1)*math.sin(a))*S,(cy-(r-1)*math.cos(a))*S)],fill=DARK,width=3*S)
    ah=(hh%12+mm/60)*math.pi/6; am=mm*math.pi/30
    dd.line([(cx*S,cy*S),((cx+r*0.5*math.sin(ah))*S,(cy-r*0.5*math.cos(ah))*S)],fill=DARK,width=4*S)
    dd.line([(cx*S,cy*S),((cx+r*0.8*math.sin(am))*S,(cy-r*0.8*math.cos(am))*S)],fill=mcol,width=3*S)
    disc(dd,cx,cy,3,DARK)
def stopped(dd,cx,cy,r,hl=False,t=0):
    if hl and blink(t): disc(dd,cx,cy,r+9,GOLD)
    hands(dd,cx,cy,r,3,0)
def slow(dd,cx,cy,r,t,rate=1.0,hl=False,start=(3,0)):
    if hl and blink(t): disc(dd,cx,cy,r+9,GOLD)
    m=(start[1]-t*rate*9)%60
    hands(dd,cx,cy,r,start[0],m)
def letter(dd,cx,y,ch,col):
    box(dd,cx-13,y,26,24,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,ch,cx,y+4,18,'press',14,col,align='c')
HEADS_={'s1':[('Chez l’inspecteur : ',CREAM),('deux horloges',GOLD)],
 's2':[('La première est ',CREAM),('arrêtée',CORAL),(' depuis des années',CREAM)],
 's3':[('La seconde ',CREAM),('retarde',CYAN),(' d’une minute par jour',CREAM)],
 's4':[('L’arrêtée est ',CREAM),('cassée',CORAL),(', c’est sûr',CREAM)],
 's5':[('L’autre n’est jamais loin de ',CREAM),('la bonne heure',GOLD)],
 's6':[('Laquelle est ',CREAM),('juste',GOLD),(' le plus souvent'+NB+'?',CREAM)],
 'q':[('Arrêtée, ',CREAM),('retardataire',CYAN),(' ou ',CREAM),('pareil',GOLD),(NB+'?',CREAM)],
 'r0':[('L’horloge ',CREAM),('arrêtée',GOLD),(' gagne'+NB+'!',CREAM)],
 'r1':[('Juste ',CREAM),('deux fois',GOLD),(' par jour',CREAM)],
 'r2':[('Le cadran : ',CREAM),('12 heures',CYAN),(' seulement',CREAM)],
 'r3':[('L’autre perd ',CREAM),('1 minute',CORAL),(' par jour',CREAM)],
 'r4':[('Pour être juste : perdre ',CREAM),('12 heures',GOLD)],
 'r5':[('720 jours',CORAL),(', presque ',CREAM),('2 ans',GOLD)],
 'r6':[('1 fois tous les 2 ans',CORAL),(' contre ',CREAM),('2 par jour',GOLD)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            stopped(dd,84,190,50); slow(dd,228,190,50,t,0.4)
            letter(dd,84,108,'A',CREAM); letter(dd,228,108,'B',CYAN)
            tagc(dd,cx,364,'DEUX HORLOGES, UN DÉFI',GOLD)
        elif key=='s2':
            stopped(dd,cx,180,66,hl=True,t=t)
            if lt>0.7: stamp(dd,cx,290,'ARRÊTÉE',RED,16)
            tagc(dd,cx,364,'ELLE NE BOUGE PLUS',CORAL)
        elif key=='s3':
            slow(dd,cx,170,66,t,1.0)
            numcard(dd,cx,262,'-1 MIN',CYAN,22)
            if lt>0.9: lbl(dd,cx,322,'PAR JOUR',CREAM,11)
            tagc(dd,cx,364,'ELLE PREND DU RETARD',CYAN)
        elif key=='s4':
            stopped(dd,cx,170,60)
            if lt>0.5: cross(dd,cx,170,34,9,RED)
            insp(dd,cx,346,t,2.6) if False else None
            tagc(dd,cx,364,'ELLE EST CASSÉE',CORAL)
        elif key=='s5':
            slow(dd,cx,170,60,t,0.5)
            if lt>0.6: numcard(dd,cx,262,'À PEU PRÈS',CYAN,14)
            tagc(dd,cx,364,'PRESQUE À L’HEURE',CYAN)
        elif key=='s6':
            stopped(dd,84,180,50); slow(dd,228,180,50,t,0.4)
            qm(dd,cx,262,t,GOLD,40)
            tagc(dd,cx,364,'LA PLUS SOUVENT JUSTE ?',GOLD)
        elif key=='q':
            stopped(dd,84,150,36); slow(dd,228,150,36,t,0.4)
            qm(dd,cx,128,t,GOLD,28)
            for y,txt,col,at_ in ((222,'A : ARRÊTÉE',CREAM,0.2),(266,'B : QUI RETARDE',CYAN,1.1),(310,'C : PAREIL',CORAL,1.8)):
                if lt>at_: numcard(dd,cx,y,txt,col,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            stopped(dd,cx,150,50)
            stamp(dd,cx,236,'LA GAGNANTE',GOLD,16)
            insp(dd,cx,346,t,3.4)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            stopped(dd,cx,140,40)
            # frise de 24 h
            box(dd,28,236,256,10,fill=GREY,border=DARK,bw=2)
            for i,l in enumerate(('0H','6H','12H','18H','24H')):
                x=28+i*64; box(dd,x-1,230,3,22,fill=CREAM); lbl(dd,x,254,l,CREAM,8)
            for x,l,at_ in ((28+256*3/24,'3H',0.3),(28+256*15/24,'15H',1.1)):
                if lt>at_: disc(dd,x,241,9,GOLD,DARK,2); lbl(dd,x,206,l,GOLD,9)
            if lt>1.6: numcard(dd,cx,296,'2 FOIS',GOLD,16)
            tagc(dd,cx,364,'JUSTE 2 FOIS PAR JOUR',GOLD)
        elif key=='r2':
            hands(dd,cx,150,50,3,0)
            for i in range(12):
                pass
            if lt>0.5: numcard(dd,cx,236,'12 HEURES',CYAN,16)
            if lt>1.6: lbl(dd,cx,300,'MATIN  +  SOIR',CREAM,11)
            tagc(dd,cx,364,'DOUZE HEURES SEULEMENT',CYAN)
        elif key=='r3':
            slow(dd,cx,150,50,t,1.2)
            numcard(dd,cx,236,'-1 MIN',CORAL,22)
            lbl(dd,cx,300,'CHAQUE JOUR',CREAM,11)
            tagc(dd,cx,364,'ELLE PERD 1 MINUTE',CORAL)
        elif key=='r4':
            slow(dd,cx,136,40,t,3.0)
            numcard(dd,cx,214,'12 H',GOLD,20)
            arrow_d(dd,cx,262,22,CREAM)
            if lt>1.2: numcard(dd,cx,290,'720 MIN',CORAL,20)
            tagc(dd,cx,364,'12 H = 720 MINUTES',GOLD)
        elif key=='r5':
            numcard(dd,cx,104,'720 JOURS',CORAL,18)
            n=int(min(1,lt/2.2)*720)
            for i in range(720):
                r,c=divmod(i,40); x=20+c*7; y=164+r*7
                box(dd,x,y,5,5,fill=(GOLD if i<n else rgb('#1C2440')))
            if lt>1.2: stamp(dd,cx,326,'2 ANS',GOLD,16)
            tagc(dd,cx,364,'PRESQUE DEUX ANS',GOLD)
        elif key=='r6':
            for x,ttl,sub,col,fn_ in ((84,'ARRÊTÉE','2 / JOUR',GOLD,0),(228,'RETARD','1 / 2 ANS',CORAL,1)):
                (stopped(dd,x,160,42) if fn_==0 else slow(dd,x,160,42,t,0.6))
                lbl(dd,x,220,ttl,col,10)
                numcard(dd,x,252,sub,col,11)
            if lt>1.0: stamp(dd,cx,330,'ARRÊTÉE GAGNE',GOLD,13)
            tagc(dd,cx,364,'DEUX FOIS PAR JOUR !',GOLD)
        elif key=='r8':
            bx=cx-30; by=108
            box(dd,bx,by,60,84,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.polygon([((bx)*S,(by)*S),((bx+60)*S,(by)*S),((bx+60)*S,(by+84)*S),((bx+30)*S,(by+64)*S),((bx)*S,(by+84)*S)],fill=CORAL,outline=DARK)
            T(dd,'#101',cx,by+16,12,'press',8,CREAM,align='c')
            insp(dd,cx,346,t,4.4)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#101'
    def fn(lay,dd):
        T(dd,'HORLOGE ARRÊTÉE',SW/2,6,42,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'OU QUI RETARDE ?!',SW/2,48,46,'anton',32,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        stopped(dd,84,214,60); slow(dd,228,214,60,t,0.4)
        letter(dd,84,128,'A',CREAM); letter(dd,228,128,'B',CYAN)
        stamp(dd,SW/2,326,'LAQUELLE EST JUSTE ?',CORAL,12)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TU VAS TE TROMPER"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^( [?!]|,)',tx)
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
end=make_end2('#102','ENREGISTRE CETTE ÉNIGME')
