# génère render/build/mux/music des épisodes 109 (zéros de 100!) et 110 (cube du prince Rupert), base 108
import re
src=open('render_e108.py').read()
tail=src[src.index('def _glue'):]
hd=src[:src.index('\nimport random\nWOODA')]
def head(n): return hd.replace("B.NUM='#108'","B.NUM='#%d'"%n)

body109=r'''
import math
def tile(dd,x,y,w,h,txt,col,fs=14,fill=CARD,tc=None):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,tc or col,align='c')
def stairs(dd,x0,yb,n,w,h,col=CYAN,k=None,hl=None):
    for i in range(n if k is None else min(n,k)):
        c=GOLD if hl==i else col
        box(dd,x0+i*w,yb-(i+1)*h,w,(i+1)*h,fill=CARD,border=c,bw=2)
FIB=[1,2,3,5,8,13,21,34,55,89]
def fibgrid(dd,y0,k,hl=None):
    for i in range(min(10,k)):
        x=14+(i%5)*58; y=y0+(i//5)*52
        tile(dd,x,y,52,42,str(FIB[i]),GOLD if hl==i else (CYAN if i<3 else CORAL),15)
def sumrow(dd,y,seq):
    w=27; x0=SW/2-len(seq)*w/2
    for i,v in enumerate(seq):
        tile(dd,x0+i*w,y,w-3,30,str(v),CYAN if v==1 else CORAL,13)
HEADS_={'s1':[('Un escalier ',CREAM),('de 10 marches',GOLD)],
 's2':[('Un pas = ',CREAM),('1 ou 2 marches',CYAN)],
 's3':[('De combien de ',CREAM),('façons',GOLD),(' monter',CREAM),(NB+'?',CREAM)],
 'q':[('Combien de ',CREAM),('façons',GOLD),(NB+'?',CREAM)],
 'r0':[('89 ',GOLD),('façons',CREAM),(NB+'!',CREAM)],
 'r1':[('Petits escaliers\u00a0: ',CREAM),('on compte',CYAN)],
 'r2':[('Le dernier pas\u00a0: ',CREAM),('1 ou 2 marches',GOLD)],
 'r3':[('Chaque nombre\u00a0: ',CREAM),('somme des deux d’avant',CORAL)],
 'r4':[('Dix marches\u00a0: ',CREAM),('89 façons',GOLD)],
 'r5':[('La suite de ',CREAM),('Fibonacci',CYAN)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            stairs(dd,21,312,10,27,15,CYAN,k=int(1+lt*6))
            if lt>1.5: lbl(dd,cx,128,'10 MARCHES',CREAM,11)
            tagc(dd,cx,364,'UN ESCALIER DE 10 MARCHES',GOLD)
        elif key=='s2':
            tile(dd,40,150,100,70,'1',CYAN,36); tile(dd,172,150,100,70,'2',CORAL,36)
            lbl(dd,90,244,'MARCHE',CYAN,11); lbl(dd,222,244,'MARCHES',CORAL,11)
            T(dd,'OU',cx,178,20,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'UN PAS = 1 OU 2 MARCHES',CYAN)
        elif key=='s3':
            rows=[[2,2,2,2,2],[1,2,2,2,2,1],[1,1,1,1,1,1,1,1,1,1]]
            for i,r in enumerate(rows):
                if lt>0.3+i*0.6: sumrow(dd,126+i*52,r)
            if lt>1.9 and blink(t): qm(dd,cx,290,t,CORAL,30)
            tagc(dd,cx,364,'DE COMBIEN DE FAÇONS ?',GOLD)
        elif key=='q':
            stairs(dd,86,176,10,14,9,CYAN)
            for i,(l,txt,col) in enumerate((('A','20 FAÇONS',CORAL),('B','55 FAÇONS',GOLD),('C','89 FAÇONS',CYAN))):
                if lt>[0.3,1.3,2.8][i]:
                    y=190+i*46-0
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+12,16,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'89',cx,128,110,'press',80,GOLD,align='c',shadow=(5,5,BLACK))
            T(dd,'FAÇONS',cx,222,30,'press',20,CREAM,align='c')
            if lt>0.4: stamp(dd,cx,276,'RÉPONSE C',CYAN,15)
            tagc(dd,cx,364,'89 FAÇONS DE MONTER',GOLD)
        elif key=='r1':
            for i,(a,b) in enumerate(((1,1),(2,2),(3,3))):
                if lt>[0.0,1.6,3.3][i]:
                    y=126+i*62
                    stairs(dd,40,y+44,a,18,12,CYAN)
                    T(dd,'%d MARCHE%s'%(a,'S' if a>1 else ''),150,y+8,14,'press',10,CREAM)
                    T(dd,'= %d FAÇON%s'%(b,'S' if b>1 else ''),150,y+24,14,'press',10,GOLD)
            tagc(dd,cx,364,'1, 2, 3 FAÇONS',CYAN)
        elif key=='r2':
            tile(dd,30,134,110,46,'+1 MARCHE',CYAN,9) if lt>0.0 else None
            if lt>1.0: tile(dd,172,134,110,46,'+2 MARCHES',CORAL,9)
            if lt>2.2:
                tile(dd,36,214,56,46,'3',CYAN,20); T(dd,'+',110,229,24,'press',20,CREAM,align='c')
                tile(dd,130,214,56,46,'2',CORAL,20); T(dd,'=',208,229,24,'press',20,CREAM,align='c')
                if lt>3.0: tile(dd,226,214,56,46,'5',GOLD,20)
                lbl(dd,cx,284,'POUR 4 MARCHES',CREAM,10)
            tagc(dd,cx,364,'ON ADDITIONE LES DEUX CAS',GOLD)
        elif key=='r3':
            ths=[0,0.55,1.1,1.8,2.4,3.1]
            k=3+sum(1 for x in ths if lt>=x)
            fibgrid(dd,128,k)
            tagc(dd,cx,364,'SOMME DES DEUX D’AVANT',CORAL)
        elif key=='r4':
            fibgrid(dd,128,10,hl=9)
            if lt>0.3: stamp(dd,cx,262,'10 MARCHES = 89',GOLD,13)
            tagc(dd,cx,364,'DIX MARCHES : 89 FAÇONS',GOLD)
        elif key=='r5':
            numcard(dd,cx,146,'FIBONACCI',CYAN,24)
            for i,v in enumerate((1,1,2,3,5,8)):
                tile(dd,24+i*44,214,40,38,str(v),CORAL,14)
            if lt>0.6: lbl(dd,cx,290,'1 · 1 · 2 · 3 · 5 · 8 · 13 …',CREAM,10)
            tagc(dd,cx,364,'LA SUITE DE FIBONACCI',CYAN)
        elif key=='r8':
            x=cx-38; y=120
            poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#109'
    def fn(lay,dd):
        T(dd,'ESCALIER DE 10 MARCHES',SW/2,8,40,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMBIEN DE FAÇONS ?',SW/2,48,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        stairs(dd,21,300,10,27,17,CYAN)
        tile(dd,34,112,36,34,'1',CYAN,14); T(dd,'OU',90,122,16,'press',11,CREAM,align='c'); tile(dd,112,112,36,34,'2',CORAL,14)
        qm(dd,SW/2+4,150,t,CORAL,30)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="UN OU DEUX PAS À LA FOIS"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

body110=r'''
import math
CT=rgb('#BFEFFF'); CL=rgb('#5BB5D6'); CR=rgb('#3A86A8'); HOLEC=rgb('#070A14')
def hexpts(cx,cy,s): return [(cx,cy-s),(cx+.866*s,cy-.5*s),(cx+.866*s,cy+.5*s),(cx,cy+s),(cx-.866*s,cy+.5*s),(cx-.866*s,cy-.5*s)]
def cube_iso(dd,cx,cy,s,top=CT,left=CL,right=CR,edge=DARK):
    poly(dd,[(cx,cy-s),(cx+.866*s,cy-.5*s),(cx,cy),(cx-.866*s,cy-.5*s)],top)
    poly(dd,[(cx-.866*s,cy-.5*s),(cx,cy),(cx,cy+s),(cx-.866*s,cy+.5*s)],left)
    poly(dd,[(cx,cy),(cx+.866*s,cy-.5*s),(cx+.866*s,cy+.5*s),(cx,cy+s)],right)
    h=hexpts(cx,cy,s)
    for i in range(6): line(dd,h[i],h[(i+1)%6],edge,2)
    for a in ((cx-.866*s,cy-.5*s),(cx+.866*s,cy-.5*s),(cx,cy+s)): line(dd,(cx,cy),a,edge,2)
def top_hole(dd,cx,cy,s,k=0.5):
    mx,my=cx,cy-.5*s
    pts=[(mx+(x-mx)*k,my+(y-my)*k) for x,y in [(cx,cy-s),(cx+.866*s,cy-.5*s),(cx,cy),(cx-.866*s,cy-.5*s)]]
    poly(dd,pts,HOLEC)
    for i in range(4): line(dd,pts[i],pts[(i+1)%4],DARK,2)
def sq(dd,cx,cy,h,col,w=3,fill=None):
    pts=[(cx-h,cy-h),(cx+h,cy-h),(cx+h,cy+h),(cx-h,cy+h)]
    if fill: poly(dd,pts,fill)
    for i in range(4): line(dd,pts[i],pts[(i+1)%4],col,w)
HEADS_={'s1':[('Un cube plein ',CREAM),('de 10 cm',GOLD)],
 's2':[('Il y perce ',CREAM),('un trou',GOLD)],
 's3':[('Un cube ',CREAM),('identique',CYAN),(' doit le traverser',CREAM)],
 'q':[('Le 2e cube ',CREAM),('passe-t-il',GOLD),(NB+'?',CREAM)],
 'r0':[('Oui, ',CREAM),('avec de la marge',GOLD),(NB+'!',CREAM)],
 'r1':[('Regarde le cube ',CREAM),('en diagonale',CYAN)],
 'r2':[('Son ombre\u00a0: ',CREAM),('un hexagone',GOLD)],
 'r3':[('Dedans, un carré ',CREAM),('plus grand qu’une face',CORAL)],
 'r4':[('On perce ',CREAM),('dans cette direction',GOLD)],
 'r5':[('Le cube ',CREAM),('traverse',CYAN),(' le cube',CREAM)],
 'r6':[('Même un cube ',CREAM),('6 % plus grand',GOLD)],
 'r7':[('Le cube du ',CREAM),('prince Rupert',CORAL)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            cube_iso(dd,cx,222,62)
            numcard(dd,cx,122,'10 CM',CREAM,14)
            tagc(dd,cx,364,'UN CUBE PLEIN DE 10 CM',GOLD)
        elif key=='s2':
            cube_iso(dd,cx,222,62)
            if lt>0.5: top_hole(dd,cx,222,62,min(0.55,0.15+lt*0.25))
            tagc(dd,cx,364,'IL PERCE UN TROU',GOLD)
        elif key=='s3':
            cube_iso(dd,cx,262,50); top_hole(dd,cx,262,50,0.55)
            by=140+min(1.0,lt/2.0)*0
            cube_iso(dd,cx,by,50,CT,CL,CR)
            if blink(t): arrow_d(dd,cx,196,34,GOLD)
            lbl(dd,cx,334,'UN 2E CUBE IDENTIQUE',CYAN,10)
            tagc(dd,cx,364,'IL DOIT TRAVERSER',CYAN)
        elif key=='q':
            cube_iso(dd,cx,134,30); top_hole(dd,cx,134,30,0.55)
            for i,(l,txt,col) in enumerate((('A','IMPOSSIBLE',CORAL),('B','OUI, AVEC MARGE',GOLD),('C','OUI, MAIS IL CASSE',CYAN))):
                if lt>[0.1,1.5,3.3][i]:
                    y=178+i*46
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+13,16,'press',11,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'OUI!',cx,140,90,'press',54,GOLD,align='c',shadow=(5,5,BLACK))
            if lt>0.4: stamp(dd,cx,252,'RÉPONSE B',CYAN,15)
            tagc(dd,cx,364,'ÇA PASSE, AVEC DE LA MARGE',GOLD)
        elif key=='r1':
            cube_iso(dd,cx,214,68)
            line(dd,(cx-.5*68,214-1.4*68*0.5),(cx+.5*68,214+1.4*68*0.5),GOLD,3) if False else None
            if lt>0.5:
                disc(dd,cx,214,6,GOLD,DARK,2)
                lbl(dd,cx,320,'REGARD DANS L’AXE DE LA DIAGONALE',GOLD,8)
            tagc(dd,cx,364,'EN DIAGONALE',CYAN)
        elif key=='r2':
            h=hexpts(cx,206,78)
            poly(dd,h,CARD)
            for i in range(6): line(dd,h[i],h[(i+1)%6],GOLD,4)
            if lt>0.6: lbl(dd,cx,318,'HEXAGONE RÉGULIER',GOLD,10)
            tagc(dd,cx,364,'SON OMBRE : UN HEXAGONE',GOLD)
        elif key=='r3':
            R=78; h=hexpts(cx,206,R)
            poly(dd,h,CARD)
            for i in range(6): line(dd,h[i],h[(i+1)%6],DIM,3)
            g=min(1,lt/1.2)
            sq(dd,cx,206,0.6339*R*g,GOLD,4)
            if lt>1.4: sq(dd,cx,206,0.6124*R,CYAN,2)
            if lt>1.6: lbl(dd,cx,318,'PLUS GRAND QU’UNE FACE',CORAL,9)
            tagc(dd,cx,364,'UN CARRÉ PLUS GRAND QU’UNE FACE',CORAL)
        elif key=='r4':
            cube_iso(dd,cx,214,68)
            g=min(1,lt/1.0)
            sq(dd,cx,214,0.625*68*g,GOLD,2,HOLEC)
            tagc(dd,cx,364,'ON PERCE DANS CETTE DIRECTION',GOLD)
        elif key=='r5':
            cube_iso(dd,cx,206,68); sq(dd,cx,206,0.625*68,GOLD,2,HOLEC)
            g=min(1,lt/2.0); y=60+(206-60)*g
            sq(dd,cx,y,0.6124*68,CYAN,4,rgb('#2A6C8A'))
            lbl(dd,cx,318,'LE CUBE PASSE PAR LE TROU',CYAN,10)
            tagc(dd,cx,364,'IL TRAVERSE !',CYAN)
        elif key=='r6':
            numcard(dd,cx,150,'+ 6 %',GOLD,40)
            if lt>0.8: lbl(dd,cx,252,'UN CUBE PLUS GRAND PASSE AUSSI',CREAM,9)
            tagc(dd,cx,364,'JUSQU’À 6 % PLUS GRAND',GOLD)
        elif key=='r7':
            x=cx-52; y=150
            poly(dd,[(x,y+70),(x,y+8),(x+26,y+38),(x+52,y),(x+78,y+38),(x+104,y+8),(x+104,y+70)],GOLD,DARK)
            for i in range(3): disc(dd,x+22+i*30,y+54,5,[CORAL,CYAN,CORAL][i],DARK,2)
            insp(dd,cx,344,t,2.6) if False else None
            lbl(dd,cx,262,'UN PARI DU 17E SIÈCLE',CREAM,8)
            tagc(dd,cx,364,'LE CUBE DU PRINCE RUPERT',CORAL)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#110'
    def fn(lay,dd):
        T(dd,'UN CUBE TRAVERSE',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UN CUBE IDENTIQUE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cube_iso(dd,SW/2,246,50); top_hole(dd,SW/2,246,50,0.55)
        cube_iso(dd,SW/2,150,40)
        arrow_d(dd,SW/2+52,150,34,GOLD)
        qm(dd,SW/2-70,150,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="SANS LE CASSER EN DEUX"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
def mk(n,body,pill,nxt,hist,ans,sfx):
    t=re.sub(r"end=make_end2\(.*\)","end=make_end2('#%d',%r)"%(nxt,pill),tail)
    open(f'render_e{n}.py','w').write(head(n)+body+t)
    b=open('build_e108.py').read().replace('e108',f'e{n}').replace('ep108',f'ep{n}')
    old_h="[('s1', 2.38), ('s2', 4.8), ('s3', 8.0), ('q', 10.46)]"; old_a="[('r0', 0.0), ('r1', 3.28), ('r2', 6.5), ('r3', 9.12), ('r4', 13.08), ('r5', 15.08), ('r8', 18.18)]"
    assert old_h in b and old_a in b
    b=b.replace(old_h,repr(hist)).replace(old_a,repr(ans))
    order=['cover']+[k for k,_ in hist]+['dec','cd']+[k for k,_ in ans]+['e0','e1','e2','e3']
    b=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,b)
    keys=[k for k,_ in hist]+[k for k,_ in ans]
    b=re.sub(r"for k in \[.*?\]: whoosh\(T\[k\]-0.03\)\n.*?\n","for k in %r: whoosh(T[k]-0.03)\n%s\n"%([k for k in keys if k not in ('s1','r0')],sfx),b,flags=re.S,count=1)
    open(f'build_e{n}.py','w').write(b)
    open(f'mux_e{n}.sh','w').write(open('mux_e108.sh').read().replace('e108',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e108.py').read().replace('e108',f'e{n}'))
mk(109,body109,'ENREGISTRE CETTE ÉNIGME',110,[('s1',3.46),('s2',6.0),('s3',8.78),('q',11.5)],
   [('r0',0.0),('r1',2.78),('r2',8.24),('r3',12.5),('r4',17.0),('r5',19.16),('r8',21.04)],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
mk(110,body110,'ENVOIE-LA À QUELQU’UN',111,[('s1',3.22),('s2',6.64),('s3',8.06),('q',13.5)],
   [('r0',0.0),('r1',3.44),('r2',6.5),('r3',9.04),('r4',13.92),('r5',16.72),('r6',19.5),('r7',21.74),('r8',23.86)],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
