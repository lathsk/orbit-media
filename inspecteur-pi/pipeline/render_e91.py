from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#091'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
PILL=rgb('#F4F6FA'); PILLD=rgb('#9AA3BD'); JA=rgb('#FF7A59'); JB=rgb('#8FE3FF'); SKIN=rgb('#F1C39B'); SKIND=rgb('#C98F6B')
def ell(dd,cx,cy,rx,ry,fill,outline=DARK,w=2):
    dd.ellipse([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],fill=fill,outline=outline,width=int(w*S))
def pill(dd,x,y,r,tag=None,tc=DARK):
    disc(dd,x+2,y+3,r,BLACK); disc(dd,x,y,r,PILL,DARK,2)
    dd.arc([(x-r*0.72)*S,(y-r*0.72)*S,(x+r*0.72)*S,(y+r*0.72)*S],20,160,fill=PILLD,width=int(2*S))
    if tag: T(dd,tag,x+1,y-r*0.42,int(r*0.8)+3,'press',int(r*0.75),tc,align='c')
    else: box(dd,x-r*0.62,y-1,r*1.24,2,fill=PILLD)
def half(dd,x,y,r,left,tag=None,tc=DARK):
    a0,a1=(90,270) if left else (270,450)
    dd.pieslice([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],a0,a1,fill=PILL,outline=DARK,width=int(2*S))
    if tag: T(dd,tag,x+(-r*0.45 if left else r*0.45),y-r*0.34,int(r*0.62)+3,'press',int(r*0.58),tc,align='c')
def jar(dd,cx,y,letter,col,count):
    box(dd,cx-20,y,40,14,fill=col,border=DARK,bw=2)
    box(dd,cx-34,y+12,68,78,fill=CARD,border=CREAM,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-24,y+22,48,30,fill=col,border=DARK,bw=2)
    T(dd,letter,cx+1,y+27,22,'press',18,DARK,align='c')
    for i in range(count):
        pill(dd,cx-(count-1)*12+i*24,y+72,10)
def hand(dd,cx,y):
    box(dd,cx-84,y,168,40,fill=SKIN,border=DARK,bw=3,shadow=(4,4,BLACK))
    for i in range(4): box(dd,cx-84+i*34,y-22,30,26,fill=SKIN,border=DARK,bw=3)
    box(dd,cx-80,y-2,158,8,fill=SKIN)
    box(dd,cx+60,y+8,40,22,fill=SKIN,border=DARK,bw=3)
    box(dd,cx-48,y+40,96,26,fill=rgb('#6B4A2E'),border=DARK,bw=3)
def three(dd,y,t,gap=62,r=24,cx=None):
    cx=cx or SW/2
    for i in range(3):
        pill(dd,cx+(i-1)*gap,y+math.sin(t*3+i*2)*3,r)
        T(dd,'?',cx+(i-1)*gap,y-r-34+math.sin(t*3+i*2)*3,28,'press',22,GOLD,align='c')
def day(dd,x,y,w,txt,col):
    box(dd,x-w/2,y,w,24,fill=col,border=DARK,bw=2); T(dd,txt,x,y+7,13,'silk7',10,DARK,align='c',sp=1)
def pile(dd,cx,cy,r,col,tags=True):
    box(dd,cx-66,cy-58,132,116,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
    for i,(tg,c) in enumerate((('A',rgb('#C8421F')),('A',rgb('#C8421F')),('B',rgb('#1F6FA8')),('B',rgb('#1F6FA8')))):
        x=cx-30+(i%2)*60; y=cy-26+(i//2)*52
        half(dd,x+(r*0.42 if (i%2==0) else -r*0.42),y,r,i%2==0,tg if tags else None,c)
HEADS_={'s1':[('Une pilule ',CREAM),('A',CORAL),(' et une ',CREAM),('B',CYAN),(' chaque jour',CREAM)],
 's2':[('Il lui reste : ',CREAM),('2 A et 2 B',GOLD)],
 's3':[('Il verse ',CREAM),('une A',CORAL),(' dans sa main',CREAM)],
 's4':[('Puis ',CREAM),('deux B',CYAN),(' tombent en même temps',CREAM)],
 's5':[('3 pilules ',CREAM),('impossibles à distinguer',GOLD)],
 's6':[('Interdit d’en ',CREAM),('jeter une seule',CORAL)],
 'q':[('Alors, ',CREAM),('comment fait-il',GOLD),(NB+'?',CREAM)],
 'r0':[('La ',CREAM),('solution',GOLD),(NB+'!',CREAM)],
 'r1':[('Il ajoute la ',CREAM),('dernière A',CORAL)],
 'r2':[('Il a les 4 : ',CREAM),('2 A et 2 B',GOLD)],
 'r3':[('Il coupe ',CREAM),('chaque pilule en deux',GOLD)],
 'r4':[('Une moitié ',CREAM),('à gauche',CORAL),(', une ',CREAM),('à droite',CYAN)],
 'r5':[('Dans chaque tas : ',CREAM),('2 demi-A, 2 demi-B',GOLD)],
 'r6':[('Soit ',CREAM),('une A et une B',GOLD),(NB+'!',CREAM)],
 'r7':[('Un tas ',CREAM),('aujourd’hui',CORAL),(', l’autre ',CREAM),('demain',CYAN)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            day(dd,84,104,122,'AUJOURD’HUI',GOLD); day(dd,228,104,122,'DEMAIN',GOLD)
            for x in (84,228): pill(dd,x-28,168,24,'A',rgb('#C8421F')); pill(dd,x+28,168,24,'B',rgb('#1F6FA8'))
            insp(dd,cx,346,t,4.8)
            tagc(dd,cx,364,'POUR GUÉRIR : LES DEUX',GOLD)
        elif key=='s2':
            jar(dd,88,128,'A',JA,2); jar(dd,224,128,'B',JB,2)
            lbl(dd,cx,262,'JUSTE ASSEZ POUR 2 JOURS',CREAM,10)
            tagc(dd,cx,364,'PAS UNE DE PLUS',GOLD)
        elif key=='s3':
            jar(dd,88,96,'A',JA,1)
            p=ease(min(1,lt/0.7))
            hand(dd,cx,292)
            pill(dd,88+(cx-60-88)*p,168+(258-168)*p,21,'A',rgb('#C8421F'))
            tagc(dd,cx,364,'UNE PILULE A',CORAL)
        elif key=='s4':
            jar(dd,224,96,'B',JB,0)
            p=ease(min(1,lt/0.8))
            hand(dd,cx,292)
            pill(dd,cx-60,258,21,'A',rgb('#C8421F'))
            for i,x in enumerate((cx,cx+54)):
                pill(dd,224+(x-224)*p,168+(258-168)*p,21,'B',rgb('#1F6FA8'))
            if lt>0.8: stamp(dd,92,170,'OUPS !',CORAL,18)
            tagc(dd,cx,364,'LES DEUX B D’UN COUP',CYAN)
        elif key=='s5':
            hand(dd,cx,262)
            three(dd,222,t,56,23)
            stamp(dd,cx,106,'LAQUELLE ?',GOLD,18)
            tagc(dd,cx,364,'MÊME FORME, MÊME COULEUR',GOLD)
        elif key=='s6':
            three(dd,168,t,70,25)
            box(dd,cx-34,258,68,76,fill=STEEL,border=DARK,bw=3,shadow=(3,3,BLACK)); box(dd,cx-42,246,84,14,fill=STEEL,border=DARK,bw=3); box(dd,cx-12,236,24,12,fill=STEEL,border=DARK,bw=2)
            if lt>0.25: xmark_(dd,cx,296,40,10)
            tagc(dd,cx,364,'ZÉRO GASPILLAGE',CORAL)
        elif key=='q':
            qm(dd,cx,92,t,GOLD,40)
            three(dd,208,t,70,25)
            insp(dd,cx,350,t,4.2)
            tagc(dd,cx,364,'À TOI DE TROUVER',GOLD)
        elif key=='r0':
            trophy(dd,cx,100,1.6)
            for i in range(4): pill(dd,cx-99+i*66,232,24)
            if blink(t): star(dd,52,130,t,5); star(dd,262,130,t+1,5)
            if lt>0.5: stamp(dd,cx,306,'4 PILULES',GOLD,18)
            tagc(dd,cx,364,'SANS LES RECONNAÎTRE',GOLD)
        elif key=='r1':
            jar(dd,76,100,'A',JA,0)
            for i in range(3): pill(dd,cx-54+i*54,282,21)
            p=ease(min(1,lt/0.9))
            hand(dd,cx,306) if False else None
            box(dd,40,306,232,12,fill=SKIN,border=DARK,bw=3)
            pill(dd,76+(cx+98-76)*p,172+(282-172)*p,21,'A',rgb('#C8421F'))
            if blink(t): arrow_d(dd,cx+98,232,22,GOLD)
            tagc(dd,cx,364,'3 + 1 = 4 PILULES',CORAL)
        elif key=='r2':
            for i in range(4):
                x=58+i*66; pill(dd,x,222,27)
            box(dd,30,266,252,6,fill=GOLD)
            numcard(dd,cx,106,'2 A + 2 B',GOLD,18)
            lbl(dd,cx,290,'MAIS ON IGNORE LESQUELLES',CREAM,10)
            tagc(dd,cx,364,'ET C’EST PAS GRAVE',GOLD)
        elif key=='r3':
            for i in range(4):
                x=88+(i%2)*136; y=150+(i//2)*130
                p=ease(min(1,max(0,lt-i*0.12)/0.35))
                half(dd,x-14*p,y,38,True); half(dd,x+14*p,y,38,False)
                if p<1: box(dd,x-1,y-52+p*60,3,44,fill=STEEL)
            tagc(dd,cx,364,'4 PILULES, 8 MOITIÉS',GOLD)
        elif key=='r4':
            for i in range(4):
                y=112+i*54
                p=ease(min(1,max(0,lt-i*0.28)/0.5))
                xl=cx-14+(72-(cx-14))*p; xr=cx+14+(240-(cx+14))*p
                half(dd,xl,y+12,23,True); half(dd,xr,y+12,23,False)
                if p>0.6: arrow_r(dd,cx+12,y+12,44,CYAN); box(dd,cx-48,y+10,34,5,fill=CORAL); dd.polygon([((cx-48)*S,(y+5)*S),((cx-48)*S,(y+20)*S),((cx-58)*S,(y+12.5)*S)],fill=CORAL)
            day(dd,64,316,96,'TAS 1',CORAL); day(dd,248,316,96,'TAS 2',CYAN)
            tagc(dd,cx,364,'POUR LES 4 PILULES',GOLD)
        elif key=='r5':
            pile(dd,84,208,24,CORAL); pile(dd,228,208,24,CYAN)
            lbl(dd,84,282,'TAS 1',CORAL,11); lbl(dd,228,282,'TAS 2',CYAN,11)
            T(dd,'=',cx,196,28,'press',18,GOLD,align='c')
            tagc(dd,cx,364,'DEUX TAS IDENTIQUES',GOLD)
        elif key=='r6':
            for j,(x,col,name) in enumerate(((84,CORAL,'TAS 1'),(228,CYAN,'TAS 2'))):
                pill(dd,x,158,32,'A',rgb('#C8421F')); T(dd,'+',x,198,28,'press',20,CREAM,align='c'); pill(dd,x,262,32,'B',rgb('#1F6FA8'))
                lbl(dd,x,310,name,col,11)
            if blink(t): check(dd,cx,206,16,6)
            tagc(dd,cx,364,'½A + ½A = 1 A',GOLD)
        elif key=='r7':
            pile(dd,84,178,24,CORAL); pile(dd,228,178,24,CYAN)
            day(dd,84,244,112,'AUJOURD’HUI',CORAL); day(dd,228,244,112,'DEMAIN',CYAN)
            insp(dd,cx,356,t,3.4)
            if blink(t): star(dd,52,310,t,5); star(dd,262,310,t+1,5)
            tagc(dd,cx,364,'L’INSPECTEUR EST SAUVÉ',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#091'
    def fn(lay,dd):
        T(dd,'3 PILULES IDENTIQUES',SW/2,10,42,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UNE ERREUR = PERDU',SW/2,52,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        three(dd,166,t,92,38)
        insp(dd,SW/2,346,t,4.6)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LAQUELLE EST LAQUELLE ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#092','ENREGISTRE L’ÉNIGME')
