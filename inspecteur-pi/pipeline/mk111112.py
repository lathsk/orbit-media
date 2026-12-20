# génère render/build/mux/music des épisodes 111 (pari +50 % / -40 %) et 112 (piste droite ou courbe), base 110
import re
src=open('render_e110.py').read()
tail=src[src.index('def _glue'):]
hd=src[:src.index('\nimport math\nCT=')]
def head(n): return hd.replace("B.NUM='#110'","B.NUM='#%d'"%n)

body111=r'''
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
'''

body112=r'''
import math
AX,AY,RR_=36,132,76.4
def cyc(th): return (AX+RR_*(th-math.sin(th)),AY+RR_*(1-math.cos(th)))
BX,BY=cyc(math.pi)
def path(dd,pts,col,w=4):
    dd.line([(x*S,y*S) for x,y in pts],fill=col,width=int(w*S))
def curve_pts(n=40,k=1.0,ox=0,oy=0,sc=1.0):
    return [(ox+(cyc(math.pi*i/n)[0]-AX)*sc,oy+(cyc(math.pi*i/n)[1]-AY)*sc) for i in range(n+1)]
def tracks(dd,ox,oy,sc,straight=True,curve=True,w=4):
    if straight: path(dd,[(ox,oy),(ox+(BX-AX)*sc,oy+(BY-AY)*sc)],CORAL,w)
    if curve: path(dd,curve_pts(40,1,ox,oy,sc),CYAN,w)
    box(dd,ox-6,oy-6,12,12,fill=CREAM,border=DARK,bw=2); box(dd,ox+(BX-AX)*sc-6,oy+(BY-AY)*sc-6,12,12,fill=GOLD,border=DARK,bw=2)
def ball(dd,x,y,col,r=7): disc(dd,x,y,r,col,DARK,2)
TC_=1.0
def ball_curve(f): return cyc(math.pi*min(1,f))
def ball_line(f):
    f=min(1,f); return (AX+(BX-AX)*f,AY+(BY-AY)*f)
HEADS_={'s1':[('Deux billes ',CREAM),('lâchées',GOLD),(' ensemble',CREAM)],
 's2':[('Piste ',CREAM),('toute droite',CORAL)],
 's3':[('Piste ',CREAM),('courbée',CYAN),(', qui plonge',CREAM)],
 'q':[('Quelle bille ',CREAM),('gagne',GOLD),(NB+'?',CREAM)],
 'r0':[('La courbe ',CREAM),('gagne',CYAN),(NB+'!',CREAM)],
 'r1':[('Droite\u00a0: ',CREAM),('le plus court',CORAL)],
 'r2':[('La courbe ',CREAM),('plonge d’abord',CYAN)],
 'r3':[('16\u00a0%',GOLD),(' de temps en moins',CREAM)],
 'r4':[('Cette courbe\u00a0: ',CREAM),('cycloïde',CYAN)],
 'r5':[('Le plus court',CORAL),(' n’est pas ',CREAM),('le plus rapide',CYAN)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            box(dd,AX-6,AY-6,12,12,fill=CREAM,border=DARK,bw=2)
            ball(dd,AX-9,AY-14,GOLD); ball(dd,AX+9,AY-14,CREAM)
            if lt>2.0: lbl(dd,AX+36,AY-42,'DÉPART',CREAM,8)
            if lt>2.8:
                box(dd,BX-6,BY-6,12,12,fill=GOLD,border=DARK,bw=2); lbl(dd,BX-40,BY+14,'ARRIVÉE',GOLD,8)
            tagc(dd,cx,364,'MÊME DÉPART, MÊME ARRIVÉE',GOLD)
        elif key=='s2':
            tracks(dd,AX,AY,1.0,True,False)
            ball(dd,AX,AY-12,CREAM)
            if lt>0.5: lbl(dd,cx+30,150,'PISTE DROITE',CORAL,9)
            tagc(dd,cx,364,'UNE PISTE TOUTE DROITE',CORAL)
        elif key=='s3':
            tracks(dd,AX,AY,1.0,True,True)
            ball(dd,AX,AY-12,CREAM)
            if lt>0.5: lbl(dd,AX+170,AY+40,'PISTE COURBÉE',CYAN,9)
            if lt>1.2 and blink(t): arrow_d(dd,AX+4,AY+34,30,GOLD)
            tagc(dd,cx,364,'UNE PISTE COURBÉE',CYAN)
        elif key=='q':
            tracks(dd,AX+26,114,0.6,True,True,3)
            for i,(l,txt,col) in enumerate((('A','LA DROITE GAGNE',CORAL),('B','LA COURBE GAGNE',CYAN),('C','ÉGALITÉ',GOLD))):
                if lt>[0.1,1.2,2.5][i]:
                    y=216+i*44
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+13,16,'press',11,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'B',cx,126,100,'press',74,CYAN,align='c',shadow=(5,5,BLACK))
            if lt>0.3: stamp(dd,cx,252,'LA COURBE GAGNE',CYAN,13)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key=='r1':
            tracks(dd,AX,AY,1.0,True,False,5)
            path(dd,[(AX,AY),(BX,BY)],GOLD,2)
            if lt>0.5: lbl(dd,cx+34,AY+34,'LE PLUS COURT',CORAL,9)
            tagc(dd,cx,364,'LA DROITE : LE PLUS COURT',CORAL)
        elif key=='r2':
            tracks(dd,AX,AY,1.0,False,True,4)
            for i,th in enumerate((0.15,0.5,0.9,1.4,2.0,2.6)):
                if lt>0.5+i*0.45:
                    x,y=cyc(th); L=14+i*7
                    arrow_r(dd,x+8,y-14,L,GOLD)
            ball(dd,AX,AY-12,CYAN) if lt<0.4 else None
            if lt>0.4: ball(dd,*cyc(min(math.pi,0.2+max(0,lt-0.4)*0.55)),CYAN)
            if lt>0.6: lbl(dd,cx,AY+176,'VITESSE QUI MONTE',GOLD,8)
            tagc(dd,cx,364,'ELLE PLONGE : ELLE ACCÉLÈRE',CYAN)
        elif key=='r3':
            tracks(dd,AX,AY,1.0,True,True,3)
            r0=max(0.0,lt-0.2)
            fc=r0/1.6; fl=(r0/1.6)**2/1.1855**2*0+ (r0/(1.6*1.1855))**2
            xc,yc=ball_curve(fc); xl,yl=ball_line(fl)
            ball(dd,xl,yl,CORAL,7); ball(dd,xc,yc,CYAN,7)
            if fc>=1.0:
                stamp(dd,cx,326,'- 16 % DE TEMPS',GOLD,11)
            tagc(dd,cx,364,'LA COURBE ARRIVE LA PREMIÈRE',CYAN)
        elif key=='r4':
            # roue qui roule sous un plafond : le point trace la cycloïde (échelle réduite)
            sc=0.6; rs=RR_*sc; ox=cx-math.pi*rs/2; oy=150
            box(dd,ox-rs-10,oy-8,int(math.pi*rs+2*rs+20),6,fill=CREAM)
            g=min(1.0,max(0.0,(lt-0.2)/2.6)); th=math.pi*g
            wx=ox+rs*th; wy=oy+rs
            path(dd,[(wx+rs*math.cos(a*math.pi/20),wy+rs*math.sin(a*math.pi/20)) for a in range(41)],DIM,2)
            def cp(q): return (ox+rs*(q-math.sin(q)),oy+rs*(1-math.cos(q)))
            px,py=cp(th)
            if th>0.02: path(dd,[cp(th*i/30) for i in range(31)],CYAN,4)
            path(dd,[(wx,wy),(px,py)],GOLD,2)
            disc(dd,wx,wy,3,CREAM); ball(dd,px,py,GOLD,6)
            if lt>2.4: lbl(dd,cx,oy+2*rs+30,'AUSSI : BRACHISTOCHRONE',CREAM,7)
            tagc(dd,cx,364,'UNE ROUE QUI ROULE : UNE CYCLOÏDE',CYAN)
        elif key=='r5':
            tracks(dd,AX,AY,1.0,True,True,4)
            if lt>0.2: lbl(dd,AX+150,AY+22,'LE PLUS COURT',CORAL,9)
            if lt>1.0: lbl(dd,AX+60,AY+130,'LE PLUS RAPIDE',CYAN,9)
            tagc(dd,cx,364,'COURT N’EST PAS RAPIDE',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#112'
    def fn(lay,dd):
        T(dd,'DROITE OU COURBE ?',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUI GAGNE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        tracks(dd,36,126,0.9,True,True,4)
        ball(dd,36,112,CREAM); ball(dd,50,106,GOLD)
        qm(dd,SW/2-30,288,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="MÊME DÉPART, MÊME ARRIVÉE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
def mk(n,body,pill,nxt,hist,ans,sfx):
    t=re.sub(r"end=make_end2\(.*\)","end=make_end2('#%d',%r)"%(nxt,pill),tail)
    open(f'render_e{n}.py','w').write(head(n)+body+t)
    b=open('build_e110.py').read().replace('e110',f'e{n}').replace('ep110',f'ep{n}')
    old_h="[('s1', 3.22), ('s2', 6.64), ('s3', 8.06), ('q', 13.5)]"; old_a="[('r0', 0.0), ('r1', 3.44), ('r2', 6.5), ('r3', 9.04), ('r4', 13.92), ('r5', 16.72), ('r6', 19.5), ('r7', 21.74), ('r8', 23.86)]"
    assert old_h in b and old_a in b
    b=b.replace(old_h,repr(hist)).replace(old_a,repr(ans))
    order=['cover']+[k for k,_ in hist]+['dec','cd']+[k for k,_ in ans]+['e0','e1','e2','e3']
    b=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,b)
    keys=[k for k,_ in hist]+[k for k,_ in ans]
    b=re.sub(r"for k in \[.*?\]: whoosh\(T\[k\]-0.03\)\n.*?\n","for k in %r: whoosh(T[k]-0.03)\n%s\n"%([k for k in keys if k not in ('s1','r0')],sfx),b,flags=re.S,count=1)
    open(f'build_e{n}.py','w').write(b)
    open(f'mux_e{n}.sh','w').write(open('mux_e110.sh').read().replace('e110',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e110.py').read().replace('e110',f'e{n}'))
mk(111,body111,'ENREGISTRE CETTE ÉNIGME',112,[('s1',2.52),('s2',5.28),('s3',7.78),('s4',10.16),('q',12.8)],
   [('r0',0.0),('r1',2.34),('r2',7.84),('r3',11.9),('r4',14.3),('r5',18.58),('r6',21.2),('r8',23.96)],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
mk(112,body112,'ENVOIE-LA À QUELQU’UN',113,[('s1',2.36),('s2',7.46),('s3',9.22),('q',11.78)],
   [('r0',0.0),('r1',2.28),('r2',4.88),('r3',10.02),('r4',12.72),('r5',17.12),('r8',19.42)],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
