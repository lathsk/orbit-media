# génère render/build/mux/music des épisodes 089 et 090 (base 088)
import re,wave,numpy as np
src=open('render_e88.py').read()
head=src.split("NB='\\u00a0'")[0]
tail=src[src.index('def _glue'):]

body89=r'''NB=' '
PAPER=rgb('#F3E6CF'); LINE_=rgb('#9FB4D8'); T1=rgb('#FF9C82'); T2=rgb('#8FE3FF'); POP=rgb('#FFF3B0'); POPD=rgb('#E0A83A')
def sheet(dd,cx,y,w,h,col=None):
    box(dd,cx-w/2,y,w,h,fill=PAPER,border=col or DARK,bw=3,shadow=(3,3,BLACK))
    for i in range(1,int((h-10)//11)):
        box(dd,cx-w/2+7,y+4+i*11,w-14,2,fill=LINE_)
def ell(dd,cx,cy,rx,ry,fill,outline=DARK,w=2):
    dd.ellipse([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],fill=fill,outline=outline,width=int(w*S))
def kernel(dd,x,y,k=1.0):
    for dx,dy,r in ((-2.4,0.6,3.2),(2.4,0.2,3.0),(0,-2.2,3.1)):
        ell(dd,x+dx*k,y+dy*k,r*k,r*k,POP,POPD,1)
def popfill(dd,cx,base,w,h,level):
    ht=h*level
    rnd=random.Random(int(w*7))
    y=base-5
    row=0
    while y>base-ht+4:
        x=cx-w/2+6+(4 if row%2 else 0)
        while x<=cx+w/2-6:
            kernel(dd,x+rnd.uniform(-1,1),y+rnd.uniform(-1,1))
            x+=9
        y-=8; row+=1
def tube(dd,cx,base,w,h,col,level=0.0,t=0.0,heap=False):
    ry=max(5,w*0.14)
    ell(dd,cx,base,w/2,ry,col)
    box(dd,cx-w/2,base-h,w,h,fill=CARD if level>0 else col)
    if level>0:
        popfill(dd,cx,base,w,h,level)
    else:
        box(dd,cx-w/2+w*0.14,base-h,w*0.12,h,fill=PAPER)
        for i in range(1,int(h//13)): box(dd,cx-w/2+4,base-h+i*13,w-8,2,fill=PAPER)
    box(dd,cx-w/2-1,base-h,4,h,fill=col); box(dd,cx+w/2-3,base-h,4,h,fill=col)
    ell(dd,cx,base-h,w/2,ry,None if level>0.9 else DARK,col,3)
    if heap and level>0.9:
        for dx,dy in ((-0.32,0),(-0.12,-5),(0.1,-6),(0.3,0),(0,0),(-0.2,1),(0.2,1),(0,-10)):
            kernel(dd,cx+dx*w,base-h+dy,1.1)
# proportions réelles A4 : tube haut (diamètre 6,7 cm, hauteur 29,7) / tube large (diamètre 9,5 cm, hauteur 21)
def tall(dd,cx,base,k,level=0.0,t=0.0,heap=False): tube(dd,cx,base,6.68*k,29.7*k,T1,level,t,heap)
def wide(dd,cx,base,k,level=0.0,t=0.0,heap=False): tube(dd,cx,base,9.45*k,21*k,T2,level,t,heap)
def floor_(dd,y):
    box(dd,24,y,264,10,fill=TABLEC,border=TABLED,bw=2)
HEADS_={'s1':[('Deux feuilles ',CREAM),('identiques',GOLD)],
 's2':[('La 1re : un tube ',CREAM),('haut et étroit',CORAL)],
 's3':[('La 2e : un tube ',CREAM),('bas et large',CYAN)],
 's4':[('Les deux tubes sont posés ',CREAM),('debout',GOLD)],
 's5':[('Remplis de pop-corn ',CREAM),('jusqu’en haut',GOLD)],
 'q':[('Lequel contient ',CREAM),('le plus de pop-corn',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('le tube large',CYAN),(NB+'!',CREAM)],
 'r1':[('Le tube haut : environ ',CREAM),('1'+NB+'litre',CORAL)],
 'r2':[('Le tube large : presque ',CREAM),('1,5'+NB+'litre',CYAN)],
 'r3':[('Son fond est ',CREAM),('2 fois plus grand',GOLD)],
 'r4':[('Mais il n’est ',CREAM),('pas 2 fois moins haut',GOLD)],
 'r5':[('La largeur compte ',CREAM),('2 fois',GOLD)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            sheet(dd,88,104,84,119); sheet(dd,224,104,84,119)
            T(dd,'=',cx,148,32,'press',28,GOLD,align='c')
            insp(dd,cx,346,t,4.8)
            tagc(dd,cx,364,'DEUX FEUILLES A4',GOLD)
        elif key=='s2':
            sheet(dd,76,150,84,119,CORAL)
            arrow_r(dd,132,208,54,GOLD)
            tall(dd,236,318,6.6,0,t)
            lbl(dd,76,282,'DANS CE SENS',GREY,8)
            floor_(dd,326)
            tagc(dd,cx,364,'TUBE HAUT ET ÉTROIT',CORAL)
        elif key=='s3':
            sheet(dd,82,168,119,84,CYAN)
            arrow_r(dd,152,208,48,GOLD)
            wide(dd,244,318,6.6,0,t)
            lbl(dd,82,268,'DANS L’AUTRE SENS',GREY,8)
            floor_(dd,326)
            tagc(dd,cx,364,'TUBE BAS ET LARGE',CYAN)
        elif key=='s4':
            tall(dd,90,314,6.8,0,t); wide(dd,218,314,6.8,0,t)
            floor_(dd,324)
            insp(dd,cx,348,t,0.1) if False else None
            tagc(dd,cx,364,'MÊME PAPIER, DEUX FORMES',GOLD)
        elif key=='s5':
            p=min(1,lt/1.9)
            tall(dd,90,314,6.8,max(0.04,p),t,True); wide(dd,218,314,6.8,max(0.04,p),t,True)
            if p<1:
                for i in range(5):
                    for x in (90,218): kernel(dd,x+(i%3-1)*9,92+((lt*150+i*37)%100),1.2)
            floor_(dd,324)
            tagc(dd,cx,364,'À RAS BORD',GOLD)
        elif key=='q':
            tall(dd,90,284,5.8,1.0,t,True); wide(dd,218,284,5.8,1.0,t,True)
            floor_(dd,293)
            qm(dd,cx,150,t,GOLD,34)
            for x,w_,c,s_ in ((62,'HAUT',CORAL,13),(150,'LARGE',CYAN,13),(246,'PAREIL',GOLD,13)):
                numcard(dd,x,314,w_,c,s_ if w_!='PAREIL' else 11)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            trophy(dd,cx,94,1.5)
            wide(dd,cx,320,10.0,1.0,t,True)
            if lt>0.8: stamp(dd,cx,262,'LE LARGE',GOLD,20)
            if blink(t): star(dd,48,150,t,5); star(dd,266,150,t+1,5)
            tagc(dd,cx,364,'ET DE BEAUCOUP',GOLD)
        elif key=='r1':
            tall(dd,96,318,7.4,1.0,t,True)
            numcard(dd,226,180,'1 L',CORAL,30)
            lbl(dd,226,240,'ENVIRON',GREY,10)
            floor_(dd,327)
            tagc(dd,cx,364,'LE TUBE HAUT',CORAL)
        elif key=='r2':
            wide(dd,102,318,8.6,1.0,t,True)
            numcard(dd,230,180,'1,5 L',CYAN,22)
            lbl(dd,230,234,'PRESQUE',GREY,10)
            if lt>1.0: stamp(dd,230,282,'+41 %',GOLD,16)
            floor_(dd,327)
            tagc(dd,cx,364,'LE TUBE LARGE',CYAN)
        elif key=='r3':
            lbl(dd,cx,96,'VUS DU DESSUS',GREY,10)
            disc(dd,82,210,36,T1,DARK,3)
            disc(dd,214,210,36*1.414,T2,DARK,3)
            if blink(t): pass
            T(dd,'x1',82,200,24,'press',20,DARK,align='c')
            T(dd,'x2',214,200,24,'press',20,DARK,align='c')
            lbl(dd,82,276,'35 cm²',CORAL,11); lbl(dd,214,276,'70 cm²',CYAN,11)
            tagc(dd,cx,364,'LE FOND DU TUBE LARGE : DOUBLE',GOLD)
        elif key=='r4':
            base=318
            p=ease(min(1,lt/0.8))
            for x,v,c,col,name in ((86,29.7,T1,CORAL,'HAUT'),(190,21,T2,CYAN,'LARGE')):
                h=max(8,v*6.6*p)
                box(dd,x-30,base-h,60,h,fill=c,border=DARK,bw=2)
                T(dd,str(round(v))+' cm',x,base-h-24,18,'press',14,col,align='c')
                lbl(dd,x,base+10,name,col,10)
            y_=base-29.7*6.6/2
            for i in range(9): box(dd,38+i*27,y_,15,3,fill=GOLD)
            lbl(dd,266,y_-7,'LA MOITIÉ',GOLD,8)
            tagc(dd,cx,364,'21 : BIEN PLUS QUE LA MOITIÉ',GOLD)
        elif key=='r5':
            wide(dd,cx,206,6.0,1.0,t,True)
            for i,(w_,c) in enumerate((('LARGEUR',CYAN),('PROFONDEUR',CYAN),('HAUTEUR',GOLD))):
                y=228+i*36
                box(dd,56,y,200,30,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
                T(dd,w_,cx,y+7,18,'press',13,c,align='c')
            tagc(dd,cx,364,'ÉLARGIR RAPPORTE DOUBLE',CYAN)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#089'
    def fn(lay,dd):
        T(dd,'MÊME FEUILLE',SW/2,8,46,'anton',40,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LEQUEL GAGNE ?',SW/2,54,46,'anton',38,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        tall(dd,84,298,6.0,1.0,t,True); wide(dd,220,298,6.0,1.0,t,True)
        floor_(dd,307)
        T(dd,'OU',152,214,24,'press',20,GOLD,align='c')
        T(dd,'DEUX TUBES, DU POP-CORN',SW/2,326,16,'silk7',11,GREY,align='c',sp=1)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="ATTENTION, C’EST UN PIÈGE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

body90=r'''NB=' '
BOY=rgb('#4DA3FF'); GIRL_=rgb('#FF7AB5'); SKIN=rgb('#F1C39B'); WALL=rgb('#D9E2F2')
def baby(dd,x,y,col,k=1.0):
    box(dd,x-6*k,y+7*k,12*k,10*k,fill=col,border=DARK,bw=1)
    disc(dd,x,y+4*k,5.5*k,SKIN,DARK,1)
    box(dd,x-5*k,y-3*k,10*k,4*k,fill=col)
    box(dd,x-3*k,y+3*k,1.6*k,1.6*k,fill=DARK); box(dd,x+1.6*k,y+3*k,1.6*k,1.6*k,fill=DARK)
def babies(dd,n,boys,y0,cols,gx=26,gy=26,k=1.0,shown=999,seed=5):
    idx=list(range(n)); random.Random(seed).shuffle(idx); bs=set(idx[:boys])
    x0=SW/2-(cols-1)*gx/2
    for i in range(min(n,shown)):
        r,c=divmod(i,cols)
        baby(dd,x0+c*gx,y0+r*gy,BOY if i in bs else GIRL_,k)
def hosp(dd,cx,base,w,h,col,floors=2):
    box(dd,cx-w/2,base-h,w,h,fill=WALL,border=DARK,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-w/2-4,base-h-8,w+8,10,fill=col,border=DARK,bw=2)
    box(dd,cx-11,base-h-32,22,22,fill=CREAM,border=DARK,bw=2)
    box(dd,cx-3,base-h-29,6,16,fill=RED); box(dd,cx-8,base-h-24,16,6,fill=RED)
    cols=max(2,int((w-12)//24))
    sx=cx-(cols*24-10)/2
    for r in range(floors):
        for c in range(cols):
            y=base-h+12+r*24
            if y+14<base-26: box(dd,sx+c*24,y,14,14,fill=BOY if (r+c)%2 else CYAN,border=DARK,bw=1)
    box(dd,cx-9,base-22,18,22,fill=col,border=DARK,bw=2)
def small(dd,cx,base,k=1.0): hosp(dd,cx,base,76*k,78*k,CORAL,2)
def big(dd,cx,base,k=1.0): hosp(dd,cx,base,128*k,128*k,CYAN,4)
def days(dd,count,col,y0,seed,shown=999):
    ids=list(range(365)); random.Random(seed).shuffle(ids); on=sorted(ids[:count])
    vis=set(on[:shown])
    x0=SW/2-25*11/2
    for i in range(365):
        r,c=divmod(i,25)
        box(dd,x0+c*11,y0+r*11,8,8,fill=col if i in vis else EDGE)
def sim(n,seed,days_=30):
    r=random.Random(seed)
    return [sum(r.random()<0.5 for _ in range(n))/n for _ in range(days_)]
def chart(dd,vals,col,y0,h,lt,lab=True):
    x0=34; x1=282
    def Y(v): return y0+h/2-(v-0.5)*h*1.55
    box(dd,x0-8,y0-6,x1-x0+16,h+12,fill=CARD,border=EDGE,bw=2)
    for i in range(int((x1-x0)/14)):
        box(dd,x0+i*14,Y(0.6),8,2,fill=GOLD)
    box(dd,x0,Y(0.5),x1-x0,1,fill=GREY)
    n=max(2,min(len(vals),int(lt*28)+2))
    pts=[((x0+i*(x1-x0)/(len(vals)-1))*S,Y(v)*S) for i,v in enumerate(vals[:n])]
    dd.line(pts,fill=col,width=3*S)
    for i,v in enumerate(vals[:n]):
        if v>0.6: disc(dd,x0+i*(x1-x0)/(len(vals)-1),Y(v),4,GOLD,DARK,1)
    if lab:
        lbl(dd,x1-22,Y(0.6)-16,'60 %',GOLD,8)
SMALLV=sim(15,1); BIGV=sim(45,9)
def calendar_(dd,y0,marks,shown=999):
    x0=SW/2-7*30/2
    k=0
    for i in range(28):
        r,c=divmod(i,7); x=x0+c*30; y=y0+r*28
        box(dd,x+1,y+1,26,24,fill=CREAM,border=DARK,bw=1)
        if i in marks:
            if k<shown: check(dd,x+14,y+13,8,4,rgb('#2E6FC0'))
            k+=1
def coin(dd,x,y,r,heads):
    disc(dd,x,y,r,GOLD if heads else STEEL,DARK,2)
    T(dd,'P' if heads else 'F',x,y-r*0.55,r+2,'press',int(r*0.9),DARK,align='c')
HEADS_={'s1':[('L’inspecteur surveille ',CREAM),('deux maternités',GOLD)],
 's2':[('La petite : ',CORAL),('15 naissances par jour',CREAM)],
 's3':[('La grande : ',CYAN),('45 naissances par jour',CREAM)],
 's4':[('Chaque bébé : ',CREAM),('1 chance sur 2',GOLD)],
 's5':[('Il coche les jours à ',CREAM),('plus de 60' + NB + '% de garçons',BOY)],
 'q':[('En un an, qui a ',CREAM),('le plus de jours cochés',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('la petite',CORAL),(NB+'!',CREAM)],
 'r1':[('La petite : environ ',CREAM),('55 jours par an',CORAL)],
 'r2':[('La grande : environ ',CREAM),('25 jours',CYAN)],
 'r3':[('Peu de naissances'+NB+': ',CREAM),('le hasard secoue',CORAL)],
 'r4':[('Avec beaucoup'+NB+': ',CREAM),('ça s’équilibre',CYAN)],
 'r5':[('7 piles sur 10 pièces : ',CREAM),('ça arrive',GOLD)],
 'r6':[('700 piles sur 1000 : ',CREAM),('jamais',CORAL),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            small(dd,76,244); big(dd,218,244)
            insp(dd,cx,346,t,4.0)
            tagc(dd,cx,364,'UNE PETITE, UNE GRANDE',GOLD)
        elif key=='s2':
            small(dd,cx,190)
            babies(dd,15,8,236,5,32,34,1.4,shown=int(lt*16)+1)
            tagc(dd,cx,364,'15 BÉBÉS CHAQUE JOUR',CORAL)
        elif key=='s3':
            big(dd,cx,205,0.66)
            babies(dd,45,22,216,9,26,28,1.1,shown=int(lt*40)+1,seed=9)
            tagc(dd,cx,364,'45 BÉBÉS CHAQUE JOUR',CYAN)
        elif key=='s4':
            qm(dd,cx,176,t,GOLD,34)
            baby(dd,84,150,BOY,4.2); baby(dd,228,150,GIRL_,4.2)
            numcard(dd,84,250,'50 %',BOY,18); numcard(dd,228,250,'50 %',GIRL_,18)
            lbl(dd,84,306,'GARÇON',BOY,11); lbl(dd,228,306,'FILLE',GIRL_,11)
            tagc(dd,cx,364,'COMME À PILE OU FACE',GOLD)
        elif key=='s5':
            numcard(dd,cx,88,'PLUS DE 60 %',BOY,17)
            calendar_(dd,152,(3,9,16,17,25),shown=int(max(0,lt-0.3)*4))
            lbl(dd,cx,282,'EXEMPLE : 10 GARÇONS SUR 15',CREAM,9)
            tagc(dd,cx,364,'UN JOUR COCHÉ',GOLD)
        elif key=='q':
            small(dd,78,252); big(dd,218,252)
            qm(dd,78,102,t,GOLD,32)
            numcard(dd,78,272,'15',CORAL,24); numcard(dd,218,272,'45',CYAN,24)
            lbl(dd,cx,332,'OU À PEU PRÈS PAREIL ?',CREAM,10)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            trophy(dd,cx,92,1.2)
            small(dd,cx,306,1.2)
            if lt>0.8: stamp(dd,cx,328,'LA PETITE',GOLD,18)
            if blink(t): star(dd,52,240,t,5); star(dd,262,240,t+1,5)
            tagc(dd,cx,364,'ET DE TRÈS LOIN',GOLD)
        elif key=='r1':
            numcard(dd,cx,88,'55 JOURS',CORAL,26)
            days(dd,55,CORAL,156,3,shown=int(lt*60))
            tagc(dd,cx,364,'LA PETITE, SUR UN AN',CORAL)
        elif key=='r2':
            numcard(dd,cx,88,'25 JOURS',CYAN,26)
            days(dd,25,CYAN,156,8,shown=int(lt*40))
            if lt>1.0: stamp(dd,cx,338,'2 FOIS MOINS',GOLD,14)
            tagc(dd,cx,364,'LA GRANDE, SUR UN AN',CYAN)
        elif key=='r3':
            lbl(dd,cx,96,'PART DE GARÇONS, JOUR APRÈS JOUR',GREY,8)
            chart(dd,SMALLV,CORAL,130,180,lt)
            lbl(dd,cx,326,'LA PETITE : 15 PAR JOUR',CORAL,10)
            tagc(dd,cx,364,'ÇA MONTE, ÇA DESCEND',CORAL)
        elif key=='r4':
            lbl(dd,cx,96,'PART DE GARÇONS, JOUR APRÈS JOUR',GREY,8)
            chart(dd,BIGV,CYAN,130,180,lt)
            lbl(dd,cx,326,'LA GRANDE : 45 PAR JOUR',CYAN,10)
            tagc(dd,cx,364,'PLUS PRÈS DE LA MOITIÉ',CYAN)
        elif key=='r5':
            numcard(dd,cx,96,'7 SUR 10',GOLD,24)
            for i in range(10):
                r,c=divmod(i,5); coin(dd,60+c*48,200+r*54,19,i in (0,1,3,4,5,7,9))
            lbl(dd,cx,316,'PILE = P, FACE = F',GREY,9)
            tagc(dd,cx,364,'PETIT NOMBRE : SURPRISES',GOLD)
        elif key=='r6':
            numcard(dd,cx,96,'700 SUR 1000',CORAL,18)
            rnd=random.Random(2)
            for i in range(200):
                r,c=divmod(i,20)
                box(dd,38+c*12,148+r*13,9,9,fill=GOLD if rnd.random()<0.5 else STEEL)
            if lt>0.7: stamp(dd,cx,302,'JAMAIS',CORAL,24)
            lbl(dd,cx,332,'ON RESTE PRÈS DE 500',CREAM,10)
            tagc(dd,cx,364,'GRAND NOMBRE : PAS DE SURPRISE',CORAL)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#090'
    def fn(lay,dd):
        T(dd,'TROP DE GARÇONS !',SW/2,8,42,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUEL HÔPITAL ?',SW/2,52,46,'anton',39,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        small(dd,76,270); big(dd,220,270)
        numcard(dd,76,286,'15',CORAL,18); numcard(dd,220,286,'45',CYAN,18)
        T(dd,'NAISSANCES PAR JOUR',SW/2,338,14,'silk7',10,GREY,align='c',sp=1)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="ATTENTION, C’EST UN PIÈGE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

for n,body,nx,pill in ((89,body89,'#090','ENREGISTRE L’ÉNIGME'),(90,body90,'#091','ENVOIE-LA À QUELQU’UN')):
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
    order=['cover']+keys+['dec','cd']+akeys+['e0','e1','e2','e3']
    s=re.sub(r"order=\[.*?\]\n",lambda m:f"order={order}\n",s)
    open(f'build_e{n}.py','w').write(s)
    open(f'mux_e{n}.sh','w').write(open('mux_e88.sh').read().replace('e88',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e88.py').read().replace('music_e88',f'music_e{n}'))
    print(n,'onsets',on1,on3)
mk(89,[('s1',2.94),('s2',5.20),('s3',7.70),('s4',10.14),('s5',11.72),('q',14.32)],
   [('r0',0.0),('r1',3.76),('r2',6.48),('r3',8.98),('r4',11.68),('r5',13.84),('r8',17.32)],['r0','r2'])
mk(90,[('s1',2.84),('s2',5.10),('s3',7.44),('s4',9.16),('s5',11.70),('q',14.50)],
   [('r0',0.0),('r1',3.52),('r2',6.40),('r3',8.88),('r4',12.80),('r5',14.84),('r6',17.76),('r8',20.86)],['r0','r2'])
