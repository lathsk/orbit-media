# génère render/build/mux/music des épisodes 127 (trois 9) et 128 (deux urnes), base 126
import re
src=open('render_e126.py').read()
hd=src[:src.index("X0=38; PXM")]
tail=src[src.index('def _glue'):]
def head(n):
    h=hd.replace("B.NUM='#126'","B.NUM='#%d'"%n); assert "B.NUM='#%d'"%n in h; return h
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#127','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s','%s')"%(nxt,pill) in t
    return t
body127=r'''
def pw(dd,cx,y,base,exp,s,col,ecol=None,es=None):
    es=es or max(8,int(s*0.62)); ecol=ecol or col
    wb=len(base)*s; we=len(exp)*es; x0=cx-(wb+we)/2
    T(dd,base,x0,y,int(s*1.3),'press',s,col,shadow=(3,3,BLACK))
    T(dd,exp,x0+wb+1,y-int(s*0.5),int(es*1.3),'press',es,ecol,shadow=(2,2,BLACK))
def tower(dd,cx,y,s,c1=GOLD,c2=GOLD,c3=GOLD):
    s2=int(s*0.64); s3=int(s*0.44); w=s+s2+s3; x0=cx-w/2
    T(dd,'9',x0,y,int(s*1.3),'press',s,c1,shadow=(3,3,BLACK))
    T(dd,'9',x0+s,y-int(s*0.5),int(s2*1.3),'press',s2,c2,shadow=(3,3,BLACK))
    T(dd,'9',x0+s+s2,y-int(s*0.5)-int(s2*0.55),int(s3*1.3),'press',s3,c3,shadow=(2,2,BLACK))
def opt2(dd,y,l,col,fn):
    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
    fn(dd,180,y)
HEADS_={'s1':[('Trois ',CREAM),('chiffres 9',GOLD)],
 's2':[('Tu peux les ',CREAM),('coller',CORAL)],
 's3':[('Ou utiliser les ',CREAM),('exposants',CYAN)],
 's4':[('9 exposant 9 = ',CREAM),('9 x … x 9',GOLD)],
 'q':[('Le plus ',CREAM),('grand',GOLD),(' nombre'+NB+'?',CREAM)],
 'r0':[('La ',CREAM),('tour',GOLD),(' de neuf'+NB+'!',CREAM)],
 'r1':[('On la lit ',CREAM),('de haut en bas',CYAN)],
 'r2':[('D’abord ',CREAM),('le haut',CYAN)],
 'r3':[('Puis ',CREAM),('9 exposant ce nombre',GOLD)],
 'r4':[('Plus de ',CREAM),('369 millions',GOLD),(' de chiffres',CREAM)],
 'r5':[('Un chiffre par ',CREAM),('seconde',CORAL)],
 'r6':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            w=64; g=14; x0=cx-(3*w+2*g)/2
            for i,tt in enumerate((1.2,1.55,1.9)):
                if lt>tt: tile(dd,x0+i*(w+g),160,w,76,'9',GOLD,30)
            if lt>2.7: stamp(dd,cx,276,'PAS UN DE PLUS',RED,11)
            tagc(dd,cx,364,'TROIS CHIFFRES 9 SEULEMENT',GOLD)
        elif key=='s2':
            if lt<1.1:
                w=64; g=14; x0=cx-(3*w+2*g)/2
                for i in range(3): tile(dd,x0+i*(w+g),160,w,76,'9',GOLD,30)
            else:
                tile(dd,cx-120,160,240,76,'999',GOLD,38)
            if lt>1.9: T(dd,'COLLÉS',cx,262,16,'press',13,CREAM,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'ON COLLE LES TROIS 9',CORAL)
        elif key=='s3':
            pw(dd,cx-10,170,'9','9',64,GOLD,CYAN,40)
            if lt>0.6: T(dd,'EXPOSANT',cx+40,84,16,'press',12,CYAN,align='c',shadow=(3,3,BLACK)); arrow_d(dd,cx+40,102,30,CYAN)
            tagc(dd,cx,364,'LES EXPOSANTS',CYAN)
        elif key=='s4':
            pw(dd,cx,128,'9','9',44,GOLD,CYAN,28)
            w=22; g=10; x0=cx-(9*w+8*g)/2
            for i in range(9):
                if lt>1.9+0.14*i:
                    tile(dd,x0+i*(w+g),230,w,30,'9',GOLD,12)
                    if i<8: T(dd,'×',x0+i*(w+g)+w+g/2,236,12,'press',8,CREAM,align='c')
            if lt>3.2: T(dd,'9 FOIS',cx,284,16,'press',13,CORAL,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'9 X 9 X 9 ... (9 FOIS)',GOLD)
        elif key=='q':
            qm(dd,cx,124,t,GOLD,34)
            if lt>2.66: opt2(dd,196,'A',CORAL,lambda d,x,y: T(d,'999',x,y+11,20,'press',15,CREAM,align='c'))
            if lt>3.95: opt2(dd,244,'B',GOLD,lambda d,x,y: pw(d,x,y+13,'9','99',15,CREAM,CREAM,10))
            if lt>5.9: opt2(dd,292,'C',CYAN,lambda d,x,y: tower(d,x-8,y+17,18,CREAM,CREAM,CREAM))
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tower(dd,cx,200,60,GOLD,GOLD,GOLD)
            if lt>0.5: stamp(dd,cx,296,'LA TOUR DE NEUF !',GOLD,11)
            tagc(dd,cx,364,'RÉPONSE : LA TOUR DE NEUF',GOLD)
        elif key=='r1':
            tower(dd,cx-30,196,50,GOLD if lt<2.2 else CYAN,GOLD if lt<2.2 else CYAN,GOLD)
            arrow_d(dd,cx+78,150,110,CREAM)
            T(dd,'HAUT',cx+78,132,14,'press',10,CREAM,align='c'); T(dd,'BAS',cx+78,266,14,'press',10,CREAM,align='c')
            if lt>1.0: stamp(dd,cx,306,'DE HAUT EN BAS',GOLD,11)
            tagc(dd,cx,364,'UNE TOUR SE LIT DE HAUT EN BAS',CYAN)
        elif key=='r2':
            pw(dd,cx,140,'9','9',50,CYAN,CYAN,32)
            if lt>1.6: T(dd,'=',cx,214,20,'press',16,CREAM,align='c')
            if lt>2.4: tile(dd,cx-118,240,236,54,'387 420 489',GOLD,17)
            if lt>3.4: stamp(dd,cx,316,'PLUS DE 387 MILLIONS',CORAL,10)
            tagc(dd,cx,364,'LE HAUT : 9 EXPOSANT 9',CYAN)
        elif key=='r3':
            pw(dd,cx,176,'9','387 420 489',46,GOLD,CYAN,16)
            if lt>1.0: T(dd,'9 EXPOSANT CE NOMBRE',cx,284,18,'press',11,CREAM,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'9 EXPOSANT CE GROS NOMBRE',GOLD)
        elif key=='r4':
            rows=['4 2 8 1 2 4 7 7','3 1 7 5 7 4 7 0','4 8 0 3 6 9 8 7']
            for i,rw in enumerate(rows):
                if lt>0.2+0.35*i: T(dd,rw+(' ...' if i==2 else ''),cx,134+i*28,20,'press',14,CYAN,align='c',shadow=(2,2,BLACK))
            if lt>1.6: tile(dd,cx-125,236,250,58,'369 MILLIONS',GOLD,19)
            if lt>2.4: T(dd,'DE CHIFFRES',cx,306,18,'press',14,CREAM,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'PLUS DE 369 MILLIONS DE CHIFFRES',GOLD)
        elif key=='r5':
            if lt>0.4: tile(dd,cx-135,140,270,52,'1 CHIFFRE / SEC',CORAL,15)
            if lt>1.6: arrow_d(dd,cx,204,34,CREAM)
            if lt>2.9: tile(dd,cx-130,252,260,62,'+ DE 11 ANS',GOLD,20)
            tagc(dd,cx,364,'PLUS DE 11 ANS POUR L’ÉCRIRE',GOLD)
        elif key=='r6':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#127'
    def fn(lay,dd):
        T(dd,'TROIS 9 SEULEMENT :',SW/2,8,44,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'PLUS GRAND NOMBRE ?',SW/2,52,46,'anton',31,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        w=70; g=14; x0=SW/2-(3*w+2*g)/2
        for i in range(3): tile(dd,x0+i*(w+g),150,w,92,'9',GOLD,40)
        qm(dd,SW/2,288,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="LES EXPOSANTS SONT PERMIS"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body128=r'''
WBC=CREAM; BBC=rgb('#05050A')
def ball(dd,x,y,r,white=True):
    disc(dd,x,y,r+1.5,DARK if white else rgb('#9AA0C8')); disc(dd,x,y,r,WBC if white else BBC)
def urn(dd,cx,y,w=96,h=96,col=CREAM,ring=None):
    if ring is not None: box(dd,cx-w/2-8,y-12,w+16,h+20,fill=None,border=ring,bw=3) if False else dd.rectangle([(cx-w/2-8)*S,(y-12)*S,(cx+w/2+8)*S,(y+h+8)*S],outline=ring,width=3*S)
    box(dd,cx-w/2,y,w,h,fill=rgb('#1B2142'),border=col,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-w/2-6,y-8,w+12,10,fill=col,border=DARK,bw=2)
def heap(dd,cx,y,nw,nb,r=4.2,perrow=10,seed=3):
    rnd=random.Random(seed); n=nw+nb; items=[True]*nw+[False]*nb; rnd.shuffle(items)
    rows=(n+perrow-1)//perrow
    for i,wh in enumerate(items):
        rr,cc=divmod(i,perrow); 
        x=cx-(perrow-1)*(2*r+1)/2+cc*(2*r+1)+(r if rr%2 else 0)*0
        yy=y-rr*(2*r+0.8)
        ball(dd,x,yy,r,wh)
def inurn(dd,cx,y,w,h,nw,nb,r=3.6,seed=5,show_white_only=False):
    perrow=int((w-10)/(2*r+1))
    heap(dd,cx,y+h-r-4,nw,nb,r,perrow,seed)
def bars(dd,cx,y):
    box(dd,cx-70,y,140,110,fill=rgb('#0D1226'),border=GREY,bw=3)
    for i in range(5): box(dd,cx-56+i*28,y,8,110,fill=GREY)
def padlock(dd,cx,y,open_=False,col=GOLD):
    box(dd,cx-20,y+22,40,32,fill=col,border=DARK,bw=3,shadow=(3,3,BLACK))
    if open_:
        line(dd,(cx+14,y+22),(cx+14,y+6),CREAM,5); line(dd,(cx+14,y+6),(cx+2,y-2),CREAM,5) if False else None
        line(dd,(cx+14,y+6),(cx+14,y),CREAM,5); line(dd,(cx+14,y),(cx-2,y),CREAM,5)
    else:
        line(dd,(cx-12,y+22),(cx-12,y+6),CREAM,5); line(dd,(cx+12,y+22),(cx+12,y+6),CREAM,5); line(dd,(cx-12,y+6),(cx+12,y+6),CREAM,5)
    disc(dd,cx,y+36,4,DARK)
def face(dd,cx,y,blind=True):
    disc(dd,cx,y,24,DARK); disc(dd,cx,y,22,rgb('#F2C9A0'))
    if blind: box(dd,cx-24,y-9,48,12,fill=rgb('#111111'))
    box(dd,cx-8,y+10,16,3,fill=rgb('#7B3F2B'))
HEADS_={'s1':[('Tu es ',CREAM),('prisonnier',CORAL)],
 's2':[('50 ',CREAM),('blanches',CREAM),(', 50 ',CREAM),('noires',GREY)],
 's3':[('Et ',CREAM),('2 urnes',GOLD)],
 's4':[('Tu répartis ',CREAM),('comme tu veux',GOLD)],
 's5':[('Le gardien choisit ',CREAM),('au hasard',CORAL)],
 's6':[('Tu pioches ',CREAM),('les yeux bandés',CYAN)],
 's7':[('Blanche',GOLD),(' : tu es ',CREAM),('libre',GRN)],
 'q':[('Comment ',CREAM),('répartir',GOLD),(NB+'?',CREAM)],
 'r0':[('Une ',CREAM),('seule blanche',GOLD),(' seule',CREAM)],
 'r1':[('Urne 1 : ',CREAM),('libre à coup sûr',GRN)],
 'r2':[('Urne 2 : ',CREAM),('presque 1 sur 2',CYAN)],
 'r3':[('Au total : ',CREAM),('environ 75 %',GOLD)],
 'r4':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','s7','q')
UA=84; UB=228
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            bars(dd,cx,150); padlock(dd,cx,196)
            tagc(dd,cx,364,'TU ES ENFERMÉ',CORAL)
        elif key=='s2':
            if lt>0.2: heap(dd,cx-72,262,50,0,5,8,seed=2)
            if lt>0.9: tile(dd,cx-130,274,116,44,'50',CREAM,20)
            if lt>1.4: heap(dd,cx+72,262,0,50,5,8,seed=4)
            if lt>1.9: tile(dd,cx+14,274,116,44,'50',GREY,20)
            tagc(dd,cx,364,'50 BLANCHES ET 50 NOIRES',GOLD)
        elif key=='s3':
            urn(dd,UA,190); urn(dd,UB,190)
            if lt>0.4: T(dd,'URNE 1',UA,150,14,'press',10,CREAM,align='c'); T(dd,'URNE 2',UB,150,14,'press',10,CREAM,align='c')
            tagc(dd,cx,364,'DEUX URNES',GOLD)
        elif key=='s4':
            urn(dd,UA,170); urn(dd,UB,170)
            if lt>0.5: inurn(dd,UA,170,96,96,int(min(lt-0.5,2)*7),int(min(lt-0.5,2)*3),seed=1)
            if lt>0.8: inurn(dd,UB,170,96,96,int(min(lt-0.8,2)*9),int(min(lt-0.8,2)*9),seed=6)
            if lt>2.3: stamp(dd,cx,306,'AUCUNE URNE VIDE',CORAL,10)
            tagc(dd,cx,364,'TU RÉPARTIS COMME TU VEUX',GOLD)
        elif key=='s5':
            pick=int(lt*4)%2
            urn(dd,UA,170,ring=(CORAL if pick==0 else None)); urn(dd,UB,170,ring=(CORAL if pick==1 else None))
            inurn(dd,UA,170,96,96,12,12,seed=1); inurn(dd,UB,170,96,96,38,38,seed=6)
            T(dd,'?',cx,214,40,'press',30,GOLD,align='c',shadow=(3,3,BLACK))
            if lt>1.6: stamp(dd,cx,306,'AU HASARD',CORAL,12)
            tagc(dd,cx,364,'UNE URNE AU HASARD',CORAL)
        elif key=='s6':
            urn(dd,cx+50,190,w=96,h=96); inurn(dd,cx+50,190,96,96,26,26,seed=2)
            face(dd,cx-70,230)
            by=170-int(min(lt,1.5)*14)
            if lt>0.4: ball(dd,cx+50,by,8,True)
            if lt>0.4: arrow_d(dd,cx+50,120+0,26,GOLD) if False else None
            tagc(dd,cx,364,'LES YEUX BANDÉS',CYAN)
        elif key=='s7':
            ball(dd,cx-60,200,26,True); padlock(dd,cx+60,172,open_=True,col=GRN)
            if lt>0.5: stamp(dd,cx,300,'TU ES LIBRE !',GRN,12)
            tagc(dd,cx,364,'BLANCHE = LIBRE',GRN)
        elif key=='q':
            urn(dd,cx-46,126,w=60,h=52); urn(dd,cx+46,126,w=60,h=52)
            qm(dd,cx,108,t,GOLD,26) if False else None
            if lt>1.4: opt(dd,196,'A','MOITIÉ-MOITIÉ',CORAL,11)
            if lt>2.68: opt(dd,244,'B','BLANCHES ENSEMBLE',GOLD,10)
            if lt>4.1: opt(dd,292,'C','UNE BLANCHE SEULE',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key in ('r0','r1','r2'):
            ra=GRN if key=='r1' else None; rb=CYAN if key=='r2' else None
            urn(dd,UA,162,ring=ra); urn(dd,UB,162,ring=rb)
            T(dd,'URNE 1',UA,128,14,'press',10,CREAM,align='c'); T(dd,'URNE 2',UB,128,14,'press',10,CREAM,align='c')
            ball(dd,UA,162+96-8,5.5,True)
            inurn(dd,UB,162,96,96,49,50,r=3.6,seed=9)
            if key=='r0' and lt>1.0: stamp(dd,cx,300,'UNE SEULE BLANCHE',GOLD,10)
            if key=='r1' and lt>1.8: tile(dd,UA-44,282,88,42,'100 %',GRN,16)
            if key=='r2':
                if lt>1.0: tile(dd,UB-66,280,132,42,'49 / 99',CYAN,16)
                if lt>3.4: T(dd,'PRESQUE 1 SUR 2',UB,330,14,'press',10,CYAN,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,{'r0':'UNE BLANCHE SEULE, URNE 1','r1':'URNE 1 : LIBRE À COUP SÛR','r2':'URNE 2 : PRESQUE UNE CHANCE SUR DEUX'}[key],{'r0':GOLD,'r1':GRN,'r2':CYAN}[key])
        elif key=='r3':
            T(dd,'50 % + 25 %',cx,150,22,'press',17,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>0.7: line(dd,(cx-110,196),(cx+110,196),CREAM,3); tile(dd,cx-125,214,250,62,'ENV. 75 %',GOLD,24)
            if lt>2.3:
                T(dd,'AU LIEU DE 50 %',cx,300,18,'press',12,CORAL,align='c',shadow=(3,3,BLACK))
                line(dd,(cx-90,306),(cx+90,306),RED,2) if False else None
            tagc(dd,cx,364,'ENVIRON 3 CHANCES SUR 4',GOLD)
        elif key=='r4':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#128'
    def fn(lay,dd):
        T(dd,'UNE BILLE BLANCHE',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ET TU ES LIBRE ?',SW/2,52,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        urn(dd,SW/2-70,196,w=100,h=92); urn(dd,SW/2+70,196,w=100,h=92)
        inurn(dd,SW/2-70,196,100,92,13,13,seed=1); inurn(dd,SW/2+70,196,100,92,13,13,seed=6)
        qm(dd,SW/2,128,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="COMMENT RÉPARTIR LES BILLES ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e127.py','w').write(head(127)+body127+tl(127,'#128','ENREGISTRE CETTE ÉNIGME'))
open('render_e128.py','w').write(head(128)+body128+tl(128,'#129','ENVOIE-LA À QUELQU’UN'))

b=open('build_e126.py').read()
def mkbuild(n,story,ans,order,whs,chimes):
    s=b.replace('126',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    s=s.replace("chime(T['r0']);chime(T['r6']);thump(T['r0']+0.25);","chime(T['r0']);chime(T['%s']);thump(T['r0']+0.25);"%chimes)
    assert chimes in s and 'render_e%d'%n in s
    return s
st127=[('s1',3.08),('s2',6.50),('s3',9.00),('s4',10.94),('q',14.72)]
an127=[('r0',0.0),('r1',3.66),('r2',7.22),('r3',11.66),('r4',14.0),('r5',17.34),('r6',21.94)]
st128=[('s1',2.90),('s2',4.12),('s3',6.90),('s4',8.06),('s5',12.08),('s6',14.72),('s7',17.04),('q',18.76)]
an128=[('r0',0.0),('r1',3.68),('r2',6.66),('r3',11.74),('r4',15.62)]
def order(st,an): return ['cover']+[k for k,_ in st]+['dec','cd']+[k for k,_ in an]+['e0','e1','e2','e3']
def wh(st,an): return [k for k,_ in st[1:]]+[k for k,_ in an[1:]]
open('build_e127.py','w').write(mkbuild(127,st127,an127,order(st127,an127),wh(st127,an127),'r3'))
open('build_e128.py','w').write(mkbuild(128,st128,an128,order(st128,an128),wh(st128,an128),'r3'))
for n in (127,128):
    open(f'mux_e{n}.sh','w').write(open('mux_e126.sh').read().replace('126',str(n)))
    open(f'music_e{n}.py','w').write(open('music_e126.py').read().replace('126',str(n)))
print('ok')
