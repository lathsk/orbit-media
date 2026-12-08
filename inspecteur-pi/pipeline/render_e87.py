from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#087'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB='\u00a0'
ANT_A=rgb('#FF7A59'); ANT_B=rgb('#8FE3FF'); RUL=rgb('#E8C98A'); RULD=rgb('#B58A4A')
ANT=['.............X..X.',
     '..............XX..',
     '..XXXX.......XXXX.',
     '.XXXXXX.XX..XXXXXX',
     'XXXXXXXXXXXXXXXEXX',
     '.XXXXXXXXXX..XXXXX',
     '..XXXX.XXXX...XXX.',
     '......X.X..X......',
     '.....X..X...X.....',
     '....XX..XX..XX....']
ANT2=ANT[:7]+['.......X.XX.......','.......X.X.X......','......XX.XX.XX....']
def ant(dd,x,feet,col,d=1,k=2.2,t=0.0,walk=True):
    rows=ANT2 if walk and int(t*8+x*0.05)%2 else ANT
    if d<0: rows=[r[::-1] for r in rows]
    c=k*14.0/18
    sprite(dd,rows,{'X':'#%02X%02X%02X'%col,'E':'#10142A'},x-9*c,feet-10*c,c,18)
def chrono(dd,cx,cy,r,sec):
    box(dd,cx-7,cy-r-14,14,10,fill=CORAL,border=DARK,bw=2); disc(dd,cx,cy,r+5,STEEL); disc(dd,cx,cy,r,CREAM)
    for i in range(12):
        a=i*math.pi/6
        dd.line([((cx+(r-8)*math.sin(a))*S,(cy-(r-8)*math.cos(a))*S),((cx+(r-2)*math.sin(a))*S,(cy-(r-2)*math.cos(a))*S)],fill=DARK,width=2*S)
    a=sec*math.pi/30
    if sec>0.5: dd.pieslice([(cx-r+10)*S,(cy-r+10)*S,(cx+r-10)*S,(cy+r-10)*S],-90,-90+min(359.9,sec*6),fill=rgb('#FFD23F'))
    dd.line([(cx*S,cy*S),((cx+(r-7)*math.sin(a))*S,(cy-(r-7)*math.cos(a))*S)],fill=RED,width=3*S)
    disc(dd,cx,cy,4,DARK)
def ruler(dd,y,x0=26,x1=286,lab=True):
    box(dd,x0,y,x1-x0,16,fill=RUL,border=RULD,bw=2)
    for i in range(21):
        x=x0+2+i*(x1-x0-5)/20
        box(dd,x,y+2,1,8 if i%5==0 else 4,fill=RULD)
    if lab: pass
def ghosts(starts,dirs,t,speed,x0,x1):
    """modèle exact : des fantômes qui se traversent ; les fourmis réelles gardent leur ordre"""
    g=[(x+d*speed*t,d) for x,d in zip(starts,dirs)]
    return sorted(g)
def crowd(dd,y,t,starts,dirs,speed=34,k=2.0,x0=26,x1=286,wrap=False):
    pos=ghosts(starts,dirs,t,speed,x0,x1)
    for i,(x,d) in enumerate(pos):
        if x0<=x<=x1: ant(dd,x,y,ANT_A if i%2==0 else ANT_B,d,k,t)
        else:
            over=(x0-x) if x<x0 else (x-x1)
            fy=y+over*over*0.12+over*0.6
            if fy<350: ant(dd,x,fy,ANT_A if i%2==0 else ANT_B,d,k,t)
def pair(dd,y,u,mode,k=3.2,t=0.0,names=False,cx=156):
    """u de 0 à 1, choc à u=0.5. Les deux modes occupent les mêmes places (hors instant du choc)."""
    g=24; v=u-0.5
    if mode=='bounce':
        a=cx-g/2-abs(v)*150; b=cx+g/2+abs(v)*150
        da=1 if v<0 else -1; db=-da
    else:
        e=v*150+g/2*max(-1,min(1,v/0.1))
        a=cx+e; b=cx-e; da=1; db=-1
    ant(dd,a,y,ANT_A,da,k,t); ant(dd,b,y,ANT_B,db,k,t)
    if names:
        T(dd,'A',a,y-7*k-18,14,'press',12,ANT_A,align='c'); T(dd,'B',b,y-7*k-18,14,'press',12,ANT_B,align='c')
ST=[34,52,74,92,118,136,160,182,204,226,246,272]
DI=[1,-1,1,1,-1,1,-1,-1,1,-1,1,-1]
HEADS_={'s1':[('Une règle ',CREAM),('d’un mètre',GOLD)],
 's2':[('Chacune part à ',CREAM),('gauche ou droite',CYAN)],
 's3':[('Toutes marchent à ',CREAM),('1 m par minute',GOLD)],
 's4':[('Elles se cognent : ',CREAM),('demi-tour',CORAL)],
 's5':[('Au bout, elles ',CREAM),('tombent',CORAL)],
 'q':[('Au pire, la règle est ',CREAM),('vide en combien',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('1 minute',GOLD),(NB+'!',CREAM)],
 'r1':[('Elles se cognent et ',CREAM),('repartent',CORAL)],
 'r2':[('Imagine qu’elles se ',CREAM),('traversent',CYAN)],
 'r3':[('Tu vois ',CREAM),('la même chose',GOLD)],
 'r4':[('Seuls leurs ',CREAM),('noms',CORAL),(' changent',CREAM)],
 'r5':[('Elle marche ',CREAM),('1 mètre au maximum',GOLD)],
 'r6':[('En ',CREAM),('1 minute',GOLD),(', tout est tombé',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            insp(dd,cx,252,t,6.0)
            ruler(dd,280)
            dim_y=312
            box(dd,26,dim_y,260,3,fill=GOLD); box(dd,26,dim_y-6,3,15,fill=GOLD); box(dd,283,dim_y-6,3,15,fill=GOLD)
            T(dd,'1 m',cx,322,19,'press',16,GOLD,align='c')
            tagc(dd,cx,364,'ET 100 FOURMIS DESSUS',CORAL)
        elif key=='s2':
            ruler(dd,262)
            for i,(x,d) in enumerate(((52,-1),(104,1),(156,1),(208,-1),(260,1))):
                c=ANT_A if i%2==0 else ANT_B
                ant(dd,x,262,c,d,2.6,t)
                y=196+int(math.sin(t*5+i)*4)
                if d>0: arrow_r(dd,x-14,y,30,GOLD)
                else:
                    box(dd,x-10,y-2,24,5,fill=GOLD); dd.polygon([((x-9)*S,(y-7)*S),((x-9)*S,(y+8)*S),((x-16)*S,(y+0.5)*S)],fill=GOLD)
            qm(dd,cx,106,t,CREAM,30)
            tagc(dd,cx,364,'CHACUNE AU HASARD',CYAN)
        elif key=='s3':
            chrono(dd,cx,170,54,(lt*20)%60)
            ruler(dd,292)
            p=(lt*0.22)%1.0
            ant(dd,40+232*p,292,ANT_A,1,3.0,t)
            T(dd,'1 m = 1 min',cx,326,17,'press',14,GOLD,align='c')
            tagc(dd,cx,364,'TOUTES À LA MÊME VITESSE',GOLD)
        elif key=='s4':
            u=(lt*0.55)%1.0
            ruler(dd,262)
            pair(dd,262,u,'bounce',4.0,t)
            if 0.45<u<0.68: stamp(dd,cx,150,'BOUM !',GOLD,18)
            tagc(dd,cx,364,'ET ELLES REPARTENT',CORAL)
        elif key=='s5':
            ruler(dd,200,66,246)
            for i,(x,d) in enumerate(((100,-1),(212,1),(150,-1),(164,1))):
                v=x+d*(lt*38+(0 if i<2 else -6))
                c=ANT_A if i%2==0 else ANT_B
                if 66<=v<=246: ant(dd,v,200,c,d,2.8,t)
                else:
                    o=(66-v) if v<66 else (v-246)
                    vx=(66-min(o,34)) if v<66 else (246+min(o,34))
                    fy=200+o*o*0.05+o*0.8
                    if fy<346: ant(dd,vx,fy,c,d,2.8,t)
            tagc(dd,cx,364,'POUR DE BON',CORAL)
        elif key=='q':
            ruler(dd,200)
            for i,x in enumerate(ST[::2]+[262]):
                x2=x+DI[i]*math.sin(t*4+i)*5
                ant(dd,x2,200,ANT_A if i%2==0 else ANT_B,DI[i] if math.cos(t*4+i)>0 else -DI[i],2.4,t)
            chrono(dd,cx,276,38,(t*30)%60)
            qm(dd,56,254,t,GOLD,34); qm(dd,256,254,t+0.5,GOLD,34)
            T(dd,'100 FOURMIS',cx,124,24,'press',18,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TON TEMPS',GOLD)
        elif key=='r0':
            chrono(dd,cx,180,60,min(60,lt*45))
            if lt>0.7: stamp(dd,cx,274,'1 MINUTE',GOLD,24)
            ruler(dd,316)
            if blink(t): star(dd,48,132,t,5); star(dd,266,212,t+1,5)
            tagc(dd,cx,364,'JAMAIS PLUS',GOLD)
        elif key=='r1':
            u=min(0.97,(lt*0.38)%1.25)
            ruler(dd,250)
            pair(dd,250,u,'bounce',4.0,t,names=True)
            if 0.45<u<0.66: stamp(dd,cx,136,'BOUM !',GOLD,18)
            tagc(dd,cx,364,'LA VRAIE SCÈNE',CORAL)
        elif key=='r2':
            u=min(0.97,(lt*0.42)%1.25)
            ruler(dd,250)
            pair(dd,250,u,'cross',4.0,t,names=True)
            tagc(dd,cx,364,'COMME DES FANTÔMES',CYAN)
        elif key=='r3':
            u=min(0.97,(lt*0.55)%1.15)
            lbl(dd,cx,92,'ELLES REBONDISSENT',CORAL,11)
            ruler(dd,174); pair(dd,174,u,'bounce',3.0,t)
            lbl(dd,cx,214,'ELLES SE TRAVERSENT',CYAN,11)
            ruler(dd,296); pair(dd,296,u,'cross',3.0,t)
            box(dd,24,200,264,3,fill=STEEL)
            T(dd,'=',cx,320,28,'press',24,GOLD,align='c')
            tagc(dd,cx,364,'MÊMES PLACES AU MÊME MOMENT',GOLD)
        elif key=='r4':
            lbl(dd,cx,92,'APRÈS LE CHOC',GOLD,11)
            lbl(dd,cx,128,'REBOND',CORAL,11)
            ruler(dd,190)
            ant(dd,86,190,ANT_A,-1,3.4,t); ant(dd,226,190,ANT_B,1,3.4,t)
            T(dd,'A',86,146,16,'press',14,ANT_A,align='c'); T(dd,'B',226,146,16,'press',14,ANT_B,align='c')
            lbl(dd,cx,232,'TRAVERSÉE',CYAN,11)
            ruler(dd,296)
            ant(dd,86,296,ANT_B,-1,3.4,t); ant(dd,226,296,ANT_A,1,3.4,t)
            T(dd,'B',86,252,16,'press',14,ANT_B,align='c'); T(dd,'A',226,252,16,'press',14,ANT_A,align='c')
            tagc(dd,cx,364,'MÊMES PLACES, AUTRES NOMS',CORAL)
        elif key=='r5':
            ruler(dd,214)
            p=ease(min(1,max(0,(lt-0.2)/2.0)))
            x=30+250*p
            box(dd,30,246,max(2,x-30),6,fill=GOLD)
            ant(dd,x,214,ANT_A,1,3.4,t)
            box(dd,28,236,3,26,fill=CREAM); box(dd,281,236,3,26,fill=CREAM)
            T(dd,'1 m MAX',cx,276,24,'press',20,GOLD,align='c')
            chrono(dd,cx,136,32,60*p)
            tagc(dd,cx,364,'D’UN BOUT À L’AUTRE : 1 MIN',GOLD)
        elif key=='r6':
            ruler(dd,240)
            chrono(dd,cx,150,44,60)
            stamp(dd,cx,214,'PLUS RIEN !',GOLD,16)
            insp(dd,cx,350,t,3.6)
            if lt<2.4: B.confetti(dd,t,t-lt)
            tagc(dd,cx,364,'PEU IMPORTE LEUR NOMBRE',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#087'
    def fn(lay,dd):
        T(dd,'100 FOURMIS',SW/2,10,48,'anton',42,CORAL,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ELLES TOMBENT QUAND ?',SW/2,60,32,'anton',25,CREAM,sp=1,align='c',shadow=(3,3,BLACK))
        # trois règles pleines de fourmis qui se cognent
        for j,y in enumerate((150,214,278)):
            ruler(dd,y,44,268)
            for i in range(6):
                xx=64+i*37+math.sin(t*5+i*1.9+j*2.3)*7
                ant(dd,xx,y,ANT_A if (i+j)%2==0 else ANT_B,1 if math.cos(t*5+i*1.9+j*2.3)>0 else -1,2.4,t)
        qm(dd,22,190,t,GOLD,30); qm(dd,292,190,t+0.4,GOLD,30)
        T(dd,'ELLES SE COGNENT !',SW/2,318,20,'press',13,GOLD,align='c')
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LA RÉPONSE TIENT EN UN MOT"; txt="LA RÉPONSE VA TE SURPRENDRE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#088','ENREGISTRE L’ÉNIGME')
