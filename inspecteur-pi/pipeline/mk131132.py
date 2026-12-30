# génère render/build/mux/music des épisodes 131 (couronne, corde tangente) et 132 (cent élèves, quatre goûts), base 128
import re
src=open('render_e128.py').read()
hd=src[:src.index("\nWBC=CREAM")]
tail=src[src.index('def _glue'):]
def head(n):
    h=hd.replace("B.NUM='#128'","B.NUM='#%d'"%n); assert "B.NUM='#%d'"%n in h; return h
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#129','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s','%s')"%(nxt,pill) in t
    return t
common=r'''
HOLE=rgb('#0B0F1C'); CHOC=rgb('#A86B3F')
def circ(dd,cx,cy,r,col,w=3): dd.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],outline=col,width=int(w*S))
def brk(dd,xa,xb,y,txt,col=GOLD):
    line(dd,(xa,y),(xb,y),col,3); line(dd,(xa,y-6),(xa,y+6),col,3); line(dd,(xb,y-6),(xb,y+6),col,3)
    T(dd,txt,(xa+xb)/2,y+10,14,'press',11,col,align='c',shadow=(2,2,BLACK))
def pitxt(dd,cx,y,pre,fs,col,post='',shadow=None):
    fa=F('press',fs); fg=F('press_greek',fs)
    wa=tw(pre,fa,0); wg=tw('π',fg,0); wp=tw(post,fa,0) if post else 0
    x=cx-(wa+wg+wp)/2
    if pre: T(dd,pre,x,y,int(fs*1.3),'press',fs,col,shadow=shadow)
    T(dd,'π',x+wa,y,int(fs*1.3),'press_greek',fs,col,shadow=shadow)
    if post: T(dd,post,x+wa+wg,y,int(fs*1.3),'press',fs,col,shadow=shadow)
'''
body131=common+r'''
CX0=156; CY0=232; RB=96; RS=60
HW=math.sqrt(RB**2-RS**2)
def cring(dd,col=DCO,edge=DARK):
    disc(dd,CX0,CY0,RB,col,edge,3); disc(dd,CX0,CY0,RS,HOLE,edge,3)
def twocirc(dd,lt=9,chord=False,tang=False,dot=True,hlb=CORAL,hls=CYAN):
    circ(dd,CX0,CY0,RB,hlb,4)
    if lt>0.7: circ(dd,CX0,CY0,RS,hls,4)
    if chord: line(dd,(CX0-HW,CY0-RS),(CX0+HW,CY0-RS),GOLD,5)
    if tang: disc(dd,CX0,CY0-RS,5,CREAM,DARK,2)
    if dot: disc(dd,CX0,CY0,4,CREAM)
HEADS_={'s1':[('Deux ',CREAM),('cercles',CORAL)],
 's2':[('Une ',CREAM),('corde',GOLD),(' de ',CREAM),('10 cm',GOLD)],
 's3':[('Elle touche le ',CREAM),('petit',CYAN),(' cercle',CREAM)],
 's4':[('L’aire de la ',CREAM),('couronne',CORAL),(NB+'?',CREAM)],
 'q':[('Aire de la ',CREAM),('couronne',CORAL),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('A',GOLD)],
 'r1':[('Relie le ',CREAM),('centre',CYAN),(' à la corde',CREAM)],
 'r2':[('Un triangle ',CREAM),('rectangle',GOLD)],
 'r3':[('Les ',CREAM),('2 rayons',CORAL),(' et ',CREAM),('5',GOLD)],
 'r4':[('Grand² ',CORAL),('moins',CREAM),(' petit²',CYAN),(' = 25',GOLD)],
 'r5':[('Aire = ',CREAM),('pi',GOLD),(' × la différence',CREAM)],
 'r6':[('25 pi',GOLD),(' ~ 78,5 cm²',CREAM)],
 'r7':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            twocirc(dd,lt)
            tagc(dd,cx,364,'DEUX CERCLES, MÊME CENTRE',CORAL)
        elif key=='s2':
            twocirc(dd,9)
            if lt>0.4: line(dd,(CX0-HW,CY0-RS),(CX0+HW,CY0-RS),GOLD,5)
            if lt>0.9: brk(dd,CX0-HW,CX0+HW,CY0-RS-34,'10 CM',GOLD)
            tagc(dd,cx,364,'UNE CORDE DE 10 CM',GOLD)
        elif key=='s3':
            twocirc(dd,9,chord=True,tang=lt>0.6)
            brk(dd,CX0-HW,CX0+HW,CY0-RS-34,'10 CM',GOLD)
            if lt>1.0: stamp(dd,CX0,CY0+22,'ELLE TOUCHE JUSTE',CYAN,9)
            tagc(dd,cx,364,'ELLE TOUCHE LE PETIT CERCLE',CYAN)
        elif key=='s4':
            cring(dd)
            circ(dd,CX0,CY0,RB,CORAL,4); circ(dd,CX0,CY0,RS,CYAN,4)
            line(dd,(CX0-HW,CY0-RS),(CX0+HW,CY0-RS),GOLD,4)
            if lt>0.5: stamp(dd,CX0,CY0+RS-6,'AIRE ?',CORAL,13) if False else None
            if lt>0.5: T(dd,'?',CX0,CY0-RS-96+0,0,'press',1,CREAM) if False else None
            tagc(dd,cx,364,'LA COURONNE : QUELLE AIRE ?',CORAL)
        elif key=='q':
            tile(dd,cx-120,122,240,40,'AIRE DE LA COURONNE',CORAL,11)
            # petit anneau en haut, options en dessous
            if lt>0.3: opt(dd,170,'A','25 PI CM²',GOLD,11)
            if lt>1.9: opt(dd,218,'B','IMPOSSIBLE',CORAL,11)
            if lt>4.5: opt(dd,266,'C','100 PI CM²',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            box(dd,cx-120,150,240,78,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            T(dd,'A :',cx-100,176,26,'press',20,GOLD)
            pitxt(dd,cx+34,176,'25',20,GOLD)
            if lt>0.5: stamp(dd,cx,284,'≈ 78,5 CM²'.replace('≈','~'),CYAN,12)
            tagc(dd,cx,364,'RÉPONSE : A',GOLD)
        elif key=='r1':
            twocirc(dd,9,chord=True,tang=True)
            if lt>0.6: line(dd,(CX0,CY0),(CX0,CY0-RS),CYAN,4)
            if lt>2.0: line(dd,(CX0,CY0),(CX0+HW,CY0-RS),CORAL,4)
            tagc(dd,cx,364,'CENTRE, MILIEU, PUIS BOUT',CYAN)
        elif key=='r2':
            twocirc(dd,9,chord=True,tang=True,dot=False)
            poly(dd,[(CX0,CY0),(CX0,CY0-RS),(CX0+HW,CY0-RS)],DGD)
            line(dd,(CX0,CY0),(CX0,CY0-RS),CYAN,4); line(dd,(CX0,CY0),(CX0+HW,CY0-RS),CORAL,4); line(dd,(CX0,CY0-RS),(CX0+HW,CY0-RS),GOLD,4)
            box(dd,CX0-12,CY0-RS,12,12,fill=None,border=CREAM,bw=2)
            if lt>0.8: stamp(dd,CX0-4,CY0+44,'ANGLE DROIT',GRN,9)
            tagc(dd,cx,364,'UN TRIANGLE RECTANGLE',GOLD)
        elif key=='r3':
            twocirc(dd,9,chord=True,tang=True,dot=False)
            poly(dd,[(CX0,CY0),(CX0,CY0-RS),(CX0+HW,CY0-RS)],DGD)
            line(dd,(CX0,CY0),(CX0,CY0-RS),CYAN,4); line(dd,(CX0,CY0),(CX0+HW,CY0-RS),CORAL,4); line(dd,(CX0,CY0-RS),(CX0+HW,CY0-RS),GOLD,4)
            if lt>0.3: T(dd,'r',CX0-14,CY0-RS/2-8,16,'press',12,CYAN,align='c',shadow=(2,2,BLACK))
            if lt>1.6: T(dd,'5',CX0+HW/2,CY0-RS-18,20,'press',14,GOLD,align='c',shadow=(2,2,BLACK))
            if lt>3.0: T(dd,'R',CX0+HW/2+12,CY0-RS/2+8,16,'press',12,CORAL,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'r, 5 ET R',GOLD)
        elif key=='r4':
            T(dd,'R² - r² = 5²',cx,132,26,'press',17,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>0.7: T(dd,'R² - r² = 25',cx,184,26,'press',17,GOLD,align='c',shadow=(3,3,BLACK))
            if lt>1.6: tile(dd,cx-110,244,220,70,'= 25',GOLD,30)
            tagc(dd,cx,364,'LA DIFFÉRENCE DES CARRÉS : 25',GOLD)
        elif key=='r5':
            cring(dd)
            pitxt(dd,cx,336,'',16,GOLD,post=' × (R² - r²)')
            T(dd,'AIRE = π × (R² − r²)'.replace('π','P'),cx,0,0,'press',1,CREAM) if False else None
            if lt>0.6: stamp(dd,cx,184,'COURONNE',CORAL,12)
            if lt>1.4: pitxt(dd,cx,330,'π × 25',16,CREAM) if False else None
            tagc(dd,cx,364,'AIRE = PI × LA DIFFÉRENCE',GOLD)
        elif key=='r6':
            box(dd,cx-120,150,240,78,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            pitxt(dd,cx,176,'25',24,GOLD)
            if lt>0.8: tile(dd,cx-110,252,220,56,'≈ 78,5 CM²'.replace('≈','~'),CYAN,16)
            tagc(dd,cx,364,'25 PI = 78,5 CM² ENVIRON',CYAN)
        elif key=='r7':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#131'
    def fn(lay,dd):
        T(dd,'AUCUN RAYON DONNÉ :',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'CALCULE L’AIRE !',SW/2,52,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cy=232; cring(dd); circ(dd,CX0,cy,RB,CORAL,4); circ(dd,CX0,cy,RS,CYAN,4)
        line(dd,(CX0-HW,cy-RS),(CX0+HW,cy-RS),GOLD,5)
        brk(dd,CX0-HW,CX0+HW,cy-RS-34,'10 CM',GOLD)
        qm(dd,CX0,cy+RS+8-60,t,CORAL,40) if False else qm(dd,CX0,cy+14,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="IL MANQUE LES RAYONS. OU PAS ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body132=common+r'''
TASTES=[('CHOCOLAT',70,CHOC),('BONBONS',75,CORAL),('GÂTEAUX',80,GOLD),('GLACES',85,CYAN)]
BX0=112; BW=180  # barre de 100 -> 180 px
def bars(dd,n,lt,t0s=(0,0,0,0),comp=False):
    for i,(nm,v,c) in enumerate(TASTES):
        if i>=n: break
        y=134+i*50
        T(dd,nm,22,y+8,14,'press',9,CREAM,shadow=(2,2,BLACK))
        box(dd,BX0,y,BW,30,fill=CARD,border=GREY,bw=2)
        if comp:
            w=BW*(100-v)/100
            box(dd,BX0+BW-w,y,w,30,fill=RED)
            if v<100: box(dd,BX0,y,BW-w,30,fill=DGD if False else CARD)
        else:
            f=min(1,max(0,(lt-t0s[i])/0.5)) if t0s[i] is not None else 1
            if f>0.05: box(dd,BX0,y,BW*v/100*f,30,fill=c)
            if f>=1: T(dd,str(v),BX0+BW*v/100-8,y+7,16,'press',12,DARK,align='r' if False else 'l') if False else T(dd,str(v),BX0+8,y+7,16,'press',12,DARK)
def stack(dd,lt,y=196,t0=(0.0,0.9,1.8,2.7),showleft=False):
    segs=[(30,CHOC,'30'),(25,CORAL,'25'),(20,GOLD,'20'),(15,CYAN,'15')]
    x=BX0-60; W=250; xx=x
    box(dd,x-2,y-2,W+4,44,fill=CARD,border=GREY,bw=2)
    for i,(v,c,tx) in enumerate(segs):
        w=W*v/100
        if lt>t0[i]:
            f=min(1,(lt-t0[i])/0.4); box(dd,xx,y,w*f,40,fill=c)
            if f>=1: T(dd,tx,xx+w/2,y+11,16,'press',12,DARK,align='c')
        xx+=w
    return x,W
HEADS_={'s1':[('Une classe de ',CREAM),('100 élèves',GOLD)],
 's2':[('70',GOLD),(' aiment le ',CREAM),('chocolat',CHOC)],
 's3':[('75',GOLD),(' aiment les ',CREAM),('bonbons',CORAL)],
 's4':[('80',GOLD),(' aiment les ',CREAM),('gâteaux',GOLD)],
 's5':[('85',GOLD),(' aiment les ',CREAM),('glaces',CYAN)],
 's6':[('Combien aiment ',CREAM),('les 4',CORAL),(NB+'?',CREAM)],
 'q':[('Au ',CREAM),('minimum',GOLD),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('C',GOLD)],
 'r1':[('Compte ceux qui ',CREAM),('n’aiment pas',RED)],
 'r2':[('30',CHOC),(', 25, ',CORAL),('20',GOLD),(', 15',CYAN)],
 'r3':[('30 + 25 + 20 + 15',CREAM),(' = 90',GOLD)],
 'r4':[('100 − 90 = ',CREAM),('10',GRN)],
 'r5':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def pupils(dd,cx,y0,n=100,cols=20,s=10,gap=4,lit=100,col=CREAM):
    rows=(n+cols-1)//cols; x0=cx-(cols*(s+gap)-gap)/2
    for k in range(n):
        x=x0+(k%cols)*(s+gap); y=y0+(k//cols)*(s+gap)
        box(dd,x,y,s,s,fill=(col if k<lit else CARD),border=DARK,bw=1)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            pupils(dd,cx,134,100,10,16,5,min(100,int(lt*60)+1))
            T(dd,'100',cx,128,0,'press',1,CREAM) if False else None
            tagc(dd,cx,364,'UNE CLASSE DE 100 ÉLÈVES',GOLD)
        elif key=='s2':
            bars(dd,1,lt,(0.0,0,0,0)); tagc(dd,cx,364,'70 AIMENT LE CHOCOLAT',CHOC)
        elif key=='s3':
            bars(dd,2,lt,(None,0.0,0,0)); tagc(dd,cx,364,'75 AIMENT LES BONBONS',CORAL)
        elif key=='s4':
            bars(dd,3,lt,(None,None,0.0,0)); tagc(dd,cx,364,'80 AIMENT LES GÂTEAUX',GOLD)
        elif key=='s5':
            bars(dd,4,lt,(None,None,None,0.0)); tagc(dd,cx,364,'85 AIMENT LES GLACES',CYAN)
        elif key=='s6':
            insp(dd,cx-60,330,t,4.4)
            qm(dd,cx+60,140,t,CORAL,44)
            if lt>0.5: tile(dd,cx-8,240,150,50,'LES 4 ?',GOLD,16)
            tagc(dd,cx,364,'COMBIEN AIMENT LES QUATRE ?',CORAL)
        elif key=='q':
            tile(dd,cx-85,122,170,40,'AU MINIMUM ?',CORAL,13)
            if lt>0.3: opt(dd,180,'A','ZÉRO',CORAL,11)
            if lt>1.2: opt(dd,228,'B','30',GOLD,11)
            if lt>2.4: opt(dd,276,'C','10',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-120,150,240,78,'C : 10',GOLD,24)
            if lt>0.5: stamp(dd,cx,284,'AU MINIMUM',GRN,12)
            tagc(dd,cx,364,'RÉPONSE : C, DIX',GOLD)
        elif key=='r1':
            insp(dd,cx,330,t,4.0)
            qm(dd,cx+78,150,t,RED,36)
            if lt>0.8: tile(dd,cx-120,150,100,44,'PAS',RED,14) if False else None
            tagc(dd,cx,364,'COMPTE CEUX QUI N’AIMENT PAS',RED)
        elif key=='r2':
            for i,(nm,v,c) in enumerate(TASTES):
                y=134+i*50
                T(dd,nm,22,y+8,14,'press',9,CREAM,shadow=(2,2,BLACK))
                box(dd,BX0,y,BW,30,fill=CARD,border=GREY,bw=2)
                box(dd,BX0,y,BW*v/100,30,fill=DGD if False else rgb('#2A3358'))
                th=[0.0,1.44,2.55,3.45][i]
                if lt>th:
                    f=min(1,(lt-th)/0.4); w=BW*(100-v)/100
                    box(dd,BX0+BW-w*f,y,w*f,30,fill=RED)
                    if f>=1: T(dd,str(100-v),BX0+BW-w/2,y+7,16,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'EN ROUGE : CEUX QUI N’AIMENT PAS',RED)
        elif key=='r3':
            x,W=stack(dd,lt+9) if False else (None,None)
            segs=[(30,CHOC),(25,CORAL),(20,GOLD),(15,CYAN)]
            x=BX0-60; W=250; xx=x; y=170
            box(dd,x-2,y-2,W+4,44,fill=CARD,border=GREY,bw=2)
            for i,(v,c) in enumerate(segs):
                w=W*v/100; box(dd,xx,y,w,40,fill=c); T(dd,str(v),xx+w/2,y+11,16,'press',12,DARK,align='c'); xx+=w
            brk(dd,x,x+W*0.9,y+56,'90 MAXIMUM',RED)
            if lt>1.0: tile(dd,cx-110,262,220,56,'= 90',GOLD,26)
            tagc(dd,cx,364,'90 ÉLÈVES AU MAXIMUM',RED)
        elif key=='r4':
            segs=[(30,CHOC),(25,CORAL),(20,GOLD),(15,CYAN)]
            x=BX0-60; W=250; xx=x; y=170
            box(dd,x-2,y-2,W+4,44,fill=CARD,border=GREY,bw=2)
            for i,(v,c) in enumerate(segs):
                w=W*v/100; box(dd,xx,y,w,40,fill=c); xx+=w
            box(dd,xx,y,W*0.10,40,fill=GRN)
            brk(dd,xx,xx+W*0.10,y+56,'10',GRN)
            if lt>0.6: T(dd,'100 - 90',cx,124,24,'press',16,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>1.4: tile(dd,cx-110,262,220,56,'AU MOINS 10',GRN,16)
            tagc(dd,cx,364,'AU MOINS 10 AIMENT LES QUATRE',GRN)
        elif key=='r5':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#132'
    def fn(lay,dd):
        T(dd,'CENT ÉLÈVES, 4 GOÛTS :',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMBIEN AIMENT TOUT ?',SW/2,52,46,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        for i,(nm,v,c) in enumerate(TASTES):
            y=140+i*44
            box(dd,BX0-30,y,BW+30,30,fill=CARD,border=GREY,bw=2); box(dd,BX0-30,y,(BW+30)*v/100,30,fill=c)
            T(dd,str(v),BX0-22,y+7,16,'press',12,DARK)
        qm(dd,SW-40,300,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="ET AU MINIMUM ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e131.py','w').write(head(131)+body131+tl(131,'#132','ENREGISTRE CETTE ÉNIGME'))
open('render_e132.py','w').write(head(132)+body132+tl(132,'#133','ENVOIE-LA À QUELQU’UN'))

b=open('build_e130.py').read()
def mkbuild(n,story,ans,order,whs,chime):
    s=b.replace('130',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    s=s.replace("chime(T['r0']);chime(T['r6']);","chime(T['r0']);chime(T['%s']);"%chime)
    assert chime in s and 'render_e%d'%n in s
    return s
st131=[('s1',3.20),('s2',6.26),('s3',9.76),('s4',13.18),('q',15.50)]
an131=[('r0',0.0),('r1',3.10),('r2',7.18),('r3',9.14),('r4',13.58),('r5',17.58),('r6',20.54),('r7',24.04)]
st132=[('s1',3.58),('s2',5.56),('s3',7.50),('s4',9.00),('s5',10.54),('s6',12.30),('q',14.50)]
an132=[('r0',0.0),('r1',2.78),('r2',5.12),('r3',10.00),('r4',13.90),('r5',17.08)]
def order(st,an): return ['cover']+[k for k,_ in st]+['dec','cd']+[k for k,_ in an]+['e0','e1','e2','e3']
def wh(st,an): return [k for k,_ in st[1:]]+[k for k,_ in an[1:]]
open('build_e131.py','w').write(mkbuild(131,st131,an131,order(st131,an131),wh(st131,an131),'r6'))
open('build_e132.py','w').write(mkbuild(132,st132,an132,order(st132,an132),wh(st132,an132),'r4'))
for n in (131,132):
    open(f'mux_e{n}.sh','w').write(open('mux_e130.sh').read().replace('130',str(n)))
    open(f'music_e{n}.py','w').write(open('music_e130.py').read().replace('130',str(n)))
print('ok')
