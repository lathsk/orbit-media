# génère render/build/mux/music des épisodes 105 (ruban de Möbius) et 106 (augmentations), base 104
import re,wave,numpy as np
src=open('render_e104.py').read()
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

body105=r'''
TOPC=GOLD; BOTC=CYAN; ONE=rgb('#FF7A59'); PAPER=rgb('#F3E6CF')
def shade(c,k): return tuple(int(c[i]*k) for i in range(3))
def mob(dd,cx,cy,R,W,rot=0.0,cut=0.0,tmax=2*math.pi,d=0.0,cols=None,edge=True,mark=False,h=1):
    # ruban de Möbius en 3D (peintre) : moitié v>0 or, v<0 cyan ; cut = longueur déjà découpée (0..1)
    nu=int(110*tmax/(2*math.pi)); tilt=0.92
    bands=((-W,0.0),(0.0,W)) if d==0.0 else ((d-W,d+W),)
    def P(t,v):
        a=t+rot
        x=(R+v*math.cos(h*t/2))*math.cos(a); y=(R+v*math.cos(h*t/2))*math.sin(a); z=v*math.sin(h*t/2)
        return (cx+x, cy+y*math.cos(tilt)-z*math.sin(tilt)*1.25, y*math.sin(tilt)+z*math.cos(tilt))
    quads=[]
    for j,(v0,v1) in enumerate(bands):
        for i in range(nu):
            t0=tmax*i/nu; t1=tmax*(i+1)/nu+0.004
            p=[P(t0,v0),P(t1,v0),P(t1,v1),P(t0,v1)]
            z=sum(q[2] for q in p)/4
            base=(cols[j] if cols else (BOTC if j==0 else TOPC))
            lum=(0.62+0.38*abs(math.cos(t0/2+0.3))) if h==1 else (0.48+0.52*abs(math.cos(h*t0/2)))
            quads.append((z,[(q[0],q[1]) for q in p],shade(base,lum),(p[0],p[1],p[2],p[3]),i/nu,j))
    quads.sort(key=lambda q:q[0])
    for z,pts,col,p,fr,j in quads:
        poly(dd,pts,col)
        if edge:
            if d!=0.0 or j==0: line(dd,p[0][:2],p[1][:2],DARK,2)
            if d!=0.0 or j==1: line(dd,p[3][:2],p[2][:2],DARK,2)
        if d==0.0 and j==1 and cut>0 and fr<cut:
            if int(fr*nu)%4!=3: line(dd,p[0][:2],p[1][:2],DARK,4)
    if d==0.0 and cut>0:
        front=P(tmax*min(cut,0.999),0.0); return (front[0],front[1])
    return None
def scissors(dd,x,y,t,k=1.0,col=CREAM):
    o=(6 if int(t*6)%2 else 2)*k
    line(dd,(x,y),(x+22*k,y-o),col,4*k); line(dd,(x,y),(x+22*k,y+o),col,4*k)
    line(dd,(x,y),(x-10*k,y+o*0.8),col,3*k); line(dd,(x,y),(x-10*k,y-o*0.8),col,3*k)
    for s in (-1,1): disc(dd,x-15*k,y+s*(o*0.9+3*k),6*k,None,CORAL,3)
def strip(dd,x,y,w,h,twist=0.0):
    # bande de papier à plat ; twist 0..1 : demi-tour sur le bout droit
    n=60; top=[]; bot=[]
    for i in range(n+1):
        u=i/n; a=0.0
        if u>0.55: a=math.pi*twist*((u-0.55)/0.45)
        c=math.cos(a); top.append((x+w*u,y+h/2-c*h/2)); bot.append((x+w*u,y+h/2+c*h/2))
    mid=y+h/2
    for i in range(n):
        flip=(bot[i][1]+bot[i+1][1])<(top[i][1]+top[i+1][1])
        poly(dd,[top[i],top[i+1],(top[i+1][0],mid),(top[i][0],mid)],BOTC if flip else TOPC)
        poly(dd,[(bot[i][0],mid),(bot[i+1][0],mid),bot[i+1],bot[i]],TOPC if flip else BOTC)
        line(dd,top[i],top[i+1],DARK,3); line(dd,bot[i],bot[i+1],DARK,3)
    line(dd,top[0],bot[0],DARK,3); line(dd,top[n],bot[n],DARK,3)
def seam(dd,p=1.0):
    # bande à plat : la moitié du haut (à droite) se recolle à la moitié du bas (à gauche)
    x0,x1=50,262; y=158
    box(dd,x0,y,x1-x0,32,fill=TOPC); box(dd,x0,y+32,x1-x0,32,fill=BOTC)
    box(dd,x0,y+31,x1-x0,2,fill=DARK)
    def path(pts,col,f):
        L=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; rem=sum(L)*f
        for i,l in enumerate(L):
            if rem<=0: break
            k=min(1,rem/l); a=pts[i]; b=pts[i+1]
            line(dd,a,(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k),col,5); rem-=l
        if f>=1:
            a,b=pts[-2],pts[-1]; poly(dd,[(b[0]+1,b[1]),(b[0]-11,b[1]-9),(b[0]-11,b[1]+9)],col)
    path([(x1,y+16),(x1+26,y+16),(x1+26,y+96),(16,y+96),(16,y+48),(x0,y+48)],GOLD,p)
    path([(x1,y+48),(x1+14,y+48),(x1+14,y-24),(30,y-24),(30,y+16),(x0,y+16)],CYAN,p)
HEADS_={'s1':[('Une longue ',CREAM),('bande de papier',GOLD)],
 's2':[('Un ',CREAM),('demi-tour',GOLD),(' à un seul bout',CREAM)],
 's3':[('Puis il ',CREAM),('colle les deux bouts',CYAN)],
 's4':[('Il coupe tout le long, ',CREAM),('en plein milieu',CORAL)],
 'q':[('Il obtient ',CREAM),('quoi',GOLD),(NB+'?',CREAM)],
 'r0':[('Une ',CREAM),('seule boucle',CORAL),(NB+'!',CREAM)],
 'r1':[('Elle est juste ',CREAM),('2 fois plus longue',GOLD)],
 'r2':[('Tout vient du ',CREAM),('demi-tour',GOLD)],
 'r3':[('La moitié du ',CREAM),('haut',GOLD),(' se colle à celle du ',CREAM),('bas',CYAN)],
 'r4':[('Suis le haut : tu ',CREAM),('arrives en bas',CYAN)],
 'r5':[('Les deux moitiés n’en font ',CREAM),('qu’une',CORAL),(NB+'!',CREAM)],
 'r6':[('Essaie ce soir avec ',CREAM),('une feuille',GOLD)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            strip(dd,24,160,264*min(1,0.25+lt/1.0),56)
            insp(dd,cx,340,t,3.6)
            tagc(dd,cx,364,'UNE BANDE TOUTE SIMPLE',GOLD)
        elif key=='s2':
            tw_=min(1,max(0,(lt-0.15)/1.0))
            strip(dd,24,170,264,66,tw_)
            if lt>0.6: lbl(dd,238,130,'DEMI-TOUR',CORAL,11); poly(dd,[(228,152),(248,152),(238,164)],CORAL)
            insp(dd,70,340,t,2.6)
            tagc(dd,cx,364,'OR DESSUS, BLEU DESSOUS... PUIS L’INVERSE',GOLD) if False else tagc(dd,cx,364,'UN BOUT SE RETOURNE',GOLD)
        elif key=='s3':
            mob(dd,cx,222,96,32,rot=1.0+lt*0.35)
            if lt>0.6: stamp(dd,cx,320,'COLLÉ !',GOLD,13)
            tagc(dd,cx,364,'UNE BOUCLE UN PEU TORDUE',CYAN)
        elif key=='s4':
            c=min(1,max(0,(lt-1.2)/(max(1.0,dur-1.6))))
            f=mob(dd,cx,226,100,34,rot=1.2,cut=c)
            if f: scissors(dd,f[0],f[1],t,1.3)
            else: scissors(dd,cx+40,128,t,1.6)
            tagc(dd,cx,364,'COUPE AU MILIEU',CORAL)
        elif key=='q':
            mob(dd,cx,176,80,26,rot=1.2+lt*0.12,cut=1.0)
            if lt>1.6: numcard(dd,cx,262,'A : 2 BOUCLES',GOLD,14)
            if lt>2.6: numcard(dd,cx,312,'B : 1 BOUCLE',CYAN,14)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            mob(dd,cx,216,116,24,rot=1.0+lt*0.3,h=4,cols=(ONE,ONE))
            if lt>0.3: stamp(dd,cx,324,'RÉPONSE B',CORAL,15)
            tagc(dd,cx,364,'UNE SEULE BOUCLE',GOLD)
        elif key=='r1':
            lbl(dd,cx,108,'AVANT',CREAM,11)
            box(dd,84,136,144,26,fill=TOPC,border=DARK,bw=3)
            lbl(dd,cx,190,'APRÈS',CREAM,11)
            g=min(1,max(0,(lt-0.3)/0.8))
            box(dd,12,218,144+144*g,26,fill=ONE,border=DARK,bw=3)
            if lt>1.2: numcard(dd,cx,272,'LONGUEUR × 2',GOLD,15)
            tagc(dd,cx,364,'2 FOIS PLUS LONGUE',GOLD)
        elif key=='r2':
            mob(dd,cx,212,100,34,rot=0.25)
            if lt>0.5: lbl(dd,cx,306,'LE DEMI-TOUR CHANGE TOUT',GOLD,10)
            tagc(dd,cx,364,'POURQUOI ?',CORAL)
        elif key=='r3':
            seam(dd,min(1,max(0,(lt-0.3)/1.6)))
            lbl(dd,cx,108,'LE COLLAGE, VU À PLAT',CREAM,10)
            tagc(dd,cx,364,'HAUT → BAS'.replace('→','VERS'),GOLD)
        elif key=='r4':
            seam(dd,1.0)
            a=(lt/1.8)%2
            first=lt<1.8
            x=50+212*(a%1); yy=174 if a<1 else 206
            disc(dd,x,yy,11,CREAM,DARK,3)
            lbl(dd,cx,108,'TOUR 1 : EN HAUT' if a<1 else 'TOUR 2 : EN BAS',GOLD if a<1 else CYAN,11)
            tagc(dd,cx,364,'SANS JAMAIS LEVER LE DOIGT',CYAN)
        elif key=='r5':
            mob(dd,cx,216,116,24,rot=2.2+lt*0.5,h=4,cols=(ONE,ONE))
            if lt>0.5: stamp(dd,cx,324,'1 SEUL MORCEAU',GOLD,12)
            tagc(dd,cx,364,'HAUT + BAS = LA MÊME BOUCLE',CORAL)
        elif key=='r6':
            strip(dd,30,126,252,40,1.0)
            scissors(dd,cx-20,212,t,2.4)
            insp(dd,cx,340,t,3.2)
            tagc(dd,cx,364,'PAPIER, COLLE, CISEAUX',GOLD)
        elif key=='r8':
            x=cx-38; y=120
            poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#105'
    def fn(lay,dd):
        T(dd,'COUPE CE RUBAN :',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMBIEN ?',SW/2,50,52,'anton',42,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        f=mob(dd,SW/2,204,108,36,rot=1.2+t*0.25,cut=0.62)
        scissors(dd,f[0],f[1],t,1.4)
        qm(dd,SW/2,292,t,CORAL,40)
        B.band(lay,SH-60,56); d2_=ImageDraw.Draw(lay); txt="2 BOUCLES, OU 1 SEULE ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-40,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body106=r'''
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
'''
def mk(n,body,pill,nxt,hist,ans,sfx):
    t=tail
    t=re.sub(r"end=make_end2\(.*\)","end=make_end2('#%d',%r)"%(nxt,pill),t)
    open(f'render_e{n}.py','w').write(head(n)+body+t)
    b=open('build_e104.py').read().replace('e104',f'e{n}').replace('ep104',f'ep{n}')
    b=b.replace("L=0.23; a=","L=%s; a="%hist[0]).replace("[('s1', 3.44), ('s2', 8.9), ('s3', 10.6), ('s4', 13.54), ('q', 16.84)]",repr(hist[1]))
    b=b.replace("L=0.17; c_=","L=%s; c_="%ans[0]).replace("[('r0', 0.0), ('r1', 1.14), ('r2', 2.94), ('r3', 5.54), ('r4', 8.58), ('r5', 11.64), ('r6', 14.26), ('r8', 16.92)]",repr(ans[1]))
    keys=[k for k,_ in hist[1]]+['r0','r1','r2','r3','r4','r5','r6','r8']
    b=re.sub(r"order=\[.*?\]\n","order=%r\n"%(['cover']+[k for k,_ in hist[1]]+['dec','cd']+[k for k,_ in ans[1]]+['e0','e1','e2','e3']),b)
    b=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0.03\)\n.*?\n","for k in %r: whoosh(T[k]-0.03)\n%s\n"%([k for k in keys if k not in ('s1','r0')],sfx),b)
    open(f'build_e{n}.py','w').write(b)
    open(f'mux_e{n}.sh','w').write(open('mux_e104.sh').read().replace('e104',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e104.py').read().replace('e104',f'e{n}'))
mk(105,body105,'ENREGISTRE CETTE ÉNIGME',106,(0.28,[('s1',2.38),('s2',4.68),('s3',6.30),('s4',9.74),('q',14.76)]),
   (0.30,[('r0',0.0),('r1',1.52),('r2',3.80),('r3',6.34),('r4',10.04),('r5',14.58),('r6',16.48),('r8',18.42)]),"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
mk(106,body106,'ENVOIE-LA À QUELQU’UN',107,(0.31,[('s1',3.16),('s2',5.70),('s3',10.86),('q',16.60)]),
   (0.22,[('r0',0.0),('r1',2.54),('r2',8.58),('r3',10.90),('r4',14.62),('r5',19.56),('r6',21.90),('r8',24.10)]),"chime(T['r0']);chime(T['r2']+0.8);thump(T['r0']+0.25);")
