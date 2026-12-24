from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#119'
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
end=make_end2('#120','ENREGISTRE CETTE ÉNIGME')
