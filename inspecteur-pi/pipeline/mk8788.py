# génère render/build/mux/music des épisodes 087 et 088 (mécanique de mk8586, base 084)
import re,wave,numpy as np
src=open('render_e84.py').read()
common_head=src.split('NB=')[0].replace("B.NUM='#084'","B.NUM='#%s'")
tail=src[src.index('def _glue'):]
def onset(f):
    w=wave.open(f); x=np.abs(np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float))/32768
    return round(float(np.argmax(x>0.02))/w.getframerate(),2)
b84=open('build_e84.py').read()
def mk(n,story_keys,ans_keys,chimes):
    on1=onset(f'ep{n}/voix/01_histoire.wav'); on3=onset(f'ep{n}/voix/03_reponse.wav')
    s=b84.replace('e84',f'e{n}').replace("G='ep84/voix/'",f"G='ep{n}/voix/'").replace('ep84/voix/',f'ep{n}/voix/')
    s=re.sub(r"L=0\.27; a=add",f"L={on1}; a=add",s)
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)",lambda m:f"for k,t in {story_keys}: T[k]=at(a,t-0.06,L)",s)
    s=re.sub(r"L=0\.26; c_=add",f"L={on3}; c_=add",s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)",lambda m:f"for k,t in {ans_keys}: T[k]=at(c_,max(t-0.06,L),L)",s)
    keys=[k for k,_ in story_keys]; akeys=[k for k,_ in ans_keys]
    wh=keys[1:]+[k for k in akeys[1:]]
    s=re.sub(r"for k in \['s2'.*?\]: whoosh",lambda m:f"for k in {wh}: whoosh",s)
    s=s.replace("chime(T['r0']);chime(T['r5']);",''.join(f"chime(T['{c}']);" for c in chimes))
    order=['cover']+keys+['dec','cd']+akeys+['e0','e1','e2','e3']
    s=re.sub(r"order=\[.*?\]\n",lambda m:f"order={order}\n",s)
    open(f'build_e{n}.py','w').write(s)
    open(f'mux_e{n}.sh','w').write(open('mux_e84.sh').read().replace('e84',f'e{n}'))
    print(n,'onsets',on1,on3)
mk(87,[('s1',3.22),('s2',5.70),('s3',7.98),('s4',9.98),('s5',12.76),('q',14.82)],
   [('r0',0.0),('r1',2.66),('r2',6.06),('r3',8.42),('r4',11.12),('r5',12.64),('r6',15.54),('r8',17.96)],['r0','r6'])
mk(88,[('s1',3.56),('s2',5.24),('s3',7.16),('s4',9.44),('s5',11.40),('s6',13.50),('q',15.64)],
   [('r0',0.0),('r1',3.82),('r2',6.02),('r3',7.94),('r4',10.86),('r5',12.42),('r6',15.42),('r8',18.46)],['r0','r3'])

# ---------- 087 : les cent fourmis ----------
body87=r'''NB=' '
ANT_A=rgb('#FF7A59'); ANT_B=rgb('#8FE3FF'); RUL=rgb('#E8C98A'); RULD=rgb('#B58A4A')
ANT=['..........X.X.',
     '...........X..',
     '.XXX..XX..XXXX',
     'XXXXXXXXXXXXEX',
     'XXXXX.XX..XXXX',
     '.XXX.X..X..X..',
     '....X....X....']
def ant(dd,x,feet,col,d=1,k=2.2,t=0.0,walk=True):
    rows=ANT if d>0 else [r[::-1] for r in ANT]
    if walk and int(t*9+x*0.1)%2:
        rows=rows[:6]+[('..'+rows[6])[:14] if d>0 else rows[6][2:]+'..']
    sprite(dd,rows,{'X':'#%02X%02X%02X'%col,'E':'#10142A'},x-7*k,feet-7*k,k,14)
def ruler(dd,y,x0=26,x1=286,lab=True):
    box(dd,x0,y,x1-x0,16,fill=RUL,border=RULD,bw=2)
    for i in range(21):
        x=x0+2+i*(x1-x0-5)/20
        box(dd,x,y+2,1,8 if i%5==0 else 4,fill=RULD)
    if lab: pass
def ghosts(starts,dirs,t,speed,x0,x1):
    """modèle exact : des fantômes qui se traversent ; les fourmis réelles gardent leur ordre"""
    g=[(x+d*speed*t,d) for x,d in zip(starts,dirs)]
    return sorted(g)
def crowd(dd,y,t,starts,dirs,speed=34,k=2.0,x0=26,x1=286,wrap=False):
    pos=ghosts(starts,dirs,t,speed,x0,x1)
    for i,(x,d) in enumerate(pos):
        if x0<=x<=x1: ant(dd,x,y,ANT_A if i%2==0 else ANT_B,d,k,t)
        else:
            over=(x0-x) if x<x0 else (x-x1)
            fy=y+over*over*0.12+over*0.6
            if fy<350: ant(dd,x,fy,ANT_A if i%2==0 else ANT_B,d,k,t)
def pair(dd,y,u,mode,k=3.2,t=0.0,names=False,cx=156):
    """u de 0 à 1 : deux fourmis s'approchent, se touchent à u=0.5. mode 'bounce' ou 'cross'"""
    gap=24
    xa=cx-90+2*90*u; xb=cx+90-2*90*u
    if mode=='bounce':
        a=min(xa,cx-gap/2*1.0); b=max(xb,cx+gap/2*1.0)
        if u>0.5: a=cx-gap/2-(u-0.5)*150; b=cx+gap/2+(u-0.5)*150
        da=1 if u<0.5 else -1; db=-da
        ant(dd,a,y,ANT_A,da,k,t); ant(dd,b,y,ANT_B,db,k,t)
        if names:
            T(dd,'A',a,y-7*k-18,14,'press',12,ANT_A,align='c'); T(dd,'B',b,y-7*k-18,14,'press',12,ANT_B,align='c')
    else:
        off=gap/2
        a=xa-off*(1 if u<0.5 else -1)*0+0; b=xb
        a=cx-gap/2-(0.5-u)*150 if u<0.5 else cx-gap/2+(u-0.5)*150+0
        b=cx+gap/2+(0.5-u)*150 if u<0.5 else cx+gap/2-(u-0.5)*150
        if u>=0.5: a,b=max(a,b) if False else cx+gap/2+(u-0.5)*150, cx-gap/2-(u-0.5)*150
        else: a,b=a,b
        ant(dd,a,y,ANT_A,1,k,t); ant(dd,b,y,ANT_B,-1,k,t)
        if names:
            T(dd,'A',a,y-7*k-18,14,'press',12,ANT_A,align='c'); T(dd,'B',b,y-7*k-18,14,'press',12,ANT_B,align='c')
ST=[34,52,74,92,118,136,160,182,204,226,246,272]
DI=[1,-1,1,1,-1,1,-1,-1,1,-1,1,-1]
HEADS_={'s1':[('Une règle d’',CREAM),('un mètre',GOLD)],
 's2':[('Chacune part à ',CREAM),('gauche ou droite',CYAN)],
 's3':[('Toutes marchent à ',CREAM),('1 m par minute',GOLD)],
 's4':[('Elles se cognent : ',CREAM),('demi-tour',CORAL)],
 's5':[('Au bout, elles ',CREAM),('tombent',CORAL)],
 'q':[('Au pire, la règle est ',CREAM),('vide en combien',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('1 minute',GOLD),(NB+'!',CREAM)],
 'r1':[('Elles se cognent et ',CREAM),('repartent',CORAL)],
 'r2':[('Imagine qu’elles se ',CREAM),('traversent',CYAN)],
 'r3':[('Tu vois ',CREAM),('la même chose',GOLD)],
 'r4':[('Seuls leurs ',CREAM),('noms',CORAL),(' changent',CREAM)],
 'r5':[('Elle marche ',CREAM),('1 mètre au maximum',GOLD)],
 'r6':[('En ',CREAM),('1 minute',GOLD),(', tout est tombé',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            insp(dd,cx,262,t,6.4)
            ruler(dd,292)
            dim_y=326
            box(dd,26,dim_y,260,3,fill=GOLD); box(dd,26,dim_y-6,3,15,fill=GOLD); box(dd,283,dim_y-6,3,15,fill=GOLD)
            T(dd,'1 m',cx,336,19,'press',16,GOLD,align='c')
            tagc(dd,cx,364,'ET 100 FOURMIS DESSUS',CORAL)
        elif key=='s2':
            ruler(dd,262)
            for i,(x,d) in enumerate(((52,-1),(104,1),(156,1),(208,-1),(260,1))):
                c=ANT_A if i%2==0 else ANT_B
                ant(dd,x,262,c,d,2.6,t)
                y=196+int(math.sin(t*5+i)*4)
                if d>0: arrow_r(dd,x-14,y,30,GOLD)
                else:
                    box(dd,x-10,y-2,24,5,fill=GOLD); dd.polygon([((x-9)*S,(y-7)*S),((x-9)*S,(y+8)*S),((x-16)*S,(y+0.5)*S)],fill=GOLD)
            qm(dd,cx,106,t,CREAM,30)
            tagc(dd,cx,364,'CHACUNE AU HASARD',CYAN)
        elif key=='s3':
            clock(dd,cx,164,58,12,(lt*20)%60)
            ruler(dd,292)
            p=(lt*0.22)%1.0
            ant(dd,40+232*p,292,ANT_A,1,3.0,t)
            T(dd,'1 m = 1 min',cx,326,17,'press',14,GOLD,align='c')
            tagc(dd,cx,364,'TOUTES À LA MÊME VITESSE',GOLD)
        elif key=='s4':
            u=(lt*0.55)%1.0
            ruler(dd,262)
            pair(dd,262,u,'bounce',4.0,t)
            if 0.45<u<0.68: stamp(dd,cx,150,'BOUM !',GOLD,18)
            tagc(dd,cx,364,'ET ELLES REPARTENT',CORAL)
        elif key=='s5':
            ruler(dd,200,66,246)
            for i,(x,d) in enumerate(((100,-1),(212,1),(150,-1),(164,1))):
                v=x+d*(lt*62+(0 if i<2 else -10))
                c=ANT_A if i%2==0 else ANT_B
                if 66<=v<=246: ant(dd,v,200,c,d,2.8,t)
                else:
                    o=(66-v) if v<66 else (v-246)
                    vx=(66-min(o,34)) if v<66 else (246+min(o,34))
                    fy=200+o*o*0.05+o*0.8
                    if fy<346: ant(dd,vx,fy,c,d,2.8,t)
            arrow_d(dd,34,250,44,GOLD); arrow_d(dd,278,250,44,GOLD)
            tagc(dd,cx,364,'POUR DE BON',CORAL)
        elif key=='q':
            ruler(dd,200)
            for i,x in enumerate(ST):
                x2=x+DI[i]*math.sin(t*4+i)*5
                ant(dd,x2,200-(i%3)*1,ANT_A if i%2==0 else ANT_B,DI[i] if math.cos(t*4+i)>0 else -DI[i],1.8,t)
            clock(dd,cx,276,40,12,(t*30)%60)
            qm(dd,56,254,t,GOLD,34); qm(dd,256,254,t+0.5,GOLD,34)
            T(dd,'100 FOURMIS',cx,124,24,'press',18,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TON TEMPS',GOLD)
        elif key=='r0':
            clock(dd,cx,176,62,12,min(60,lt*45))
            if lt>0.7: stamp(dd,cx,274,'1 MINUTE',GOLD,24)
            ruler(dd,316)
            if blink(t): star(dd,48,132,t,5); star(dd,266,212,t+1,5)
            tagc(dd,cx,364,'JAMAIS PLUS',GOLD)
        elif key=='r1':
            u=min(0.97,(lt*0.38)%1.25)
            ruler(dd,250)
            pair(dd,250,u,'bounce',4.0,t,names=True)
            if 0.45<u<0.66: stamp(dd,cx,136,'BOUM !',GOLD,18)
            tagc(dd,cx,364,'LA VRAIE SCÈNE',CORAL)
        elif key=='r2':
            u=min(0.97,(lt*0.42)%1.25)
            ruler(dd,250)
            pair(dd,250,u,'cross',4.0,t,names=True)
            tagc(dd,cx,364,'COMME DES FANTÔMES',CYAN)
        elif key=='r3':
            u=min(0.97,(lt*0.55)%1.15)
            lbl(dd,cx,92,'ELLES REBONDISSENT',CORAL,11)
            ruler(dd,174); pair(dd,174,u,'bounce',3.0,t)
            lbl(dd,cx,214,'ELLES SE TRAVERSENT',CYAN,11)
            ruler(dd,296); pair(dd,296,u,'cross',3.0,t)
            box(dd,24,200,264,3,fill=STEEL)
            T(dd,'=',cx,320,28,'press',24,GOLD,align='c')
            tagc(dd,cx,364,'MÊMES PLACES AU MÊME MOMENT',GOLD)
        elif key=='r4':
            lbl(dd,cx,92,'APRÈS LE CHOC',GOLD,11)
            lbl(dd,cx,128,'REBOND',CORAL,11)
            ruler(dd,190)
            ant(dd,86,190,ANT_A,-1,3.4,t); ant(dd,226,190,ANT_B,1,3.4,t)
            T(dd,'A',86,146,16,'press',14,ANT_A,align='c'); T(dd,'B',226,146,16,'press',14,ANT_B,align='c')
            lbl(dd,cx,232,'TRAVERSÉE',CYAN,11)
            ruler(dd,296)
            ant(dd,86,296,ANT_B,-1,3.4,t); ant(dd,226,296,ANT_A,1,3.4,t)
            T(dd,'B',86,252,16,'press',14,ANT_B,align='c'); T(dd,'A',226,252,16,'press',14,ANT_A,align='c')
            tagc(dd,cx,364,'MÊMES PLACES, AUTRES NOMS',CORAL)
        elif key=='r5':
            ruler(dd,214)
            p=ease(min(1,max(0,(lt-0.2)/2.0)))
            x=30+250*p
            box(dd,30,246,max(2,x-30),6,fill=GOLD)
            ant(dd,x,214,ANT_A,1,3.4,t)
            box(dd,28,236,3,26,fill=CREAM); box(dd,281,236,3,26,fill=CREAM)
            T(dd,'1 m MAX',cx,276,24,'press',20,GOLD,align='c')
            clock(dd,cx,136,34,12,60*p)
            tagc(dd,cx,364,'D’UN BOUT À L’AUTRE : 1 MIN',GOLD)
        elif key=='r6':
            ruler(dd,240)
            clock(dd,cx,148,48,12,0)
            stamp(dd,cx,214,'RÈGLE VIDE',GOLD,16)
            insp(dd,cx,350,t,3.6)
            if lt<2.4: B.confetti(dd,t,t-lt)
            tagc(dd,cx,364,'PEU IMPORTE LEUR NOMBRE',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#087'
    def fn(lay,dd):
        T(dd,'100 FOURMIS',SW/2,10,48,'anton',42,CORAL,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ELLES TOMBENT QUAND ?',SW/2,60,32,'anton',25,CREAM,sp=1,align='c',shadow=(3,3,BLACK))
        # trois règles pleines de fourmis qui se cognent
        for j,y in enumerate((150,214,278)):
            ruler(dd,y,44,268)
            for i,x in enumerate(ST[:9]):
                xx=62+i*23+math.sin(t*5+i*1.9+j*2.3)*7
                ant(dd,xx,y,ANT_A if (i+j)%2==0 else ANT_B,1 if math.cos(t*5+i*1.9+j*2.3)>0 else -1,1.7,t)
        qm(dd,22,190,t,GOLD,30); qm(dd,292,190,t+0.4,GOLD,30)
        T(dd,'ELLES SE COGNENT !',SW/2,318,20,'press',13,GOLD,align='c')
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LA RÉPONSE TIENT EN UN MOT"; txt="LA RÉPONSE VA TE SURPRENDRE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
# ---------- 088 : les deux voitures ----------
body88=r'''NB=' '
RCAR=rgb('#FF4D5E'); BCAR=rgb('#4DA3FF'); ROAD=rgb('#2A2F45')
def car(dd,cx,base,col,k=1.0,t=0.0,move=True):
    b=math.sin(t*11+cx)*0.9 if move else 0
    y=base+b-0
    dk=tuple(int(c*0.62) for c in col)
    box(dd,cx-26*k,y-46*k,48*k,20*k,fill=col,border=DARK,bw=2)
    box(dd,cx-21*k,y-42*k,17*k,13*k,fill=CYAN,border=DARK,bw=2); box(dd,cx,y-42*k,17*k,13*k,fill=CYAN,border=DARK,bw=2)
    box(dd,cx-44*k,y-28*k,90*k,18*k,fill=col,border=DARK,bw=2)
    box(dd,cx-44*k,y-15*k,90*k,5*k,fill=dk)
    box(dd,cx+38*k,y-25*k,7*k,7*k,fill=GOLD)
    for x in (cx-27*k,cx+27*k):
        disc(dd,x,base-10*k,10*k,DARK,CREAM,2); disc(dd,x,base-10*k,3*k,CREAM)
def road(dd,y,t,x0=3,x1=309):
    box(dd,x0,y,x1-x0,14,fill=ROAD)
    off=(t*60)%34
    for i in range(11):
        x=x0+i*34-off
        if x0<=x and x+16<=x1: box(dd,x,y+6,16,3,fill=CREAM)
def jerry(dd,x,y,col=GOLD,off=False,k=1.0):
    c=DIM if off else col
    box(dd,x+3*k,y,8*k,5*k,fill=c)
    box(dd,x,y+4*k,18*k,20*k,fill=c,border=DARK,bw=2)
    box(dd,x+7*k,y+9*k,4*k,10*k,fill=DARK)
def jerrys(dd,n,saved,y0,col,k=1.0,per=5,shown=99,show_saved=True):
    """n bidons de 1 litre, les 'saved' derniers sont économisés (grisés et barrés)"""
    gx=28*k; gy=31*k
    rows_=(n+per-1)//per
    x0=SW/2-(per*gx-10*k)/2
    for i in range(min(n,shown)):
        r,c=divmod(i,per); x=x0+c*gx; y=y0+r*gy
        off=show_saved and i>=n-saved
        jerry(dd,x,y,col,off,k)
        if off: cross(dd,x+9*k,y+14*k,8*k,3,GOLD)
def pill_(dd,x,y,txt,col,size=18): numcard(dd,x,y,txt,col,size)
def km(dd,cx,y,a,b,col,t,show_b=True):
    numcard(dd,cx-76,y,a,col,28)
    arrow_r(dd,cx-24,y+25,48,GOLD)
    numcard(dd,cx+76,y,b if show_b else '?',col,28)
HEADS_={'s1':[('Deux voitures : ',CREAM),('une rouge',CORAL),(', une bleue',CYAN)],
 's2':[('Chacune doit rouler ',CREAM),('100 km',GOLD)],
 's3':[('La rouge : ',CORAL),('4 km avec 1 litre',CREAM)],
 's4':[('Réparée : ',CREAM),('5 km',GOLD),(' avec 1 litre',CREAM)],
 's5':[('La bleue : ',CYAN),('20 km avec 1 litre',CREAM)],
 's6':[('Réparée : ',CREAM),('50 km',GOLD),(' avec 1 litre',CREAM)],
 'q':[('Quelle réparation ',CREAM),('économise le plus',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('la rouge',CORAL),(NB+'!',CREAM)],
 'r1':[('Compte les litres pour ',CREAM),('100 km',GOLD)],
 'r2':[('La rouge buvait ',CREAM),('25 litres',CORAL)],
 'r3':[('Maintenant : ',CREAM),('20 litres',GOLD)],
 'r4':[('La bleue buvait ',CREAM),('5 litres',CYAN)],
 'r5':[('Maintenant : ',CREAM),('2 litres',GOLD)],
 'r6':[('Compte les ',CREAM),('litres',GOLD),(', pas les km',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            insp(dd,cx,214,t,5.0)
            road(dd,300,t)
            car(dd,80,304,RCAR,1.25,t); car(dd,232,304,BCAR,1.25,t)
            tagc(dd,cx,364,'LES DEUX VONT AU GARAGE',GOLD)
        elif key=='s2':
            box(dd,92,108,128,64,fill=rgb('#1F6B45'),border=CREAM,bw=3); T(dd,'100 km',cx,130,24,'press',18,CREAM,align='c')
            box(dd,150,172,12,40,fill=STEEL)
            road(dd,262,t); car(dd,92,266,RCAR,1.1,t)
            road(dd,328,t); car(dd,206,332,BCAR,1.1,t)
            tagc(dd,cx,364,'LA MÊME DISTANCE',GOLD)
        elif key in ('s3','s4'):
            road(dd,206,t); car(dd,cx,210,RCAR,1.7,t)
            if key=='s3':
                numcard(dd,cx,240,'4 km',CORAL,32)
                jerry(dd,34,254,GOLD,False,1.6); T(dd,'1 L',49,300,14,'press',12,GOLD,align='c')
                tagc(dd,cx,364,'AVANT LA RÉPARATION',CORAL)
            else:
                km(dd,cx,244,'4','5',CORAL,t,show_b=lt>0.8)
                if lt>1.0: T(dd,'+1 km',cx,316,24,'press',20,GOLD,align='c')
                tagc(dd,cx,364,'UN SEUL KILOMÈTRE DE PLUS',CORAL)
        elif key in ('s5','s6'):
            road(dd,206,t); car(dd,cx,210,BCAR,1.7,t)
            if key=='s5':
                numcard(dd,cx,240,'20 km',CYAN,32)
                tagc(dd,cx,364,'DÉJÀ TRÈS ÉCONOME',CYAN)
            else:
                km(dd,cx,244,'20','50',CYAN,t,show_b=lt>0.5)
                if lt>0.7: T(dd,'+30 km',cx,316,24,'press',20,GOLD,align='c')
                tagc(dd,cx,364,'UN BOND ÉNORME',CYAN)
        elif key=='q':
            box(dd,20,92,272,104,fill=CARD,border=CORAL,bw=3,shadow=(3,3,BLACK))
            car(dd,78,164,RCAR,0.95,t); T(dd,'4 PUIS 5',214,124,22,'press',13,CREAM,align='c'); T(dd,'+1 km',214,156,20,'press',16,CORAL,align='c')
            box(dd,20,208,272,104,fill=CARD,border=CYAN,bw=3,shadow=(3,3,BLACK))
            car(dd,78,280,BCAR,0.95,t); T(dd,'20 PUIS 50',214,240,22,'press',12,CREAM,align='c'); T(dd,'+30 km',214,272,20,'press',16,CYAN,align='c')
            T(dd,'SUR 100 km',cx,330,17,'press',13,GOLD,align='c')
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            road(dd,272,t); car(dd,cx,276,RCAR,2.0,t)
            trophy(dd,cx,104,1.6)
            if lt>0.8: stamp(dd,cx,318,'LA ROUGE',GOLD,18)
            if blink(t): star(dd,52,140,t,5); star(dd,262,140,t+1,5)
            tagc(dd,cx,364,'ET DE LOIN',GOLD)
        elif key=='r1':
            box(dd,92,100,128,56,fill=rgb('#1F6B45'),border=CREAM,bw=3); T(dd,'100 km',cx,118,24,'press',18,CREAM,align='c')
            jerry(dd,cx-27,180,GOLD,False,3.0); qm(dd,60,196,t,GOLD,34); qm(dd,258,196,t+0.5,GOLD,34)
            road(dd,326,t); car(dd,80,330,RCAR,0.9,t); car(dd,232,330,BCAR,0.9,t)
            tagc(dd,cx,364,'COMBIEN DE LITRES ?',GOLD)
        elif key=='r2':
            numcard(dd,cx,88,'100 ÷ 4 = 25 L',CORAL,17)
            jerrys(dd,25,0,142,RCAR,1.1,5,shown=int(lt*30)+1)
            tagc(dd,cx,364,'AVANT : 25 BIDONS D’UN LITRE',CORAL)
        elif key=='r3':
            numcard(dd,cx,88,'100 ÷ 5 = 20 L',GOLD,17)
            jerrys(dd,25,5,142,RCAR,1.1,5)
            if lt>1.2: stamp(dd,cx,328,'5 L GAGNÉS',GOLD,18)
            tagc(dd,cx,364,'APRÈS : 20 LITRES',GOLD)
        elif key=='r4':
            numcard(dd,cx,96,'100 ÷ 20 = 5 L',CYAN,17)
            jerrys(dd,5,0,176,BCAR,1.8,5,show_saved=False)
            road(dd,300,t); car(dd,cx,304,BCAR,1.2,t)
            tagc(dd,cx,364,'AVANT : DÉJÀ PEU',CYAN)
        elif key=='r5':
            numcard(dd,cx,96,'100 ÷ 50 = 2 L',GOLD,17)
            jerrys(dd,5,3,176,BCAR,1.8,5)
            if lt>1.2: stamp(dd,cx,284,'3 L GAGNÉS',GOLD,18)
            tagc(dd,cx,364,'APRÈS : 2 LITRES',GOLD)
        elif key=='r6':
            lbl(dd,cx,94,'LITRES ÉCONOMISÉS SUR 100 km',GOLD,10)
            base=318
            p=ease(min(1,lt/0.9))
            for x,v,c,col in ((90,5,RCAR,CORAL),(222,3,BCAR,CYAN)):
                h=max(3,int(v*30*p))
                box(dd,x-38,base-h,76,h,fill=c,border=DARK,bw=2)
                T(dd,str(v)+' L',x,base-h-30,24,'press',20,col,align='c')
                car(dd,x,base+34,c,0.75,t,False)
            if blink(t): star(dd,38,150,t,4)
            tagc(dd,cx,364,'5 CONTRE 3',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#088'
    def fn(lay,dd):
        T(dd,'QUI ÉCONOMISE',SW/2,10,40,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE PLUS ?',SW/2,50,44,'anton',37,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        for y,c,col,big,sm in ((184,RCAR,CORAL,'+1 km','4 PUIS 5'),(296,BCAR,CYAN,'+30 km','20 PUIS 50')):
            road(dd,y,t); car(dd,78,y+4,c,1.25,t)
            numcard(dd,226,y-72,big,col,18); T(dd,sm,226,y-26,14,'press',11,CREAM,align='c')
        T(dd,'OU',SW/2,212,22,'press',18,GOLD,align='c')
        T(dd,'(KM AVEC 1 LITRE)',SW/2,322,16,'silk7',11,GREY,align='c',sp=1)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="ATTENTION, C’EST UN PIÈGE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
for n,body,nx,pill in ((87,body87,'#088','ENREGISTRE L’ÉNIGME'),(88,body88,'#089','ENVOIE-LA À QUELQU’UN')):
    h=common_head.replace('#%s','#0%d'%n)
    t_=re.sub(r"end=make_end2\('#0\d\d','[^']*'\)",f"end=make_end2('{nx}','{pill}')",tail)
    extra="TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')\n"
    open(f'render_e{n}.py','w').write(h+extra+body+t_)
    print('render',n)
