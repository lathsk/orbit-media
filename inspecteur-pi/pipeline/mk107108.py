# génère render/build/mux/music des épisodes 105 (ruban de Möbius) et 106 (augmentations), base 104
import re,wave,numpy as np
src=open('render_e106.py').read()
tail=src[src.index('def _glue'):]
def head(n):
    return '''from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#%d'
def blink(t): return int(t*2.5)%%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)
'''%n

body107=r'''
METAL=rgb('#9AA6BF'); HOT=rgb('#FF6A3D'); HOLE=rgb('#0B0F1C')
FL1=rgb('#FF7A2E'); FL2=rgb('#FFD23F'); FL3=rgb('#FFF3B0')
def mixc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def ring(dd,cx,cy,R,r,col=METAL,edge=DARK):
    disc(dd,cx,cy,R,col,edge,3); disc(dd,cx,cy,r,HOLE,edge,3)
    disc(dd,cx-R*0.55,cy-R*0.55,max(3,R*0.07),CREAM)
def flame(dd,cx,y,t,k=1.0):
    fl=math.sin(t*14)*3*k; w=30*k; h=50*k
    poly(dd,[(cx-w,y),(cx-w*0.75,y-h*0.45),(cx-6*k+fl,y-h*0.5),(cx+fl*1.6,y-h),(cx+9*k+fl,y-h*0.5),(cx+w*0.75,y-h*0.45),(cx+w,y)],FL1)
    w2=w*0.62; h2=h*0.66
    poly(dd,[(cx-w2,y),(cx-w2*0.7,y-h2*0.45),(cx-3*k+fl,y-h2*0.5),(cx+fl*1.2,y-h2),(cx+6*k+fl,y-h2*0.5),(cx+w2*0.7,y-h2*0.45),(cx+w2,y)],FL2)
    w3=w*0.3; h3=h*0.33
    poly(dd,[(cx-w3,y),(cx,y-h3),(cx+w3,y)],FL3)
def rad_arrows(dd,cx,cy,R,col=GOLD,w=4):
    for a in (45,135,225,315,0,90,180,270):
        c=math.cos(math.radians(a)); s_=math.sin(math.radians(a))
        line(dd,(cx+c*(R+6),cy+s_*(R+6)),(cx+c*(R+22),cy+s_*(R+22)),col,w)
        poly(dd,[(cx+c*(R+30),cy+s_*(R+30)),(cx+c*(R+16)-s_*7,cy+s_*(R+16)+c*7),(cx+c*(R+16)+s_*7,cy+s_*(R+16)-c*7)],col)
HEADS_={'s1':[('Un ',CREAM),('anneau de métal',GOLD)],
 's2':[('On le pose ',CREAM),('sur la flamme',CORAL)],
 's3':[('Le métal chauffe, ',CREAM),('il se dilate',GOLD)],
 'q':[('Que devient ',CREAM),('le trou',GOLD),(NB+'?',CREAM)],
 'r0':[('Le trou ',CREAM),('grandit',CORAL),(NB+'!',CREAM)],
 'r1':[('Tout l’anneau ',CREAM),('se dilate',GOLD)],
 'r2':[('Comme une photo ',CREAM),('agrandie',CYAN)],
 'r3':[('Chaque morceau ',CREAM),('s’écarte',GOLD)],
 'r4':[('Le cercle entier ',CREAM),('s’élargit',CORAL)],
 'r5':[('Couvercle coincé\u00a0? ',CREAM),('Eau chaude',CYAN)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            ring(dd,cx,196,78,28)
            insp(dd,cx,346,t,2.6) if False else None
            lbl(dd,cx,300,'MÉTAL FROID',CYAN,11)
            tagc(dd,cx,364,'UN ANNEAU AVEC UN TROU',GOLD)
        elif key=='s2':
            ring(dd,cx,150,66,24,mixc(METAL,HOT,min(1,lt/3.0)))
            flame(dd,cx,320,t,1.5)
            tagc(dd,cx,364,'ON LE CHAUFFE',CORAL)
        elif key=='s3':
            p=min(1,lt/1.5); R=70+8*p
            ring(dd,cx,190,R,26,mixc(METAL,HOT,p))
            if lt>0.5: rad_arrows(dd,cx,190,R,GOLD,4)
            if lt>1.0: stamp(dd,cx,322,'CHAUD = DILATÉ',GOLD,12)
            tagc(dd,cx,364,'LE MÉTAL SE DILATE',GOLD)
        elif key=='q':
            ring(dd,cx,150,60,22,HOT)
            if blink(t): qm(dd,cx,128,t,CORAL,22)
            for i,(l,txt,col) in enumerate((('A','RÉTRÉCIT',CORAL),('B','RESTE PAREIL',GOLD),('C','GRANDIT',CYAN))):
                if lt>[1.8,3.3,5.0][i]:
                    y=236+i*40
                    box(dd,28,y,256,34,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,34,34,fill=col); T(dd,l,45,y+9,18,'press',14,DARK,align='c')
                    T(dd,txt,176,y+10,16,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            R,r=84,38
            ring(dd,cx,196,R,r,HOT)
            for i in range(28):
                a=2*math.pi*i/28
                if i%2==0: disc(dd,cx+26*math.cos(a),196+26*math.sin(a),2,CREAM)
            if lt>0.4: stamp(dd,cx,318,'RÉPONSE C',GOLD,15)
            tagc(dd,cx,364,'LE TROU GRANDIT',CYAN)
        elif key=='r1':
            ring(dd,82,190,44,16,CYAN); ring(dd,222,190,60,22,HOT)
            arrow_r(dd,118,190,34,GOLD) if False else None
            lbl(dd,82,258,'FROID',CYAN,11); lbl(dd,222,268,'CHAUD',CORAL,11)
            if lt>1.0: stamp(dd,cx,326,'TROU COMPRIS',GOLD,13)
            tagc(dd,cx,364,'TOUT S’AGRANDIT ENSEMBLE',GOLD)
        elif key=='r2':
            box(dd,16,176,96,96,fill=CARD,border=CREAM,bw=3); ring(dd,64,224,32,12,METAL)
            g=min(1,max(0,(lt-0.6)/1.0))
            wd=96+50*g
            box(dd,128,150,wd+8,wd+8,fill=CARD,border=CREAM,bw=3); ring(dd,128+(wd+8)/2,150+(wd+8)/2,32*wd/96,12*wd/96,METAL)
            lbl(dd,64,290,'PHOTO',CREAM,11)
            if lt>1.6: lbl(dd,205,318,'AGRANDIE',GOLD,11)
            tagc(dd,cx,364,'LE TROU SUIT LE MOUVEMENT',CYAN)
        elif key=='r3':
            R=54+min(1.0,lt/2.0)*22; n=24
            for i in range(n):
                a=2*math.pi*i/n+0.13
                x=cx+R*math.cos(a); y=196+R*math.sin(a)
                box(dd,x-8,y-8,16,16,fill=mixc(METAL,HOT,min(1,lt/2.0)),border=DARK,bw=2)
            if lt>0.6: lbl(dd,cx,196-6,'ESPACE',GOLD,10)
            tagc(dd,cx,364,'LES MORCEAUX S’ÉCARTENT',GOLD)
        elif key=='r4':
            ring(dd,cx,190,92,60,HOT)
            for i in range(36):
                a=2*math.pi*i/36
                if i%2==0: disc(dd,cx+40*math.cos(a),190+40*math.sin(a),2,CREAM)
            for a in (0,60,120,180,240,300):
                c=math.cos(math.radians(a)); s_=math.sin(math.radians(a))
                line(dd,(cx+c*42,190+s_*42),(cx+c*54,190+s_*54),GOLD,4)
            tagc(dd,cx,364,'LE TROU S’ÉLARGIT AUSSI',CORAL)
        elif key=='r5':
            box(dd,106,176,100,110,fill=rgb('#3A6A86'),border=CREAM,bw=3)
            lw=100+min(1.0,lt/2.5)*14
            box(dd,cx-lw/2,150,lw,28,fill=METAL,border=DARK,bw=3)
            for i in range(5):
                y=96+((t*70+i*30)%60)
                disc(dd,cx-30+i*15,y,4,rgb('#7FD0FF'))
            box(dd,cx-48,84,96,10,fill=HOT,border=DARK,bw=2)
            if lt>1.0:
                line(dd,(cx-lw/2-4,164),(cx-lw/2-26,164),GOLD,4); line(dd,(cx+lw/2+4,164),(cx+lw/2+26,164),GOLD,4)
            lbl(dd,cx,310,'LE COUVERCLE SE DESSERRE',CORAL,10)
            tagc(dd,cx,364,'ASTUCE DU BOCAL',CYAN)
        elif key=='r8':
            x=cx-38; y=120
            poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#107'
    def fn(lay,dd):
        T(dd,'ANNEAU CHAUFFÉ :',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE TROU ?',SW/2,50,52,'anton',42,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        ring(dd,SW/2,176,70,24,HOT)
        flame(dd,SW/2,296,t,1.1)
        qm(dd,SW/2,150,t,CORAL,24)
        B.band(lay,SH-60,56); d2_=ImageDraw.Draw(lay); txt="RÉTRÉCIT, PAREIL OU GRANDIT ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-40,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body108=r'''
import random
WOODA=rgb('#2B2030'); WOODB=rgb('#352740'); LINEC=rgb('#B58A4A'); NDL=rgb('#8FE3FF')
def scatter(dd,y0,sp,rows=3,cnt=24,seed=1,show=24,cross_col=GOLD,mark=True):
    for i in range(rows):
        box(dd,12,y0+i*sp,288,sp,fill=WOODA if i%2==0 else WOODB)
    for i in range(rows+1): box(dd,12,y0+i*sp-1,288,3,fill=LINEC)
    r=random.Random(seed); lines=[y0+i*sp for i in range(rows+1)]
    for i in range(cnt):
        x=r.uniform(30,282); y=y0+sp*(0.5+(rows-1)*r.random()) if False else r.uniform(y0+0.5*sp,y0+(rows-0.5)*sp); a=r.uniform(0,math.pi)
        dy=sp/2*math.sin(a); dx=sp/2*math.cos(a)
        crossed=any(min(y-dy,y+dy)<=l<=max(y-dy,y+dy) for l in lines)
        if i>=show: continue
        col=cross_col if (crossed and mark) else NDL
        line(dd,(x-dx,y-dy),(x+dx,y+dy),col,4)
        disc(dd,x-dx,y-dy,3,CREAM); disc(dd,x+dx,y+dy,3,CREAM)
def one_needle(dd,x,y,a,L=64,col=GOLD):
    dx=L/2*math.cos(a); dy=L/2*math.sin(a)
    line(dd,(x-dx,y-dy),(x+dx,y+dy),col,5); disc(dd,x-dx,y-dy,4,CREAM); disc(dd,x+dx,y+dy,4,CREAM)
HEADS_={'s1':[('Des lattes ',CREAM),('de 5 cm',GOLD)],
 's2':[('Une ',CREAM),('aiguille de 5 cm',CYAN),(' tombe',CREAM)],
 's3':[('Au hasard, ',CREAM),('dans tous les sens',GOLD)],
 'q':[('Elle touche une ligne\u00a0: ',CREAM),('quelle chance',GOLD),(NB+'?',CREAM)],
 'r0':[('Presque ',CREAM),('2 chances sur 3',GOLD)],
 'r1':[('Exactement ',CREAM),('2 divisé par pi',CYAN)],
 'r2':[('Pi, le nombre ',CREAM),('des cercles',CORAL),(NB+'!',CREAM)],
 'r3':[('Une aiguille pointe dans ',CREAM),('toutes les directions',GOLD)],
 'r4':[('Voilà pourquoi ',CREAM),('pi s’invite',CORAL)],
 'r5':[('Des milliers d’aiguilles : ',CREAM),('on calcule pi',CYAN)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            scatter(dd,130,64,3,0,show=0)
            line(dd,(34,131),(34,193),CREAM,3); line(dd,(28,131),(40,131),CREAM,3); line(dd,(28,193),(40,193),CREAM,3)
            numcard(dd,150,146,'5 CM',CREAM,12)
            tagc(dd,cx,364,'DES LATTES LARGES DE 5 CM',GOLD)
        elif key=='s2':
            scatter(dd,130,64,3,0,show=0)
            y=118+min(1.0,lt/1.6)*130; a=0.5+min(1.0,lt/1.6)*1.0
            one_needle(dd,cx,y,a,64,GOLD)
            lbl(dd,cx,336,'AIGUILLE : 5 CM',CYAN,10)
            tagc(dd,cx,364,'ELLE TOMBE',CYAN)
        elif key=='s3':
            scatter(dd,130,64,3,24,show=int(min(24,1+lt*6)),mark=False)
            tagc(dd,cx,364,'AU HASARD, DANS TOUS LES SENS',GOLD)
        elif key=='q':
            one_needle(dd,cx,132,0.4,64,GOLD)
            for i,(l,txt,col) in enumerate((('A','1 CHANCE SUR 3',CORAL),('B','1 CHANCE SUR 2',GOLD),('C','PRESQUE 2 SUR 3',CYAN))):
                if lt>[2.6,4.1,5.2][i]-0.2:
                    y=178+i*46
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+12,16,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'64 %',cx,140,96,'press',64,GOLD,align='c',shadow=(5,5,BLACK))
            if lt>0.4: stamp(dd,cx,256,'RÉPONSE C',CYAN,15)
            tagc(dd,cx,364,'PRESQUE 2 CHANCES SUR 3',GOLD)
        elif key=='r1':
            numcard(dd,cx,128,'2 ÷ PI',CYAN,26)
            if lt>0.8: arrow_d(dd,cx,198,30,CREAM)
            if lt>1.4: numcard(dd,cx,240,'= 0,64',GOLD,22)
            tagc(dd,cx,364,'SOIT 64 %',GOLD)
        elif key=='r2':
            disc(dd,cx,198,66,CARD,CYAN,4)
            line(dd,(cx-66,198),(cx+66,198),GOLD,4)
            lbl(dd,cx,222,'PI = 3,14...',CREAM,12)
            if lt>0.8: lbl(dd,cx,290,'CERCLE ÷ DIAMÈTRE',CORAL,10)
            tagc(dd,cx,364,'LE NOMBRE DES CERCLES',CORAL)
        elif key=='r3':
            disc(dd,cx,200,70,CARD,CYAN,3)
            for i in range(12):
                a=math.pi*i/12; line(dd,(cx-30*math.cos(a),200-30*math.sin(a)),(cx+30*math.cos(a),200+30*math.sin(a)),DIM,2)
            one_needle(dd,cx,200,lt*1.8,64,GOLD)
            lbl(dd,cx,300,'TOUTES LES DIRECTIONS',CREAM,10)
            tagc(dd,cx,364,'UN CERCLE DE DIRECTIONS',GOLD)
        elif key=='r4':
            numcard(dd,cx,124,'DIRECTIONS = CERCLE',CYAN,12)
            arrow_d(dd,cx,174,30,CREAM)
            if lt>0.8: numcard(dd,cx,216,'DONC PI',CORAL,22)
            insp(dd,cx,346,t,2.4)
            tagc(dd,cx,364,'LE CERCLE FAIT ENTRER PI',CORAL)
        elif key=='r5':
            scatter(dd,130,64,3,24,show=int(min(24,1+lt*8)))
            lbl(dd,cx,336,'+ DE LANCERS = + DE PRÉCISION',CYAN,9)
            tagc(dd,cx,364,'ON RETROUVE PI',CYAN)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#108'
    def fn(lay,dd):
        T(dd,'CETTE AIGUILLE',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TOUCHE UNE LIGNE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        scatter(dd,118,56,3,9,seed=1,show=9,mark=False)
        one_needle(dd,SW/2,206,0.5,56,GOLD)
        qm(dd,SW/2,292,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="PLUS D’UNE CHANCE SUR DEUX ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
def mk(n,body,pill,nxt,hist,ans,sfx):
    t=tail
    t=re.sub(r"end=make_end2\(.*\)","end=make_end2('#%d',%r)"%(nxt,pill),t)
    open(f'render_e{n}.py','w').write(head(n)+body+t)
    b=open('build_e106.py').read().replace('e106',f'e{n}').replace('ep106',f'ep{n}')
    b=b.replace("L=0.31; a=","L=%s; a="%hist[0]).replace("[('s1', 3.16), ('s2', 5.7), ('s3', 10.86), ('q', 16.6)]",repr(hist[1]))
    b=b.replace("L=0.22; c_=","L=%s; c_="%ans[0]).replace("[('r0', 0.0), ('r1', 2.54), ('r2', 8.58), ('r3', 10.9), ('r4', 14.62), ('r5', 19.56), ('r6', 21.9), ('r8', 24.1)]",repr(ans[1]))
    keys=[k for k,_ in hist[1]]+[k for k,_ in ans[1]]
    b=re.sub(r"order=\[.*?\]\n","order=%r\n"%(['cover']+[k for k,_ in hist[1]]+['dec','cd']+[k for k,_ in ans[1]]+['e0','e1','e2','e3']),b)
    b=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0.03\)\n.*?\n","for k in %r: whoosh(T[k]-0.03)\n%s\n"%([k for k in keys if k not in ('s1','r0')],sfx),b)
    open(f'build_e{n}.py','w').write(b)
    open(f'mux_e{n}.sh','w').write(open('mux_e106.sh').read().replace('e106',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e106.py').read().replace('e106',f'e{n}'))
mk(107,body107,'ENREGISTRE CETTE ÉNIGME',108,(0.0,[('s1',3.12),('s2',6.9),('s3',9.96),('q',12.1)]),
   (0.0,[('r0',0.0),('r1',2.54),('r2',5.02),('r3',9.66),('r4',12.16),('r5',14.4),('r8',20.22)]),"chime(T['r0']);thump(T['r0']+0.25);")
mk(108,body108,'ENVOIE-LA À QUELQU’UN',109,(0.0,[('s1',2.38),('s2',4.8),('s3',8.0),('q',10.46)]),
   (0.0,[('r0',0.0),('r1',3.28),('r2',6.5),('r3',9.12),('r4',13.08),('r5',15.08),('r8',18.18)]),"chime(T['r0']);chime(T['r2']);thump(T['r0']+0.25);")
