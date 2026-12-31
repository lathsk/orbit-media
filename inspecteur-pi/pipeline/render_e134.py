from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#134'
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
end=make_end2('#135','ENVOIE-LA À QUELQU’UN')
