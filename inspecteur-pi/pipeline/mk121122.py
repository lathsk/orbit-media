# génère render/build/mux/music des épisodes 121 (gâteau troué) et 122 (52 cartes), base 120
import re,math
src=open('render_e120.py').read()
hd=src[:src.index("HEADS_={")]
tail=src[src.index('def _glue'):]
def head(n): return hd.replace("B.NUM='#120'","B.NUM='#%d'"%n)
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#121','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s'"%nxt in t
    return t
COMMON=r'''
HOLEC=rgb('#0A0E1C')
def outline(dd,x,y,w,h,col,bw=2):
    box(dd,x,y,w,bw,fill=col); box(dd,x,y+h-bw,w,bw,fill=col); box(dd,x,y,bw,h,fill=col); box(dd,x+w-bw,y,bw,h,fill=col)
def rc(r): return (r[0]+r[2]/2, r[1]+r[3]/2)
def rect_poly(r): x,y,w,h=r; return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def line_ends(P,Q,r):
    dx,dy=Q[0]-P[0],Q[1]-P[1]; x,y,w,h=r; t0,t1=-1e9,1e9
    for p,d,lo,hi in ((P[0],dx,x,x+w),(P[1],dy,y,y+h)):
        if abs(d)<1e-9:
            if p<lo or p>hi: return None
        else:
            a,b=(lo-p)/d,(hi-p)/d
            if a>b: a,b=b,a
            t0=max(t0,a); t1=min(t1,b)
    return (P[0]+dx*t0,P[1]+dy*t0),(P[0]+dx*t1,P[1]+dy*t1)
def halfpoly(P,Q,side,big=700):
    dx,dy=Q[0]-P[0],Q[1]-P[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy*side,ux*side
    A=(P[0]-ux*big,P[1]-uy*big); Bq=(P[0]+ux*big,P[1]+uy*big)
    return [A,Bq,(Bq[0]+nx*big,Bq[1]+ny*big),(A[0]+nx*big,A[1]+ny*big)]
CK=(46,156,220,120); HL=(178,166,60,32)
def cake(dd,r=CK,hole=HL,hole_on=True,split=None,hlcake=False,hlhole=False,t=0.0):
    x,y,w,h=r
    box(dd,x,y,w,h,fill=BROWN,border=BROWN3,bw=3,shadow=(4,4,BLACK))
    box(dd,x+5,y+5,w-10,h-10,fill=CREAM)
    for cx_,cy_ in ((x+22,y+h-20),(x+w/2-14,y+h-20),(x+w/2+30,y+h-20),(x+22,y+h/2+4),(x+w-24,y+h-20)):
        if not (hole_on and hole and hole[0]-8<cx_<hole[0]+hole[2]+8 and hole[1]-8<cy_<hole[1]+hole[3]+8): disc(dd,cx_,cy_,4.5,CORAL)
    if split:
        P,Q,c1,c2=split
        fillp(dd,clip(rect_poly(r),halfpoly(P,Q,1)),c1); fillp(dd,clip(rect_poly(r),halfpoly(P,Q,-1)),c2)
        outline(dd,x,y,w,h,BROWN3,3)
    if hole_on and hole:
        box(dd,hole[0],hole[1],hole[2],hole[3],fill=HOLEC,border=(GOLD if hlhole else CORAL),bw=2)
def cline(dd,P,Q,r,col=GOLD,w=3,prog=1.0,ext=14):
    e=line_ends(P,Q,r)
    if not e: return
    (a,b)=e; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    a=(a[0]-ux*ext,a[1]-uy*ext); b2=(b[0]+ux*ext,b[1]+uy*ext)
    tgt=(a[0]+(b2[0]-a[0])*prog,a[1]+(b2[1]-a[1])*prog)
    line(dd,a,tgt,col,w)
def knife(dd,cx,y):
    poly(dd,[(cx-62,y+8),(cx+8,y),(cx+14,y+14),(cx-62,y+14)],rgb('#D8DEEB'),DARK)
    box(dd,cx+14,y+2,46,14,fill=BROWN2,border=BROWN3,bw=2)
'''
body121=COMMON+r'''
HEADS_={'s1':[('Un seul ',CREAM),('coup',CORAL),(NB+'!',CREAM)],
 's2':[('Un gâteau ',CREAM),('rectangulaire',GOLD)],
 's3':[('Un morceau ',CREAM),('a disparu',CORAL)],
 's4':[('Un seul ',CREAM),('coup droit',CYAN)],
 'q':[('Où passe le ',CREAM),('couteau',GOLD),(NB+'?',CREAM)],
 'r0':[('Par les ',CREAM),('deux centres',GOLD),(NB+'!',CREAM)],
 'r1':[('Le centre ',CREAM),('coupe en deux',CYAN)],
 'r2':[('Gâteau et ',CREAM),('morceau',GOLD)],
 'r3':[('Une droite, ',CREAM),('deux centres',CORAL)],
 'r4':[('Moitié ',CREAM),('moins',GOLD),(' moitié',CREAM)],
 'r5':[('Deux parts ',CREAM),('égales',GOLD)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
CC=rc(CK); HC=rc(HL)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            cake(dd)
            if lt>0.5: qm(dd,cx,300,t,GOLD,36)
            tagc(dd,cx,364,'UN SEUL COUP, DEUX PARTS ÉGALES',GOLD)
        elif key=='s2':
            cake(dd,hole_on=False)
            tagc(dd,cx,364,'UN GÂTEAU RECTANGULAIRE',CYAN)
        elif key=='s3':
            cake(dd,hole_on=lt>0.9)
            if lt<0.9: box(dd,HL[0],HL[1]-int(lt*20),HL[2],HL[3],fill=CREAM,border=GOLD,bw=2)
            if lt>0.9 and blink(t): pass
            if lt>1.2: T(dd,'UN MORCEAU',cx,294,16,'silk7',13,GOLD,align='c',sp=1)
            tagc(dd,cx,364,'UN MORCEAU A DISPARU',CORAL)
        elif key=='s4':
            cake(dd)
            knife(dd,cx-20,310)
            tagc(dd,cx,364,'UN SEUL COUP DROIT',CYAN)
        elif key=='q':
            cake(dd)
            ang=lt*1.9; P=(CC[0]+42*math.sin(lt*2.3),CC[1]+26*math.cos(lt*1.7)); Q=(P[0]+math.cos(ang),P[1]+math.sin(ang))
            cline(dd,P,Q,CK,GOLD,2,ext=10)
            qm(dd,cx,300,t,CORAL,36)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            cake(dd,hlhole=lt>0.9)
            if lt>0.3: disc(dd,CC[0],CC[1],6,CYAN,DARK,2)
            if lt>0.9: disc(dd,HC[0],HC[1],6,GOLD,DARK,2)
            if lt>1.4: cline(dd,CC,HC,CK,GOLD,3,prog=min(1,(lt-1.4)/0.6))
            tagc(dd,cx,364,'LA DROITE PAR LES DEUX CENTRES',GOLD)
        elif key=='r1':
            R_=(66,150,180,110); c=rc(R_)
            angs=[0.35,1.2,2.1]; k=min(2,int(lt/1.35)); a=angs[k]
            P=c; Q=(c[0]+math.cos(a),c[1]+math.sin(a))
            box(dd,R_[0],R_[1],R_[2],R_[3],fill=BROWN,border=BROWN3,bw=3,shadow=(4,4,BLACK))
            fillp(dd,clip(rect_poly(R_),halfpoly(P,Q,1)),CYAN); fillp(dd,clip(rect_poly(R_),halfpoly(P,Q,-1)),GOLD)
            outline(dd,R_[0],R_[1],R_[2],R_[3],BROWN3,3)
            cline(dd,P,Q,R_,CREAM,2,ext=10)
            disc(dd,c[0],c[1],6,CORAL,DARK,2)
            if lt>0.3: T(dd,'MOITIÉ',cx,290,16,'silk7',13,CYAN,align='c',sp=1)
            tagc(dd,cx,364,'CENTRE : DEUX MOITIÉS ÉGALES',GOLD)
        elif key=='r2':
            cake(dd,hlcake=lt>0.8,hlhole=lt>2.3)
            if lt>0.8:
                outline(dd,CK[0]-4,CK[1]-4,CK[2]+8,CK[3]+8,CYAN,2); disc(dd,CC[0],CC[1],6,CYAN,DARK,2); T(dd,'GÂTEAU',cx,126,16,'silk7',13,CYAN,align='c',sp=1)
            if lt>2.3:
                disc(dd,HC[0],HC[1],6,GOLD,DARK,2); T(dd,'TROU',cx,298,16,'silk7',13,GOLD,align='c',sp=1)
            tagc(dd,cx,364,'GÂTEAU ENTIER, MORCEAU MANGÉ',CYAN)
        elif key=='r3':
            cake(dd,hlhole=True)
            disc(dd,CC[0],CC[1],6,CYAN,DARK,2); disc(dd,HC[0],HC[1],6,GOLD,DARK,2)
            cline(dd,CC,HC,CK,GOLD,3,prog=min(1,lt/1.6))
            tagc(dd,cx,364,'TRACE LA DROITE : DEUX CENTRES',GOLD)
        elif key=='r4':
            cake(dd,split=(CC,HC,CYAN,GOLD) if lt>0.4 else None)
            disc(dd,CC[0],CC[1],5,CORAL,DARK,2); disc(dd,HC[0],HC[1],5,CORAL,DARK,2)
            cline(dd,CC,HC,CK,CREAM,2,ext=10)
            if lt>1.5: T(dd,'MOITIÉ DU GÂTEAU',cx,292,16,'silk7',12,CREAM,align='c',sp=1)
            if lt>3.2: T(dd,'MOINS MOITIÉ DU TROU',cx,316,16,'silk7',12,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'DE CHAQUE CÔTÉ : MÊME RESTE',GOLD)
        elif key=='r5':
            cake(dd,split=(CC,HC,CYAN,GOLD))
            disc(dd,CC[0],CC[1],5,CORAL,DARK,2); disc(dd,HC[0],HC[1],5,CORAL,DARK,2)
            cline(dd,CC,HC,CK,CREAM,2,ext=10)
            if lt>0.5: stamp(dd,cx,306,'DEUX PARTS IDENTIQUES',GOLD,10)
            if lt>1.0: check(dd,cx,336,12,5,GRN)
            tagc(dd,cx,364,'DEUX PARTS IDENTIQUES',GOLD)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#121'
    def fn(lay,dd):
        T(dd,'GÂTEAU TROUÉ',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UN SEUL COUP !',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cake(dd,r=(46,126,220,130),hole=(178,138,60,34))
        qm(dd,SW/2,276,t,CORAL,48)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="DEUX PARTS ÉGALES ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body122=COMMON+r'''
SUITS=('h','d','c','s')
def suit(dd,x,y,s,r_=4.0):
    if s=='h':
        disc(dd,x-r_*0.55,y-r_*0.3,r_*0.65,RED); disc(dd,x+r_*0.55,y-r_*0.3,r_*0.65,RED); poly(dd,[(x-r_*1.15,y),(x+r_*1.15,y),(x,y+r_*1.5)],RED)
    elif s=='d': poly(dd,[(x,y-r_*1.3),(x+r_,y),(x,y+r_*1.3),(x-r_,y)],RED)
    elif s=='c':
        disc(dd,x,y-r_*0.7,r_*0.6,DARK); disc(dd,x-r_*0.7,y+r_*0.2,r_*0.6,DARK); disc(dd,x+r_*0.7,y+r_*0.2,r_*0.6,DARK); box(dd,x-1,y,2,r_*1.4,fill=DARK)
    else:
        poly(dd,[(x,y-r_*1.3),(x+r_*1.1,y+r_*0.3),(x-r_*1.1,y+r_*0.3)],DARK); disc(dd,x-r_*0.55,y+r_*0.3,r_*0.6,DARK); disc(dd,x+r_*0.55,y+r_*0.3,r_*0.6,DARK); box(dd,x-1,y+r_*0.3,2,r_*1.2,fill=DARK)
def card(dd,x,y,rank=None,s='h',w=32,h=46,back=False):
    if back:
        box(dd,x,y,w,h,fill=CORAL,border=DARK,bw=2,shadow=(2,2,BLACK)); box(dd,x+4,y+4,w-8,h-8,fill=None,border=CREAM,bw=2); return
    box(dd,x,y,w,h,fill=CREAM,border=DARK,bw=2,shadow=(2,2,BLACK))
    col=RED if s in 'hd' else DARK
    T(dd,rank,x+w/2,y+5,14,'press',10 if len(rank)>1 else 12,col,align='c'); suit(dd,x+w/2,y+h-15,s,w*0.13)
def crow(dd,cx,y,cards,gap=36,w=32,h=46,show=None):
    n=len(cards); x0=cx-((n-1)*gap+w)/2
    for i,(r_,s_) in enumerate(cards):
        if show is not None and not show[i]: continue
        card(dd,x0+i*gap,y,r_,s_,w,h)
HEADS_={'s1':[('52 ',CORAL),('cartes',CREAM)],
 's2':[('Tu les ',CREAM),('mélanges',GOLD)],
 's3':[('Combien ',CREAM),('d’ordres',CYAN),(NB+'?',CREAM)],
 'q':[('Plus que les ',CREAM),('atomes',CYAN),(NB+'?',CREAM)],
 'r0':[('Plus que les ',CREAM),('atomes',GOLD),(NB+'!',CREAM)],
 'r1':[('Première ',CREAM),('carte',GOLD)],
 'r2':[('Deuxième ',CREAM),('carte',CYAN)],
 'r3':[('Puis ',CREAM),('50',CORAL),(' et la ',CREAM),('suite',GOLD)],
 'r4':[('On ',CREAM),('multiplie',GOLD),(' tout',CREAM)],
 'r5':[('Un nombre à ',CREAM),('68 chiffres',CORAL)],
 'r6':[('Atomes de la ',CREAM),('Terre',CYAN)],
 'r7':[('Jamais deux ',CREAM),('pareils',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
F52='80658175170943878571660636856403766975289505440883277824000000000000'
ROWS=[[('A','s'),('K','h'),('Q','d'),('J','c'),('10','h')],[('K','h'),('A','s'),('10','h'),('Q','d'),('J','c')],[('Q','d'),('10','h'),('A','s'),('K','h'),('J','c')]]
def tile2(dd,x,y,w,h,txt,col,fs):
    tile(dd,x,y,w,h,txt,col,fs)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            for i in range(9): card(dd,cx-120+i*26,160,back=True,w=36,h=54)
            if lt>0.5: atile(dd,cx,244,'52 CARTES',GOLD,22,56)
            tagc(dd,cx,364,'UN JEU DE 52 CARTES',GOLD)
        elif key=='s2':
            rnd=random.Random(int(lt*6)+7); allc=[('A','s'),('K','h'),('Q','d'),('J','c'),('10','h'),('7','s'),('4','d'),('9','c')]
            for i,(r_,s_) in enumerate(allc):
                card(dd,34+(i%4)*68+rnd.randint(-8,8),130+(i//4)*100+rnd.randint(-10,10),r_,s_,38,54)
            tagc(dd,cx,364,'TU LES MÉLANGES',CYAN)
        elif key=='s3':
            for k in range(3):
                if lt>0.1+0.7*k: crow(dd,cx,128+k*70,ROWS[k],gap=40,w=34,h=50)
            if lt>2.0: qm(dd,cx,330,t,CORAL,30)
            tagc(dd,cx,364,'COMBIEN D’ORDRES POSSIBLES ?',GOLD)
        elif key=='q':
            for i in range(3): card(dd,cx-62+i*44,122,back=True,w=36,h=54)
            qm(dd,cx+90,140,t,CORAL,32)
            if lt>0.1: opt(dd,206,'A','QUELQUES MILLIERS',CORAL,10)
            if lt>0.85: opt(dd,254,'B','DES MILLIARDS',GOLD,11)
            if lt>1.8: opt(dd,302,'C','PLUS QUE D’ATOMES',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'C',CYAN,48)
            if lt>0.8: stamp(dd,cx,254,'PLUS QUE D’ATOMES',CYAN,10)
            tagc(dd,cx,364,'RÉPONSE C',CYAN)
        elif key=='r1':
            for i in range(10): card(dd,26+i*26,140,back=True,w=36,h=54)
            if lt>0.5: arrow_d(dd,cx,204,26,GOLD)
            if lt>1.1: atile(dd,cx,244,'52 CHOIX',GOLD,22,56)
            tagc(dd,cx,364,'PREMIÈRE CARTE : 52 CHOIX',GOLD)
        elif key=='r2':
            tile(dd,cx-98,170,80,70,'52',CYAN,26)
            if lt>0.5: T(dd,'×',cx,192,26,'press',22,CREAM,align='c')
            if lt>0.7: tile(dd,cx+18,170,80,70,'51',GOLD,26)
            if lt>1.4: T(dd,'UNE CARTE EST DÉJÀ PARTIE',cx,268,16,'silk7',12,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'DEUXIÈME CARTE : 51 CHOIX',GOLD)
        elif key=='r3':
            tile(dd,26,170,56,60,'52',CYAN,20)
            T(dd,'×',92,190,22,'press',16,CREAM,align='c')
            tile(dd,102,170,56,60,'51',GOLD,20)
            T(dd,'×',168,190,22,'press',16,CREAM,align='c')
            if lt>0.1: tile(dd,178,170,56,60,'50',CORAL,20)
            if lt>0.8: T(dd,'...',262,196,22,'press',16,CREAM,align='c')
            if lt>1.2: T(dd,'ET AINSI DE SUITE',cx,260,16,'silk7',12,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'52 × 51 × 50 × ... × 1',GOLD)
        elif key=='r4':
            T(dd,'52 × 51 × 50',cx,150,26,'press',18,CORAL,align='c',shadow=(3,3,BLACK))
            T(dd,'× ... × 2 × 1',cx,190,26,'press',18,CYAN,align='c',shadow=(3,3,BLACK))
            if lt>1.0: qm(dd,cx,236,t,GOLD,40)
            tagc(dd,cx,364,'ON MULTIPLIE TOUT',GOLD)
        elif key=='r5':
            n=min(68,int(lt*36)); 
            for i in range(n):
                rr,cc=divmod(i,17); T(dd,F52[i],26+cc*16.5,140+rr*30,16,'press',13,(GOLD if (i//17)%2==0 else CORAL))
            if n>=68: atile(dd,cx,290,'68 CHIFFRES',GOLD,18,46)
            tagc(dd,cx,364,'UN NOMBRE À 68 CHIFFRES',GOLD)
        elif key=='r6':
            T(dd,'52 CARTES',24,126,16,'silk7',12,GOLD,sp=1)
            box(dd,24,148,68*3.5,34,fill=GOLD,border=DARK,bw=2,shadow=(3,3,BLACK)); T(dd,'68 CHIFFRES',30,159,14,'press',11,DARK)
            if lt>1.2:
                T(dd,'ATOMES DE LA TERRE',24,212,16,'silk7',12,CYAN,sp=1)
                box(dd,24,234,51*3.5,34,fill=CYAN,border=DARK,bw=2,shadow=(3,3,BLACK)); T(dd,'51 CHIFFRES',30,245,14,'press',11,DARK)
            tagc(dd,cx,364,'BIEN PLUS QUE LES ATOMES',CYAN)
        elif key=='r7':
            if lt>0.6:
                for i in range(7): sorted_man(dd,36+i*40,200,t+i*0.3,CANDP[i%6],2.2)
            if lt>0.6: T(dd,'TOUS LES HUMAINS',cx,212,16,'silk7',12,CREAM,align='c',sp=1)
            if lt>2.3: atile(dd,cx,240,'1000 JEUX CHACUN',GOLD,13,40)
            if lt>4.5: stamp(dd,cx,306,'ZÉRO CHANCE OU PRESQUE',RED,9)
            tagc(dd,cx,364,'JAMAIS DEUX FOIS LE MÊME',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#122'
    def fn(lay,dd):
        T(dd,'CE MÉLANGE EST',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UNIQUE AU MONDE',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cs=[('A','s'),('K','h'),('Q','d'),('J','c'),('10','h')]
        for i,(r_,s_) in enumerate(cs): card(dd,SW/2-92+i*38,140+abs(i-2)*12,r_,s_,48,70)
        qm(dd,SW/2,250,t,CORAL,56)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="COMBIEN D’ORDRES POSSIBLES ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e121.py','w').write(head(121)+body121+tl(121,'#122','ENREGISTRE CETTE ÉNIGME'))
open('render_e122.py','w').write(head(122)+body122+tl(122,'#123','ENVOIE-LA À QUELQU’UN'))

# build files
b=open('build_e120.py').read()
def mkbuild(n,story,ans,order,whs,chimes):
    s=b.replace('120',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"chime\(T\['r0'\]\);chime\(T\['r5'\]\);thump\(T\['r0'\]\+0\.25\);",chimes,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    return s
s121=mkbuild(121,[('s1',1.48),('s2',3.58),('s3',5.44),('s4',8.98),('q',11.64)],[('r0',0.0),('r1',2.72),('r2',7.0),('r3',10.58),('r4',13.4),('r5',17.32),('r8',19.36)],
 ['cover','s1','s2','s3','s4','q','dec','cd','r0','r1','r2','r3','r4','r5','r8','e0','e1','e2','e3'],['s2','s3','s4','q','r1','r2','r3','r4','r5','r8'],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
s122=mkbuild(122,[('s1',2.66),('s2',4.34),('s3',5.36),('q',7.7)],[('r0',0.0),('r1',3.36),('r2',5.6),('r3',7.18),('r4',9.28),('r5',10.58),('r6',12.94),('r7',16.18),('r8',23.18)],
 ['cover','s1','s2','s3','q','dec','cd','r0','r1','r2','r3','r4','r5','r6','r7','r8','e0','e1','e2','e3'],['s2','s3','q','r1','r2','r3','r4','r5','r6','r7','r8'],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
open('build_e121.py','w').write(s121); open('build_e122.py','w').write(s122)
for n in (121,122):
    open(f'mux_e{n}.sh','w').write(open('mux_e120.sh').read().replace('120',str(n)))
