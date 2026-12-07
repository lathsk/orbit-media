# génère render/build/mux/music des épisodes 085 et 086 à partir du 084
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
mk(85,[('s1',2.54),('s2',4.92),('s3',6.88),('s4',9.24),('s5',13.02),('q',15.36)],
   [('r0',0.0),('r1',3.32),('r2',8.96),('r3',13.38),('r4',14.98),('r5',17.64),('r6',21.66),('r8',23.44)],['r0','r4'])
mk(86,[('s1',3.08),('s2',5.46),('s3',7.96),('s4',10.54),('s5',13.32),('s6',14.96),('q',16.66)],
   [('r0',0.0),('r1',3.1),('r2',4.68),('r3',8.28),('r4',12.04),('r5',15.68),('r6',18.1),('r8',21.36)],['r0','r3'])

# ---------- 085 : le verre et la ficelle ----------
body85=r'''NB=' '
STR=rgb('#FF7A59'); GL=rgb('#8FE3FF'); GLF=rgb('#1D3A5C')
def ln_(dd,a,b,col,w=3): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def ell(dd,cx,cy,rx,ry,fill=None,col=GL,w=3):
    dd.ellipse([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],fill=fill,outline=col,width=int(w*S))
def arc(dd,cx,cy,rx,ry,a0,a1,col,w=3):
    dd.arc([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],a0,a1,fill=col,width=int(w*S))
def glass(dd,cx,base,k=10.0,rim=False):
    w=7*k; h=15*k; ry=w*0.14; top=base-h
    box(dd,cx-w/2,top,w,h-ry,fill=GLF)
    dd.pieslice([(cx-w/2)*S,(base-2*ry)*S,(cx+w/2)*S,base*S],0,180,fill=GLF)
    ln_(dd,(cx-w/2+1,top),(cx-w/2+1,base-ry),GL); ln_(dd,(cx+w/2-1,top),(cx+w/2-1,base-ry),GL)
    arc(dd,cx,base-ry,w/2,ry,0,180,GL)
    ell(dd,cx,top,w/2,ry,fill=rgb('#10142A'))
    box(dd,cx-w/2+8,top+16,6,h-ry-34,fill=rgb('#3E6A8E'))
    if rim: ell(dd,cx,top,w/2+3,ry+3,col=STR,w=4)
def dim_v(dd,x,y0,y1,txt,col=CREAM,left=True,size=14):
    ln_(dd,(x,y0),(x,y1),col,3); ln_(dd,(x-6,y0),(x+6,y0),col,3); ln_(dd,(x-6,y1),(x+6,y1),col,3)
    w=len(txt)*size
    tx=x-w/2-10 if left else x+w/2+10
    T(dd,txt,tx,(y0+y1)/2-size/2,size+3,'press',size,col,align='c')
def dim_h(dd,x0,x1,y,txt,col=CREAM,size=14,above=True):
    ln_(dd,(x0,y),(x1,y),col,3); ln_(dd,(x0,y-6),(x0,y+6),col,3); ln_(dd,(x1,y-6),(x1,y+6),col,3)
    T(dd,txt,(x0+x1)/2,y-size-10 if above else y+10,size+3,'press',size,col,align='c')
def rope(dd,x,y0,y1,col=STR,w=6):
    ln_(dd,(x,y0),(x,y1),col,w)
    for y in range(int(y0)+3,int(y1)-3,9): ln_(dd,(x-w/2,y+3),(x+w/2,y),rgb('#C0451F'),2)
    disc(dd,x,y0,w/2+1,col); disc(dd,x,y1,w/2+1,col)
def pisym(dd,x,y,k=1.0,col=GOLD):
    box(dd,x-24*k,y,48*k,9*k,fill=col); box(dd,x-15*k,y+9*k,9*k,30*k,fill=col); box(dd,x+7*k,y+9*k,9*k,30*k,fill=col); box(dd,x+16*k,y+31*k,8*k,8*k,fill=col)
HEADS_={'s1':[('Un ',CREAM),('verre',CYAN),(' sur la table',CREAM)],
 's2':[('Hauteur : ',CREAM),('15 cm',GOLD)],
 's3':[('Largeur du bord : ',CREAM),('7 cm',GOLD)],
 's4':[('Une ficelle ',CREAM),('fait le tour',CORAL)],
 's5':[('Puis on la ',CREAM),('tend',CORAL),(' à côté',CREAM)],
 'q':[('La ficelle est-elle',CREAM),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('plus longue',GOLD),(NB+'!',CREAM)],
 'r1':[('Tour = largeur × ',CREAM),('pi',GOLD)],
 'r2':[('7 × 3,14 = ',CREAM),('environ 22 cm',GOLD)],
 'r3':[('Le verre : ',CREAM),('15 cm',CYAN),(' seulement',CREAM)],
 'r4':[('Elle dépasse de ',CREAM),('7 cm',CORAL),(NB+'!',CREAM)],
 'r5':[('Ton œil oublie la ',CREAM),('partie cachée',CORAL)],
 'r6':[('Essaie avec un ',CREAM),('vrai verre',CYAN)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            box(dd,20,300,272,12,fill=TABLEC,border=TABLED,bw=2); box(dd,34,312,14,40,fill=TABLED); box(dd,264,312,14,40,fill=TABLED)
            glass(dd,206,300,10.0); insp(dd,78,350,t,6.0)
            tagc(dd,cx,364,'L’INSPECTEUR ET SON VERRE',GOLD)
        elif key=='s2':
            glass(dd,cx+26,340,13.0); dim_v(dd,cx-44,340-195,340,'15 cm',GOLD)
            tagc(dd,cx,364,'DE HAUT',GOLD)
        elif key=='s3':
            glass(dd,cx,340,13.0); dim_h(dd,cx-45.5,cx+45.5,116,'7 cm',GOLD)
            tagc(dd,cx,364,'D’UN BORD À L’AUTRE',GOLD)
        elif key=='s4':
            glass(dd,cx,340,13.0)
            p=ease(min(1,max(0,(lt-0.3)/1.8)))
            arc(dd,cx,145,49,16,90,90+360*p,STR,6)
            a=math.radians(90+360*p); disc(dd,cx+46*math.cos(a),145+13*math.sin(a),6,GOLD)
            tagc(dd,cx,364,'UN SEUL TOUR DU BORD',CORAL)
        elif key=='s5':
            glass(dd,96,330,10.0)
            rope(dd,220,128,330) if False else None
            for y in range(112,330,18): box(dd,217,y,7,10,fill=STR)
            qm(dd,262,200,t,GOLD,34); ln_(dd,(40,333),(272,333),STEEL,3)
            tagc(dd,cx,364,'QUELLE LONGUEUR ?',CORAL)
        elif key=='q':
            opts=[('PLUS COURTE',CYAN),('AUSSI LONGUE',CREAM),('PLUS LONGUE',CORAL)]
            for i,(tx,c) in enumerate(opts):
                y=102+i*50; box(dd,24,y,264,40,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
                T(dd,tx,cx,y+13,16,'press',13,c,align='c')
            glass(dd,cx-36,352,6.4)
            for y in range(258,352,13): box(dd,cx+36,y,6,7,fill=STR)
            T(dd,'?',cx+70,292,30,'press',24,GOLD,align='c')
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            glass(dd,100,340,10.0); rope(dd,208,120,340)
            for x in range(56,236,14): box(dd,x,190,7,3,fill=CREAM)
            if lt>0.9: stamp(dd,cx+20,262,'PLUS LONGUE',GOLD,16)
            if blink(t): star(dd,262,130,t,5)
            tagc(dd,cx,364,'DE TRÈS LOIN',GOLD)
        elif key=='r1':
            ell(dd,cx,180,72,72,fill=GLF,col=STR,w=6)
            dim_h(dd,cx-69,cx+69,180,'7 cm',CREAM,14)
            if lt>2.2:
                pisym(dd,cx-58,282,1.2)
                T(dd,'= 3,14',cx+44,298,24,'press',18,GOLD,align='c')
            tagc(dd,cx,364,'POUR TOUS LES CERCLES',GOLD)
        elif key=='r2':
            numcard(dd,cx,116,'7 x 3,14',CREAM,22)
            if lt>1.4: arrow_d(dd,cx,172,30,GOLD)
            if lt>1.9: numcard(dd,cx,212,'22 cm',GOLD,36)
            if lt>1.9: rope(dd,cx-110,300,300) if False else None
            if lt>1.9:
                ln_(dd,(46,318),(266,318),STR,8); disc(dd,46,318,5,STR); disc(dd,266,318,5,STR)
                T(dd,'LA FICELLE',cx,330,14,'silk7',10,CORAL,align='c',sp=1)
            tagc(dd,cx,364,'LE TOUR DU BORD',GOLD)
        elif key=='r3':
            glass(dd,cx+30,340,13.0); dim_v(dd,cx-40,340-195,340,'15 cm',CYAN)
            tagc(dd,cx,364,'DE HAUT, PAS PLUS',CYAN)
        elif key=='r4':
            glass(dd,92,340,10.0); rope(dd,200,120,340)
            for x in range(52,214,14): box(dd,x,190,7,3,fill=CREAM)
            T(dd,'15',36,262,19,'press',16,CYAN,align='c'); ln_(dd,(50,192),(50,338),CYAN,3)
            T(dd,'22',236,262,19,'press',16,CORAL,align='c')
            if lt>0.8:
                ln_(dd,(224,120),(224,190),GOLD,4); ln_(dd,(216,120),(232,120),GOLD,4); ln_(dd,(216,190),(232,190),GOLD,4)
                T(dd,'+7 cm',268,146,19,'press',13,GOLD,align='c')
            B.confetti(dd,t,t-lt) if lt<2.0 else None
            tagc(dd,cx,364,'22 CONTRE 15',CORAL)
        elif key=='r5':
            glass(dd,cx,340,13.0)
            arc(dd,cx,145,49,16,0,180,CYAN,6)
            for a in range(184,360,22): arc(dd,cx,145,49,16,a,a+12,GOLD if blink(t) else STR,6)
            lbl(dd,cx,106,'DERRIÈRE : CACHÉ',GOLD,11) ; lbl(dd,cx,174,'DEVANT : VISIBLE',CYAN,11)
            tagc(dd,cx,364,'ET IL ÉCRASE LE CERCLE',CORAL)
        elif key=='r6':
            glass(dd,96,334,11.0,rim=True); insp(dd,224,346,t,6.0)
            box(dd,24,336,144,8,fill=TABLEC)
            tagc(dd,cx,364,'AVEC UNE FICELLE',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#085'
    def fn(lay,dd):
        T(dd,'TOUR DU VERRE',SW/2,12,38,'anton',31,CORAL,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'OU HAUTEUR ?',SW/2,50,40,'anton',32,CYAN,sp=1,align='c',shadow=(3,3,BLACK))
        glass(dd,SW/2,338,13.5,rim=True)
        T(dd,'LE PLUS',50,196,14,'silk7',11,CREAM,align='c',sp=1); T(dd,'LONG ?',50,214,14,'silk7',11,CREAM,align='c',sp=1)
        qm(dd,50,236,t,GOLD,36); qm(dd,262,196,t+0.4,GOLD,36)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TES YEUX VONT TE MENTIR"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
# ---------- 086 : paniers (Simpson) ----------
body86=r'''NB=' '
LEA=rgb('#FF7AB6'); MARC=rgb('#4DA3FF'); BALL=rgb('#FF8A2B')
PL=dict(MPAL,T='#FF7AB6'); PM=dict(MPAL,T='#4DA3FF')
def ln_(dd,a,b,col,w=3): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def ball(dd,x,y,r=11):
    disc(dd,x,y,r,BALL,DARK,2); ln_(dd,(x-r+2,y),(x+r-2,y),DARK,1.5); ln_(dd,(x,y-r+2),(x,y+r-2),DARK,1.5)
def hoop(dd,cx,y,k=1.0):
    box(dd,cx-32*k,y,64*k,44*k,fill=CREAM,border=DARK,bw=3); box(dd,cx-12*k,y+18*k,24*k,18*k,fill=None,border=CORAL,bw=3)
    box(dd,cx-20*k,y+36*k,40*k,6*k,fill=RED)
    for i in range(5): ln_(dd,(cx-18*k+i*9*k,y+42*k),(cx-10*k+i*5*k,y+66*k),CREAM,1.5)
def player(dd,cx,feet,t,pal,name,col,k=5.0,tagy=None):
    sprite(dd,MAN,pal,cx-5*k,feet-14*k+math.sin(t*3+cx)*1.2,k,10)
    if tagy is not None: tagc(dd,cx,tagy,name,col)
XL,XM=124,238
def table_(dd,rows_,pct=False,win=False,y0=136):
    tagc(dd,XL,y0-34,'LÉA',LEA,70); tagc(dd,XM,y0-34,'MARC',MARC,70)
    for i,(day,a,b) in enumerate(rows_):
        y=y0+i*76
        T(dd,day,38,y+14,14,'silk7',11,GOLD,align='c',sp=1)
        for x,v,c in ((XL,a,LEA),(XM,b,MARC)):
            if v: numcard(dd,x,y,v[0],c,15)
            else: numcard(dd,x,y,'..',c,15,dim=True)
            if pct and v:
                T(dd,v[1],x,y+42,19,'press',15,GOLD if (win and x==XL) else CREAM,align='c')
LUN=('LUNDI',('8/10','80%'),('63/90','70%'))
MAR=('MARDI',('36/90','40%'),('3/10','30%'))
HEADS_={'s1':[('Chacun lance ',CREAM),('100 ballons',GOLD)],
 's2':[('Lundi, ',CREAM),('Léa',LEA),(' : 8 sur 10',CREAM)],
 's3':[('Marc',MARC),(' : 63 sur 90',CREAM)],
 's4':[('Mardi, ',CREAM),('Léa',LEA),(' : 36 sur 90',CREAM)],
 's5':[('Marc',MARC),(' : 3 sur 10',CREAM)],
 's6':[('Chaque jour, ',CREAM),('Léa fait mieux',LEA)],
 'q':[('Sur les 2 jours, qui a le ',CREAM),('meilleur score',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('Marc',MARC),(NB+'!',CREAM)],
 'r1':[('Compte ',CREAM),('tous les paniers',GOLD)],
 'r2':[('Léa',LEA),(' : 44 sur 100',CREAM)],
 'r3':[('Marc',MARC),(' : 66 sur 100',CREAM)],
 'r4':[('Marc tire surtout le ',CREAM),('bon jour',GOLD)],
 'r5':[('Léa tire surtout le ',CREAM),('mauvais jour',CORAL)],
 'r6':[('C’est le ',CREAM),('paradoxe de Simpson',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def bars100(dd,y,name,col,a,b,labels=True):
    # barre des 100 tirs : part de lundi puis de mardi
    x0=26; W=260
    T(dd,name,x0,y,14,'silk7',11,col,sp=1)
    w1=W*a/100
    box(dd,x0,y+18,w1,34,fill=rgb('#7A5C12'),border=GOLD,bw=2); box(dd,x0+w1,y+18,W-w1,34,fill=rgb('#4A2230'),border=CORAL,bw=2)
    for x,w,v,c in ((x0,w1,a,GOLD),(x0+w1,W-w1,b,CORAL)):
        if w>40: T(dd,str(v),x+w/2,y+28,17,'press',14,CREAM,align='c')
        else: T(dd,str(v),x+w/2,y+30,13,'press',10,CREAM,align='c')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            hoop(dd,cx,96,1.4)
            p=(t*1.3)%1.0
            ball(dd,70+(cx-70)*p,250-150*p-70*math.sin(math.pi*p),12)
            q_=(t*1.3+0.5)%1.0
            ball(dd,242-(242-cx)*q_,250-150*q_-70*math.sin(math.pi*q_),12)
            player(dd,62,340,t,PL,'LÉA',LEA,6.0); player(dd,250,340,t,PM,'MARC',MARC,6.0)
            T(dd,'LÉA',62,238,14,'silk7',11,LEA,align='c'); T(dd,'MARC',250,238,14,'silk7',11,MARC,align='c')
            tagc(dd,cx,364,'DEUX JOURS DE MATCH',GOLD)
        elif key=='s2':
            table_(dd,[('LUNDI',LUN[1],None),('MARDI',None,None)]); tagc(dd,cx,364,'10 TIRS SEULEMENT',LEA)
        elif key=='s3':
            table_(dd,[LUN,('MARDI',None,None)]); tagc(dd,cx,364,'90 TIRS CE JOUR-LÀ',MARC)
        elif key=='s4':
            table_(dd,[LUN,('MARDI',MAR[1],None)]); tagc(dd,cx,364,'ELLE TIRE 90 FOIS',LEA)
        elif key=='s5':
            table_(dd,[LUN,MAR]); tagc(dd,cx,364,'LUI, SEULEMENT 10',MARC)
        elif key=='s6':
            table_(dd,[LUN,MAR],pct=True,win=True)
            if lt>0.4: star(dd,66,193,t,3); star(dd,66,269,t+1,3)
            tagc(dd,cx,364,'80 > 70 ET 40 > 30',GOLD)
        elif key=='q':
            table_(dd,[LUN,MAR],pct=True,win=True)
            box(dd,24,290,264,4,fill=STEEL)
            T(dd,'TOTAL',50,316,14,'silk7',11,GOLD,align='c',sp=1)
            numcard(dd,XL,302,'?',LEA,18); numcard(dd,XM,302,'?',MARC,18)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            player(dd,cx,300,t,PM,'MARC',MARC,10.0); trophy(dd,58,214,1.3); hoop(dd,258,120,1.0)
            if lt>0.9: stamp(dd,cx,330,'MARC GAGNE',GOLD,15)
            if blink(t): star(dd,50,130,t,5)
            tagc(dd,cx,364,'ET LARGEMENT',GOLD)
        elif key=='r1':
            for i in range(100):
                r_,c_=divmod(i,10)
                if lt>i*0.011: ball(dd,66+c_*20,114+r_*23,8)
            tagc(dd,cx,364,'LES 100 TIRS DE CHACUN',GOLD)
        elif key=='r2':
            numcard(dd,cx,108,'8 + 36',LEA,24)
            if lt>1.7: arrow_d(dd,cx,168,28,GOLD)
            if lt>2.0: numcard(dd,cx,208,'44/100',LEA,30)
            if lt>2.0: T(dd,'44%',cx,286,36,'press',30,CREAM,align='c')
            tagc(dd,cx,364,'LE TOTAL DE LÉA',LEA)
        elif key=='r3':
            numcard(dd,cx,108,'63 + 3',MARC,24)
            if lt>1.6: arrow_d(dd,cx,168,28,GOLD)
            if lt>1.9: numcard(dd,cx,208,'66/100',MARC,30)
            if lt>1.9: T(dd,'66%',cx,286,36,'press',30,GOLD,align='c')
            if lt>2.2: B.confetti(dd,t,t-lt)
            tagc(dd,cx,364,'66 CONTRE 44',MARC)
        elif key=='r4':
            lbl(dd,86,100,'BON JOUR',GOLD,11); lbl(dd,226,100,'MAUVAIS JOUR',CORAL,11)
            bars100(dd,140,'MARC',MARC,90,10)
            if lt>0.5: arrow_d(dd,120,224,40,GOLD)
            T(dd,'90 TIRS LUNDI',cx,290,17,'press',14,GOLD,align='c')
            tagc(dd,cx,364,'LUNDI, TOUT RENTRE MIEUX',GOLD)
        elif key=='r5':
            lbl(dd,86,100,'BON JOUR',GOLD,11); lbl(dd,226,100,'MAUVAIS JOUR',CORAL,11)
            bars100(dd,128,'MARC',MARC,90,10)
            bars100(dd,208,'LÉA',LEA,10,90)
            T(dd,'90 TIRS MARDI',cx,298,17,'press',14,CORAL,align='c')
            tagc(dd,cx,364,'LES TOTAUX NE SE VALENT PAS',CORAL)
        elif key=='r6':
            table_(dd,[LUN,MAR],pct=True,win=True,y0=134)
            box(dd,24,288,264,4,fill=STEEL)
            T(dd,'TOTAL',50,314,14,'silk7',11,GOLD,align='c',sp=1)
            numcard(dd,XL,300,'44%',LEA,17); numcard(dd,XM,300,'66%',GOLD,17)
            tagc(dd,cx,364,'GAGNER PARTOUT, PERDRE AU TOTAL',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#086'
    def fn(lay,dd):
        T(dd,'QUI A LE MEILLEUR',SW/2,12,36,'anton',28,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'SCORE AU TOTAL ?',SW/2,48,40,'anton',31,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        hoop(dd,SW/2,100,1.15); ball(dd,SW/2+4,128+math.sin(t*4)*6,12)
        player(dd,70,300,t,PL,'LÉA',LEA,7.0,tagy=312); player(dd,242,300,t,PM,'MARC',MARC,7.0,tagy=312)
        qm(dd,SW/2,236,t,GOLD,36)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LÉA GAGNE LES DEUX JOURS"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
for n,body,nx,pill in ((85,body85,'#086','ENREGISTRE L’ÉNIGME'),(86,body86,'#087','ENVOIE-LA À QUELQU’UN')):
    h=common_head.replace('#%s','#0%d'%n)
    t_=tail.replace("end=make_end2('#085','ENVOIE-LA À QUELQU’UN')",f"end=make_end2('{nx}','{pill}')")
    extra="TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')\n"
    open(f'render_e{n}.py','w').write(h+extra+body+t_)
