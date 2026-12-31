# génère render/build/mux/music des épisodes 133 (cinq engrenages en anneau) et 134 (partie interrompue, 100 euros), base 132
import re
src=open('render_e132.py').read()
hd=src[:src.index("\nBROWN=rgb")]
tail=src[src.index('def _glue'):]
def head(n):
    h=hd.replace("B.NUM='#132'","B.NUM='#%d'"%n); assert "B.NUM='#%d'"%n in h; return h
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#133','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s','%s')"%(nxt,pill) in t
    return t

body133=r'''
CYC=rgb('#2A3358')
GCOL=[CORAL,CYAN,GOLD,GRN,rgb('#C79BFF')]
def gpos(N,cx,cy,rp,a0=-90):
    R=2*rp/(2*math.sin(math.pi/N))
    return [(cx+R*math.cos(math.radians(a0+360*k/N)),cy+R*math.sin(math.radians(a0+360*k/N))) for k in range(N)]
def gphases(N,pos,teeth=12):
    p=2*math.pi/teeth; ph=[0.0]
    for k in range(N-1):
        phi=math.atan2(pos[k+1][1]-pos[k][1],pos[k+1][0]-pos[k][0])
        ph.append((2*phi-p/2-ph[k])%p)
    return ph
def gear(dd,cx,cy,rp,ang,col,teeth=12,num=None,edge=DARK,fs=12,hubcol=DARK):
    p=2*math.pi/teeth; pts=[]
    for k in range(teeth):
        a0=ang+k*p
        for da,r in ((-0.5,rp-5),(-0.27,rp+5),(0.27,rp+5),(0.5,rp-5)):
            a=a0+da*p; pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    poly(dd,pts,col)
    dd.line([(x*S,y*S) for x,y in pts+[pts[0]]],fill=edge,width=2*S)
    disc(dd,cx,cy,rp*0.46,hubcol,edge,2)
    if num is not None: T(dd,str(num),cx,cy-fs*0.55,int(fs*1.3),'press',fs,CREAM,align='c')
def rarrow(dd,cx,cy,r,cw,col,t=0.0,w=4,span=250):
    s=1 if cw else -1; a0=math.radians(-125)+ (t*1.5*s)
    n=18; pts=[]
    for i in range(n+1):
        a=a0+s*math.radians(span)*i/n; pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    dd.line([(x*S,y*S) for x,y in pts],fill=col,width=w*S)
    a=a0+s*math.radians(span); tx,ty=-math.sin(a)*s,math.cos(a)*s; px,py=cx+r*math.cos(a),cy+r*math.sin(a)
    nx,ny=math.cos(a),math.sin(a)
    tip=(px+tx*9,py+ty*9); b1=(px-tx*3+nx*7,py-ty*3+ny*7); b2=(px-tx*3-nx*7,py-ty*3-ny*7)
    poly(dd,[tip,b1,b2],col)
RC=(156,246); RP=37
POS5=gpos(5,RC[0],RC[1],RP); PH5=gphases(5,POS5)
def ring(dd,show=5,cols=None,arrows=(),t=0.0,hl=None,numbers=True):
    for i in range(min(show,5)):
        x,y=POS5[i]; c=(cols[i] if cols else CYC)
        gear(dd,x,y,RP,PH5[i],c,num=(i+1 if numbers else None),edge=(CREAM if hl==i else DARK))
    for (i,cw,col) in arrows:
        x,y=POS5[i]; rarrow(dd,x,y,RP*0.72,cw,col,t,w=3)
def contact(dd,i,j,col=GOLD,r=5):
    x=(POS5[i][0]+POS5[j][0])/2; y=(POS5[i][1]+POS5[j][1])/2; disc(dd,x,y,r,col,DARK,2)
HEADS_={'s1':[('Un anneau de ',CREAM),('5 engrenages',GOLD)],
 's2':[('Chacun touche ',CREAM),('2 voisins',CYAN)],
 's3':[('Le ',CREAM),('premier',GOLD),(' tourne',CREAM)],
 's4':[('Que se ',CREAM),('passe-t-il',CORAL),(NB+'?',CREAM)],
 'q':[('Que se ',CREAM),('passe-t-il',CORAL),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('B',GOLD)],
 'r1':[('Voisins : ',CREAM),('sens inverse',GOLD)],
 'r2':[('1er',CYAN),(', puis ',CREAM),('2e',CORAL)],
 'r3':[('3e',CYAN),(' et ',CREAM),('4e',CORAL)],
 'r4':[('Le ',CREAM),('5e',CYAN),(' comme le 1er',CREAM)],
 'r5':[('Le ',CREAM),('5e',CYAN),(' touche le ',CREAM),('1er',CYAN)],
 'r6':[('Impair',GOLD),(' = ',CREAM),('bloqué',RED)],
 'r7':[('Pair',GRN),(' = ',CREAM),('ça tourne',GRN)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
POS4=gpos(4,156,240,RP,a0=-45); PH4=gphases(4,POS4)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            n=min(5,int(lt/0.38)+1)
            cols=[GCOL[i] for i in range(5)]
            ring(dd,n,cols)
            tagc(dd,cx,364,'UN ANNEAU FERMÉ DE 5',GOLD)
        elif key=='s2':
            ring(dd,5,[GCOL[i] for i in range(5)])
            for k in range(5):
                if lt>0.2+0.30*k: contact(dd,k,(k+1)%5,CREAM if int(lt*4)%2 else GOLD)
            tagc(dd,cx,364,'CHACUN TOUCHE SES 2 VOISINS',CYAN)
        elif key=='s3':
            ring(dd,5,[CYAN]+[CYC]*4,arrows=[(0,True,CREAM)],t=t,hl=0)
            tagc(dd,cx,364,'SENS DES AIGUILLES D’UNE MONTRE',CYAN)
        elif key=='s4':
            ring(dd,5,[CYAN]+[CYC]*4)
            qm(dd,cx,RC[1]-22,t,CORAL,40)
            tagc(dd,cx,364,'QUE SE PASSE-T-IL ?',CORAL)
        elif key=='q':
            tile(dd,cx-140,122,280,40,'QUE SE PASSE-T-IL ?',CORAL,12)
            if lt>0.3: opt(dd,180,'A','ILS TOURNENT TOUS',CYAN,10)
            if lt>1.35: opt(dd,228,'B','TOUT SE BLOQUE',GOLD,11)
            if lt>2.65: opt(dd,276,'C','UN SEUL IMMOBILE',CORAL,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-130,150,260,78,'B : BLOQUÉ',GOLD,22)
            if lt>0.5: stamp(dd,cx,284,'TOUT SE BLOQUE',RED,12)
            tagc(dd,cx,364,'RÉPONSE : B, TOUT SE BLOQUE',GOLD)
        elif key=='r1':
            rp=44; x0=cx-rp; x1=cx+rp; y=232
            p=2*math.pi/12; w=1.5
            gear(dd,x0,y,rp,w*t,CYAN,edge=DARK); gear(dd,x1,y,rp,-w*t-p/2,CORAL,edge=DARK)
            rarrow(dd,x0,y,rp*0.7,True,CREAM,t,w=3); rarrow(dd,x1,y,rp*0.7,False,CREAM,t,w=3)
            T(dd,'SENS',x0,y-132,16,'press',11,CYAN,align='c',shadow=(2,2,BLACK)) if False else None
            tagc(dd,cx,364,'VOISINS : SENS INVERSE',GOLD)
        elif key=='r2':
            ar=[(0,True,CREAM)]+([(1,False,CREAM)] if lt>1.5 else [])
            cols=[CYAN,CORAL if lt>1.5 else CYC]+[CYC]*3
            ring(dd,5,cols,arrows=ar,t=t)
            tagc(dd,cx,364,'1ER : UN SENS. 2E : L’AUTRE',GOLD)
        elif key=='r3':
            ar=[(0,True,CREAM),(1,False,CREAM),(2,True,CREAM)]+([(3,False,CREAM)] if lt>1.55 else [])
            cols=[CYAN,CORAL,CYAN,CORAL if lt>1.55 else CYC,CYC]
            ring(dd,5,cols,arrows=ar,t=t)
            tagc(dd,cx,364,'3E = 1ER, 4E = 2E',GOLD)
        elif key=='r4':
            ar=[(0,True,CREAM),(1,False,CREAM),(2,True,CREAM),(3,False,CREAM)]+([(4,True,CREAM)] if lt>0.45 else [])
            cols=[CYAN,CORAL,CYAN,CORAL,CYAN if lt>0.45 else CYC]
            ring(dd,5,cols,arrows=ar,t=t)
            tagc(dd,cx,364,'5E COMME LE 1ER',CYAN)
        elif key=='r5':
            ar=[(0,True,CREAM),(1,False,CREAM),(2,True,CREAM),(3,False,CREAM),(4,True,CREAM)]
            ring(dd,5,[CYAN,CORAL,CYAN,CORAL,CYAN],arrows=ar,t=t)
            if int(lt*4)%2==0 or lt>2.4: contact(dd,4,0,RED,8)
            if lt>2.4: stamp(dd,cx,124,'IMPOSSIBLE',RED,13)
            tagc(dd,cx,364,'LE 5E ET LE 1ER : MÊME SENS',RED)
        elif key=='r6':
            for i,v in enumerate((3,5,7)):
                tile(dd,cx-120+i*88,150,64,64,str(v),RED,22)
            if lt>0.6: stamp(dd,cx,252,'NOMBRE IMPAIR',GOLD,12)
            if lt>1.5: stamp(dd,cx,300,'L’ANNEAU SE BLOQUE',RED,11)
            tagc(dd,cx,364,'IMPAIR : L’ANNEAU SE BLOQUE',RED)
        elif key=='r7':
            w=1.5
            for i,(x,y) in enumerate(POS4):
                s=1 if i%2==0 else -1
                gear(dd,x,y,RP,s*w*t+PH4[i],[CYAN,CORAL][i%2],num=i+1)
            for i,(x,y) in enumerate(POS4): rarrow(dd,x,y,RP*0.72,i%2==0,CREAM,t,w=3)
            tagc(dd,cx,364,'4 OU 6 ENGRENAGES : ÇA TOURNE',GRN)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#133'
    def fn(lay,dd):
        T(dd,'ENGRENAGES EN CERCLE :',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ÇA TOURNE ?',SW/2,52,46,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        ring(dd,5,[GCOL[i] for i in range(5)],numbers=False)
        qm(dd,SW/2,RC[1]-22,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="TOURNE OU BLOQUE ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

body134=r'''
LCOL=CORAL; MCOL=CYAN
def pips(dd,x,y,n_filled,col,total=3,s=22,gap=8):
    for i in range(total):
        box(dd,x+i*(s+gap),y,s,s,fill=(col if i<n_filled else CARD),border=(col if i<n_filled else GREY),bw=2)
def board(dd,lt,sl=2,sm=1,show=True):
    # LÉA à gauche, MARC à droite
    tile(dd,12,130,140,34,'LÉA',LCOL,15)
    tile(dd,160,130,140,34,'MARC',MCOL,15)
    pips(dd,41,176,sl,LCOL); pips(dd,189,176,sm,MCOL)
def pot(dd,cx,y,txt='100 EUROS',col=GOLD,fs=15):
    w=len(txt)*fs+34
    tile(dd,cx-w/2,y,w,fs*2+10,txt,col,fs)
def coin(dd,cx,cy,r,t,col=GOLD):
    k=max(0.3,abs(math.cos(t*5)))
    box(dd,cx-r,cy-r*max(0.12,k),2*r,2*r*max(0.12,k),fill=col,border=DARK,bw=3,shadow=(3,3,BLACK))
CASES=[('L','L'),('L','M'),('M','L'),('M','M')]
def case(dd,x,y,c,col=None,dim=False,w=118,h=58):
    bc=GREY if dim else (col or CREAM)
    box(dd,x,y,w,h,fill=CARD,border=bc,bw=3,shadow=(3,3,BLACK))
    for i,ch in enumerate(c):
        cc=LCOL if ch=='L' else MCOL
        if dim: cc=rgb('#3A4366')
        bx=x+10+i*52; box(dd,bx,y+10,44,38,fill=cc,border=DARK,bw=2)
        T(dd,ch,bx+22,y+20,16,'press',14,DARK,align='c')
def cases(dd,lt,hl=(),dimother=False,cols=None,t0=(0.2,0.65,1.1,1.55)):
    pos=[(32,128),(162,128),(32,200),(162,200)]
    for i,c in enumerate(CASES):
        if lt<t0[i] and not hl: continue
        dim=dimother and i not in hl
        col=None
        if i in hl: col=(cols or {}).get(i,GOLD)
        case(dd,pos[i][0],pos[i][1],c,col,dim,w=118)
HEADS_={'s1':[('Léa',LCOL),(' vs ',CREAM),('Marc',MCOL)],
 's2':[('Premier à ',CREAM),('3 manches',GOLD)],
 's3':[('L’inspecteur ',CREAM),('arrête',RED),(' le jeu',CREAM)],
 's4':[('Léa mène ',CREAM),('2 à 1',GOLD)],
 's5':[('Partager ',CREAM),('100 euros',GOLD),(NB+'?',CREAM)],
 'q':[('Qui touche ',CREAM),('quoi',GOLD),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('C',GOLD)],
 'r1':[('2 manches',GOLD),(' de plus',CREAM)],
 'r2':[('4 cas',GOLD),(', aussi probables',CREAM)],
 'r3':[('Léa gagne dans ',CREAM),('3',LCOL)],
 'r4':[('Marc ',MCOL),('seulement',CREAM),(' si MM',MCOL)],
 'r5':[('Léa : ',CREAM),('3 chances sur 4',GOLD)],
 'r6':[('75',LCOL),(' Léa, ',CREAM),('25',MCOL),(' Marc',CREAM)],
 'r7':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            tile(dd,12,130,140,34,'LÉA',LCOL,15); tile(dd,160,130,140,34,'MARC',MCOL,15)
            coin(dd,cx,258,40,t)
            T(dd,'PILE',cx-86,300,16,'press',11,GOLD,align='c',shadow=(2,2,BLACK)); T(dd,'FACE',cx+86,300,16,'press',11,GOLD,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'MANCHES À PILE OU FACE',GOLD)
        elif key=='s2':
            board(dd,lt,0,0)
            pot(dd,cx,232)
            T(dd,'PREMIER À 3 MANCHES',cx,212,16,'silk7',11,CREAM,align='c',sp=1) if False else None
            if lt>0.6: stamp(dd,cx,300,'GAGNE LE POT',GOLD,12)
            tagc(dd,cx,364,'LE PREMIER À 3 MANCHES',GOLD)
        elif key=='s3':
            insp(dd,cx,330,t,4.4)
            if lt>0.3: stamp(dd,cx,150,'STOP',RED,22)
            tagc(dd,cx,364,'L’INSPECTEUR ARRÊTE LE JEU',RED)
        elif key=='s4':
            board(dd,lt,2,1)
            T(dd,'2',82,232,40,'press',30,LCOL,align='c',shadow=(3,3,BLACK)); T(dd,'1',230,232,40,'press',30,MCOL,align='c',shadow=(3,3,BLACK))
            if lt>0.5: stamp(dd,cx,300,'LÉA MÈNE',LCOL,13)
            tagc(dd,cx,364,'LÉA MÈNE 2 À 1',LCOL)
        elif key=='s5':
            board(dd,lt,2,1)
            pot(dd,cx,222)
            qm(dd,cx,276,t,CORAL,38)
            tagc(dd,cx,364,'COMMENT PARTAGER ?',CORAL)
        elif key=='q':
            tile(dd,cx-120,122,240,40,'QUI TOUCHE QUOI ?',CORAL,12)
            if lt>0.3: opt(dd,180,'A','MOITIÉ-MOITIÉ',CREAM,11)
            if lt>0.95: opt(dd,228,'B','67 LÉA, 33 MARC',GOLD,10)
            if lt>3.45: opt(dd,276,'C','75 LÉA, 25 MARC',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-140,150,280,78,'C : 75 / 25',GOLD,22)
            if lt>0.5: stamp(dd,cx,284,'75 POUR LÉA',LCOL,13)
            tagc(dd,cx,364,'RÉPONSE : C, 75 POUR LÉA',GOLD)
        elif key=='r1':
            tile(dd,cx-120,140,100,70,'1',LCOL if False else GOLD,30); tile(dd,cx+20,140,100,70,'2',GOLD,30)
            if lt>0.8: stamp(dd,cx,262,'2 MANCHES DE PLUS',CREAM,11)
            insp(dd,cx,346,t,3.4) if False else None
            tagc(dd,cx,364,'IMAGINE 2 MANCHES DE PLUS',GOLD)
        elif key=='r2':
            cases(dd,lt)
            tagc(dd,cx,364,'4 CAS, TOUS AUSSI PROBABLES',GOLD)
        elif key=='r3':
            cases(dd,9,hl=(0,1,2),dimother=True,cols={0:LCOL,1:LCOL,2:LCOL})
            if lt>0.3: T(dd,'LÉA GAGNE',cx,278,18,'press',13,LCOL,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'LÉA GAGNE DANS 3 CAS SUR 4',LCOL)
        elif key=='r4':
            cases(dd,9,hl=(3,),dimother=True,cols={3:MCOL})
            if lt>0.3: T(dd,'MARC GAGNE',cx,278,18,'press',13,MCOL,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'MARC GAGNE LES 2 MANCHES',MCOL)
        elif key=='r5':
            W=280; x0=cx-W/2; y=150
            for i in range(4):
                c=LCOL if i<3 else MCOL
                box(dd,x0+i*W/4,y,W/4-4,50,fill=c,border=DARK,bw=2)
            if lt>0.4: tile(dd,cx-90,232,180,56,'3 SUR 4',GOLD,22)
            tagc(dd,cx,364,'LÉA : 3 CHANCES SUR 4',GOLD)
        elif key=='r6':
            W=288; x0=cx-W/2; y=150
            box(dd,x0,y,W*0.75,52,fill=LCOL,border=DARK,bw=3); box(dd,x0+W*0.75,y,W*0.25,52,fill=MCOL,border=DARK,bw=3)
            T(dd,'75',x0+W*0.375,y+14,22,'press',18,DARK,align='c'); T(dd,'25',x0+W*0.875,y+14,22,'press',18,DARK,align='c')
            if lt>0.5: tile(dd,x0,226,W*0.75-6,44,'LÉA',LCOL,14)
            if lt>0.9: tile(dd,x0+W*0.75+2,226,W*0.25-2,44,'MARC',MCOL,9)
            if lt>1.3: stamp(dd,cx,308,'75 EUROS / 25 EUROS',GOLD,11)
            tagc(dd,cx,364,'75 EUROS POUR LÉA, 25 POUR MARC',GOLD)
        elif key=='r7':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#134'
    def fn(lay,dd):
        T(dd,'PARTIE INTERROMPUE :',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'100 EUROS À PARTAGER',SW/2,52,46,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        board(dd,9,2,1)
        T(dd,'2',82,232,40,'press',30,LCOL,align='c',shadow=(3,3,BLACK)); T(dd,'1',230,232,40,'press',30,MCOL,align='c',shadow=(3,3,BLACK))
        qm(dd,SW/2,276,t,CORAL,38)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="COMMENT PARTAGER ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e133.py','w').write(head(133)+body133+tl(133,'#134','ENREGISTRE CETTE ÉNIGME'))
open('render_e134.py','w').write(head(134)+body134+tl(134,'#135','ENVOIE-LA À QUELQU’UN'))

b=open('build_e132.py').read()
def mkbuild(n,story,ans,order,whs,chime):
    s=b.replace('132',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    s=s.replace("chime(T['r0']);chime(T['r4']);","chime(T['r0']);chime(T['%s']);"%chime)
    assert chime in s and 'render_e%d'%n in s
    return s
st133=[('s1',3.2),('s2',5.84),('s3',7.96),('s4',11.02),('q',12.16)]
an133=[('r0',0.0),('r1',2.76),('r2',7.26),('r3',10.0),('r4',13.04),('r5',14.96),('r6',18.94),('r7',21.88),('r8',24.2)]
st134=[('s1',2.92),('s2',4.94),('s3',6.8),('s4',8.56),('s5',9.86),('q',12.0)]
an134=[('r0',0.0),('r1',3.24),('r2',5.92),('r3',8.36),('r4',10.0),('r5',12.02),('r6',13.88),('r7',16.38)]
def order(st,an): return ['cover']+[k for k,_ in st]+['dec','cd']+[k for k,_ in an]+['e0','e1','e2','e3']
def wh(st,an): return [k for k,_ in st[1:]]+[k for k,_ in an[1:]]
open('build_e133.py','w').write(mkbuild(133,st133,an133,order(st133,an133),wh(st133,an133),'r6'))
open('build_e134.py','w').write(mkbuild(134,st134,an134,order(st134,an134),wh(st134,an134),'r6'))
for n in (133,134):
    open(f'mux_e{n}.sh','w').write(open('mux_e132.sh').read().replace('132',str(n)))
    open(f'music_e{n}.py','w').write(open('music_e132.py').read().replace('132',str(n)))
print('ok')
