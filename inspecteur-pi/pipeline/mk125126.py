# génère render/build/mux/music des épisodes 125 (table ronde, symétrie) et 126 (paradoxe du bus), base 124
import re,math
src=open('render_e124.py').read()
hd=src[:src.index("PC=(156,240)")]
tail=src[src.index('def _glue'):]
def head(n): 
    h=hd.replace("B.NUM='#124'","B.NUM='#%d'"%n); assert "B.NUM='#%d'"%n in h; return h
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#125','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s'"%nxt in t
    return t
common=r'''
def pcoin(dd,x,y,r,col,ring=None):
    if ring is not None: disc(dd,x,y,r+6,None,ring,2)
    disc(dd,x,y,r+2,DARK); disc(dd,x,y,r,col); disc(dd,x,y,r*0.62,None,lerpc(col,(255,255,255),0.45),2)
'''
body125=common+r'''
TC=(156,224); TR=88; CR=13
WOOD=rgb('#8A5A34'); WOOD2=rgb('#A86B3F'); WOODD=rgb('#4A2A16')
def table(dd,r=TR,c=TC):
    disc(dd,c[0],c[1],r+6,WOODD); disc(dd,c[0],c[1],r,WOOD2); disc(dd,c[0],c[1],r-8,WOOD)
def mir(p): return (2*TC[0]-p[0],2*TC[1]-p[1])
def pol(a,rr): a=math.radians(a); return (TC[0]+rr*math.cos(a),TC[1]+rr*math.sin(a))
CROWD=[pol(a,rr) for a,rr in ((0,0),(0,44),(60,44),(120,44),(180,44),(240,44),(300,44),(20,72),(80,72),(140,72),(200,72),(260,72),(320,72))]
HEADS_={'s1':[('Une pièce ',CREAM),('chacun',GOLD),(' à son tour',CREAM)] if False else [('Chacun ',CREAM),('son tour',GOLD)],
 's2':[('Ni ',CREAM),('contact',CORAL),(', ni ',CREAM),('débord',CYAN)],
 's3':[('Plus de place : ',CREAM),('perdu',RED)],
 'q':[('Ta ',CREAM),('première',GOLD),(' pièce : où'+NB+'?',CREAM)],
 'r0':[('Au ',CREAM),('centre',GOLD),(NB+'!',CREAM)],
 'r1':[('Pile au ',CREAM),('milieu',GOLD)],
 'r2':[('Juste ',CREAM),('en face',CORAL),(' de lui',CREAM)],
 'r3':[('Pourquoi ça ',CREAM),('marche',GOLD),(NB+'?',CREAM)],
 'r4':[('Il trouve une ',CREAM),('place',CYAN)],
 'r5':[('La ',CREAM),('symétrique',GOLD),(' est libre',CREAM)],
 'r6':[('Tu as ',CREAM),('toujours',GOLD),(' un coup',CREAM)],
 'r7':[('Lui est ',CREAM),('bloqué',RED),(NB+'!',CREAM)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
PAIRS=[pol(35,50),pol(150,62),pol(250,40)]
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            table(dd)
            seq=[(pol(300,52),CYAN),(pol(100,56),CORAL),(pol(190,40),CYAN),(pol(20,66),CORAL),(pol(235,66),CYAN),(pol(140,34),CORAL)]
            for i,(p,c) in enumerate(seq):
                if lt>0.15+0.45*i: pcoin(dd,p[0],p[1],CR,c)
            tagc(dd,cx,364,'À TOUR DE RÔLE, UNE PIÈCE',GOLD)
        elif key=='s2':
            table(dd)
            a=pol(210,50); pcoin(dd,a[0],a[1],CR,CYAN)
            if lt<1.6 or int(lt*3)%2==0:
                b=(a[0]+16,a[1]+12); pcoin(dd,b[0],b[1],CR,CORAL)
                xmark_(dd,b[0]+4,b[1],20,6,RED)
            if lt>0.9:
                e=pol(330,TR); pcoin(dd,e[0],e[1],CR,CORAL); xmark_(dd,e[0],e[1],18,6,RED)
            tagc(dd,cx,364,'NI CONTACT, NI DÉBORD',CORAL)
        elif key=='s3':
            table(dd)
            for i,p in enumerate(CROWD): pcoin(dd,p[0],p[1],CR,CYAN if i%2==0 else CORAL)
            if lt>0.3: stamp(dd,cx,TC[1]+104,'PLUS DE PLACE = PERDU',RED,10)
            if lt>1.9: stamp(dd,cx,TC[1]-20,'TU COMMENCES !',GOLD,11)
            tagc(dd,cx,364,'LE PREMIER BLOQUÉ PERD',RED)
        elif key=='q':
            table(dd,36,(cx,152)); qm(dd,cx,136,t,GOLD,30)
            if lt>1.3: opt(dd,196,'A','AU CENTRE',CORAL,11)
            if lt>1.99: opt(dd,244,'B','SUR LE BORD',GOLD,11)
            if lt>2.85: opt(dd,292,'C','AU HASARD',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD) if False else None
        elif key=='r0':
            table(dd)
            pcoin(dd,TC[0],TC[1],CR,GOLD,ring=GOLD if blink(t) else None)
            if lt>0.5: stamp(dd,cx,TC[1]+104,'AU CENTRE !',GOLD,12)
            tagc(dd,cx,364,'RÉPONSE : AU CENTRE',GOLD)
        elif key=='r1':
            table(dd)
            dline(dd,(TC[0]-TR,TC[1]),(TC[0]+TR,TC[1]),CREAM,2,dash=5,gap=4); dline(dd,(TC[0],TC[1]-TR),(TC[0],TC[1]+TR),CREAM,2,dash=5,gap=4)
            pcoin(dd,TC[0],TC[1],CR,GOLD)
            if lt>0.8: stamp(dd,cx,TC[1]+104,'PILE AU MILIEU',GOLD,11)
            tagc(dd,cx,364,'PREMIÈRE PIÈCE : LE CENTRE',GOLD)
        elif key=='r2':
            table(dd); pcoin(dd,TC[0],TC[1],CR,GOLD)
            tms=[(0.4,1.4),(2.7,3.7),(4.8,5.8)]
            for (ta,tb),p in zip(tms,PAIRS):
                if lt>ta: pcoin(dd,p[0],p[1],CR,CYAN)
                if lt>tb:
                    q_=mir(p); pcoin(dd,q_[0],q_[1],CR,CORAL)
                    dline(dd,p,q_,CREAM,1.5,dash=3,gap=4)
            tagc(dd,cx,364,'SA PIÈCE, LA TIENNE EN FACE',CORAL)
        elif key in ('r3','r4','r5'):
            table(dd); pcoin(dd,TC[0],TC[1],CR,GOLD)
            p=PAIRS[0]; q_=mir(p)
            if key!='r3' or lt>0.2: pcoin(dd,p[0],p[1],CR,CYAN)
            if key=='r3':
                qm(dd,q_[0],q_[1]-14,t,GOLD,24)
            else:
                dd.ellipse([(q_[0]-CR-3)*S,(q_[1]-CR-3)*S,(q_[0]+CR+3)*S,(q_[1]+CR+3)*S],outline=(GRN if key=='r5' else GOLD),width=3*S)
                dline(dd,p,q_,CREAM,1.5,dash=3,gap=4)
                if key=='r4':
                    T(dd,'PLACE TROUVÉE',p[0]+CR+6,p[1]-30,14,'silk7',10,CYAN,sp=1) if False else None
                    stamp(dd,cx,TC[1]+104,'ET SA JUMELLE ?',GOLD,11)
                else:
                    check(dd,q_[0],q_[1],10,4,GRN)
                    stamp(dd,cx,TC[1]+104,'ELLE EST LIBRE !',GRN,11)
            tagc(dd,cx,364,{'r3':'LA SYMÉTRIE FAIT TOUT','r4':'IL PLACE UNE PIÈCE','r5':'SA JUMELLE EST LIBRE'}[key],{'r3':GOLD,'r4':CYAN,'r5':GRN}[key])
        elif key=='r6':
            table(dd); pcoin(dd,TC[0],TC[1],CR,GOLD)
            for p in PAIRS:
                pcoin(dd,p[0],p[1],CR,CYAN); q_=mir(p); pcoin(dd,q_[0],q_[1],CR,CORAL)
            if lt>0.6: stamp(dd,cx,TC[1]+104,'TOUJOURS UN COUP',GOLD,11)
            tagc(dd,cx,364,'TU AS TOUJOURS UNE RÉPONSE',CORAL)
        elif key=='r7':
            table(dd)
            for i,p in enumerate(CROWD): pcoin(dd,p[0],p[1],CR,CYAN if i%2==1 else CORAL) if i>0 else pcoin(dd,p[0],p[1],CR,GOLD)
            if lt>0.4: stamp(dd,cx,TC[1]+104,'L’ADVERSAIRE PERD',RED,10)
            tagc(dd,cx,364,'C’EST LUI QUI EST BLOQUÉ',RED)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#125'
    def fn(lay,dd):
        T(dd,'TABLE RONDE, PIÈCES :',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TU GAGNES TOUJOURS',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        c=(SW/2,226); table(dd,82,c)
        for a,rr,col in ((300,50,CYAN),(110,48,CORAL),(200,30,CYAN)):
            p=(c[0]+rr*math.cos(math.radians(a)),c[1]+rr*math.sin(math.radians(a))); pcoin(dd,p[0],p[1],CR,col)
        pcoin(dd,c[0],c[1],CR,GOLD)
        qm(dd,SW/2+98,150,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="COMMENT GAGNER À COUP SÛR ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body126=common+r'''
X0=38; PXM=10.4; AY=250
def bx(m): return X0+m*PXM
BUSM=[0,2,20,22]
def bus(dd,x,y,k=1.0,col=None,t=0.0):
    col=col or GOLD
    box(dd,x-13*k,y-16*k,26*k,16*k,fill=col,border=DARK,bw=2)
    for i in range(3): box(dd,x-10*k+i*7.5*k,y-13*k,6*k,6*k,fill=rgb('#BFEFFF'),border=DARK,bw=1)
    disc(dd,x-7*k,y,3.2*k,DARK); disc(dd,x+7*k,y,3.2*k,DARK)
def axis(dd,upto=5,hl=None):
    line(dd,(X0-8,AY),(bx(24.5),AY),CREAM,3)
    for i,m in enumerate(BUSM):
        if i<upto:
            line(dd,(bx(m),AY-4),(bx(m),AY+8),CREAM,2); bus(dd,bx(m),AY-6,0.8)
def brace(dd,m1,m2,y,txt,col):
    line(dd,(bx(m1),y),(bx(m2),y),col,3); line(dd,(bx(m1),y-5),(bx(m1),y+5),col,3); line(dd,(bx(m2),y-5),(bx(m2),y+5),col,3)
    T(dd,txt,(bx(m1)+bx(m2))/2,y-24,16,'press',12,col,align='c',shadow=(3,3,BLACK))
HEADS_={'s1':[('Il passe ',CREAM),('en alternance',GOLD)],
 's2':[('D’abord ',CREAM),('2 minutes',CORAL),(' après',CREAM)],
 's3':[('Puis ',CREAM),('18 minutes',CYAN),(' après',CREAM)],
 's4':[('Puis ',CREAM),('2',CORAL),(', puis ',CREAM),('18',CYAN),(', en boucle',CREAM)],
 's5':[('Moyenne : ',CREAM),('10 minutes',GOLD)],
 's6':[('Tu arrives ',CREAM),('au hasard',GOLD)],
 'q':[('Ton attente ',CREAM),('moyenne',GOLD),(NB+'?',CREAM)],
 'r0':[('Environ ',CREAM),('8 minutes',GOLD),(NB+'!',CREAM)],
 'r1':[('Un cycle de ',CREAM),('20 minutes',GOLD)],
 'r2':[('18',CYAN),(' dans le ',CREAM),('grand écart',CYAN)],
 'r3':[('9 chances',GOLD),(' sur ',CREAM),('10',GOLD)],
 'r4':[('Attente moyenne : ',CREAM),('9 min',CYAN)],
 'r5':[('Petit écart : ',CREAM),('1 min',CORAL)],
 'r6':[('Au total : ',CREAM),('8,2 min',GOLD)],
 'r7':[('Irrégulier : ',CREAM),('plus d’attente',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
RND=[0.12,0.53,0.31,0.86,0.47,0.7,0.95,0.2]
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            axis(dd,min(4,int(lt/0.45)+1))
            if lt>1.0: T(dd,'TEMPS',bx(24.5),AY+16,14,'silk7',10,GREY,align='r',sp=1)
            tagc(dd,cx,364,'UN BUS EN ALTERNANCE',GOLD)
        elif key=='s2':
            axis(dd,4); brace(dd,0,2,200,'2 MIN',CORAL)
            tagc(dd,cx,364,'PETIT ÉCART : 2 MINUTES',CORAL)
        elif key=='s3':
            axis(dd,4); brace(dd,0,2,200,'2',CORAL); brace(dd,2,20,200,'18 MIN',CYAN)
            tagc(dd,cx,364,'GRAND ÉCART : 18 MINUTES',CYAN)
        elif key=='s4':
            axis(dd,4); brace(dd,0,2,200,'2',CORAL); brace(dd,2,20,200,'18',CYAN); brace(dd,20,22,200,'2',CORAL); T(dd,'...',bx(23.6),188,16,'press',14,CREAM,align='c')
            if lt>0.5: T(dd,'EN BOUCLE...',cx,296,16,'press',13,GOLD,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'2 PUIS 18, EN BOUCLE',GOLD)
        elif key=='s5':
            tile(dd,cx-120,150,64,56,'2',CORAL,24); T(dd,'+',cx-44,166,22,'press',16,CREAM,align='c'); tile(dd,cx-30,150,76,56,'18',CYAN,24)
            if lt>0.5: T(dd,': 2',cx+72,166,22,'press',16,CREAM,align='c')
            if lt>1.0: arrow_d(dd,cx,214,30,CREAM)
            if lt>1.3: tile(dd,cx-95,256,190,60,'10 MIN',GOLD,22)
            tagc(dd,cx,364,'MOYENNE : 10 MINUTES',GOLD)
        elif key=='s6':
            axis(dd,4)
            m=RND[int(lt*3)%len(RND)]*21+0.5
            T(dd,'TOI',bx(m),150,22,'press',16,GOLD,align='c',shadow=(3,3,BLACK)); arrow_d(dd,bx(m),176,34,GOLD)
            tagc(dd,cx,364,'TU ARRIVES AU HASARD',GOLD)
        elif key=='q':
            bus(dd,cx-30,168,1.8); qm(dd,cx+50,128,t,GOLD,34)
            if lt>1.96: opt(dd,196,'A','CINQ MINUTES',CORAL,10)
            if lt>2.78: opt(dd,244,'B','HUIT MINUTES',GOLD,10)
            if lt>3.6: opt(dd,292,'C','DIX MINUTES',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            bus(dd,cx,190,2.2)
            if lt>0.4: tile(dd,cx-95,214,190,60,'8,2 MIN',GOLD,22)
            if lt>1.1: stamp(dd,cx,306,'PAS 5 MINUTES !',RED,11)
            tagc(dd,cx,364,'RÉPONSE : ENVIRON 8 MIN',GOLD)
        elif key in ('r1','r2'):
            W=252; x0=cx-W/2; u=W/20
            T(dd,'UN CYCLE : 20 MIN',cx,150,18,'press',13,CREAM,align='c')
            box(dd,x0,200,2*u,46,fill=DCO,border=CORAL,bw=3); box(dd,x0+2*u,200,18*u,46,fill=(DGD if key=='r2' else DCY),border=(GOLD if key=='r2' else CYAN),bw=3)
            T(dd,'2',x0+u,214,16,'press',12,CORAL,align='c'); T(dd,'18',x0+11*u,214,18,'press',16,(GOLD if key=='r2' else CYAN),align='c')
            if key=='r2' and lt>0.5: stamp(dd,cx,290,'18 SUR 20 !',GOLD,13)
            tagc(dd,cx,364,'18 MINUTES SUR 20' if key=='r2' else 'UN CYCLE DE 20 MINUTES',GOLD if key=='r2' else CREAM)
        elif key=='r3':
            for i in range(10):
                x=cx-5*30+i*30+2
                box(dd,x,176,26,48,fill=(DCO if i==9 else DCY),border=(CORAL if i==9 else CYAN),bw=3)
            if lt>0.5: tile(dd,cx-85,252,170,56,'9 / 10',GOLD,22)
            tagc(dd,cx,364,'9 CHANCES SUR 10',GOLD)
        elif key=='r4':
            W=252; x0=cx-W/2
            box(dd,x0,196,W,46,fill=DCY,border=CYAN,bw=3)
            T(dd,'ÉCART DE 18 MIN',cx,160,18,'press',12,CYAN,align='c')
            if lt>0.4: arrow_d(dd,cx,150+0,0,CREAM) if False else None
            if lt>0.6: line(dd,(cx,190),(cx,250),GOLD,3); T(dd,'MILIEU',cx,258,16,'press',11,GOLD,align='c')
            if lt>1.3: tile(dd,cx-76,286,152,48,'9 MIN',GOLD,22)
            tagc(dd,cx,364,'EN MOYENNE : LA MOITIÉ = 9 MIN',CYAN)
        elif key=='r5':
            W=252; x0=cx-W/2
            box(dd,x0+100,196,52,46,fill=DCO,border=CORAL,bw=3)
            T(dd,'ÉCART DE 2 MIN',cx,160,18,'press',12,CORAL,align='c')
            if lt>0.5: line(dd,(cx,190),(cx,250),GOLD,3)
            if lt>1.0: tile(dd,cx-60,276,120,48,'1 MIN',GOLD,22)
            tagc(dd,cx,364,'ÉCART DE 2 MIN : 1 MIN',CORAL)
        elif key=='r6':
            T(dd,'0,9 x 9 = 8,1',cx,150,20,'press',16,CYAN,align='c')
            if lt>1.2: T(dd,'0,1 x 1 = 0,1',cx,196,20,'press',16,CORAL,align='c')
            if lt>2.8: line(dd,(cx-110,238),(cx+110,238),CREAM,3); tile(dd,cx-95,252,190,60,'8,2 MIN',GOLD,22)
            tagc(dd,cx,364,'TOTAL : 8,2 MINUTES',GOLD)
        elif key=='r7':
            T(dd,'BUS RÉGULIERS',cx,138,18,'press',12,CREAM,align='c')
            box(dd,28,160,int(256*5/10),32,fill=DCY,border=CYAN,bw=3); T(dd,'5 MIN',28+256*5/20,168,18,'press',13,CYAN,align='c')
            if lt>0.8:
                T(dd,'BUS IRRÉGULIERS',cx,222,18,'press',12,CREAM,align='c')
                box(dd,28,244,int(256*8.2/10),32,fill=DGD,border=GOLD,bw=3); T(dd,'8,2 MIN',28+256*8.2/20,252,18,'press',13,GOLD,align='c')
            tagc(dd,cx,364,'PLUS IRRÉGULIER, PLUS TU ATTENDS',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#126'
    def fn(lay,dd):
        T(dd,'BUS TOUTES LES 10 MIN',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TU ATTENDS COMBIEN ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        bus(dd,SW/2-40,250,3.0,GOLD)
        qm(dd,SW/2+76,150,t,CORAL,48)
        tile(dd,SW/2-120,288,100,44,'2 MIN',CORAL,16); tile(dd,SW/2+20,288,100,44,'18 MIN',CYAN,16)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="2 MIN PUIS 18 MIN, EN BOUCLE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e125.py','w').write(head(125)+body125+tl(125,'#126','ENVOIE-LA À QUELQU’UN').replace("ENVOIE-LA À QUELQU’UN","ENREGISTRE CETTE ÉNIGME") if False else head(125)+body125+tl(125,'#126','ENREGISTRE CETTE ÉNIGME'))
open('render_e126.py','w').write(head(126)+body126+tl(126,'#127','ENVOIE-LA À QUELQU’UN'))

b=open('build_e124.py').read()
def mkbuild(n,story,ans,order,whs,chimes,thump):
    s=b.replace('124',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    s=s.replace("chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);","chime(T['r0']);chime(T['%s']);thump(T['r0']+0.25);"%chimes)
    assert chimes in s
    return s
st125=[('s1',2.74),('s2',5.3),('s3',7.82),('q',11.28)]
an125=[('r0',0.0),('r1',2.36),('r2',4.64),('r3',10.9),('r4',11.96),('r5',13.86),('r6',16.2),('r7',17.84),('r8',19.88)]
st126=[('s1',3.08),('s2',4.6),('s3',6.02),('s4',7.5),('s5',9.82),('s6',11.64),('q',13.94)]
an126=[('r0',0.0),('r1',2.58),('r2',4.4),('r3',6.3),('r4',10.28),('r5',12.2),('r6',14.46),('r7',20.48),('r8',23.12)]
def order(st,an): return ['cover']+[k for k,_ in st]+['dec','cd']+[k for k,_ in an]+['e0','e1','e2','e3']
def wh(st,an): return [k for k,_ in st[1:]]+[k for k,_ in an[1:]]
open('build_e125.py','w').write(mkbuild(125,st125,an125,order(st125,an125),wh(st125,an125),'r7',0))
open('build_e126.py','w').write(mkbuild(126,st126,an126,order(st126,an126),wh(st126,an126),'r6',0))
for n in (125,126):
    open(f'mux_e{n}.sh','w').write(open('mux_e124.sh').read().replace('124',str(n)))
    open(f'music_e{n}.py','w').write(open('music_e124.py').read().replace('124',str(n)))
print('ok')
