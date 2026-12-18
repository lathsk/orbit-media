from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#107'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

METAL=rgb('#9AA6BF'); HOT=rgb('#FF6A3D'); HOLE=rgb('#0B0F1C')
FL1=rgb('#FF7A2E'); FL2=rgb('#FFD23F'); FL3=rgb('#FFF3B0')
def mixc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def ring(dd,cx,cy,R,r,col=METAL,edge=DARK):
    disc(dd,cx,cy,R,col,edge,3); disc(dd,cx,cy,r,HOLE,edge,3)
    disc(dd,cx-R*0.55,cy-R*0.55,max(3,R*0.07),CREAM)
def flame(dd,cx,y,t,k=1.0):
    fl=math.sin(t*14)*3*k; w=30*k; h=50*k
    poly(dd,[(cx-w,y),(cx-w*0.75,y-h*0.45),(cx-6*k+fl,y-h*0.5),(cx+fl*1.6,y-h),(cx+9*k+fl,y-h*0.5),(cx+w*0.75,y-h*0.45),(cx+w,y)],FL1)
    w2=w*0.62; h2=h*0.66
    poly(dd,[(cx-w2,y),(cx-w2*0.7,y-h2*0.45),(cx-3*k+fl,y-h2*0.5),(cx+fl*1.2,y-h2),(cx+6*k+fl,y-h2*0.5),(cx+w2*0.7,y-h2*0.45),(cx+w2,y)],FL2)
    w3=w*0.3; h3=h*0.33
    poly(dd,[(cx-w3,y),(cx,y-h3),(cx+w3,y)],FL3)
def rad_arrows(dd,cx,cy,R,col=GOLD,w=4):
    for a in (45,135,225,315,0,90,180,270):
        c=math.cos(math.radians(a)); s_=math.sin(math.radians(a))
        line(dd,(cx+c*(R+6),cy+s_*(R+6)),(cx+c*(R+22),cy+s_*(R+22)),col,w)
        poly(dd,[(cx+c*(R+30),cy+s_*(R+30)),(cx+c*(R+16)-s_*7,cy+s_*(R+16)+c*7),(cx+c*(R+16)+s_*7,cy+s_*(R+16)-c*7)],col)
HEADS_={'s1':[('Un ',CREAM),('anneau de métal',GOLD)],
 's2':[('On le pose ',CREAM),('sur la flamme',CORAL)],
 's3':[('Le métal chauffe, ',CREAM),('il se dilate',GOLD)],
 'q':[('Que devient ',CREAM),('le trou',GOLD),(NB+'?',CREAM)],
 'r0':[('Le trou ',CREAM),('grandit',CORAL),(NB+'!',CREAM)],
 'r1':[('Tout l’anneau ',CREAM),('se dilate',GOLD)],
 'r2':[('Comme une photo ',CREAM),('agrandie',CYAN)],
 'r3':[('Chaque morceau ',CREAM),('s’écarte',GOLD)],
 'r4':[('Le cercle entier ',CREAM),('s’élargit',CORAL)],
 'r5':[('Couvercle coincé\u00a0? ',CREAM),('Eau chaude',CYAN)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            ring(dd,cx,196,78,28)
            insp(dd,cx,346,t,2.6) if False else None
            lbl(dd,cx,300,'MÉTAL FROID',CYAN,11)
            tagc(dd,cx,364,'UN ANNEAU AVEC UN TROU',GOLD)
        elif key=='s2':
            ring(dd,cx,150,66,24,mixc(METAL,HOT,min(1,lt/3.0)))
            flame(dd,cx,320,t,1.5)
            tagc(dd,cx,364,'ON LE CHAUFFE',CORAL)
        elif key=='s3':
            p=min(1,lt/1.5); R=70+8*p
            ring(dd,cx,190,R,26,mixc(METAL,HOT,p))
            if lt>0.5: rad_arrows(dd,cx,190,R,GOLD,4)
            if lt>1.0: stamp(dd,cx,322,'CHAUD = DILATÉ',GOLD,12)
            tagc(dd,cx,364,'LE MÉTAL SE DILATE',GOLD)
        elif key=='q':
            ring(dd,cx,150,60,22,HOT)
            if blink(t): qm(dd,cx,128,t,CORAL,22)
            for i,(l,txt,col) in enumerate((('A','RÉTRÉCIT',CORAL),('B','RESTE PAREIL',GOLD),('C','GRANDIT',CYAN))):
                if lt>[1.8,3.3,5.0][i]:
                    y=236+i*40
                    box(dd,28,y,256,34,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,34,34,fill=col); T(dd,l,45,y+9,18,'press',14,DARK,align='c')
                    T(dd,txt,176,y+10,16,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            R,r=84,38
            ring(dd,cx,196,R,r,HOT)
            for i in range(28):
                a=2*math.pi*i/28
                if i%2==0: disc(dd,cx+26*math.cos(a),196+26*math.sin(a),2,CREAM)
            if lt>0.4: stamp(dd,cx,318,'RÉPONSE C',GOLD,15)
            tagc(dd,cx,364,'LE TROU GRANDIT',CYAN)
        elif key=='r1':
            ring(dd,82,190,44,16,CYAN); ring(dd,222,190,60,22,HOT)
            arrow_r(dd,118,190,34,GOLD) if False else None
            lbl(dd,82,258,'FROID',CYAN,11); lbl(dd,222,268,'CHAUD',CORAL,11)
            if lt>1.0: stamp(dd,cx,326,'TROU COMPRIS',GOLD,13)
            tagc(dd,cx,364,'TOUT S’AGRANDIT ENSEMBLE',GOLD)
        elif key=='r2':
            box(dd,16,176,96,96,fill=CARD,border=CREAM,bw=3); ring(dd,64,224,32,12,METAL)
            g=min(1,max(0,(lt-0.6)/1.0))
            wd=96+50*g
            box(dd,128,150,wd+8,wd+8,fill=CARD,border=CREAM,bw=3); ring(dd,128+(wd+8)/2,150+(wd+8)/2,32*wd/96,12*wd/96,METAL)
            lbl(dd,64,290,'PHOTO',CREAM,11)
            if lt>1.6: lbl(dd,205,318,'AGRANDIE',GOLD,11)
            tagc(dd,cx,364,'LE TROU SUIT LE MOUVEMENT',CYAN)
        elif key=='r3':
            R=54+min(1.0,lt/2.0)*22; n=24
            for i in range(n):
                a=2*math.pi*i/n+0.13
                x=cx+R*math.cos(a); y=196+R*math.sin(a)
                box(dd,x-8,y-8,16,16,fill=mixc(METAL,HOT,min(1,lt/2.0)),border=DARK,bw=2)
            if lt>0.6: lbl(dd,cx,196-6,'ESPACE',GOLD,10)
            tagc(dd,cx,364,'LES MORCEAUX S’ÉCARTENT',GOLD)
        elif key=='r4':
            ring(dd,cx,190,92,60,HOT)
            for i in range(36):
                a=2*math.pi*i/36
                if i%2==0: disc(dd,cx+40*math.cos(a),190+40*math.sin(a),2,CREAM)
            for a in (0,60,120,180,240,300):
                c=math.cos(math.radians(a)); s_=math.sin(math.radians(a))
                line(dd,(cx+c*42,190+s_*42),(cx+c*54,190+s_*54),GOLD,4)
            tagc(dd,cx,364,'LE TROU S’ÉLARGIT AUSSI',CORAL)
        elif key=='r5':
            box(dd,106,176,100,110,fill=rgb('#3A6A86'),border=CREAM,bw=3)
            lw=100+min(1.0,lt/2.5)*14
            box(dd,cx-lw/2,150,lw,28,fill=METAL,border=DARK,bw=3)
            for i in range(5):
                y=96+((t*70+i*30)%60)
                disc(dd,cx-30+i*15,y,4,rgb('#7FD0FF'))
            box(dd,cx-48,84,96,10,fill=HOT,border=DARK,bw=2)
            if lt>1.0:
                line(dd,(cx-lw/2-4,164),(cx-lw/2-26,164),GOLD,4); line(dd,(cx+lw/2+4,164),(cx+lw/2+26,164),GOLD,4)
            lbl(dd,cx,310,'LE COUVERCLE SE DESSERRE',CORAL,10)
            tagc(dd,cx,364,'ASTUCE DU BOCAL',CYAN)
        elif key=='r8':
            x=cx-38; y=120
            poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#107'
    def fn(lay,dd):
        T(dd,'ANNEAU CHAUFFÉ :',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE TROU ?',SW/2,50,52,'anton',42,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        ring(dd,SW/2,176,70,24,HOT)
        flame(dd,SW/2,296,t,1.1)
        qm(dd,SW/2,150,t,CORAL,24)
        B.band(lay,SH-60,56); d2_=ImageDraw.Draw(lay); txt="RÉTRÉCIT, PAREIL OU GRANDIT ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-40,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#108','ENREGISTRE CETTE ÉNIGME')
