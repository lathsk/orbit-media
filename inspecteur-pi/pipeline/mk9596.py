# génère render/build/mux/music des épisodes 095 et 096 (base 088)
import re,wave,numpy as np
src=open('render_e88.py').read()
head=src.split("NB='\\u00a0'")[0]
tail=src[src.index('def _glue'):]

COMMON=r"""
NB=' '
"""

body95=COMMON+r'''
MIR=rgb('#1C3550'); MIRL=rgb('#8FE3FF'); FRAMEC=rgb('#B58A4A')
def mirror(dd,x,y,w,h):
    box(dd,x-5,y-5,w+10,h+10,fill=FRAMEC,border=DARK,bw=3,shadow=(3,3,BLACK))
    box(dd,x,y,w,h,fill=MIR)
    for i in range(3): dd.line([((x+8+i*9)*S,(y+6)*S),((x+4)*S,(y+10+i*9)*S)],fill=MIRL,width=2*S)
def refl(dd,cx,top,k,rows=18):
    sprite(dd,DET[:rows],DPAL,cx-10*k,top,k,20)
def line(dd,a,b,col,w=3,p=1.0):
    if p<=0: return
    x=a[0]+(b[0]-a[0])*p; y=a[1]+(b[1]-a[1])*p
    dd.line([(a[0]*S,a[1]*S),(x*S,y*S)],fill=col,width=w*S)
    disc(dd,x,y,4,col)
def ray(dd,src_,hit,eye,col,p):
    line(dd,src_,hit,col,3,min(1,p*2)); 
    if p>0.5: line(dd,hit,eye,col,3,min(1,p*2-1))
def ruler(dd,x,y0,y1,col=GOLD):
    box(dd,x,y0,3,y1-y0,fill=col)
    for y in (y0,y1-3): box(dd,x-6,y,15,3,fill=col)
def floor(dd,y): box(dd,8,y,296,5,fill=GREY)
FEET=330; K=8.0; TOP=FEET-24*K; EYE=FEET-19.5*K; MX=252
HIT_F=(MX,(EYE+FEET)/2); HIT_H=(MX,(TOP+EYE)/2)
def diagram(dd,t,xc=70,pf=1.0,ph=0.0,seg=False,faint=False):
    floor(dd,FEET)
    box(dd,MX,104,12,226,fill=CARD,border=DARK,bw=2)
    y0,y1=(HIT_H[1],HIT_F[1])
    box(dd,MX,y0,12,y1-y0,fill=GOLD if seg else MIRL,border=DARK,bw=2)
    insp(dd,xc,FEET,0.0,K)
    eye=(xc+14,EYE)
    if pf>0: ray(dd,(xc+16,FEET-3),HIT_F,eye,CORAL,pf)
    if ph>0: ray(dd,(xc+14,TOP+4),HIT_H,eye,CYAN,ph)
HEADS_={'s1':[('L’inspecteur mesure ',CREAM),('1,80'+NB+'m',GOLD)],
 's2':[('Devant lui : un ',CREAM),('petit miroir',CYAN)],
 's3':[('Il ne voit ',CREAM),('pas ses chaussures',CORAL),(NB+'!',CREAM)],
 's4':[('Alors il ',CREAM),('recule',GOLD),(', encore et encore',CREAM)],
 'q':[('Quelle ',CREAM),('taille minimale',GOLD),(' pour le miroir'+NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('reculer ne change rien',GOLD),(NB+'!',CREAM)],
 'r1':[('La lumière ',CREAM),('rebondit',CORAL),(' sur le miroir',CREAM)],
 'r2':[('Il suffit d’un point à ',CREAM),('mi-hauteur',GOLD)],
 'r3':[('À 1'+NB+'m ou à 10'+NB+'m : ',CREAM),('même endroit',GOLD)],
 'r4':[('Le chapeau : ',CREAM),('à mi-chemin',CYAN),(' aussi',CREAM)],
 'r5':[('Il faut ',CREAM),('la moitié de ta taille',GOLD)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            floor(dd,330); insp(dd,cx,330,t,8.0)
            ruler(dd,cx+100,138,330)
            numcard(dd,52,190,'1,80 m',GOLD,12)
            tagc(dd,cx,364,'CHAPEAU COMPRIS',GOLD)
        elif key=='s2':
            floor(dd,330); insp(dd,82,330,t,7.0)
            mirror(dd,216,150,64,84)
            arrow_r(dd,150,192,54,GOLD)
            tagc(dd,cx,364,'ACCROCHÉ AU MUR',CYAN)
        elif key=='s3':
            mirror(dd,80,110,166,190)
            refl(dd,cx,300-18*8.6,8.6,18)
            if lt>2.6:
                stamp(dd,cx,322,'ET LES PIEDS ?',CORAL,13)
            if lt>0.5 and lt<=2.6: lbl(dd,cx,312,'CHAPEAU, VISAGE, MANTEAU',CREAM,10)
            tagc(dd,cx,364,'LE MIROIR COUPE L’IMAGE',CORAL)
        elif key=='s4':
            floor(dd,330); mirror(dd,268,160,20,90)
            if lt<0.9: x,n=188,'1 PAS'
            elif lt<2.0: x,n=130,'3 PAS'
            else: x,n=52,'10 PAS'
            insp(dd,x,330,t,6.0)
            numcard(dd,cx,108,n,GOLD,24)
            for i in range(int((250-x)/24)): box(dd,x+34+i*24,340,10,5,fill=GOLD)
            tagc(dd,cx,364,'EST-CE QUE ÇA AIDE ?',GOLD)
        elif key=='q':
            qm(dd,48,96,t,GOLD,30); qm(dd,264,96,t+0.5,GOLD,30)
            floor(dd,330); insp(dd,82,330,t,7.0)
            mirror(dd,214,150,56,120)
            T(dd,'?',242,194,36,'press',28,GOLD,align='c')
            ruler(dd,288,150,270)
            lbl(dd,cx+66,296,'COMBIEN DE CM ?',GOLD,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,98,1.2)
            numcard(dd,cx,192,'RECULER : INUTILE',CORAL,13)
            if lt>1.6: numcard(dd,cx,248,'MIROIR : 90 cm',GOLD,15)
            if blink(t): star(dd,38,130,t,5); star(dd,274,130,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            diagram(dd,t,pf=ease(min(1,max(0.02,lt/3.4))))
            lbl(dd,162,108,'MÊME ANGLE',CREAM,10)
            tagc(dd,cx,364,'DE TES PIEDS À TES YEUX',CORAL)
        elif key=='r2':
            diagram(dd,t)
            ruler(dd,278,int(HIT_F[1]),330)
            y=HIT_F[1]
            for i in range(14): box(dd,88+i*12,y,6,2,fill=GOLD)
            lbl(dd,236,338,'MI-HAUTEUR',GOLD,10)
            if blink(t): disc(dd,HIT_F[0],y,8,GOLD,DARK,2)
            tagc(dd,cx,364,'ENTRE LE SOL ET TES YEUX',GOLD)
        elif key=='r3':
            x=70 if lt<0.9 else 150
            diagram(dd,t,xc=x)
            numcard(dd,162,100,'1 m' if x==150 else '10 m',CYAN,14)
            if blink(t): disc(dd,HIT_F[0],HIT_F[1],8,GOLD,DARK,2)
            tagc(dd,cx,364,'LE POINT NE BOUGE PAS',GOLD)
        elif key=='r4':
            diagram(dd,t,pf=1.0,ph=ease(min(1,max(0.02,lt/2.2))))
            tagc(dd,cx,364,'ENTRE TES YEUX ET TA TÊTE',CYAN)
        elif key=='r5':
            diagram(dd,t,pf=1.0,ph=1.0,seg=True)
            ruler(dd,278,int(HIT_H[1]),int(HIT_F[1]))
            if lt>1.0: numcard(dd,192,100,'90 cm',GOLD,18)
            tagc(dd,cx,364,'UN MIROIR DE 90 cm SUFFIT',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#095'
    def fn(lay,dd):
        T(dd,'RECULE : VERRAS-TU',SW/2,6,46,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TES PIEDS ?',SW/2,52,54,'anton',48,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        mirror(dd,166,126,124,130)
        refl(dd,228,256-18*6.0,6.0,18)
        T(dd,'?',228,276,46,'press',38,CORAL,align='c',shadow=(3,3,BLACK))
        floor(dd,336); insp(dd,74,336,t,6.4)
        arrow_r(dd,120,226,36,GOLD)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LA PLUPART SE TROMPENT"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body96=COMMON+r'''
TRK=rgb('#3A2A40'); LEA=rgb('#FF7A59'); MARC=rgb('#8FE3FF')
def X(m): return 56+m*2.2
def runner(dd,x,base,col,t,run=True,k=1.0):
    p=math.sin(t*14) if run else 0.6
    def L(a,b,c=col,w=5): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=c,width=int(w*k*S))
    hip=(x,base-20*k); sh=(x+3*k,base-38*k)
    L(hip,(x+10*k*p,base)); L(hip,(x-10*k*p,base))
    L(hip,sh,col,8); L(sh,(x+3*k+11*k*p,base-27*k),col,4); L(sh,(x+3*k-11*k*p,base-27*k),col,4)
    disc(dd,x+4*k,base-47*k,8*k,rgb('#F1C39B'),DARK,2)
    box(dd,x-4*k,base-56*k,16*k,6*k,fill=col,border=DARK,bw=1)
def track(dd,base,finish=True,start_m=None):
    box(dd,8,base,296,10,fill=TRK)
    for m in (0,100):
        x=X(m)
        box(dd,x-1,base-64,3,74,fill=CREAM if m==0 else GOLD)
    if start_m is not None: box(dd,X(start_m)-1,base-30,3,40,fill=LEA)
    for i in range(4):
        for j in range(3): box(dd,X(100)+2+j*6,base-64+i*6,6,6,fill=CREAM if (i+j)%2==0 else DARK)
def names(dd,x1,y1,x2,y2):
    lbl(dd,x1,y1,'LÉA',LEA,10); lbl(dd,x2,y2,'MARC',MARC,10)
def two(dd,t,ml,mm,y1=186,y2=292,run=True,start_m=None):
    track(dd,y1,start_m=start_m); track(dd,y2)
    runner(dd,X(ml),y1,LEA,t,run); runner(dd,X(mm),y2,MARC,t+0.4,run)
    lbl(dd,32,y1-78,'LÉA',LEA,10); lbl(dd,32,y2-70,'MARC',MARC,10)
def dist(dd,m0,m1,y,txt,col=GOLD):
    x0,x1=X(m0),X(m1)
    box(dd,x0,y,x1-x0,3,fill=col); box(dd,x0,y-6,3,15,fill=col); box(dd,x1-3,y-6,3,15,fill=col)
    T(dd,txt,(x0+x1)/2,y+8,14,'press',10,col,align='c')
HEADS_={'s1':[('Léa',CORAL),(' et ',CREAM),('Marc',CYAN),(' courent un 100'+NB+'m',CREAM)],
 's2':[('Léa gagne : Marc est à ',CREAM),('10'+NB+'m',GOLD),(' derrière',CREAM)],
 's3':[('Revanche : Léa part ',CREAM),('10'+NB+'m derrière',CORAL)],
 's4':[('Elle court ',CREAM),('110'+NB+'m',CORAL),(', lui ',CREAM),('100'+NB+'m',CYAN)],
 's5':[('Chacun garde ',CREAM),('la même vitesse',GOLD)],
 'q':[('Qui ',CREAM),('gagne la revanche',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('Léa gagne encore',GOLD),(NB+'!',CREAM)],
 'r1':[('1re course : ',CREAM),('100'+NB+'m contre 90'+NB+'m',GOLD)],
 'r2':[('Revanche : ',CREAM),('même rapport',GOLD)],
 'r3':[('Ils sont ',CREAM),('côte à côte',GOLD),(NB+'!',CREAM)],
 'r4':[('Reste un sprint : ',CREAM),('Léa est plus rapide',CORAL)],
 'r5':[('Marc finit à ',CREAM),('1'+NB+'m',GOLD),(' de la ligne',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            m=min(40,lt*14)
            two(dd,t,m,m*0.9)
            tagc(dd,cx,364,'LA PREMIÈRE COURSE',GOLD)
        elif key=='s2':
            k=ease(min(1,lt/1.3))
            two(dd,t,100*k,90*k,run=k<1)
            if k>=1:
                dist(dd,90,100,310,'10 m')
                if blink(t): star(dd,X(100)-20,112,t,5)
            tagc(dd,cx,364,'LÉA GAGNE DE 10 m',CORAL)
        elif key=='s3':
            k=ease(min(1,max(0,(lt-0.8)/1.2)))
            two(dd,t,-10*k,0,run=False,start_m=-10*k)
            if lt>2.0: dist(dd,-10,0,197,'10 m',CORAL)
            tagc(dd,cx,364,'ELLE RECULE SON DÉPART',CORAL)
        elif key=='s4':
            two(dd,t,-10,0,run=False,start_m=-10)
            dist(dd,-10,100,197,'110 m',CORAL); dist(dd,0,100,312,'100 m',CYAN)
            tagc(dd,cx,364,'DIX MÈTRES DE PLUS POUR ELLE',GOLD)
        elif key=='s5':
            numcard(dd,cx,100,'MÊMES VITESSES',GOLD,14)
            runner(dd,88,290,LEA,t,True,2.0); runner(dd,224,290,MARC,t+0.4,True,2.0)
            box(dd,8,292,296,8,fill=TRK)
            lbl(dd,88,312,'LÉA',LEA,11); lbl(dd,224,312,'MARC',MARC,11)
            tagc(dd,cx,364,'PERSONNE NE FATIGUE',CREAM)
        elif key=='q':
            qm(dd,cx,88,t,GOLD,30)
            numcard(dd,cx,148,'A : ÉGALITÉ',CREAM,14)
            numcard(dd,cx,200,'B : MARC GAGNE',CYAN,14)
            numcard(dd,cx,252,'C : LÉA GAGNE',CORAL,14)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,96,1.5)
            runner(dd,cx,306,LEA,t,True,2.0); box(dd,8,308,296,8,fill=TRK)
            stamp(dd,cx,336,'RÉPONSE C',GOLD,14)
            if blink(t): star(dd,48,150,t,5); star(dd,264,150,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            k=ease(min(1,lt/2.4))
            two(dd,t,100*k,90*k,run=k<1)
            if k>=1: dist(dd,0,100,197,'100 m',CORAL)
            if lt>3.0: dist(dd,0,90,312,'90 m',CYAN)
            tagc(dd,cx,364,'PENDANT LE MÊME TEMPS',GOLD)
        elif key=='r2':
            k=ease(min(1,lt/3.4))
            two(dd,t,-10+100*k,90*k,run=k<1,start_m=-10)
            if lt>1.6: dist(dd,-10,90,197,'100 m',CORAL)
            if lt>3.2: dist(dd,0,90,312,'90 m',CYAN)
            tagc(dd,cx,364,'LÉA : 100 m. MARC : 90 m.',GOLD)
        elif key=='r3':
            two(dd,t,90,90,run=False,start_m=-10)
            x=X(90)
            for i in range(8): box(dd,x-1,108+i*26,2,12,fill=GOLD)
            dist(dd,90,100,197,'10 m'); dist(dd,90,100,312,'10 m')
            tagc(dd,cx,364,'À 10 m DE L’ARRIVÉE',GOLD)
        elif key=='r4':
            k=min(1,max(0,(lt-0.8)/2.4))
            two(dd,t,90+6*k,90+5.4*k,start_m=-10)
            numcard(dd,160,100,'+ VITE',CORAL,12)
            tagc(dd,cx,364,'QUI FINIT LA PREMIÈRE ?',CORAL)
        elif key=='r5':
            two(dd,t,100,99,run=False,start_m=-10)
            arrow_d(dd,X(99)-2,208,24,GOLD)
            box(dd,150,312,142,40,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            T(dd,'1 m !',221,322,22,'press',18,GOLD,align='c')
            if blink(t): star(dd,X(100)-30,112,t,5)
            tagc(dd,cx,364,'LÉA GAGNE D’UN MÈTRE',CORAL)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#096'
    def fn(lay,dd):
        T(dd,'10 m DE HANDICAP :',SW/2,6,46,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ÉGALITÉ ?',SW/2,52,54,'anton',48,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        track(dd,206,start_m=-10); track(dd,314)
        runner(dd,X(-10),206,LEA,0.11,True,1.3); runner(dd,X(0),314,MARC,0.11,True,1.3)
        dist(dd,-10,0,222,'10 m',CORAL)
        lbl(dd,150,128,'LÉA',LEA,11); lbl(dd,150,240,'MARC',MARC,11)
        T(dd,'?',226,146,40,'press',34,CORAL,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TU VAS PERDRE TON PARI"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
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

for n,body,nx,pill in ((95,body95,'#096','ENREGISTRE L’ÉNIGME'),(96,body96,'#097','ENVOIE-LA À QUELQU’UN')):
    h=head.replace("B.NUM='#088'","B.NUM='#0%d'"%n)
    t_=re.sub(r"end=make_end2\('#0\d\d','[^']*'\)",f"end=make_end2('{nx}','{pill}')",tail)
    open(f'render_e{n}.py','w').write(h+body+t_)
if __name__=='__main__':
    mk(95,[('s1',2.94),('s2',6.48),('s3',9.06),('s4',13.4),('q',17.2)],
       [('r0',0.0),('r1',2.78),('r2',8.26),('r3',11.68),('r4',13.44),('r5',17.5),('r8',22.74)],['r0','r5'])
    mk(96,[('s1',3.24),('s2',6.18),('s3',9.36),('s4',13.02),('s5',15.74),('q',18.32)],
       [('r0',0.0),('r1',2.56),('r2',7.24),('r3',11.88),('r4',15.32),('r5',18.78),('r8',21.96)],['r0','r3'])
