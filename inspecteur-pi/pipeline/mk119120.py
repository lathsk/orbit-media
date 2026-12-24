# génère render/build/mux/music des épisodes 119 (dé : parties paires) et 120 (tablette de chocolat, 47 cassures), base 118
import re
src=open('render_e118.py').read()
hd=src[:src.index("HEADS_={")]
tail=src[src.index('def _glue'):]
def head(n): return hd.replace("B.NUM='#118'","B.NUM='#%d'"%n)

COMMON=r'''
BROWN=rgb('#7B4A2B'); BROWN2=rgb('#A86B3F'); BROWN3=rgb('#4A2A16')
PIPS={1:[(.5,.5)],2:[(.28,.28),(.72,.72)],3:[(.28,.28),(.5,.5),(.72,.72)],4:[(.28,.28),(.72,.28),(.28,.72),(.72,.72)],
 5:[(.28,.28),(.72,.28),(.5,.5),(.28,.72),(.72,.72)],6:[(.3,.24),(.3,.5),(.3,.76),(.7,.24),(.7,.5),(.7,.76)]}
def die(dd,x,y,v,s=44,fill=CREAM,pc=DARK):
    box(dd,x,y,s,s,fill=fill,border=DARK,bw=3,shadow=(3,3,BLACK))
    for px,py in PIPS[v]: disc(dd,x+px*s,y+py*s,max(2.2,s*0.085),pc)
def drow(dd,cx,y,vals,s=40,gap=10,fills=None,show=None):
    n=len(vals); tot=n*s+(n-1)*gap; x0=cx-tot/2
    for i,v in enumerate(vals):
        if show is not None and not show[i]: continue
        die(dd,x0+i*(s+gap),y,v,s,fill=(fills[i] if fills else CREAM))
    return x0,tot
def xmark(dd,x,y,s,col=CORAL,w=5):
    line(dd,(x+4,y+4),(x+s-4,y+s-4),col,w); line(dd,(x+s-4,y+4),(x+4,y+s-4),col,w)
def choc(dd,cx,y,cols,rows,cell,gapx=(),gapy=(),sep=0,col=BROWN):
    w=cols*cell; x0=cx-w/2
    for i in range(rows):
        for j in range(cols):
            ox=sep*sum(1 for g in gapx if j>=g); oy=sep*sum(1 for g in gapy if i>=g)
            box(dd,x0+j*cell+ox,y+i*cell+oy,cell-1,cell-1,fill=col,border=BROWN3,bw=1)
            box(dd,x0+j*cell+ox+3,y+i*cell+oy+3,cell-8,cell-8,fill=BROWN2)
'''

body119=COMMON+r'''
HEADS_={'s1':[('Jusqu’au ',CREAM),('premier 6',GOLD)],
 's2':[('En moyenne : ',CREAM),('6 lancers',CORAL)],
 's3':[('Que des ',CREAM),('lancers pairs',CYAN)],
 'q':[('Combien de ',CREAM),('lancers',GOLD),(NB+'?',CREAM)],
 'r0':[('1,5',GOLD),(' lancer',CREAM),(NB+'!',CREAM)],
 'r1':[('Un seul ',CREAM),('lancer',GOLD)],
 'r2':[('Deux ',CREAM),('lancers',CYAN)],
 'r3':[('Trois ',CREAM),('lancers',CORAL)],
 'r4':[('Trois fois ',CREAM),('moins',GOLD)],
 'r5':[('Les courtes ',CREAM),('dominent',GOLD)],
 'r6':[('En moyenne : ',CREAM),('1,5',GOLD)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
DD=rgb('#3A4260')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            drow(dd,cx,150,[3,5,1,2,6],s=44,gap=10,fills=[CREAM]*4+[GOLD],show=[lt>0.0,lt>0.5,lt>0.9,lt>1.3,lt>1.8])
            if lt>2.0: arrow_d(dd,cx+4*54-0,208,18,GOLD) if False else None
            tagc(dd,cx,364,'ON LANCE JUSQU’AU PREMIER SIX',GOLD)
        elif key=='s2':
            drow(dd,cx,140,[3,5,1,4,2,6],s=36,gap=6,fills=[CREAM]*5+[GOLD],show=[lt>0.0,lt>0.2,lt>0.4,lt>0.6,lt>0.8,lt>1.0])
            if lt>0.5: atile(dd,cx,214,'6 LANCERS',GOLD,24,58)
            if lt>1.0: T(dd,'EN MOYENNE',cx,290,14,'press',11,CREAM,align='c')
            tagc(dd,cx,364,'EN MOYENNE : 6 LANCERS',GOLD)
        elif key=='s3':
            if lt>0.1:
                drow(dd,cx,128,[1,3,5],s=44,gap=14,fills=[DD]*3,pc=None) if False else None
                x0,tot=drow(dd,cx,128,[1,3,5],s=44,gap=14)
                if lt>0.5:
                    for i in range(3): xmark(dd,x0+i*58,128,44,CORAL,5)
                if lt>0.5: T(dd,'IMPAIR : NON',cx,184,14,'press',10,CORAL,align='c')
            if lt>2.6:
                drow(dd,cx,226,[2,4,6],s=44,gap=14,fills=[CYAN,CYAN,GOLD])
                if lt>3.2: T(dd,'PAIR : OUI',cx,282,14,'press',10,GRN,align='c'); check(dd,cx,320,12,5,GRN)
            tagc(dd,cx,364,'SEULEMENT 2, 4 OU 6',CYAN)
        elif key=='q':
            drow(dd,cx,130,[4,2,2,6],s=44,gap=10,fills=[CYAN,CYAN,CYAN,GOLD])
            qm(dd,cx,206,t,CORAL,64)
            if lt>0.3: T(dd,'MOYENNE DE LANCERS ?',cx,310,14,'press',10,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            atile(dd,cx,130,'1,5',GOLD,56,96)
            if lt>0.8: stamp(dd,cx,254,'UN LANCER ET DEMI',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE : 1,5 LANCER',GOLD)
        elif key=='r1':
            if lt>0.2: die(dd,cx-34,140,6,68,fill=GOLD)
            if lt>0.4: T(dd,'1 LANCER',cx,228,14,'press',11,CREAM,align='c')
            if lt>2.2: atile(dd,cx,262,'1/6',GOLD,32,56)
            tagc(dd,cx,364,'UN SEUL LANCER : LE SIX',GOLD)
        elif key=='r2':
            if lt>0.3: drow(dd,cx,128,[2,6],s=40,gap=8,fills=[CYAN,GOLD])
            if lt>1.9: drow(dd,cx,184,[4,6],s=40,gap=8,fills=[CYAN,GOLD])
            if lt>3.0: atile(dd,cx,252,'1/18',GOLD,32,56)
            tagc(dd,cx,364,'DEUX LANCERS : 2 FAÇONS',CYAN)
        elif key=='r3':
            seqs=[[2,2,6],[2,4,6],[4,2,6],[4,4,6]]
            for k,sq in enumerate(seqs):
                if lt>0.2+0.18*k:
                    xx=cx-82 if k%2==0 else cx+82; yy=128+(k//2)*52
                    drow(dd,xx,yy,sq,s=34,gap=6,fills=[CYAN,CYAN,GOLD])
            if lt>1.0: T(dd,'4 FAÇONS',cx,240,14,'press',11,CREAM,align='c')
            if lt>2.4: atile(dd,cx,268,'1/54',GOLD,32,56)
            tagc(dd,cx,364,'TROIS LANCERS : 4 FAÇONS',CORAL)
        elif key=='r4':
            for k,(w,lab,col) in enumerate([(216,'1/6',GOLD),(72,'1/18',CYAN),(24,'1/54',CORAL)]):
                if lt>0.0+0.7*k:
                    yy=140+k*60; box(dd,24,yy,w,36,fill=col,border=DARK,bw=3,shadow=(3,3,BLACK))
                    T(dd,lab,24+w+14,yy+11,16,'press',12,CREAM)
            if lt>0.7: T(dd,'÷3',cx+60,196,16,'press',12,CORAL,align='c') if False else None
            if lt>0.8: atile(dd,cx+78,252,'/ 3',CORAL,22,44) if False else None
            tagc(dd,cx,364,'CHAQUE LANCER : TROIS FOIS MOINS',GOLD)
        elif key=='r5':
            box(dd,36,170,240,56,fill=CYAN,border=DARK,bw=3,shadow=(3,3,BLACK))
            box(dd,36,170,160,56,fill=GOLD,border=DARK,bw=3)
            T(dd,'2/3',116,186,22,'press',16,DARK,align='c'); T(dd,'1/3',236,186,22,'press',16,DARK,align='c')
            if lt>1.2:
                T(dd,'1 LANCER',116,242,14,'press',11,GOLD,align='c'); T(dd,'PLUS',236,242,14,'press',11,CYAN,align='c')
                T(dd,'PLUS',236,242,14,'press',10,CYAN,align='c') if False else None
            tagc(dd,cx,364,'2 PARTIES SUR 3 : UN LANCER',GOLD)
        elif key=='r6':
            atile(dd,cx,136,'1,5',GOLD,48,86)
            if lt>0.6: T(dd,'LANCER EN MOYENNE',cx,244,14,'press',11,CREAM,align='c')
            if lt>1.3: check(dd,cx,300,14,5,GRN)
            tagc(dd,cx,364,'EN MOYENNE : 1,5 LANCER',GOLD)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#119'
    def fn(lay,dd):
        T(dd,'UN DÉ, UN SIX',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMBIEN DE LANCERS',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        drow(dd,SW/2,142,[4,2,2,6],s=50,gap=10,fills=[CYAN,CYAN,CYAN,GOLD])
        qm(dd,SW/2,214,t,CORAL,60)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="SEULEMENT DES LANCERS PAIRS"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

body120=COMMON+r'''
ICE=rgb('#CFF1FF')
def glass(dd,cx,top,w,h,wl,ice=0,dash=False):
    x0=cx-w/2
    box(dd,x0+2,wl,w-4,top+h-wl-1,fill=DCY)
    line(dd,(x0,top),(x0+4,top+h),CREAM,3); line(dd,(x0+w,top),(x0+w-4,top+h),CREAM,3); line(dd,(x0+4,top+h),(x0+w-4,top+h),CREAM,3)
    if ice>6:
        box(dd,cx-ice/2,wl-0.12*ice,ice,ice,fill=ICE,border=CYAN,bw=2)
def lvl(dd,cx,w,wl,col=GOLD):
    dline(dd,(cx-w/2-14,wl),(cx+w/2+14,wl),col,2,dash=5,gap=4)
HEADS_={'s1':[('Va-t-il ',CREAM),('déborder',CORAL),(NB+'?',CREAM)],
 's2':[('Verre ',CREAM),('à ras bord',GOLD)],
 's3':[('Un glaçon ',CREAM),('flotte',CYAN)],
 's4':[('Il fond ',CREAM),('doucement',GOLD)],
 'q':[('Le niveau de ',CREAM),('l’eau',CYAN),(NB+'?',CREAM)],
 'r0':[('Il ne ',CREAM),('bouge pas',GOLD),(NB+'!',CREAM)],
 'r1':[('Il pousse ',CREAM),('son poids',CORAL)],
 'r2':[('30 g',CYAN),(' pour ',CREAM),('30 g',GOLD)],
 'r3':[('Il devient ',CREAM),('30 g d’eau',CYAN)],
 'r4':[('L’eau prend ',CREAM),('sa place',GOLD)],
 'r5':[('Même ',CREAM),('niveau',GOLD)],
 'r6':[('Sur terre : ',CREAM),('ça monte',CORAL)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
GW=112; GT=136; GH=170; WL=GT+22
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            glass(dd,cx,GT,GW,GH,WL,44)
            if lt>0.6: qm(dd,cx+96,WL+40,t,CORAL,40)
            tagc(dd,cx,364,'UN GLAÇON DANS UN VERRE PLEIN',GOLD)
        elif key=='s2':
            glass(dd,cx,GT,GW,GH,WL)
            if lt>0.8: lvl(dd,cx,GW,WL)
            if lt>0.8: T(dd,'NIVEAU',cx+GW/2+20,WL-16,14,'press',9,GOLD)
            tagc(dd,cx,364,'VERRE D’EAU REMPLI À RAS BORD',CYAN)
        elif key=='s3':
            glass(dd,cx,GT,GW,GH,WL,44); lvl(dd,cx,GW,WL)
            if lt>1.0: T(dd,'DÉPASSE',cx+GW/2+20,WL-28,14,'press',9,CORAL)
            tagc(dd,cx,364,'LE GLAÇON FLOTTE',CYAN)
        elif key=='s4':
            k=min(1.0,lt/3.0)
            glass(dd,cx,GT,GW,GH,WL,44*(1-0.45*k)); lvl(dd,cx,GW,WL)
            for i in range(3):
                if lt>0.5+0.4*i: disc(dd,cx-12+i*12,WL-30+((lt*40+i*13)%20),2.5,CYAN)
            tagc(dd,cx,364,'IL FOND TOUT DOUCEMENT',GOLD)
        elif key=='q':
            glass(dd,cx,118,64,86,118+14,26); lvl(dd,cx,64,118+14)
            if lt>1.0: opt(dd,222,'A','IL MONTE',CORAL,12)
            if lt>1.9: opt(dd,266,'B','IL DESCEND',GOLD,12)
            if lt>2.7: opt(dd,310,'C','IL NE BOUGE PAS',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'C',CYAN,48)
            if lt>0.8: stamp(dd,cx,254,'IL NE BOUGE PAS',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE C',CYAN)
        elif key=='r1':
            glass(dd,cx,GT,GW,GH,WL,44); lvl(dd,cx,GW,WL)
            if lt>0.7:
                bx=cx-22; by=WL-0.12*44+ (0.12*44+0.0)  # waterline
                box(dd,bx-3,WL-1,50,0.88*44+5,border=GOLD,bw=3)
            if lt>1.3: T(dd,'EAU',cx,WL+60,14,'press',11,GOLD,align='c')
            tagc(dd,cx,364,'LE GLAÇON POUSSE SON POIDS D’EAU',GOLD)
        elif key=='r2':
            tile(dd,26,150,260,56,'GLAÇON : 30 G',CYAN,14)
            if lt>0.6: arrow_d(dd,cx,214,26,GOLD)
            if lt>1.3: tile(dd,26,250,260,56,'EAU : 30 G',GOLD,14)
            tagc(dd,cx,364,'MÊME POIDS',GOLD)
        elif key=='r3':
            tile(dd,26,150,260,56,'GLACE : 30 G',CYAN,14)
            if lt>0.6: arrow_d(dd,cx,214,26,GOLD)
            if lt>1.3: tile(dd,26,250,260,56,'EAU : 30 G',GOLD,14)
            tagc(dd,cx,364,'EN FONDANT : 30 G D’EAU',CYAN)
        elif key=='r4':
            k=min(1.0,lt/1.6)
            glass(dd,cx,GT,GW,GH,WL,44*(1-k))
            ex=cx-22
            if k>=1.0 or lt>0.3: dline(dd,(ex-3,WL+0.88*44),(ex+47,WL+0.88*44),GOLD,2,dash=4,gap=3); dline(dd,(ex-3,WL),(ex-3,WL+0.88*44),GOLD,2,dash=4,gap=3); dline(dd,(ex+47,WL),(ex+47,WL+0.88*44),GOLD,2,dash=4,gap=3)
            lvl(dd,cx,GW,WL)
            if lt>1.4: T(dd,'ELLE PREND SA PLACE',cx,322,14,'press',10,GOLD,align='c')
            tagc(dd,cx,364,'L’EAU REMPLIT LE TROU',CYAN)
        elif key=='r5':
            glass(dd,cx-62,GT+10,84,130,WL+10,34); lvl(dd,cx-62,84,WL+10)
            glass(dd,cx+62,GT+10,84,130,WL+10,0); lvl(dd,cx+62,84,WL+10)
            T(dd,'AVANT',cx-62,GT+150,14,'press',10,CREAM,align='c'); T(dd,'APRÈS',cx+62,GT+150,14,'press',10,CREAM,align='c')
            if lt>1.0: check(dd,cx,330,12,5,GRN)
            tagc(dd,cx,364,'LE NIVEAU NE CHANGE PAS',GOLD)
        elif key=='r6':
            tile(dd,26,140,260,48,'GLACE QUI FLOTTE',CYAN,12)
            T(dd,'MER : PRESQUE RIEN',cx,200,14,'press',10,CYAN,align='c')
            if lt>2.5:
                tile(dd,26,244,260,48,'GLACE SUR TERRE',CORAL,12)
                T(dd,'MER : ÇA MONTE',cx,304,14,'press',10,CORAL,align='c')
            tagc(dd,cx,364,'BANQUISE : FLOTTE OU PAS',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#120'
    def fn(lay,dd):
        T(dd,'CE GLAÇON FOND',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE VERRE DÉBORDE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        glass(dd,SW/2,128,120,168,150,48); lvl(dd,SW/2,120,150)
        qm(dd,SW/2+102,214,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="ÇA MONTE, ÇA DESCEND, OU PAS ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

def mk(n,body,pill,nxt,hist,ans,order,whoosh,chimes):
    t=re.sub(r"end=make_end2\(.*\)","end=make_end2('#%d',%r)"%(nxt,pill),tail)
    open(f'render_e{n}.py','w').write(head(n)+body+t)
    b=open('build_e118.py').read().replace('e118',f'e{n}').replace('ep118',f'ep{n}')
    b=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%hist,b)
    b=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,b)
    b=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,b)
    b=re.sub(r"for k in \['s2'.*?\]: whoosh","for k in %r: whoosh"%whoosh,b)
    b=b.replace("chime(T['r0']);chime(T['r5']);","".join("chime(T['%s']);"%c for c in chimes))
    if n==120: b=b.replace("add(load('04_fin',L),6.5)","add(load('04_fin',L),7.8)")
    open(f'build_e{n}.py','w').write(b)
    open(f'mux_e{n}.sh','w').write(open('mux_e118.sh').read().replace('e118',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e118.py').read().replace('e118',f'e{n}'))
H119=[('s1',2.26),('s2',4.42),('s3',6.24),('q',11.1)]
A119=[('r0',0.0),('r1',2.92),('r2',6.94),('r3',11.72),('r4',15.6),('r5',18.48),('r6',22.24),('r8',25.18)]
H120=[('s1',1.56),('s2',3.54),('s3',5.94),('s4',8.58),('q',10.3)]
A120=[('r0',0.0),('r1',2.16),('r2',4.66),('r3',7.64),('r4',10.54),('r5',13.24),('r6',15.94),('r8',20.86)]
import sys
if len(sys.argv)<2 or sys.argv[1]=='119':
    mk(119,body119,'ENREGISTRE CETTE ÉNIGME',120,H119,A119,
       ['cover']+[k for k,_ in H119]+['dec','cd']+[k for k,_ in A119]+['e0','e1','e2','e3'],
       [k for k,_ in H119[1:]]+[k for k,_ in A119[1:]],['r0','r4'])
mk(120,body120,'ENVOIE-LA À QUELQU’UN',121,H120,A120,
   ['cover']+[k for k,_ in H120]+['dec','cd']+[k for k,_ in A120]+['e0','e1','e2','e3'],
   [k for k,_ in H120[1:]]+[k for k,_ in A120[1:]],['r0','r5'])
