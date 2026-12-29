# génère render/build/mux/music des épisodes 129 (vendredi 13) et 130 (bouteille dans la rivière), base 128
import re
src=open('render_e128.py').read()
hd=src[:src.index("\nWBC=CREAM")]
tail=src[src.index('def _glue'):]
def head(n):
    h=hd.replace("B.NUM='#128'","B.NUM='#%d'"%n); assert "B.NUM='#%d'"%n in h; return h
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#129','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s','%s')"%(nxt,pill) in t
    return t
body129=r'''
MOIS=['JAN','FÉV','MAR','AVR','MAI','JUIN','JUIL','AOÛT','SEP','OCT','NOV','DÉC']
JS=['LU','MA','ME','JE','VE','SA','DI']
D27=[4,0,0,3,5,1,3,6,2,4,0,2]
def mgrid(dd,cx,y0,k,col=CREAM,show13=0,wd=0,hl=None):
    w=64;h=56;g=10;x0=cx-(4*w+3*g)/2
    for i in range(12):
        if i>=k: break
        x=x0+(i%4)*(w+g); y=y0+(i//4)*(h+g)
        c=col
        if hl is not None and i in hl: c=hl[i]
        box(dd,x,y,w,h,fill=CARD,border=c,bw=2,shadow=(3,3,BLACK))
        T(dd,MOIS[i],x+w/2,y+6,12,'press',9,CREAM,align='c')
        if show13 and show13>i: T(dd,'13',x+w/2,y+26,22,'press',17,GOLD,align='c',shadow=(2,2,BLACK))
        if wd and wd>i: T(dd,JS[D27[i]],x+w/2,y+28,20,'press',14,CYAN if D27[i]!=4 else CORAL,align='c',shadow=(2,2,BLACK))
def calpage(dd,cx,y,txt='13',sub='VE',col=CORAL,w=150,h=150):
    box(dd,cx-w/2,y,w,h,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    box(dd,cx-w/2,y,w,30,fill=col,border=DARK,bw=3)
    T(dd,sub,cx,y+8,16,'press',12,CREAM,align='c')
    T(dd,txt,cx,y+52,60,'press',46,DARK,align='c')
def bigx(dd,cx,cy,r=60,col=RED):
    line(dd,(cx-r,cy-r),(cx+r,cy+r),col,9); line(dd,(cx-r,cy+r),(cx+r,cy-r),col,9)
HEADS_={'s1':[('12 ',GOLD),('mois',CREAM),(' par an',CREAM)],
 's2':[('12 dates ',CREAM),('13',GOLD)],
 's3':[('L’inspecteur ',CREAM),('enquête',CYAN)],
 's4':[('Un an sans ',CREAM),('vendredi 13',CORAL),(NB+'?',CREAM)],
 's5':[('Tous les ',CREAM),('calendriers',GOLD)],
 'q':[('Possible',GOLD),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('C',GOLD)],
 'r1':[('Le 1er du mois',CREAM),(' change',CYAN)],
 'r2':[('Les ',CREAM),('7 jours',GOLD),(' sont là',CREAM)],
 'r3':[('Donc ',CREAM),('vendredi 13',CORAL),(NB+'!',CREAM)],
 'r4':[('1 à 3',GOLD),(' par an',CREAM)],
 'r5':[('2027 : ',CREAM),('un seul',CYAN)],
 'r6':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            mgrid(dd,cx,118,int(lt/0.18)+1)
            tagc(dd,cx,364,'DOUZE MOIS PAR AN',GOLD)
        elif key=='s2':
            mgrid(dd,cx,118,12,show13=int(lt/0.16)+1)
            tagc(dd,cx,364,'DOUZE FOIS UN 13',GOLD)
        elif key=='s3':
            insp(dd,cx-40,330,t,4.6)
            qm(dd,cx+82,150,t,GOLD,34)
            if lt>0.8: tile(dd,cx+30,236,110,52,'VE 13',CORAL,20)
            tagc(dd,cx,364,'L’INSPECTEUR ENQUÊTE',CYAN)
        elif key=='s4':
            calpage(dd,cx,128,'13','VENDREDI',CORAL,170,150)
            if lt>0.9: bigx(dd,cx,208,72)
            if lt>1.6: stamp(dd,cx,308,'AUCUN VENDREDI 13 ?',CORAL,10)
            tagc(dd,cx,364,'UNE ANNÉE SANS VENDREDI 13 ?',CORAL)
        elif key=='s5':
            ys=[2024,2025,2026,2027,2028,2029]
            w=88;h=70;g=12;x0=cx-(3*w+2*g)/2
            for i,yy in enumerate(ys):
                if lt>0.15*i:
                    x=x0+(i%3)*(w+g); y=130+(i//3)*(h+g+10)
                    box(dd,x,y,w,h,fill=CARD,border=CYAN,bw=2,shadow=(3,3,BLACK))
                    T(dd,str(yy),x+w/2,y+10,16,'press',12,CREAM,align='c')
                    T(dd,'?',x+w/2,y+34,26,'press',20,GOLD,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'TOUTES LES ANNÉES POSSIBLES',GOLD)
        elif key=='q':
            tile(dd,cx-85,122,170,50,'VE 13 ?',CORAL,20)
            if lt>0.1: opt(dd,196,'A','OUI, FRÉQUENT',CORAL,11)
            if lt>2.1: opt(dd,244,'B','OUI, TRÈS RARE',GOLD,11)
            if lt>4.4: opt(dd,292,'C','NON, JAMAIS',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-120,150,240,78,'C : JAMAIS',GOLD,20)
            if lt>0.5: stamp(dd,cx,284,'UN VENDREDI 13 CHAQUE ANNÉE',GRN,9)
            tagc(dd,cx,364,'RÉPONSE : C, JAMAIS',GOLD)
        elif key=='r1':
            mgrid(dd,cx,118,12,wd=int(lt/0.28)+1)
            tagc(dd,cx,364,'LE 1ER DU MOIS : JOUR DIFFÉRENT',CYAN)
        elif key=='r2':
            w=36;g=4;x0=cx-(7*w+6*g)/2
            for i,j in enumerate(JS):
                lit=lt>0.5+0.55*i
                box(dd,x0+i*(w+g),170,w,56,fill=(GOLD if lit else CARD),border=(DARK if lit else GREY),bw=2,shadow=(3,3,BLACK))
                T(dd,j,x0+i*(w+g)+w/2,190,16,'press',12,(DARK if lit else GREY),align='c')
            T(dd,'LE 1ER DU MOIS TOMBE SUR',cx,120,16,'press',10,CREAM,align='c',shadow=(2,2,BLACK))
            if lt>4.4: stamp(dd,cx,290,'7 JOURS SUR 7',GRN,12)
            tagc(dd,cx,364,'LES 7 JOURS APPARAISSENT',GOLD)
        elif key=='r3':
            w=36;g=4;x0=cx-(7*w+6*g)/2
            for i,j in enumerate(JS):
                v=(j=='VE')
                box(dd,x0+i*(w+g),130,w,50,fill=(CORAL if v else CARD),border=(DARK if v else GREY),bw=2,shadow=(3,3,BLACK))
                T(dd,j,x0+i*(w+g)+w/2,148,16,'press',12,(CREAM if v else GREY),align='c')
            if lt>0.5: arrow_d(dd,cx,190,40,CREAM)
            if lt>1.2: calpage(dd,cx,236,'13','VENDREDI',CORAL,150,112)
            tagc(dd,cx,364,'DONC UN VENDREDI 13 EXISTE',CORAL)
        elif key=='r4':
            for i,(v,c) in enumerate((('1',CYAN),('2',CREAM),('3',CORAL))):
                if lt>0.3+0.5*i: tile(dd,cx-120+i*84,160,72,80,v,c,34)
            if lt>0.4: T(dd,'MINI',cx-84,252,16,'press',10,CYAN,align='c',shadow=(2,2,BLACK))
            if lt>1.4: T(dd,'MAXI',cx+84,252,16,'press',10,CORAL,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'DE 1 À 3 VENDREDIS 13 PAR AN',GOLD)
        elif key=='r5':
            tile(dd,cx-70,130,140,56,'2027',CYAN,26)
            if lt>0.8: arrow_d(dd,cx,198,34,CREAM)
            if lt>1.4: tile(dd,cx-120,242,240,66,'AOÛT : VE 13',CORAL,14)
            tagc(dd,cx,364,'EN 2027 : UN SEUL, EN AOÛT',CYAN)
        elif key=='r6':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#129'
    def fn(lay,dd):
        T(dd,'VENDREDI 13 :',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UNE ANNÉE SANS ?',SW/2,52,46,'anton',34,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        calpage(dd,SW/2,128,'13','VENDREDI',CORAL,170,150)
        bigx(dd,SW/2,208,66)
        qm(dd,SW/2,296,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="PEUT-ON Y ÉCHAPPER ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body130=r'''
WATER=rgb('#1E5870'); WAVE=rgb('#3C8BA8'); BOARD=rgb('#7B4A2B')
BX=150; K=80   # pont à x=150, 1 km = 80 px
def river(dd,t,y0=200,y1=292):
    dd.rectangle([0,y0*S,SW*S,y1*S],fill=WATER)
    for i in range(9):
        for r in range(3):
            x=((i*44+r*17+t*22)%(SW+30))-15; yy=y0+16+r*26
            dd.rectangle([x*S,yy*S,(x+14)*S,(yy+2)*S],fill=WAVE)
    dd.rectangle([0,(y0-6)*S,SW*S,y0*S],fill=BROWN3); dd.rectangle([0,y1*S,SW*S,(y1+6)*S],fill=BROWN3)
def bridge(dd,cx=BX):
    box(dd,cx-34,154,10,50,fill=BROWN2,border=DARK,bw=2); box(dd,cx+24,154,10,50,fill=BROWN2,border=DARK,bw=2)
    box(dd,cx-52,140,104,16,fill=BROWN,border=DARK,bw=2,shadow=(3,3,BLACK))
    T(dd,'PONT',cx,122,14,'press',9,CREAM,align='c',shadow=(2,2,BLACK))
def boat(dd,x,y,flip=False):
    poly(dd,[(x-24,y-8),(x+24,y-8),(x+16,y+6),(x-16,y+6)],CORAL,DARK)
    box(dd,x-8,y-22,16,14,fill=CREAM,border=DARK,bw=2); box(dd,x-3,y-18,6,6,fill=CYAN)
    box(dd,x+(-24 if not flip else 18),y-12,6,4,fill=GOLD)
def bottle(dd,x,y):
    box(dd,x-4,y-9,8,16,fill=GRN,border=DARK,bw=2); box(dd,x-2,y-14,4,6,fill=GRN,border=DARK,bw=1); box(dd,x-2,y-16,4,3,fill=BROWN2)
def arrl(dd,x,y,w=24,col=CREAM):
    box(dd,x+6,y-2,w-6,5,fill=col); dd.polygon([((x+7)*S,(y-7)*S),((x+7)*S,(y+8)*S),((x)*S,(y+0.5)*S)],fill=col)
def brk(dd,xa,xb,y,txt,col=GOLD):
    line(dd,(xa,y),(xb,y),col,3); line(dd,(xa,y-6),(xa,y+6),col,3); line(dd,(xb,y-6),(xb,y+6),col,3)
    T(dd,txt,(xa+xb)/2,y+10,14,'press',11,col,align='c',shadow=(2,2,BLACK))
HEADS_={'s1':[('Un bateau ',CREAM),('remonte',CORAL),(' la rivière',CREAM)],
 's2':[('Sous le ',CREAM),('pont',GOLD),(', splash',CREAM),(NB+'!',CREAM)],
 's3':[('10 min',GOLD),(' plus tard',CREAM)],
 's4':[('Demi-tour',CORAL),(' !',CREAM)],
 's5':[('Rattrapée à ',CREAM),('1 km',GOLD),(' du pont',CREAM)],
 's6':[('Vitesse du bateau ',CREAM),('inconnue',CORAL)],
 'q':[('Vitesse du ',CREAM),('courant',CYAN),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('B',GOLD)],
 'r1':[('Place-toi ',CREAM),('dans l’eau',CYAN)],
 'r2':[('La bouteille ',CREAM),('ne bouge pas',GOLD)],
 'r3':[('Aller ',CREAM),('10 min',CYAN),(', retour ',CREAM),('10',CYAN)],
 'r4':[('20 minutes',GOLD),(' en tout',CREAM)],
 'r5':[('Le courant : ',CREAM),('1 km',GOLD)],
 'r6':[('3 km',GOLD),(' par heure',CREAM)],
 'r7':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            river(dd,t); bridge(dd)
            bx=300-min(lt,4)*40; boat(dd,bx,210); arrl(dd,bx-22,244,44,CREAM)
            if lt>0.8: T(dd,'CONTRE LE COURANT',cx,312,16,'press',10,CREAM,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'LE BATEAU REMONTE LA RIVIÈRE',CORAL)
        elif key=='s2':
            river(dd,t); bridge(dd)
            boat(dd,BX,210)
            by=min(196+max(lt-0.6,0)*30,262)
            if lt>0.6: bottle(dd,BX+4+max(lt-1.4,0)*6,by)
            if lt>1.6: stamp(dd,cx,326,'SPLASH !',CYAN,11)
            tagc(dd,cx,364,'UNE BOUTEILLE TOMBE À L’EAU',GOLD)
        elif key=='s3':
            river(dd,t); bridge(dd)
            boat(dd,70,210); bottle(dd,BX+40,256)
            tile(dd,cx-64,306,128,40,'10 MIN',GOLD,16)
            T(dd,'!',70,134,40,'press',30,CORAL,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'LE CAPITAINE S’EN APERÇOIT',CORAL)
        elif key=='s4':
            river(dd,t); bridge(dd)
            boat(dd,70+min(lt,3)*20,210,flip=True); bottle(dd,BX+40+lt*4,256)
            arrow_r(dd,24,172,44,GOLD)
            if lt>0.6: tile(dd,cx-120,306,240,40,'MÊME VITESSE DANS L’EAU',CYAN,9)
            tagc(dd,cx,364,'DEMI-TOUR !',GOLD)
        elif key=='s5':
            river(dd,t); bridge(dd)
            boat(dd,BX+K*1.0+20,210); bottle(dd,BX+K*1.0+20,258)
            if lt>0.3: brk(dd,BX,BX+K+20,300,'1 KM',GOLD)
            tagc(dd,cx,364,'RATTRAPÉE 1 KM PLUS BAS',GOLD)
        elif key=='s6':
            boat(dd,cx,260); T(dd,'?',cx,140,60,'press',48,CORAL,align='c',shadow=(4,4,BLACK))
            tile(dd,cx-110,290,220,44,'VITESSE DU BATEAU ?',CORAL,10)
            tagc(dd,cx,364,'VITESSE DU BATEAU : INCONNUE',CORAL)
        elif key=='q':
            river(dd,t,128,184); bottle(dd,cx-30,172); arrow_r(dd,cx+10,156,50,GOLD)
            tile(dd,cx-60,112,0,0,'',GOLD,1) if False else None
            if lt>1.3: opt(dd,206,'A','1,5 KM/H',CORAL,11)
            if lt>3.0: opt(dd,252,'B','3 KM/H',GOLD,11)
            if lt>4.5: opt(dd,298,'C','6 KM/H',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-120,150,240,78,'B : 3 KM/H',GOLD,20)
            if lt>0.5: stamp(dd,cx,284,'LE COURANT',CYAN,12)
            tagc(dd,cx,364,'RÉPONSE : B, 3 KM PAR HEURE',GOLD)
        elif key=='r1':
            river(dd,t,170,300); insp(dd,cx,240,t,3.0)
            T(dd,'DANS L’EAU',cx,314,16,'press',11,CYAN,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'PLACE-TOI DANS L’EAU',CYAN)
        elif key=='r2':
            river(dd,t,170,300); bottle(dd,cx,236)
            if lt>0.5: tile(dd,cx-90,122,180,40,'0 KM/H',GOLD,18)
            if lt>1.2: stamp(dd,cx,324,'IMMOBILE',GRN,11)
            tagc(dd,cx,364,'POUR TOI, ELLE NE BOUGE PAS',GOLD)
        elif key=='r3':
            tile(dd,cx-140,150,130,70,'ALLER',CORAL,18) 
            tile(dd,cx+10,150,130,70,'RETOUR',CYAN,16)
            if lt>0.4: T(dd,'10 MIN',cx-75,236,18,'press',14,GOLD,align='c',shadow=(2,2,BLACK)); arrl(dd,cx-102,276,44,CORAL)
            if lt>1.4: T(dd,'10 MIN',cx+75,236,18,'press',14,GOLD,align='c',shadow=(2,2,BLACK)); arrow_r(dd,cx+58,276,44,CYAN)
            tagc(dd,cx,364,'ALLER 10 MIN, RETOUR 10 MIN',CYAN)
        elif key=='r4':
            T(dd,'10 + 10',cx,140,30,'press',22,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>0.6: tile(dd,cx-120,200,240,86,'20 MIN',GOLD,34)
            tagc(dd,cx,364,'VINGT MINUTES EN TOUT',GOLD)
        elif key=='r5':
            river(dd,t); bridge(dd)
            bottle(dd,BX+min(lt/3.0,1)*(K+20),258)
            if lt>1.0: brk(dd,BX,BX+K+20,300,'1 KM',GOLD)
            tagc(dd,cx,364,'LE COURANT A EMPORTÉ LA BOUTEILLE',GOLD)
        elif key=='r6':
            tile(dd,cx-60,126,120,46,'1 KM',CREAM,20)
            line(dd,(cx-90,188),(cx+90,188),CREAM,3)
            if lt>0.3: tile(dd,cx-70,200,140,46,'20 MIN',CREAM,20)
            if lt>1.2: T(dd,'=',cx,262,24,'press',20,CREAM,align='c')
            if lt>1.8: tile(dd,cx-120,290,240,56,'3 KM/H',GOLD,26)
            tagc(dd,cx,364,'1 KM EN 20 MIN = 3 KM/H',GOLD)
        elif key=='r7':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#130'
    def fn(lay,dd):
        T(dd,'UNE BOUTEILLE TOMBE :',SW/2,8,44,'anton',28,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE COURANT ?',SW/2,52,46,'anton',38,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        river(dd,t,196,290); bridge(dd); boat(dd,230,212); bottle(dd,BX+10,252); arrow_r(dd,BX+30,270,50,GOLD)
        qm(dd,SW-56,118,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="QUELLE EST SA VITESSE ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e129.py','w').write(head(129)+body129+tl(129,'#130','ENREGISTRE CETTE ÉNIGME'))
open('render_e130.py','w').write(head(130)+body130+tl(130,'#131','ENVOIE-LA À QUELQU’UN'))

b=open('build_e128.py').read()
def mkbuild(n,story,ans,order,whs,chime):
    s=b.replace('128',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    s=s.replace("chime(T['r0']);chime(T['r3']);thump(T['r0']+0.25);","chime(T['r0']);chime(T['%s']);thump(T['r0']+0.25);"%chime)
    assert chime in s and 'render_e%d'%n in s
    return s
st129=[('s1',2.80),('s2',4.76),('s3',6.76),('s4',8.42),('s5',11.88),('q',14.02)]
an129=[('r0',0.0),('r1',2.50),('r2',4.94),('r3',10.16),('r4',12.92),('r5',15.70),('r6',18.78)]
st130=[('s1',2.24),('s2',4.00),('s3',6.34),('s4',8.68),('s5',11.56),('s6',14.66),('q',16.56)]
an130=[('r0',0.0),('r1',2.92),('r2',4.82),('r3',6.62),('r4',9.74),('r5',11.28),('r6',14.32),('r7',17.46)]
def order(st,an): return ['cover']+[k for k,_ in st]+['dec','cd']+[k for k,_ in an]+['e0','e1','e2','e3']
def wh(st,an): return [k for k,_ in st[1:]]+[k for k,_ in an[1:]]
open('build_e129.py','w').write(mkbuild(129,st129,an129,order(st129,an129),wh(st129,an129),'r3'))
open('build_e130.py','w').write(mkbuild(130,st130,an130,order(st130,an130),wh(st130,an130),'r6'))
for n in (129,130):
    open(f'mux_e{n}.sh','w').write(open('mux_e128.sh').read().replace('128',str(n)))
    open(f'music_e{n}.py','w').write(open('music_e128.py').read().replace('128',str(n)))
print('ok')
