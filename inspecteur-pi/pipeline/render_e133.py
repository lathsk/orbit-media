from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#133'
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
end=make_end2('#134','ENREGISTRE CETTE ÉNIGME')
