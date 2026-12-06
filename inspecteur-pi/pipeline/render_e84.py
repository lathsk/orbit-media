from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#084'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB=' '
BOY=rgb('#4DA3FF'); GIRL=rgb('#FF7AB6')
def kid(dd,cx,y,boy,k=1.0,dim=False):
    c=DIM if dim else (BOY if boy else GIRL)
    box(dd,cx-9*k,y+16*k,18*k,18*k,fill=c,border=DARK,bw=2)          # corps
    box(dd,cx-8*k,y,16*k,16*k,fill=rgb('#F3D2B0') if not dim else DIM,border=DARK,bw=2)  # tête
    box(dd,cx-8*k,y,16*k,5*k,fill=rgb('#5A3A22') if boy else rgb('#C0451F'),border=None)  # cheveux
    if not boy:
        box(dd,cx-12*k,y+1*k,5*k,7*k,fill=GIRL,border=DARK,bw=1); box(dd,cx+7*k,y+1*k,5*k,7*k,fill=GIRL,border=DARK,bw=1)
    box(dd,cx-5*k,y+8*k,3*k,3*k,fill=DARK); box(dd,cx+2*k,y+8*k,3*k,3*k,fill=DARK)
def house(dd,cx,y,col=CORAL,k=1.0):
    box(dd,cx-20*k,y+16*k,40*k,28*k,fill=CREAM,border=DARK,bw=2)
    dd.polygon([((cx-26*k)*S,(y+17*k)*S),((cx+26*k)*S,(y+17*k)*S),(cx*S,(y-4*k)*S)],fill=col,outline=DARK,width=2*S)
    box(dd,cx-5*k,y+28*k,10*k,16*k,fill=DARK)
def dots(dd,x0,y0,cols,rows_,n,dx=6.2,cb=None):
    # grille de n points (cols colonnes) ; cb(i)->couleur
    for i in range(n):
        r_,c_=divmod(i,cols)
        box(dd,x0+c_*dx,y0+r_*dx,4,4,fill=cb(i))
HEADS_={'s1':[('Dans un village, ',CREAM),('chaque famille',GOLD)],
 's2':[('Elle veut ',CREAM),('un garçon',BOY)],
 's3':[('Puis elle ',CREAM),('s’arrête',CORAL)],
 's4':[('Chaque naissance : ',CREAM),('50/50',GOLD)],
 's5':[('Des années plus tard',CREAM),(NB+'?',CREAM)],
 'q':[('Qui est ',CREAM),('plus nombreux',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('autant',GOLD),(NB+'!',CREAM)],
 'r1':[('Prends ',CREAM),('1000 familles',GOLD)],
 'r2':[('1000 bébés : ',CREAM),('500',BOY),(' et ',CREAM),('500',GIRL)],
 'r3':[('Les ',CREAM),('500',GIRL),(' continuent',CREAM)],
 'r4':[('Puis ',CREAM),('125',BOY),(' et ',CREAM),('125',GIRL),(', etc.',CREAM)],
 'r5':[('Au total : ',CREAM),('1000',BOY),(' et ',CREAM),('1000',GIRL)],
 'r6':[('Un ',CREAM),('pile ou face',GOLD),(' à chaque fois',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            for i,x in enumerate((62,156,250)):
                house(dd,x,150,(CORAL,CYAN,GOLD)[i],1.3)
            box(dd,20,222,272,5,fill=STEEL)
            kid(dd,cx-24,240,True,1.5); kid(dd,cx+24,240,False,1.5)
            tagc(dd,cx,364,'UN VILLAGE, DES FAMILLES',GOLD)
        elif key=='s2':
            house(dd,48,120,CORAL,1.2)
            seq=[False,False,True]
            for i,b in enumerate(seq):
                if lt>0.3+i*0.9: kid(dd,100+i*58,170,b,1.6)
            if lt>0.3+2*0.9: T(dd,'!',100+2*58,130,30,'press',22,GOLD,align='c')
            tagc(dd,cx,364,'ELLE VEUT UN GARÇON',BOY)
        elif key=='s3':
            kid(dd,cx,150,True,2.4); stamp(dd,cx,274,'STOP',RED,22)
            tagc(dd,cx,364,'LA FAMILLE S’ARRÊTE',CORAL)
        elif key=='s4':
            kid(dd,84,130,True,2.4); kid(dd,228,130,False,2.4)
            numcard(dd,84,230,'50 %',BOY,20); numcard(dd,228,230,'50 %',GIRL,20)
            T(dd,'OU',cx,160,22,'press',16,CREAM,align='c')
            tagc(dd,cx,364,'UNE CHANCE SUR DEUX',GOLD)
        elif key=='s5':
            for i,x in enumerate((50,110,170,230)):
                house(dd,x,130+(i%2)*40,(CORAL,CYAN,GOLD,CORAL)[i],0.9)
            for i in range(10): kid(dd,34+i*27,270+(i%2)*8,i%3==0,0.9)
            qm(dd,cx,222,t,GOLD,30)
            tagc(dd,cx,364,'DES ANNÉES PLUS TARD',GOLD)
        elif key=='q':
            opts=[('PLUS DE GARÇONS',BOY),('PLUS DE FILLES',GIRL),('AUTANT',GOLD)]
            for i,(tx,c) in enumerate(opts):
                y=118+i*66; box(dd,24,y,264,52,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
                T(dd,tx,cx,y+19,16,'press',12,c,align='c')
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            kid(dd,84,150,True,2.4); kid(dd,228,150,False,2.4)
            T(dd,'=',cx,170,40,'press',32,GOLD,align='c',shadow=(4,4,BLACK))
            if lt>0.7: numcard(dd,cx,262,'AUTANT',GOLD,26)
            if blink(t): star(dd,30,110,t,5); star(dd,282,110,t+1,5)
            tagc(dd,cx,364,'PAS PLUS DE FILLES',GOLD)
        elif key=='r1':
            dots(dd,24,118,40,25,1000,6.6,lambda i:CREAM)
            if lt>0.2: numcard(dd,cx,296,'1000 FAMILLES',GOLD,16)
            tagc(dd,cx,364,'MILLE FAMILLES',GOLD)
        elif key=='r2':
            sp=lt>1.5
            def cb(i):
                if not sp: return CREAM
                return BOY if i<500 else GIRL
            dots(dd,24,118,40,25,1000,6.6,cb)
            if lt>1.55: numcard(dd,84,296,'500 G',BOY,16)
            if lt>2.5: numcard(dd,228,296,'500 F',GIRL,16)
            tagc(dd,cx,364,'PREMIÈRES NAISSANCES',GOLD)
        elif key=='r3':
            sp=lt>1.7
            def cb(i):
                if i<500: return DIM
                return (BOY if i<750 else GIRL) if sp else GIRL
            dots(dd,24,118,40,25,1000,6.6,cb)
            if lt>1.85: numcard(dd,84,296,'250 G',BOY,16)
            if lt>3.1: numcard(dd,228,296,'250 F',GIRL,16)
            tagc(dd,cx,364,'LES FAMILLES DE FILLES',GIRL)
        elif key=='r4':
            rowsv=[('250','250'),('125','125'),('62','62'),('31','31')]
            for i,(a,b) in enumerate(rowsv):
                if lt<i*0.7: continue
                y=118+i*54
                numcard(dd,84,y,a,BOY,18); numcard(dd,228,y,b,GIRL,18)
            if lt>2.4: T(dd,'...',cx,340,22,'press',18,CREAM,align='c')
            tagc(dd,cx,364,'ET AINSI DE SUITE',GOLD)
        elif key=='r5':
            kid(dd,84,118,True,1.8); kid(dd,228,118,False,1.8)
            numcard(dd,80,196,'1000',BOY,20); numcard(dd,232,196,'1000',GIRL,20)
            T(dd,'=',cx,203,26,'press',20,GOLD,align='c')
            B.confetti(dd,t,t-lt)
            tagc(dd,cx,364,'EXACTEMENT AUTANT',GOLD)
        elif key=='r6':
            sq=abs(math.cos(t*7)) if lt<2.6 else 1.0
            coin(dd,cx,206,64,'P' if lt>=2.6 else ('P' if int(t*7/math.pi)%2 else 'F'),sq)
            tagc(dd,cx,364,'LA PIÈCE NE CHANGE PAS',GOLD)
        elif key=='r8':
            bx=cx-46; by=150; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            if blink(t): arrow_r(dd,cx-20,262,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#084'
    def fn(lay,dd):
        T(dd,'PLUS DE GARÇONS',SW/2,12,32,'anton',23,BOY,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'OU DE FILLES ?',SW/2,46,40,'anton',32,GIRL,sp=1,align='c',shadow=(3,3,BLACK))
        for i,x in enumerate((62,156,250)): house(dd,x,126,(CORAL,CYAN,GOLD)[i],1.2)
        kid(dd,90,232,True,3.0); kid(dd,222,232,False,3.0)
        qm(dd,SW/2,236,t,GOLD,36)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="UN GARÇON, ET ON S’ARRÊTE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^(\u00a0[?!]|,)',tx)
        if m and out:
            out[-1]=(out[-1][0]+m.group(1),out[-1][1]); tx=tx[m.end():]
        if tx: out.append((tx,c))
    return out
HEADS={k:_glue(v) for k,v in HEADS_.items()}

story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def make_decide2():
    ns=dict(vars(R14))
    src=inspect.getsource(R14.decide).replace('COMMENTE TON PLAN','RÉPONDS EN COMMENTAIRE').replace("[('Écris ton idée en ',CREAM),('commentaire',CORAL),(' !',CREAM)]","[('Écris ta ',CREAM),('réponse',CORAL),(' en commentaire !',CREAM)]").replace('def decide','def decide_')
    exec(src,ns)
    return lambda n,t,ft=None: ns['decide_'](n,t,ft)
def make_end2(num_next,pill):
    ns=dict(vars(R14))
    src=inspect.getsource(R14.end).replace("bulb(d,262,150,True,k=1.3,t=t,gk=1.0)","star(d,262,176,t,8)").replace("'#010 >>'","'%s >>'"%num_next).replace("'PARTAGE LA VIDÉO À UN AMI'",repr(pill)).replace('def end','def end_')
    ns['star']=star
    exec(src,ns)
    return lambda level,t: ns['end_'](level,t)
decide=make_decide2()
end=make_end2('#085','ENVOIE-LA À QUELQU’UN')
