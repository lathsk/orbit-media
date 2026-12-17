from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#106'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

def money(n): return f'{n:,}'.replace(',',' ')
def coinstack(dd,x,base,n,col=GOLD):
    for i in range(n): box(dd,x-16,base-9*(i+1),32,8,fill=col,border=DARK,bw=1)
def offer(dd,y,letter,l1,l2,col,show2=True):
    box(dd,14,y,284,86,fill=CARD,border=col,bw=3,shadow=(4,4,BLACK))
    box(dd,14,y,46,86,fill=col); T(dd,letter,37,y+29,30,'press',24,DARK,align='c')
    T(dd,l1,180,y+17,20,'press',12,CREAM,align='c')
    if show2:
        T(dd,l2,180,y+49,16,'press',10,col,align='c')
def yearcard(dd,y,title,a,b,showa,showb,diff=False):
    lbl(dd,SW/2,y,title,CREAM,11)
    for x,name,v,col,sh in ((84,'A',a,GOLD,showa),(228,'B',b,CYAN,showb)):
        box(dd,x-68,y+26,136,70,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
        T(dd,name,x,y+36,16,'press',13,col,align='c')
        T(dd,money(v) if sh else '?',x,y+64,22,'press',15,CREAM,align='c')
HEADS_={'s1':[('Deux ',CREAM),('offres de salaire',GOLD)],
 's2':[('A : ',GOLD),('+1\u00a0000\u00a0€ chaque année',CREAM)],
 's3':[('B : ',CYAN),('+250\u00a0€ chaque semestre',CREAM)],
 'q':[('Laquelle rapporte ',CREAM),('le plus',GOLD),(NB+'?',CREAM)],
 'r0':[('La ',CREAM),('B',CYAN),(NB+'! Et ',CREAM),('tous les ans',GOLD)],
 'r1':[('Année 1 : B paie ',CREAM),('en deux fois',CYAN)],
 'r2':[('Année 1 : B gagne de ',CREAM),('250\u00a0€',GOLD)],
 'r3':[('Année 2 : encore ',CREAM),('250\u00a0€ de plus',GOLD)],
 'r4':[('Chaque semestre : ',CREAM),('+500\u00a0€\u00a0en\u00a0un\u00a0an',CYAN)],
 'r5':[('2 semestres = ',CREAM),('+1\u00a0000\u00a0€ par an',GOLD),(', comme A',CREAM)],
 'r6':[('Mais B a ',CREAM),('de l’avance',CYAN),(' dès le début',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            for x,l,col in ((64,'A',GOLD),(248,'B',CYAN)):
                if lt>(0.4 if l=='A' else 1.0):
                    box(dd,x-40,160,80,100,fill=CREAM,border=col,bw=4,shadow=(4,4,BLACK))
                    T(dd,l,x,178,40,'press',32,DARK,align='c')
                    for i in range(3): box(dd,x-26,226+i*9,52,4,fill=rgb('#8A93C0'))
            insp(dd,cx,344,t,3.8)
            tagc(dd,cx,364,'UNE SEULE À CHOISIR',GOLD)
        elif key=='s2':
            offer(dd,104,'A','20 000 € / AN','ANNUEL : +1 000 €',GOLD,lt>2.0)
            for i,(x,n) in enumerate(((70,4),(156,5),(242,6))):
                if lt>0.4+i*0.8:
                    coinstack(dd,x,320,n); lbl(dd,x,328,'AN %d'%(i+1),GOLD,10)
            tagc(dd,cx,364,'UNE HAUSSE PAR AN',GOLD)
        elif key=='s3':
            offer(dd,104,'B','10 000 € / 6 MOIS','PAR SEMESTRE : +250 €',CYAN,lt>2.0)
            for i in range(6):
                if lt>0.4+i*0.55:
                    x=34+i*49; coinstack(dd,x,320,2+i,CYAN); lbl(dd,x,328,'S%d'%(i+1),CYAN,9)
            tagc(dd,cx,364,'UNE HAUSSE TOUS LES 6 MOIS',CYAN)
        elif key=='q':
            offer(dd,100,'A','20 000 € / AN','+1 000 € PAR AN',GOLD)
            offer(dd,200,'B','10 000 € / 6 MOIS','+250 € PAR SEMESTRE',CYAN)
            if blink(t): qm(dd,cx,306,t,CORAL,34)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            disc(dd,cx,206,84,rgb('#1C3346'))
            box(dd,cx-52,150,104,112,fill=CYAN,border=CREAM,bw=4,shadow=(4,4,BLACK)); T(dd,'B',cx,176,70,'press',56,DARK,align='c')
            if lt>0.5: stamp(dd,cx,318,'CHAQUE ANNÉE',GOLD,13)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            yearcard(dd,110,'ANNÉE 1',20000,20250,lt>0.9,False)
            if lt>2.4: numcard(dd,228,226,'10 000',CYAN,13)
            if lt>3.6: T(dd,'+',228,268,20,'press',16,CREAM,align='c'); numcard(dd,228,294,'10 250',CYAN,13)
            tagc(dd,cx,364,'2 SEMESTRES, 2 PAIES',CYAN)
        elif key=='r2':
            yearcard(dd,110,'ANNÉE 1',20000,20250,True,True)
            if lt>0.9: stamp(dd,cx,262,'B : +250 €',GOLD,15)
            insp(dd,cx,346,t,2.6)
            tagc(dd,cx,364,'10 000 + 10 250 = 20 250',CYAN)
        elif key=='r3':
            yearcard(dd,110,'ANNÉE 2',21000,21250,lt>0.8,lt>2.0)
            if lt>2.6: stamp(dd,cx,262,'B : +250 €',GOLD,15)
            insp(dd,cx,346,t,2.6)
            tagc(dd,cx,364,'10 500 + 10 750 = 21 250',CYAN)
        elif key=='r4':
            for j,(y,name,v1,v2) in enumerate(((112,'SEMESTRE 1',10000,10500),(226,'SEMESTRE 2',10250,10750))):
                if lt<j*1.4: continue
                lbl(dd,cx,y,name,CREAM,10)
                numcard(dd,66,y+30,money(v1),CREAM,11); arrow_r(dd,134,y+47,44,GOLD); numcard(dd,246,y+30,money(v2),CYAN,11)
                lbl(dd,66,y+74,'AN 1',GREY,9); lbl(dd,246,y+74,'AN 2',CYAN,9)
                if lt>j*1.4+0.7: lbl(dd,156,y+74,'+500',GOLD,11)
            tagc(dd,cx,364,'COMPARE AVEC UN AN AVANT',GOLD)
        elif key=='r5':
            numcard(dd,cx,122,'500 + 500',CYAN,18)
            arrow_d(dd,cx,172,26,CREAM)
            if lt>0.6: numcard(dd,cx,208,'B : +1 000 €',CYAN,15)
            if lt>1.4: numcard(dd,cx,270,'A : +1 000 €',GOLD,15)
            tagc(dd,cx,364,'MÊME HAUSSE ANNUELLE',GOLD)
        elif key=='r6':
            lbl(dd,cx,104,'TOTAL PAR AN',CREAM,11)
            for i,(a,b) in enumerate(((20000,20250),(21000,21250),(22000,22250))):
                if lt<i*0.45: continue
                y=134+i*60
                lbl(dd,34,y+12,'AN %d'%(i+1),CREAM,9)
                numcard(dd,116,y,money(a),GOLD,11); numcard(dd,238,y,money(b),CYAN,11)
            if lt>1.3: stamp(dd,cx,330,'B TOUJOURS DEVANT',CYAN,12)
            tagc(dd,cx,364,'+250 € CHAQUE ANNÉE',CYAN)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#106'
    def fn(lay,dd):
        T(dd,'+1 000 € PAR AN',SW/2,8,44,'anton',34,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'OU +250 € / 6 MOIS ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        offer(dd,108,'A','20 000 € / AN','+1 000 € PAR AN',GOLD)
        offer(dd,202,'B','10 000 € / 6 MOIS','+250 € PAR SEMESTRE',CYAN)
        qm(dd,SW/2,297,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="LAQUELLE CHOISIS-TU ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#107','ENVOIE-LA À QUELQU’UN')
