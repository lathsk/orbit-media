# génère render/build/mux/music des épisodes 091 et 092 (base 088)
import re,wave,numpy as np
src=open('render_e88.py').read()
head=src.split("NB='\\u00a0'")[0]
tail=src[src.index('def _glue'):]

body91=r'''NB=' '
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
'''

body92=r'''NB=' '
WALLC=rgb('#1D2550'); WALL2=rgb('#27316A'); LINEC=rgb('#9FB4D8'); SPD=rgb('#B05CFF'); CARTON=rgb('#C9A06A'); CARTOND=rgb('#8A6A3E'); CARTONL=rgb('#E0BC86')
def seg(dd,a,b,col,w=3):
    dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def dash(dd,a,b,col,w=4,step=11,off=0.0,upto=1.0):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,int(L/step))
    for i in range(n):
        f0=i/n; f1=min((i+0.6)/n,upto)
        if f0>=upto: break
        seg(dd,(a[0]+(b[0]-a[0])*f0,a[1]+(b[1]-a[1])*f0),(a[0]+(b[0]-a[0])*f1,a[1]+(b[1]-a[1])*f1),col,w)
def spider(dd,x,y,k=1.0,t=0):
    for i,(dx,dy) in enumerate(((-11,-8),(-13,-2),(-12,5),(-8,10))):
        wig=math.sin(t*8+i)*1.2
        for s in (1,-1):
            seg(dd,(x,y),(x+s*dx*0.6*k,y+(dy-4)*0.6*k),SPD,2.2*k)
            seg(dd,(x+s*dx*0.6*k,y+(dy-4)*0.6*k),(x+s*dx*k,y+(dy+wig)*k),SPD,2.2*k)
    disc(dd,x,y+1*k,6.5*k,SPD,DARK,1); disc(dd,x,y-6*k,4*k,SPD,DARK,1)
    for s in (-1,1): box(dd,x+s*2*k-1,y-7*k,2,2,fill=CREAM)
def fly(dd,x,y,k=1.0,t=0):
    f=(2 if int(t*9)%2 else -1)*k
    for s in (-1,1):
        dd.ellipse([(x+s*3*k-6*k)*S,(y-9*k+f)*S,(x+s*3*k+6*k)*S,(y-1*k+f)*S],fill=rgb('#D9F4FF'),outline=DARK,width=S)
    disc(dd,x,y,4.5*k,rgb('#4A4F63'),CREAM,1)
    for s in (-1,1): box(dd,x+s*2*k-1,y-2*k,2,2,fill=CORAL)
def P3(x,y,z,ox=30,oy=268,sx=6.6,sz=8.4,dx=4.6,dy=3.4):
    return (ox+x*sx+y*dx, oy-z*sz-y*dy)
SP3=(0,6,11); FL3=(30,6,1)
def room3(dd,t,sp=True,fl=True,dims=True,oy=268):
    p=lambda x,y,z: P3(x,y,z,oy=oy)
    poly=lambda pts,col: dd.polygon([(a*S,b*S) for a,b in pts],fill=col)
    poly([p(0,12,0),p(30,12,0),p(30,12,12),p(0,12,12)],WALLC)
    poly([p(0,0,0),p(30,0,0),p(30,12,0),p(0,12,0)],rgb('#2A2347'))
    poly([p(0,0,0),p(0,12,0),p(0,12,12),p(0,0,12)],WALL2)
    poly([p(30,0,0),p(30,12,0),p(30,12,12),p(30,0,12)],WALL2)
    for a,b in (((0,12,0),(30,12,0)),((0,12,12),(30,12,12)),((0,12,0),(0,12,12)),((30,12,0),(30,12,12)),((0,0,0),(0,12,0)),((30,0,0),(30,12,0)),((0,0,12),(0,12,12)),((30,0,12),(30,12,12))):
        seg(dd,p(*a),p(*b),rgb('#6A7096'),2)
    for a,b in (((0,0,0),(30,0,0)),((0,0,12),(30,0,12)),((0,0,0),(0,0,12)),((30,0,0),(30,0,12))):
        seg(dd,p(*a),p(*b),CREAM,2)
    if dims:
        a=p(15,0,0); lbl(dd,a[0],a[1]+9,'30 M',GOLD,10)
        a=p(0,0,5); lbl(dd,max(26,a[0]),a[1]-9,'12 M',GOLD,10)
        a=p(30,6,0); lbl(dd,min(286,a[0]+8),a[1]+6,'12 M',GOLD,10)
    if sp: x,y=p(*SP3); spider(dd,x,y,1.0,t)
    if fl: x,y=p(*FL3); fly(dd,x,y,1.0,t)
# patron : u de -12 à 42, v de -12 à 24
def N(u,v,top=104,s=5.2): return (15+(u+12)*s, top+(24-v)*s)
FACES=(((0,12,30,24),'PLAFOND'),((0,0,30,12),'MUR LONG'),((0,-12,30,0),'SOL'),((-12,12,0,24),'MUR'),((30,-12,42,0),'MUR'))
def net(dd,t,names=True,top=104,count=5):
    for i,((u0,v0,u1,v1),nm) in enumerate(FACES[:count]):
        a=N(u0,v1,top); b=N(u1,v0,top)
        box(dd,a[0],a[1],b[0]-a[0],b[1]-a[1],fill=CARTON if i%2==0 else CARTONL,border=CARTOND,bw=2)
        if names:
            T(dd,nm,(a[0]+b[0])/2+(36 if nm=='MUR LONG' else 40 if nm=='SOL' else -36 if nm=='PLAFOND' else 0),a[1]+7 if nm!='MUR' else (a[1]+7 if u0<0 else b[1]-16),12,'silk7',9,DARK,align='c')
SPN=(-1,18); FLN=(31,-6)
def bugs(dd,t,top=104):
    x,y=N(*SPN,top=top); spider(dd,x,y,0.85,t)
    x,y=N(*FLN,top=top); fly(dd,x,y,0.95,t)
HEADS_={'s1':[('Un entrepôt de ',CREAM),('30×12×12 mètres',GOLD)],
 's2':[('L’araignée : à ',CREAM),('un mètre du plafond',CORAL)],
 's3':[('La mouche, en face : à ',CREAM),('un mètre du sol',CYAN)],
 's4':[('Elle ne vole pas : ',CREAM),('elle marche sur les murs',GOLD)],
 'q':[('Quel est son ',CREAM),('plus court chemin',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('40'+NB+'mètres',GOLD),(NB+'!',CREAM)],
 'r1':[('Par le plafond : ',CREAM),('1+30+11=42m',CORAL)],
 'r3':[('On ',CREAM),('déplie',GOLD),(' l’entrepôt comme un carton',CREAM)],
 'r4':[('À plat, le plus court : ',CREAM),('une ligne droite',GOLD)],
 'r5':[('Le triangle : ',CREAM),('32 sur 24',CYAN)],
 'r6':[('La diagonale : ',CREAM),('40'+NB+'mètres pile',GOLD),(NB+'!',CREAM)],
 'r7':[('Elle traverse ',CREAM),('5 faces',GOLD),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            room3(dd,t,sp=False,fl=False)
            insp(dd,252,350,t,2.6)
            tagc(dd,cx,364,'30 M DE LONG, 12 DE LARGE',GOLD)
        elif key=='s2':
            room3(dd,t,fl=False,dims=False)
            x,y=P3(*SP3); e=P3(0,6,12)
            seg(dd,e,(x,y),CORAL,3); lbl(dd,x+42,y-44,'1 M',CORAL,11)
            spider(dd,x,y,1.5,t)
            lbl(dd,cx,300,'AU MILIEU D’UN PETIT MUR',CREAM,10)
            tagc(dd,cx,364,'L’ARAIGNÉE, TOUT EN HAUT',CORAL)
        elif key=='s3':
            room3(dd,t,dims=False)
            x,y=P3(*FL3); e=P3(30,6,0)
            seg(dd,e,(x,y),CYAN,3); lbl(dd,x-34,y+22,'1 M',CYAN,11)
            fly(dd,x,y,1.6,t)
            tagc(dd,cx,364,'LA MOUCHE, TOUT EN BAS',CYAN)
        elif key=='s4':
            room3(dd,t,dims=False)
            a=P3(*SP3); b=P3(*FL3)
            dash(dd,a,b,RED,3,12)
            if lt>0.5: xmark_(dd,(a[0]+b[0])/2,(a[1]+b[1])/2,22,7)
            x,y=a; spider(dd,x,y,1.3,t)
            lbl(dd,cx,300,'PAS DE FIL, PAS DE SAUT',CREAM,10)
            tagc(dd,cx,364,'SEULEMENT SUR LES SURFACES',GOLD)
        elif key=='q':
            qm(dd,cx,90,t,GOLD,30)
            room3(dd,t,dims=False,oy=288)
            for i,(txt,c) in enumerate((('43 M',CORAL),('42 M',CYAN),('40 M',GOLD))):
                numcard(dd,58+i*98,304,txt,c,15)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            trophy(dd,cx,94,1.4)
            numcard(dd,cx,190,'40 M',GOLD,36)
            spider(dd,cx-46,272,2.2,t); fly(dd,cx+58,272,2.0,t)
            if lt>1.9: stamp(dd,cx,320,'PAS 42 !',CORAL,18)
            if blink(t): star(dd,48,200,t,5); star(dd,266,200,t+1,5)
        elif key=='r1':
            room3(dd,t,dims=False)
            a=P3(*SP3); b=P3(0,6,12); c=P3(30,6,12); d=P3(*FL3)
            total=min(1,lt/2.4)
            dash(dd,a,b,CORAL,4,5,upto=min(1,total*10))
            dash(dd,b,c,CORAL,4,12,upto=max(0,min(1,(total-0.1)/0.6)))
            dash(dd,c,d,CORAL,4,12,upto=max(0,min(1,(total-0.7)/0.3)))
            spider(dd,a[0],a[1],1.1,t)
            lbl(dd,a[0]+14,a[1]-36,'1',CORAL,11)
            if lt>0.9: lbl(dd,(b[0]+c[0])/2,b[1]-24,'30',CORAL,11)
            if lt>1.9: lbl(dd,d[0]+24,(c[1]+d[1])/2-9,'11',CORAL,11)
            if lt>2.6: numcard(dd,cx,300,'= 42 M',CORAL,20)
            tagc(dd,cx,364,'LE CHEMIN QUI SEMBLE ÉVIDENT',CORAL)
        elif key=='r3':
            c=1+min(4,int(lt/0.45))
            net(dd,t,top=108,count=c)
            if c>=5: bugs(dd,t,top=108)
            lbl(dd,cx,326,'TOUTES LES SURFACES À PLAT',CREAM,10)
            tagc(dd,cx,364,'COMME UNE BOÎTE EN CARTON',GOLD)
        elif key=='r4':
            net(dd,t,top=108)
            a=N(*SPN,top=108); b=N(*FLN,top=108)
            dash(dd,a,b,RED,4,10,upto=ease(min(1,lt/1.6)))
            bugs(dd,t,top=108)
            lbl(dd,cx,326,'DE L’ARAIGNÉE À LA MOUCHE',CREAM,10)
            tagc(dd,cx,364,'TOUT DROIT SUR LE CARTON',GOLD)
        elif key in ('r5','r6'):
            net(dd,t,names=False,top=108)
            a=N(*SPN,top=108); b=N(*FLN,top=108); k=N(31,18,top=108)
            seg(dd,a,k,rgb('#1F6FA8'),4); seg(dd,k,b,rgb('#1F6FA8'),4)
            box(dd,k[0]-12,k[1],12,12,fill=None,border=rgb('#1F6FA8'),bw=2)
            seg(dd,a,b,RED,4)
            bugs(dd,t,top=108)
            lbl(dd,(a[0]+k[0])/2,a[1]-24,'32 M',CYAN,11)
            lbl(dd,k[0]-28,(k[1]+b[1])/2-9,'24 M',CYAN,11)
            if key=='r5':
                lbl(dd,cx,326,'32 = 1 + 30 + 1',CREAM,10)
                tagc(dd,cx,364,'24 = 6 + 12 + 6',CYAN)
            else:
                lbl(dd,(a[0]+b[0])/2-46,(a[1]+b[1])/2+14,'40 M',GOLD,12)
                numcard(dd,cx,316,'32² + 24² = 40²',GOLD,11)
                tagc(dd,cx,364,'PYTHAGORE CONFIRME',GOLD)
        elif key=='r7':
            net(dd,t,names=False,top=108)
            a=N(*SPN,top=108); b=N(*FLN,top=108)
            seg(dd,a,b,RED,4)
            pts=[(-1,18),(0,17.25),(7,12),(23,0),(30,-5.25),(31,-6)]
            mids=[((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2) for i in range(5)]
            mids[0]=(-6,21); mids[4]=(36,-9)
            for i in range(min(5,int(lt/0.28)+1)):
                x,y=N(*mids[i],top=108); disc(dd,x,y,10,GOLD,DARK,2); T(dd,str(i+1),x+1,y-6,14,'press',11,DARK,align='c')
            bugs(dd,t,top=108)
            lbl(dd,cx,326,'MUR, PLAFOND, MUR, SOL, MUR',CREAM,10)
            tagc(dd,cx,364,'UN DÉTOUR QUI RACCOURCIT',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#092'
    def fn(lay,dd):
        T(dd,'42 MÈTRES ?',SW/2,6,46,'anton',40,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ELLE FAIT MIEUX !',SW/2,52,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        room3(dd,t,dims=True,oy=272)
        a=P3(*SP3,oy=272); spider(dd,a[0]+2,a[1],1.7,t)
        b=P3(*FL3,oy=272); fly(dd,b[0],b[1],1.7,t)
        T(dd,'L’ARAIGNÉE ET LA MOUCHE',SW/2,322,16,'silk7',11,GREY,align='c',sp=1)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TROUVE SON RACCOURCI"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

for n,body,nx,pill in ((91,body91,'#092','ENREGISTRE L’ÉNIGME'),(92,body92,'#093','ENVOIE-LA À QUELQU’UN')):
    h=head.replace("B.NUM='#088'","B.NUM='#0%d'"%n)
    t_=re.sub(r"end=make_end2\('#0\d\d','[^']*'\)",f"end=make_end2('{nx}','{pill}')",tail)
    extra="TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')\n" if 'TABLEC=' not in h else ''
    open(f'render_e{n}.py','w').write(h+extra+body+t_)

b88=open('build_e88.py').read()
def onset(f):
    w=wave.open(f); x=np.abs(np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float))/32768
    return round(float(np.argmax(x>0.02))/w.getframerate(),2)
def mk(n,sk,ak,chimes):
    on1=onset(f'ep{n}/voix/01_histoire.wav'); on3=onset(f'ep{n}/voix/03_reponse.wav')
    s=b88.replace('e88',f'e{n}').replace('ep88',f'ep{n}')
    s=re.sub(r"L=0\.23; a=add",f"L={on1}; a=add",s)
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)",lambda m:f"for k,t in {sk}: T[k]=at(a,t-0.06,L)",s)
    s=re.sub(r"L=0\.3; c_=add",f"L={on3}; c_=add",s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)",lambda m:f"for k,t in {ak}: T[k]=at(c_,max(t-0.06,L),L)",s)
    keys=[k for k,_ in sk]; akeys=[k for k,_ in ak]
    s=re.sub(r"for k in \['s2'.*?\]: whoosh",lambda m:f"for k in {keys[1:]+akeys[1:]}: whoosh",s)
    s=s.replace("chime(T['r0']);chime(T['r3']);",''.join(f"chime(T['{c}']);" for c in chimes))
    s=s.replace("for k,t in [('e0', 0.0), ('e1', 2.0), ('e2', 2.75), ('e3', 3.8)]","for k,t in [('e0', 0.0), ('e1', 2.0), ('e2', 2.75), ('e3', 3.86)]")
    order=['cover']+keys+['dec','cd']+akeys+['e0','e1','e2','e3']
    s=re.sub(r"order=\[.*?\]\n",lambda m:f"order={order}\n",s)
    open(f'build_e{n}.py','w').write(s)
    open(f'mux_e{n}.sh','w').write(open('mux_e88.sh').read().replace('e88',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e88.py').read().replace('music_e88',f'music_e{n}'))
    print(n,'onsets',on1,on3)
mk(91,[('s1',3.76),('s2',9.4),('s3',12.16),('s4',14.18),('s5',16.58),('s6',19.52),('q',21.22)],
   [('r0',0.0),('r1',1.76),('r2',4.26),('r3',7.06),('r4',8.9),('r5',11.8),('r6',15.1),('r7',17.88),('r8',21.38)],['r0','r6'])
mk(92,[('s1',3.02),('s2',7.58),('s3',11.64),('s4',14.92),('q',17.82)],
   [('r0',0.0),('r1',3.62),('r3',8.98),('r4',11.96),('r5',15.58),('r6',18.2),('r7',21.26),('r8',23.58)],['r0','r6'])
