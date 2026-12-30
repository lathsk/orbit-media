from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#132'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import math, random
GRN=rgb('#8FE3A0')
def tile(dd,x,y,w,h,txt,col,fs=14,fill=CARD,tc=None):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,tc or col,align='c')
def opt(dd,y,l,txt,col,fs=11):
    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
    T(dd,txt,180,y+13,16,'press',fs,CREAM,align='c')
def sendicon(dd,cx):
    bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
def savicon(dd,cx):
    x=cx-38; y=120
    poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
def clip(subj,clp):
    ar=sum(clp[i][0]*clp[(i+1)%len(clp)][1]-clp[(i+1)%len(clp)][0]*clp[i][1] for i in range(len(clp)))
    sg=1 if ar>0 else -1
    out=list(subj)
    for i in range(len(clp)):
        a=clp[i]; b=clp[(i+1)%len(clp)]
        inp=out; out=[]
        if not inp: break
        def side(p): return sg*((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))
        for j in range(len(inp)):
            p=inp[j]; q=inp[(j+1)%len(inp)]
            sp,sq=side(p),side(q)
            if sp>=0 or sq>=0:
                if sp>=0: out.append(p)
                if (sp>=0)!=(sq>=0):
                    f=sp/(sp-sq); out.append((p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f))
    return out
def fillp(dd,pts,col):
    if len(pts)>=3: poly(dd,pts,col)
def dline(dd,a,b,col,w,dash=6,gap=5):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); 
    if L<1: return
    ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L; d=0
    while d<L:
        e=min(d+dash,L); line(dd,(a[0]+ux*d,a[1]+uy*d),(a[0]+ux*e,a[1]+uy*e),col,w); d+=dash+gap

DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C')
def atile(dd,cx,y,txt,col,fs,h=None):
    w=len(txt)*fs+34; tile(dd,cx-w/2,y,w,h or int(fs*1.9),txt,col,fs)
def row(dd,cx,y,nums,cols,w=52,h=52,fs=24,gap=20,show=None):
    n=len(nums); tot=n*w+(n-1)*gap; x0=cx-tot/2
    for i,v in enumerate(nums):
        if show is not None and show[i] is False: continue
        tile(dd,x0+i*(w+gap),y,w,h,str(v),cols[i] if isinstance(cols,list) else cols,fs)
        if i<n-1 and (show is None or show[i+1]!=False): T(dd,'×',x0+i*(w+gap)+w+gap/2,y+h/2-9,18,'press',16,CREAM,align='c')
    return x0,tot
def grid(dd,cx,y,n,cell,col):
    x0=cx-n*cell/2
    for i in range(n):
        for j in range(n):
            box(dd,x0+j*cell+1,y+i*cell+1,cell-2,cell-2,fill=col,border=DARK,bw=1)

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

ICE=rgb('#CFF1FF')
def glass(dd,cx,top,w,h,wl,ice=0,dash=False):
    x0=cx-w/2
    box(dd,x0+2,wl,w-4,top+h-wl-1,fill=DCY)
    line(dd,(x0,top),(x0+4,top+h),CREAM,3); line(dd,(x0+w,top),(x0+w-4,top+h),CREAM,3); line(dd,(x0+4,top+h),(x0+w-4,top+h),CREAM,3)
    if ice>6:
        box(dd,cx-ice/2,wl-0.12*ice,ice,ice,fill=ICE,border=CYAN,bw=2)
def lvl(dd,cx,w,wl,col=GOLD):
    dline(dd,(cx-w/2-14,wl),(cx+w/2+14,wl),col,2,dash=5,gap=4)


def pcoin(dd,x,y,r,col,ring=None):
    if ring is not None: disc(dd,x,y,r+6,None,ring,2)
    disc(dd,x,y,r+2,DARK); disc(dd,x,y,r,col); disc(dd,x,y,r*0.62,None,lerpc(col,(255,255,255),0.45),2)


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
end=make_end2('#133','ENVOIE-LA À QUELQU’UN')
