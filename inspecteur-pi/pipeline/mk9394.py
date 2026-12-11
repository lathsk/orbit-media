# génère render/build/mux/music des épisodes 093 et 094 (base 088)
import re,wave,numpy as np
src=open('render_e88.py').read()
head=src.split("NB='\\u00a0'")[0]
tail=src[src.index('def _glue'):]

COMMON=r'''NB=' '
SKIN=rgb('#F1C39B'); SACK=rgb('#9C7A4A'); PAPER=rgb('#F3E6CF'); LCD=rgb('#06170C'); LCDG=rgb('#7CFF9B')
def frac(dd,cx,y,a,b,col,size=20):
    T(dd,a,cx,y,size+3,'press',size,col,align='c')
    w=max(len(a),len(b))*size+8
    box(dd,cx-w/2,y+size+5,w,3,fill=col)
    T(dd,b,cx,y+size+10,size+3,'press',size,col,align='c')
'''

body93=COMMON+r'''
def lcd(dd,cx,y,txt,col=LCDG,size=18):
    w=len(txt)*size+30; h=size+26
    box(dd,cx-w/2,y,w,h,fill=LCD,border=CREAM,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-w/2+4,y+4,w-8,h-8,fill=LCD,border=rgb('#1E5A33'),bw=1)
    T(dd,txt,cx,y+13,size+3,'press',size,col,align='c')
    return h
def sunmoon(dd,t):
    disc(dd,62,166,18,GOLD,DARK,2)
    for i in range(8):
        a=i*math.pi/4+t; box(dd,62+math.cos(a)*27-2,166+math.sin(a)*27-2,5,5,fill=GOLD)
    disc(dd,250,166,18,rgb('#DDE6FF'),DARK,2); disc(dd,258,160,15,rgb('#0B1022'))
def warn(dd,cx,y,k=1.0):
    dd.polygon([((cx)*S,(y)*S),((cx+44*k)*S,(y+76*k)*S),((cx-44*k)*S,(y+76*k)*S)],fill=GOLD,outline=DARK,width=3*S)
    T(dd,'!',cx,y+26*k,40*k,'press',int(36*k),DARK,align='c')
HEADS_={'s1':[('Un compteur avance ',CREAM),('seconde par seconde',GOLD)],
 's2':[('Il affiche ',CREAM),('un million',GOLD),(' : combien de jours',CREAM),(NB+'?',CREAM)],
 's3':[('Il affiche ',CREAM),('un milliard',CORAL),(' : combien d’années',CREAM),(NB+'?',CREAM)],
 's4':[('Ton ',CREAM),('instinct',GOLD),(' va te piéger',CREAM)],
 'q':[('Alors, ',CREAM),('c’est combien',GOLD),(NB+'?',CREAM)],
 'r0':[('La ',CREAM),('réponse',GOLD),(NB+'!',CREAM)],
 'r1':[('Un jour : ',CREAM),('86 400 secondes',GOLD)],
 'r2':[('Un million : ',CREAM),('11 jours et demi',GOLD)],
 'r3':[('Un milliard : ',CREAM),('1 000 fois plus',CORAL)],
 'r4':[('Mille milliards : ',CREAM),('31 000 ans',GOLD)],
 'r5':[('Mille fois plus, ',CREAM),('pas un peu plus',GOLD),(NB+'!',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            n=int(lt*1.1)+1
            lcd(dd,cx,112,'0 000 %03d'%n,LCDG,20)
            lbl(dd,cx,176,'SECONDES',CREAM,11)
            insp(dd,cx,346,t,3.8)
            tagc(dd,cx,364,'UNE SECONDE À LA FOIS',GOLD)
        elif key=='s2':
            lcd(dd,cx,106,'1 000 000',GOLD,20)
            stamp(dd,cx,192,'COMBIEN DE JOURS ?',CREAM,13)
            numcard(dd,cx,226,'UNE SEMAINE ?',CYAN,12)
            numcard(dd,cx,278,'UN MOIS ?',CORAL,12)
            tagc(dd,cx,364,'UN MILLION DE SECONDES',GOLD)
        elif key=='s3':
            lcd(dd,cx,106,'1 000 000 000',CORAL,16)
            stamp(dd,cx,192,'COMBIEN D’ANNÉES ?',CREAM,12)
            numcard(dd,cx,226,'UNE SEULE ?',CYAN,12)
            numcard(dd,cx,278,'DIX ?',GOLD,12)
            tagc(dd,cx,364,'UN MILLIARD DE SECONDES',CORAL)
        elif key=='s4':
            warn(dd,cx,104,1.6)
            if blink(t): star(dd,48,150,t,5); star(dd,266,150,t+1,5)
            insp(dd,cx,350,t,3.2)
            tagc(dd,cx,364,'ATTENTION AU PIÈGE',RED)
        elif key=='q':
            qm(dd,cx,92,t,GOLD,34)
            numcard(dd,cx,148,'1 MILLION = ? JOURS',GOLD,11)
            numcard(dd,cx,198,'1 MILLIARD = ? ANS',CORAL,11)
            insp(dd,cx,350,t,3.4)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,94,1.3)
            numcard(dd,cx,184,'11 JOURS ET DEMI',GOLD,14)
            numcard(dd,cx,240,'PRESQUE 32 ANS',CORAL,14)
            if blink(t): star(dd,40,210,t,5); star(dd,274,210,t+1,5)
            tagc(dd,cx,364,'MILLION, PUIS MILLIARD',GOLD)
        elif key=='r1':
            box(dd,cx-62,104,124,118,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            box(dd,cx-62,104,124,26,fill=CORAL,border=DARK,bw=3)
            T(dd,'1 JOUR',cx,112,16,'press',12,CREAM,align='c')
            T(dd,'24 H',cx,152,30,'press',24,DARK,align='c')
            sunmoon(dd,t)
            numcard(dd,cx,248,'86 400 S',GOLD,22)
            tagc(dd,cx,364,'UN JOUR = 86 400 SECONDES',GOLD)
        elif key=='r2':
            numcard(dd,cx,104,'1 000 000 S',CORAL,17)
            arrow_d(dd,cx,150,18,CREAM)
            numcard(dd,cx,172,'÷ 86 400',CYAN,14)
            arrow_d(dd,cx,212,18,CREAM)
            if lt>0.6:
                numcard(dd,cx,234,'11 JOURS ET DEMI',GOLD,13)
            for i in range(12):
                x=cx-132+i*22
                full=i<11
                box(dd,x,296,18,18,fill=GOLD if full else CARD,border=DARK,bw=2)
                if i==11 and lt>0.6: box(dd,x+2,298,7,14,fill=GOLD)
            tagc(dd,cx,364,'UN PEU PLUS DE 11 JOURS',GOLD)
        elif key=='r3':
            numcard(dd,cx,104,'1 MILLIARD S',CORAL,17)
            arrow_d(dd,cx,150,18,CREAM)
            if lt>0.4: lbl(dd,cx+72,151,'x 1 000',GOLD,11)
            numcard(dd,cx,172,'11 574 JOURS',GOLD,17)
            arrow_d(dd,cx,216,18,CREAM)
            if lt>1.0: numcard(dd,cx,238,'PRESQUE 32 ANS',CORAL,15)
            tagc(dd,cx,364,'UNE VIE ENTIÈRE DE SECONDES',CORAL)
        elif key=='r4':
            numcard(dd,cx,108,'1 000 000 000 000 S',CORAL,11)
            arrow_d(dd,cx,152,18,CREAM)
            if lt>0.5: numcard(dd,cx,176,'PLUS DE 31 000 ANS',GOLD,14)
            lbl(dd,cx,262,'BIEN AVANT LES PYRAMIDES',CREAM,10)
            if blink(t): star(dd,44,230,t,5); star(dd,270,230,t+1,5)
            tagc(dd,cx,364,'MILLE MILLIARDS DE SECONDES',GOLD)
        elif key=='r5':
            barrow(dd,0,'UN MILLION DE SECONDES','11 JOURS',0.012,GOLD,True)
            barrow(dd,1,'UN MILLIARD DE SECONDES','32 ANS',ease(min(1,lt/1.2)),CORAL)
            if lt>1.3: stamp(dd,cx,236,'1 000 FOIS PLUS',GOLD,14)
            insp(dd,cx,350,t,3.0)
            tagc(dd,cx,364,'PAS UN PEU PLUS',CORAL)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#093'
    def fn(lay,dd):
        T(dd,'UN MILLIARD',SW/2,6,50,'anton',44,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DE SECONDES = ? ANS',SW/2,56,40,'anton',31,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        lcd(dd,SW/2,128,'1 000 000 000',LCDG,16)
        numcard(dd,SW/2,194,'COMBIEN D’ANNÉES ?',CORAL,12)
        insp(dd,SW/2,350,t,4.0)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TON INSTINCT VA SE TROMPER"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

body94=COMMON+r'''
def slip(dd,x,y,w=24,h=30,fill=None,border=DARK,txt=None,tc=DARK,dim=False):
    f=DIM if dim else (fill or PAPER)
    box(dd,x,y,w,h,fill=f,border=border,bw=2,shadow=(2,2,BLACK))
    box(dd,x+w-7,y,7,7,fill=rgb('#CDBB97') if not dim else DIM)
    if txt: T(dd,txt,x+w/2,y+h/2-4,11,'press',8,tc,align='c')
def row(dd,y,n=10,hl=(),dim=(),gold=None,nums=True,w=22,h=28,gap=6,hlcol=CORAL):
    x0=SW/2-(n*w+(n-1)*gap)/2; cs=[]
    for i in range(n):
        x=x0+i*(w+gap); cs.append(x+w/2)
        slip(dd,x,y,w,h,fill=GOLD if i==gold else None,border=hlcol if i in hl else DARK,dim=i in dim,txt='L' if i==gold else None)
        if i in hl: box(dd,x-3,y-3,w+6,3,fill=hlcol); box(dd,x-3,y+h,w+6,3,fill=hlcol)
        if nums: T(dd,str(i+1),x+w/2,y+h+6,10,'press',8,hlcol if i in hl else CREAM,align='c')
    return cs
def sack(dd,cx,y,k=1.0,n=10):
    box(dd,cx-44*k,y+20*k,88*k,70*k,fill=SACK,border=DARK,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-24*k,y+6*k,48*k,18*k,fill=SACK,border=DARK,bw=3)
    box(dd,cx-27*k,y+22*k,54*k,5*k,fill=rgb('#6A4E2A'))
    for i in range(min(n,4)): slip(dd,cx-30*k+i*16*k,y-8*k-(i%2)*5*k,14*k,18*k)
    T(dd,str(n),cx,y+50*k,20*k,'press',int(18*k),CREAM,align='c',shadow=(2,2,BLACK))
def pris(dd,x,y,k=1.0,col=CREAM,num=None):
    box(dd,x-8*k,y+13*k,16*k,17*k,fill=rgb('#3A4060'),border=DARK,bw=2)
    for i in range(3): box(dd,x-8*k,y+16*k+i*5*k,16*k,2*k,fill=col)
    disc(dd,x,y+6*k,7*k,SKIN,DARK,2)
    if num: T(dd,str(num),x,y+34*k,10,'press',8,col,align='c')
def prow(dd,y,hl=None,cur=None,done=0):
    for i in range(10):
        x=SW/2-135+i*30
        pris(dd,x,y,1.0,CORAL if i==hl else (GOLD if i==cur else (DIM if i<done else CREAM)),i+1)
HEADS_={'s1':[('Dix détenus, ',CREAM),('dix papiers',GOLD),(' dans un sac',CREAM)],
 's2':[('Un seul papier dit ',CREAM),('libre',GOLD)],
 's3':[('Chacun pioche ',CREAM),('à son tour',GOLD)],
 's4':[('Tu choisis ta place : ',CREAM),('premier',CORAL),(' ou ',CREAM),('dernier',CYAN),(NB+'?',CREAM)],
 's5':[('Le dernier reçoit ',CREAM),('ce qui reste',GOLD)],
 'q':[('Alors, ',CREAM),('quelle place',GOLD),(' choisis-tu',CREAM),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('c’est pareil',GOLD),(NB+'!',CREAM)],
 'r1':[('Le premier : ',CREAM),('1 sur 10',GOLD)],
 'r2':[('Le deuxième : ',CREAM),('9 chances sur 10',CORAL)],
 'r3':[('Puis : ',CREAM),('1 chance sur 9',CYAN)],
 'r4':[('9/10 x 1/9 = ',CREAM),('1/10',GOLD)],
 'r5':[('Le dernier : ',CREAM),('1 sur 10 aussi',GOLD)],
 'r6':[('Papiers mélangés d’avance : ',CREAM),('même chance',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            sack(dd,cx,112,1.5,10)
            row(dd,280,gap=6,nums=False)
            tagc(dd,cx,364,'DIX PAPIERS PLIÉS',GOLD)
        elif key=='s2':
            row(dd,112,nums=False)
            box(dd,cx-70,176,140,110,fill=GOLD,border=DARK,bw=3,shadow=(4,4,BLACK))
            T(dd,'LIBRE',cx,218,30,'press',24,DARK,align='c')
            if blink(t): star(dd,52,230,t,5); star(dd,262,230,t+1,5)
            tagc(dd,cx,364,'UN SEUL GAGNANT',GOLD)
        elif key=='s3':
            k=min(9,int(lt/0.5))
            sack(dd,cx,106,1.1,10-k)
            prow(dd,222,cur=k,done=k)
            arrow_d(dd,SW/2-135+k*30,196,18,GOLD)
            lbl(dd,cx,300,'SANS REMETTRE LE PAPIER',CREAM,10)
            tagc(dd,cx,364,'UN PAR UN, À TOUR DE RÔLE',GOLD)
        elif key=='s4':
            pris(dd,64,150,2.4,CORAL); pris(dd,248,150,2.4,CYAN)
            numcard(dd,64,246,'N°1',CORAL,16); numcard(dd,248,246,'N°10',CYAN,16)
            insp(dd,cx,350,t,3.4)
            tagc(dd,cx,364,'PREMIER OU DERNIER ?',GOLD)
        elif key=='s5':
            sack(dd,64,130,1.1,1)
            arrow_r(dd,118,190,60,GOLD)
            pris(dd,236,132,3.0,CYAN)
            slip(dd,262,180,28,36,txt='?')
            lbl(dd,cx,300,'IL NE RESTE QU’UN PAPIER',CREAM,10)
            tagc(dd,cx,364,'LE DERNIER A-T-IL PERDU ?',CYAN)
        elif key=='q':
            qm(dd,cx,92,t,GOLD,34)
            row(dd,170,hl=(0,9),hlcol=GOLD)
            insp(dd,cx,350,t,3.4)
            tagc(dd,cx,364,'ÉCRIS TA PLACE',GOLD)
        elif key=='r0':
            trophy(dd,cx,92,1.2)
            for i in range(10):
                box(dd,cx-137+i*28,196,22,70,fill=GOLD,border=DARK,bw=2)
                T(dd,str(i+1),cx-126+i*28,272,10,'press',8,CREAM,align='c')
            lbl(dd,cx,304,'10 % POUR CHAQUE PLACE',GOLD,11)
            tagc(dd,cx,364,'AUCUNE PLACE N’EST MEILLEURE',GOLD)
        elif key=='r1':
            row(dd,112,hl=(0,),hlcol=CORAL)
            arrow_d(dd,cx-137+11,84,18,CORAL)
            frac(dd,cx,190,'1','10',CORAL,34)
            tagc(dd,cx,364,'LE PREMIER : 10 %',CORAL)
        elif key=='r2':
            row(dd,112,dim=(0,),nums=True)
            frac(dd,cx,184,'9','10',CORAL,32)
            lbl(dd,cx,300,'LE LIBRE EST ENCORE DANS LE SAC',CREAM,10)
            tagc(dd,cx,364,'APRÈS LE PREMIER TIRAGE',CORAL)
        elif key=='r3':
            for i in range(9):
                slip(dd,cx-57+(i%3)*42,112+(i//3)*50,30,38,fill=GOLD if i==4 else None,border=CYAN if i==4 else DARK,txt='L' if i==4 else None)
            frac(dd,cx,276,'1','9',CYAN,26)
            tagc(dd,cx,364,'NEUF PAPIERS RESTANTS',CYAN)
        elif key=='r4':
            frac(dd,44,150,'9','10',CORAL,24); T(dd,'x',90,162,26,'press',22,CREAM,align='c')
            frac(dd,134,150,'1','9',CYAN,24); T(dd,'=',182,162,26,'press',22,CREAM,align='c')
            frac(dd,258,150,'1','10',GOLD,24)
            if lt>0.8:
                box(dd,22,158,44,5,fill=RED); box(dd,112,187,44,5,fill=RED)
            if lt>1.4: stamp(dd,cx,262,'NEUF SE SIMPLIFIE',GOLD,13)
            tagc(dd,cx,364,'9 SUR 10 FOIS 1 SUR 9',GOLD)
        elif key=='r5':
            xs=[28+i*43 for i in range(7)]
            frac(dd,xs[0],140,'9','10',CORAL,16); T(dd,'x',xs[1],146,18,'press',14,CREAM,align='c')
            frac(dd,xs[2],140,'8','9',CYAN,16); T(dd,'x',xs[3],146,18,'press',14,CREAM,align='c')
            frac(dd,xs[4],140,'1','8',CORAL,16); T(dd,'=',xs[5],146,18,'press',14,CREAM,align='c')
            frac(dd,xs[6],140,'1','10',GOLD,16)
            lbl(dd,cx,214,'TROISIÈME PLACE',CREAM,10)
            if lt>1.4:
                for x in (xs[0],xs[2],xs[4]): pass
                stamp(dd,cx,276,'TOUT SE SIMPLIFIE',GOLD,13)
            tagc(dd,cx,364,'LE DERNIER AUSSI : 1 SUR 10',GOLD)
        elif key=='r6':
            g=int(t*3)%10
            row(dd,126,hl=(g,),gold=g,hlcol=GOLD)
            T(dd,'?',cx,196,34,'press',28,GOLD,align='c')
            lbl(dd,cx,252,'MÊME CHANCE PARTOUT',CREAM,11)
            insp(dd,cx,350,t,3.0)
            tagc(dd,cx,364,'10 % À CHAQUE PLACE',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#094'
    def fn(lay,dd):
        T(dd,'DERNIER À PIOCHER',SW/2,8,46,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TU AS DÉJÀ PERDU ?',SW/2,54,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        row(dd,140,hl=(9,),hlcol=CORAL)
        arrow_d(dd,SW/2+137-11,112,18,CORAL)
        insp(dd,SW/2,346,t,4.6)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="UN SEUL PAPIER : LIBRE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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

for n,body,nx,pill in ((93,body93,'#094','ENREGISTRE L’ÉNIGME'),(94,body94,'#095','ENVOIE-LA À QUELQU’UN')):
    h=head.replace("B.NUM='#088'","B.NUM='#0%d'"%n)
    t_=re.sub(r"end=make_end2\('#0\d\d','[^']*'\)",f"end=make_end2('{nx}','{pill}')",tail)
    open(f'render_e{n}.py','w').write(h+body+t_)
if __name__=='__main__':
    mk(93,[('s1',3.32),('s2',8.76),('s3',13.6),('s4',18.1),('q',20.42)],
       [('r0',0.0),('r1',3.7),('r2',6.7),('r3',9.54),('r4',14.3),('r5',17.62),('r8',20.18)],['r0','r3'])
    mk(94,[('s1',2.78),('s2',5.5),('s3',7.7),('s4',10.54),('s5',14.52),('q',16.94)],
       [('r0',0.0),('r1',3.88),('r2',5.8),('r3',9.72),('r4',11.2),('r5',14.5),('r6',18.98),('r8',23.64)],['r0','r4'])
