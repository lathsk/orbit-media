from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re
B.NUM='#080'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def lerpc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def cardn(dd,cx,y,txt,col=GOLD,size=22,dim=False): return numcard(dd,cx,y,txt,col,size,dim=dim)
def ln(dd,x1,y1,x2,y2,col,w=3): dd.line([(x1*S,y1*S),(x2*S,y2*S)],fill=col,width=int(w*S))


CH=dict(MPAL,T='#FF4D5E',P='#B02A38'); CO_=dict(MPAL,T='#4DA3FF',P='#2A6BB0')
def man(dd,cx,feet,t,champ,k=4.0):
    sprite(dd,MAN,CH if champ else CO_,cx-5*k,feet-14*k+math.sin(t*3+cx)*1.2,k,10)
    if champ:
        top=feet-14*k-4*k
        box(dd,cx-3*k,top+2*k,6*k,1.5*k,fill=GOLD)
        for dx in (-3,-0.7,1.6): box(dd,cx+dx*k,top+0.5*k,1.4*k,1.6*k,fill=GOLD)
def cup(dd,cx,y,k=1.0):
    box(dd,cx-30*k,y,60*k,40*k,fill=GOLD,border=DARK,bw=2)
    for sx in (-1,1): box(dd,cx+sx*38*k-7*k,y+6*k,14*k,22*k,fill=None,border=GOLD,bw=4)
    box(dd,cx-8*k,y+40*k,16*k,18*k,fill=GOLD); box(dd,cx-26*k,y+58*k,52*k,12*k,fill=GOLD,border=DARK,bw=2)
def match(dd,cx,y,champ,t,dim=False,hl=False):
    col=RED if champ else CYAN
    box(dd,cx-45,y,90,100,fill=CARD,border=GOLD if hl else col,bw=5 if hl else 3,shadow=(3,3,BLACK))
    man(dd,cx,y+76,t,champ,3.4)
    T(dd,'CHAMPION' if champ else 'COUSIN',cx,y+83,12,'silk7',10,col,align='c')
def row(dd,y,order,t,hl=None,n=3):
    for i,c in enumerate(order[:n]): match(dd,56+i*100,y,c=='C',t,hl=(hl==i))
def both(dd,t):
    lbl(dd,SW/2,85,'OPTION A',CYAN,11); row(dd,108,'xCx',t)
    lbl(dd,SW/2,213,'OPTION B',CORAL,11); row(dd,237,'CxC',t)
HEADS_={'s1':[('Affronter ',CREAM),('2 fois',CORAL),(' le champion : bonne idée ?',CREAM)],
 's2':[('L’inspecteur veut la ',CREAM),('coupe',GOLD)],
 's3':[('3 matchs : en gagner ',CREAM),('2 d’affilée',GOLD)],
 's4':[('Un ',CREAM),('champion',CORAL),(' et son ',CREAM),('cousin',CYAN)],
 's5':[('Il doit les ',CREAM),('alterner',GOLD)],
 's6':[('Soit ',CREAM),('cousin',CYAN),(' en premier...',CREAM)],
 's7':[('... soit ',CREAM),('champion',CORAL),(' en premier',CREAM)],
 's8':[('2 fois le cousin : ',CREAM),('évident',CYAN),(' ?',CREAM)],
 'q':[('Quel ordre ',CREAM),('choisir',GOLD),(' ?',CREAM)],
 'r0':[('La réponse : ',CREAM),('2 fois le champion',GOLD),(' !',CREAM)],
 'r1':[('Le match du milieu est ',CREAM),('obligatoire',CORAL)],
 'r2':[('Au milieu : le match ',CREAM),('facile',CYAN)],
 'r3':[('Et ',CREAM),('2 chances',GOLD),(' contre le champion',CREAM)],
 'r4':[('Une seule victoire ',CREAM),('suffit',GOLD)],
 'r5':[('Exemple : tes ',CREAM),('chances',GOLD)],
 'r6':[('Champion au milieu : ',CREAM),('19 %',CORAL)],
 'r7':[('Cousin au milieu : ',CREAM),('29 %',GOLD),(' !',CREAM)],
 'r8':[('Envoie-la !',CREAM)]}
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^(\u00a0[?!]|,)',tx)
        if m and out:
            out[-1]=(out[-1][0]+m.group(1),out[-1][1]); tx=tx[m.end():]
        if tx: out.append((tx,c))
    return out
HEADS={k:_glue(v) for k,v in HEADS_.items()}

STORY=('s1','s2','s3','s4','s5','s6','s7','s8','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            row(dd,130,'CxC',t); cup(dd,cx,256,0.9); qm(dd,64,262,t,CORAL,34); qm(dd,248,262,t+0.4,GOLD,34); tagc(dd,cx,364,'LE PIÈGE DU TOURNOI',CORAL)
        elif key=='s2':
            cup(dd,222,170,1.5); insp(dd,86,310,t,6.0); tagc(dd,cx,364,'TOURNOI DE TENNIS',GOLD)
        elif key=='s3':
            for i in range(3): numcard(dd,56+i*100,146,str(i+1),GOLD if (lt>1.2 and i<2) else CREAM,34)
            lbl(dd,106,222,'GAGNE',GOLD,11) if lt>1.2 else None; lbl(dd,56,222,'',GOLD,8) if False else None
            cup(dd,cx,256,0.9); tagc(dd,cx,364,'DEUX VICTOIRES DE SUITE',GOLD)
        elif key=='s4':
            man(dd,80,300,t,True,9.0); lbl(dd,80,316,'CHAMPION',RED,12)
            if lt>2.4: man(dd,232,300,t,False,8.0); lbl(dd,232,316,'COUSIN',CYAN,12)
            tagc(dd,cx,364,'UN FORT, UN DÉBUTANT',CYAN)
        elif key=='s5':
            row(dd,170,'CxC' if int(t*1.6)%2 else 'xCx',t); tagc(dd,cx,364,'JAMAIS DEUX FOIS DE SUITE',GOLD)
        elif key=='s6':
            lbl(dd,cx,136,'OPTION A',CYAN,14); row(dd,170,'xCx',t); tagc(dd,cx,364,'COUSIN, CHAMPION, COUSIN',CYAN)
        elif key=='s7':
            lbl(dd,cx,136,'OPTION B',CORAL,14); row(dd,170,'CxC',t); tagc(dd,cx,364,'CHAMPION, COUSIN, CHAMPION',CORAL)
        elif key=='s8':
            both(dd,t); tagc(dd,cx,364,'ON CHOISIT LE COUSIN ?',CYAN)
        elif key=='q':
            both(dd,t); tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            lbl(dd,cx,124,'OPTION B',GOLD,14); row(dd,158,'CxC',t); cup(dd,cx,276,0.8)
            if blink(t): star(dd,50,300,t,5); star(dd,262,300,t+1,5)
            tagc(dd,cx,364,'CHAMPION, COUSIN, CHAMPION',GOLD)
        elif key=='r1':
            for i in range(3): numcard(dd,56+i*100,166,str(i+1),CORAL if i==1 else CREAM,34)
            lbl(dd,cx,244,'MATCH 2 PERDU =',CORAL,12); lbl(dd,cx,276,'PLUS DE COUPE',CORAL,12); tagc(dd,cx,364,'IL FAUT LE GAGNER',CORAL)
        elif key=='r2':
            row(dd,160,'CxC',t,hl=1); lbl(dd,cx,280,'LE PLUS SÛR AU CENTRE',CYAN,11); tagc(dd,cx,364,'LE COUSIN AU MILIEU',CYAN)
        elif key=='r3':
            row(dd,160,'CxC',t); lbl(dd,56,280,'ESSAI 1',GOLD,10); lbl(dd,256,280,'ESSAI 2',GOLD,10); tagc(dd,cx,364,'DEUX ESSAIS',GOLD)
        elif key=='r4':
            match(dd,56,150,True,t,hl=True); match(dd,156,150,False,t,hl=True); match(dd,256,150,True,t)
            cup(dd,106,270,0.8); tagc(dd,cx,364,'LA COUPE EST À TOI',GOLD)
        elif key=='r5':
            man(dd,80,248,t,False,6.5); man(dd,232,248,t,True,6.5)
            numcard(dd,80,266,'8/10',CYAN,18); numcard(dd,232,266,'2/10',CORAL,18); tagc(dd,cx,364,'TES CHANCES DE GAGNER',GOLD)
        elif key=='r6':
            lbl(dd,cx,112,'OPTION A',CYAN,12); row(dd,140,'xCx',t,hl=1); numcard(dd,cx,266,'19 %',CORAL,32); tagc(dd,cx,364,'COUSIN, CHAMPION, COUSIN',CORAL)
        elif key=='r7':
            lbl(dd,cx,112,'OPTION B',GOLD,12); row(dd,140,'CxC',t,hl=1); numcard(dd,cx,266,'29 %',GOLD,32); tagc(dd,cx,364,'LA MEILLEURE : B',GOLD)
        elif key=='r8':
            bx=cx-46; by=150; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            if blink(t): arrow_r(dd,cx-20,262,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#080'
    def fn(lay,dd):
        row(dd,138,'CxC',t); cup(dd,SW/2,262,1.0); qm(dd,56,270,t,CORAL,36); qm(dd,256,270,t,GOLD,36)
        T(dd,'2 FOIS LE CHAMPION :',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'BONNE IDÉE ?',SW/2,48,36,'anton',28,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="GAGNER 2 MATCHS D’AFFILÉE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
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
end=make_end2('#081','ENVOIE-LA À QUELQU’UN')
