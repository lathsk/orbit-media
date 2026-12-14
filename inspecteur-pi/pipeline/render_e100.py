from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#100'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')

NB=' '

NARROW=rgb('#FF7A59'); WIDE=rgb('#3E6FB0'); SHORT=rgb('#FFD23F'); NODE=rgb('#121830')
GREEN=rgb('#4CC36B')
def line_(dd,a,b,w,col): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=w*S)
def flow(dd,pts,t,n,col=CREAM,speed=0.45):
    L=[math.hypot(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1]) for i in range(len(pts)-1)]; tot=sum(L)
    for j in range(n):
        d=((j/n+t*speed)%1.0)*tot
        for i,l in enumerate(L):
            if d<=l:
                x=pts[i][0]+(pts[i+1][0]-pts[i][0])*d/l; y=pts[i][1]+(pts[i+1][1]-pts[i][1])*d/l
                box(dd,x-4,y-3,9,7,fill=col,border=DARK,bw=1); break
            d-=l
def nlbl(dd,x,y,txt,col=CREAM,size=9):
    f=F('press',size); w=tw(txt,f,0)+12; box(dd,x-w/2,y,w,18,fill=CARD,border=col,bw=2); T(dd,txt,x-w/2+6,y+4,size+3,'press',size,col)
def net(dd,t,cy=206,h=92,short=False,hl=(),lab=('N/100','45','45','N/100'),show=(1,1,1,1),cars=None,carcol=CREAM):
    A=(34,cy); B_=(278,cy); C=(156,cy-h); D=(156,cy+h)
    E=((A,C,NARROW,7),(C,B_,WIDE,18),(A,D,WIDE,18),(D,B_,NARROW,7))
    for i,(a,b,col,w) in enumerate(E):
        if not show[i]: continue
        if i in hl and blink(t): line_(dd,a,b,w+8,CREAM)
        line_(dd,a,b,w,col)
    if short:
        line_(dd,C,D,13 if blink(t) else 11,CREAM); line_(dd,C,D,7,SHORT)
    paths={'top':[A,C,B_],'bot':[A,D,B_],'z':[A,C,D,B_]}
    for p,n in (cars or []): flow(dd,paths[p],t,n,carcol)
    for i,(a,b,col,w) in enumerate(E):
        if show[i] and lab[i]:
            mx=(a[0]+b[0])/2; my=(a[1]+b[1])/2
            (nlbl if any(ch.isdigit() for ch in lab[i]) else lbl)(dd,mx,my-9,lab[i],GOLD if i in hl else (NARROW if col==NARROW else CYAN))
    for p,n in ((A,'A'),(B_,'B')):
        disc(dd,p[0],p[1],17,NODE,GOLD,3); T(dd,n,p[0]+1,p[1]-9,18,'press',14,GOLD,align='c')
    for p,used in ((C,show[0] or show[1]),(D,show[2] or show[3])):
        if used: disc(dd,p[0],p[1],8,NODE,CREAM,3)
HEADS_={'s1':[('4000 voitures, ',CREAM),('de A à B',GOLD)],
 's2':[('Deux chemins, avec une ',CREAM),('petite route',CORAL),(' chacun',CREAM)],
 's3':[('Petite route : ',CREAM),('voitures ÷ 100',CORAL),(' minutes',CREAM)],
 's4':[('Grande route : ',CREAM),('toujours 45 min',CYAN)],
 's5':[('Moitié-moitié : ',CREAM),('65 minutes',GOLD),(' chacun',CREAM)],
 's6':[('Le maire ouvre un ',CREAM),('raccourci instantané',GOLD)],
 'q':[('Combien de temps ',CREAM),('maintenant',GOLD),(NB+'?',CREAM)],
 'r0':[('80 minutes : ',GOLD),('c’est pire',CORAL),(NB+'!',CREAM)],
 'r1':[('Petite route : ',CREAM),('40 au pire',GOLD),(', moins que 45',CREAM)],
 'r2':[('Tout le monde prend ',CREAM),('le même trajet',GOLD)],
 'r3':[('40 + 40 = ',CREAM),('80 minutes',CORAL)],
 'r4':[('L’ancien trajet'+NB+'? ',CREAM),('85 minutes',CORAL),(NB+'!',CREAM)],
 'r5':[('Le ',CREAM),('paradoxe de Braess',GOLD)],
 'r6':[('Notre ',CREAM),('100e énigme',GOLD),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            net(dd,t,cy=206,show=(0,0,0,0))
            box(dd,56,203,196,5,fill=GREY); arrow_r(dd,230,205,24,CREAM)
            for i in range(20):
                x=44+(i%5)*22; y=240+(i//5)*18
                if i<lt*22: box(dd,x,y,15,9,fill=CREAM,border=DARK,bw=1); box(dd,x+3,y-4,9,5,fill=CYAN)
            numcard(dd,cx,100,'4000',GOLD,22)
            tagc(dd,cx,364,'L’HEURE DE POINTE',GOLD)
        elif key=='s2':
            on=lt>0.9
            net(dd,t,lab=('PETITE','','','PETITE') if on else ('','','',''),hl=(0,3) if on else (),cars=[('top',5),('bot',5)])
            tagc(dd,cx,364,'PAR LE HAUT OU PAR LE BAS',CORAL)
        elif key=='s3':
            net(dd,t,lab=('N/100','','','N/100'),hl=(0,3),cars=[('top',5),('bot',5)])
            if lt>0.8: lbl(dd,cx,197,'N = VOITURES',CREAM,10)
            tagc(dd,cx,364,'PLUS DE MONDE = PLUS LENT',CORAL)
        elif key=='s4':
            net(dd,t,hl=(1,2),cars=[('top',5),('bot',5)])
            tagc(dd,cx,364,'LARGE : JAMAIS DE BOUCHON',CYAN)
        elif key=='s5':
            net(dd,t,cars=[('top',7),('bot',7)])
            if lt>0.5: nlbl(dd,cx,144,'2000',CREAM,9); nlbl(dd,cx,250,'2000',CREAM,9)
            if lt>1.3: numcard(dd,cx,183,'20+45=65',GOLD,12)
            tagc(dd,cx,364,'ÉQUILIBRE PARFAIT',GOLD)
        elif key=='s6':
            net(dd,t,short=lt>0.6,cars=[('top',6),('bot',6)])
            if lt>1.3: nlbl(dd,156,197,'0 MIN',GOLD,9)
            tagc(dd,cx,364,'UNE ROUTE EN PLUS, GRATUITE',GOLD)
        elif key=='q':
            net(dd,t,cy=188,h=84,short=True,cars=[('top',4),('bot',4),('z',4)])
            nlbl(dd,156,179,'0 MIN',GOLD,9)
            for x,txt,col,at_ in ((58,'A : 50',CREAM,3.2),(156,'B : 65',CYAN,3.7),(254,'C : 80',CORAL,4.4)):
                if lt>at_: numcard(dd,x,302,txt,col,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            numcard(dd,cx,104,'80 MIN',CORAL,28)
            nlbl(dd,cx,178,'AVANT : 65 MIN',CREAM,9)
            if lt>1.0: stamp(dd,cx,226,'+ 15 MIN',RED,18)
            insp(dd,cx,346,t,3.6)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            net(dd,t,cy=196,h=84,short=True,hl=(0,),lab=('40 MAX','45','45','40 MAX'),cars=[('top',8)])
            if lt>1.2: numcard(dd,cx,306,'40 < 45',GOLD,16)
            tagc(dd,cx,364,'LA PETITE GAGNE TOUJOURS',GOLD)
        elif key=='r2':
            net(dd,t,short=True,lab=('40','','','40'),cars=[('z',16)],carcol=GOLD,hl=(0,3))
            nlbl(dd,156,197,'0 MIN',GOLD,9)
            tagc(dd,cx,364,'PETITE, RACCOURCI, PETITE',GOLD)
        elif key=='r3':
            net(dd,t,cy=196,h=84,short=True,lab=('40','45','45','40'),cars=[('z',16)],carcol=GOLD)
            nlbl(dd,156,187,'0',GOLD,9)
            numcard(dd,cx,306,'40+40=80',CORAL,14)
            tagc(dd,cx,364,'TOUT LE MONDE BOUCHONNE',CORAL)
        elif key=='r4':
            net(dd,t,cy=196,h=84,short=True,lab=('40','45','',''),hl=(0,1),cars=[('top',1)],carcol=GREEN)
            numcard(dd,cx,306,'40+45=85',RED,14)
            if lt>2.0: stamp(dd,cx,196,'ENCORE PIRE',RED,13)
            tagc(dd,cx,364,'PERSONNE NE VEUT CHANGER',CORAL)
        elif key=='r5':
            net(dd,t,cy=206,h=92,short=True,lab=('','','',''),cars=[('z',16)],carcol=GOLD)
            if lt>1.9: stamp(dd,cx,206,'BRAESS, 1968',GOLD,14)
            tagc(dd,cx,364,'CHACUN A RAISON, TOUS PERDENT',GOLD)
        elif key=='r6':
            trophy(dd,cx,96,1.3)
            numcard(dd,cx,184,'100',GOLD,40)
            for i in range(26):
                rg=random.Random(i); x=rg.randint(16,290); y=(rg.randint(0,260)+t*(50+i*3))%260+86
                if x<64 or x>240: box(dd,x,y,5,5,fill=[CORAL,CYAN,CREAM,GOLD][i%4])
            insp(dd,cx,346,t,3.4)
            tagc(dd,cx,364,'MERCI D’ÊTRE LÀ !',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#100'
    def fn(lay,dd):
        T(dd,'UNE ROUTE EN PLUS…',SW/2,6,42,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'PLUS DE BOUCHONS ?!',SW/2,48,46,'anton',32,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        net(dd,t,cy=208,h=90,short=True,lab=('PETITE','GRANDE','GRANDE','PETITE'),cars=[('z',14)],carcol=CREAM)
        stamp(dd,SW/2,326,'LA 100E !',CORAL,14)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="ET C’EST PROUVÉ"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#101','ENVOIE-LA À QUELQU’UN')
