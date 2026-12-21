# génère render/build/mux/music des épisodes 113 (fourmi sur corde élastique) et 114 (suite de Syracuse, 27), base 112
import re
src=open('render_e112.py').read()
tail=src[src.index('def _glue'):]
hd=src[:src.index('\nimport math\nAX')]
def head(n): return hd.replace("B.NUM='#112'","B.NUM='#%d'"%n)

COMMON=r'''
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
'''

body113=COMMON+r'''
def ant(dd,x,y,t,k=1.0,col=ANTC,walk=True):
    ph=math.sin(t*9)*2.0*k if walk else 0
    for i,dx in enumerate((-4,1,6)):
        s=1 if (i%2==0) else -1
        line(dd,(x+dx*k,y-6*k),(x+(dx+s*3)*k+ph*0.5*s,y),DARK,3)
    disc(dd,x-9*k,y-8*k,6*k,col,DARK,2); disc(dd,x,y-9*k,4.2*k,col,DARK,2); disc(dd,x+8*k,y-11*k,4.4*k,col,DARK,2)
    line(dd,(x+10*k,y-14*k),(x+15*k,y-20*k),DARK,2); line(dd,(x+8*k,y-15*k),(x+10*k,y-22*k),DARK,2)
    disc(dd,x+10*k,y-11.5*k,1.3*k,CREAM)
def rope(dd,x0,x1,y,fill_to=None,col=ROPEC):
    box(dd,x0,y,x1-x0,9,fill=col,border=DARK,bw=2)
    xx=x0+8
    while xx<x1-4:
        box(dd,xx,y+2,3,5,fill=ROPEL); xx+=14
    if fill_to is not None and fill_to>x0:
        box(dd,x0,y,fill_to-x0,9,fill=CYAN,border=DARK,bw=2)
        xx=x0+8
        while xx<fill_to-4:
            box(dd,xx,y+2,3,5,fill=rgb('#C9F3FF')); xx+=14
def flagpole(dd,x,y,col=GOLD):
    box(dd,x,y-34,4,44,fill=CREAM,border=DARK,bw=1); poly(dd,[(x+4,y-34),(x+24,y-26),(x+4,y-18)],col,DARK)
def post(dd,x,y): box(dd,x-3,y-14,6,36,fill=CREAM,border=DARK,bw=2)
RX0,RX1=22,286
HEADS_={'s1':[('Une fourmi, une corde ',CREAM),('élastique',GOLD)],
 's2':[('Elle avance de ',CREAM),('1 cm par seconde',CYAN)],
 's3':[('Chaque seconde, ',CREAM),('+ 1 km',CORAL),(' de corde',CREAM)],
 'q':[('Va-t-elle ',CREAM),('arriver',GOLD),(NB+'?',CREAM)],
 'r0':[('Oui, ',CREAM),('elle arrive',GOLD),(NB+'!',CREAM)],
 'r1':[('La corde s’étire ',CREAM),('plus vite',CORAL)],
 'r2':[('La corde ',CREAM),('l’emporte',CYAN),(' avec elle',CREAM)],
 'r3':[('La ',CREAM),('première seconde',GOLD)],
 'r4':[('Puis ',CREAM),('la moitié',GOLD),(', un tiers…',CREAM)],
 'r5':[('Une somme ',CREAM),('sans fin',GOLD)],
 'r6':[('Plus de ',CREAM),('43 000 chiffres',CORAL)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            rope(dd,RX0,RX1,226); post(dd,RX0,226); flagpole(dd,RX1-2,226)
            ant(dd,RX0+22,226,t,1.6,walk=False)
            if lt>0.8: lbl(dd,cx,270,'1 KILOMÈTRE',GOLD,12)
            if lt>0.3: lbl(dd,RX1-6,176,'BOUT',GOLD,8)
            tagc(dd,cx,364,'UNE CORDE DE 1 KILOMÈTRE',GOLD)
        elif key=='s2':
            rope(dd,RX0,RX1,226); post(dd,RX0,226); flagpole(dd,RX1-2,226)
            ant(dd,RX0+22+lt*3,226,t,1.6)
            arrow_h(dd,RX0+60,170,50,CYAN)
            lbl(dd,cx,276,'1 CM / SECONDE',CYAN,12)
            tagc(dd,cx,364,'UN CENTIMÈTRE PAR SECONDE',CYAN)
        elif key=='s3':
            rows=[(130,86,'1 KM'),(196,172,'2 KM'),(262,264,'3 KM')]
            for i,(y,w,lab) in enumerate(rows):
                if lt>i*1.0+0.1:
                    rope(dd,RX0,RX0+w,y); post(dd,RX0,y)
                    ant(dd,RX0+14+i*6,y,t,1.0,walk=False)
                    lbl(dd,RX0+w+(18 if w<200 else -2),y-(0 if w<200 else 22),lab,CORAL,9) if w<200 else lbl(dd,RX0+w-24,y-22,lab,CORAL,9)
            if lt>2.2: stamp(dd,cx,336,'+ 1 KM CHAQUE SECONDE',CORAL,9)
            tagc(dd,cx,364,'ELLE S’ÉTIRE SANS ARRÊT',CORAL)
        elif key=='q':
            rope(dd,36,276,138); post(dd,36,138); flagpole(dd,272,138)
            ant(dd,56,138,t,1.0)
            if blink(t): qm(dd,cx,150,t,CORAL,18)
            if lt>0.2: opt(dd,206,'A','JAMAIS',CORAL,13)
            if lt>0.9: opt(dd,258,'B','OUI, UN JOUR',CYAN,12)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'B',cx,126,100,'press',74,CYAN,align='c',shadow=(5,5,BLACK))
            if lt>0.4: stamp(dd,cx,252,'ELLE ARRIVE AU BOUT',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key=='r1':
            lbl(dd,cx,128,'LA CORDE',CORAL,10)
            L=min(1,lt/1.2)
            box(dd,RX0,146,int(10+250*L),12,fill=CORAL,border=DARK,bw=2)
            if L>0.9: T(dd,'+ 1 KM / S',cx,166,16,'press',12,CORAL,align='c')
            lbl(dd,cx,218,'LA FOURMI',CYAN,10)
            box(dd,RX0,236,3,12,fill=CYAN,border=DARK,bw=1)
            if lt>1.3: T(dd,'1 CM / S',cx-80,256,16,'press',12,CYAN,align='c')
            if lt>2.2: stamp(dd,cx,318,'LA CORDE GAGNE',GOLD,10)
            tagc(dd,cx,364,'LA CORDE S’ÉTIRE PLUS VITE',CORAL)
        elif key=='r2':
            g=min(1,max(0,(lt-0.5)/2.2)); w=100+170*g
            f=0.30
            rope(dd,RX0,RX0+w,236,fill_to=RX0+f*w); post(dd,RX0,236)
            ant(dd,RX0+f*w,236,t,1.5,walk=False)
            if lt>0.1: lbl(dd,cx,136,'LA PART PARCOURUE',CYAN,10)
            if lt>0.2: lbl(dd,cx,162,'RESTE LA MÊME',CYAN,10)
            if g>0.9: lbl(dd,cx,288,'ELLE NE RÉTRÉCIT JAMAIS',GOLD,9)
            tagc(dd,cx,364,'LA FOURMI EST EMPORTÉE',CYAN)
        elif key=='r3':
            rope(dd,RX0,RX1,200); post(dd,RX0,200)
            box(dd,RX0,200,5,9,fill=CYAN)
            ant(dd,RX0+14,200,t,1.3,walk=False)
            tile(dd,cx-110,246,220,48,'1 / 100 000',GOLD,16)
            if lt>0.5: lbl(dd,cx,314,'DE LA CORDE',CREAM,9)
            tagc(dd,cx,364,'PREMIÈRE SECONDE',GOLD)
        elif key=='r4':
            rowsv=[('SEC. 1','1 / 100 000',0.0,GOLD),('SEC. 2','1 / 200 000',0.3,CREAM),('SEC. 3','1 / 300 000',1.7,CREAM),('SEC. 4','1 / 400 000',2.6,CREAM)]
            for i,(a,b,th,c) in enumerate(rowsv):
                if lt>th:
                    y=122+i*48
                    box(dd,24,y,264,40,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
                    T(dd,a,60,y+13,16,'press',10,DIM if False else CYAN,align='c'); T(dd,b,198,y+13,16,'press',12,c,align='c')
            tagc(dd,cx,364,'1/100 000 x (1, 1/2, 1/3, 1/4…)',GOLD) if False else tagc(dd,cx,364,'PUIS LA MOITIÉ, UN TIERS...',GOLD)
        elif key=='r5':
            lbl(dd,cx,138,'1 + 1/2 + 1/3 + 1/4 + ...',CREAM,9)
            g=min(1,lt/3.4)
            box(dd,24,200,264,34,fill=CARD,border=EDGE,bw=3)
            box(dd,26,202,int(260*g),30,fill=GRN)
            for p in (0.25,0.5,0.75): box(dd,24+264*p-1,236,2,8,fill=DIM)
            lbl(dd,24+20,256,'0',CREAM,9); lbl(dd,24+264-26,256,'100 %',GOLD,9)
            if lt>3.3: stamp(dd,cx,308,'ELLE ARRIVE : 100 %',GRN,10)
            tagc(dd,cx,364,'UNE SOMME SANS FIN',GRN)
        elif key=='r6':
            tile(dd,cx-130,150,260,62,'43 000+',CORAL,30)
            if lt>0.6: lbl(dd,cx,236,'CHIFFRES, EN SECONDES',CREAM,10)
            if lt>1.8: lbl(dd,cx,284,'L’UNIVERS N’Y SUFFIRAIT PAS',GOLD,8)
            tagc(dd,cx,364,'DES SECONDES, À PERTE DE VUE',CORAL)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#113'
    def fn(lay,dd):
        T(dd,'CETTE FOURMI',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ARRIVERA-T-ELLE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        rope(dd,26,282,240); post(dd,26,240); flagpole(dd,278,240)
        ant(dd,50,240,t,1.9)
        arrow_r(dd,170,180,60,CORAL); lbl(dd,200,152,'+ 1 KM / S',CORAL,9)
        qm(dd,SW/2,276,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="ELLE AVANCE, LA CORDE S’ÉTIRE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

def collatz(n):
    a=[n]
    while n!=1:
        n=n//2 if n%2==0 else 3*n+1; a.append(n)
    return a
body114=COMMON+r'''
SEQ=%r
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
'''%(collatz(27),)

def mk(n,body,pill,nxt,hist,ans,sfx):
    t=re.sub(r"end=make_end2\(.*\)","end=make_end2('#%d',%r)"%(nxt,pill),tail)
    open(f'render_e{n}.py','w').write(head(n)+body+t)
    b=open('build_e112.py').read().replace('e112',f'e{n}').replace('ep112',f'ep{n}')
    old_h="[('s1', 2.36), ('s2', 7.46), ('s3', 9.22), ('q', 11.78)]"; old_a="[('r0', 0.0), ('r1', 2.28), ('r2', 4.88), ('r3', 10.02), ('r4', 12.72), ('r5', 17.12), ('r8', 19.42)]"
    assert old_h in b and old_a in b
    b=b.replace(old_h,repr(hist)).replace(old_a,repr(ans))
    order=['cover']+[k for k,_ in hist]+['dec','cd']+[k for k,_ in ans]+['e0','e1','e2','e3']
    b=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,b)
    keys=[k for k,_ in hist]+[k for k,_ in ans]
    b=re.sub(r"for k in \[.*?\]: whoosh\(T\[k\]-0.03\)\n.*?\n","for k in %r: whoosh(T[k]-0.03)\n%s\n"%([k for k in keys if k not in ('s1','r0')],sfx),b,flags=re.S,count=1)
    open(f'build_e{n}.py','w').write(b)
    open(f'mux_e{n}.sh','w').write(open('mux_e112.sh').read().replace('e112',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e112.py').read().replace('e112',f'e{n}'))
mk(113,body113,'ENREGISTRE CETTE ÉNIGME',114,[('s1',2.72),('s2',5.42),('s3',7.08),('q',10.38)],
   [('r0',0.0),('r1',2.94),('r2',6.44),('r3',12.74),('r4',16.6),('r5',20.3),('r6',24.26),('r8',28.22)],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
mk(114,body114,'ENVOIE-LA À QUELQU’UN',115,[('s1',3.48),('s2',4.6),('s3',6.64),('s4',10.3),('q',12.66)],
   [('r0',0.0),('r1',2.42),('r2',5.16),('r3',7.32),('r4',8.94),('r5',11.76),('r6',16.86),('r8',19.34)],"chime(T['r0']);chime(T['r4']);thump(T['r0']+0.25);")
