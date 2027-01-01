from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#136'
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

from PIL import Image as _IM
def ctext(dd,txt,x,yc,fs,col,shadow=None):
    T(dd,txt,x,yc-fs*0.55,int(fs*1.3),'press',fs,col,align='c',shadow=shadow)
def dashv(dd,x,y1,y2,col,w=2,dash=6,gap=5):
    y=y1
    while y<y2:
        line(dd,(x,y),(x,min(y+dash,y2)),col,w); y+=dash+gap

BK=[CORAL,CYAN,GOLD,GRN]
L_=100
TCOL=rgb('#7A4A2B'); TCOLD=rgb('#4E2F1A')
def book(dd,xr,y,col,th=22,L=L_,dim=False):
    c=rgb('#3A4366') if dim else col
    box(dd,xr-L,y,L,th,fill=c,border=DARK,bw=2)
    if not dim:
        box(dd,xr-L+6,y+4,6,th-8,fill=DARK); box(dd,xr-L+16,y+th/2-1,L*0.4,2,fill=DARK)
def table(dd,edge,top,col=TCOL):
    box(dd,8,top,edge-8,14,fill=col,border=DARK,bw=2); box(dd,24,top+14,14,34,fill=TCOLD,border=DARK,bw=2)
def edgeline(dd,edge,y1,y2,col=CREAM): dashv(dd,edge,y1,y2,col,2)
def stackpos(n,edge,L=L_):
    R=[0]*(n+1); R[n]=edge+L/(2*n)
    for k in range(n-1,0,-1): R[k]=R[k+1]+L/(2*k)
    return R
def stack(dd,n,edge,top,th=22,cnt=None,dim_from=None,L=L_):
    R=stackpos(n,edge,L); cnt=n if cnt is None else cnt
    for k in range(n,0,-1):
        if n-k+1>cnt: continue
        book(dd,R[k],top-(n-k+1)*th,BK[(k-1)%4],th,L)
    return R
def brk(dd,x1,x2,y,col,label,fs=12):
    line(dd,(x1,y),(x2,y),col,3); line(dd,(x1,y-5),(x1,y+5),col,3); line(dd,(x2,y-5),(x2,y+5),col,3)
    ctext(dd,label,(x1+x2)/2,y-16,fs,col,shadow=(2,2,BLACK))
def partial(dd,k,lt,label,col=GOLD):
    # k livres du haut posés sur un support dont le bord droit est à x=EDGE
    EDGE=96; TOP=300; th=22
    sup_R=EDGE
    book(dd,EDGE,TOP-th*0,rgb('#3A4366'),th,dim=True) if False else None
    box(dd,EDGE-L_,TOP,L_,th,fill=rgb('#3A4366'),border=DARK,bw=2)
    T(dd,'SUPPORT',EDGE-L_/2,TOP+th+3,12,'silk7',9,GREY,sp=1,align='c')
    off=[0]*(k+2)
    for j in range(k,0,-1): off[j]=off[j+1]+L_/(2*j)
    for j in range(k,0,-1):
        book(dd,EDGE+off[j],TOP-(k-j+1)*th,BK[(j-1)%4],th)
    edgeline(dd,EDGE,150,TOP+th+26)
    o=L_/(2*k)
    xa=EDGE+off[k]; xb=EDGE+off[k]-o
    ytop=TOP-k*th-18
    brk(dd,xb,xa,ytop,col,label)
    return
HEADS_={'s1':[('Des ',CREAM),('livres',GOLD),(' au bord d’une ',CREAM),('table',CYAN)],
 's2':[('Chaque livre ',CREAM),('dépasse',GOLD),(' un peu',CREAM)],
 's3':[('Le livre du haut : ',CREAM),('dans le vide',RED)],
 's4':[('Combien de ',CREAM),('livres',GOLD),(NB+'?',CREAM)],
 'q':[('Combien de ',CREAM),('livres',GOLD),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('B',GOLD)],
 'r1':[('On construit ',CREAM),('du haut',GOLD)],
 'r2':[('Le 1er dépasse de ',CREAM),('1/2',GOLD)],
 'r3':[('Les 2 premiers : ',CREAM),('1/4',GOLD)],
 'r4':[('Les 3 premiers : ',CREAM),('1/6',GOLD)],
 'r5':[('Les 4 premiers : ',CREAM),('1/8',GOLD)],
 'r6':[('Total : plus que ',CREAM),('1',GOLD)],
 'r7':[('Avec 3 livres : ',CREAM),('trop court',RED)],
 'r8':[('Avec plus de livres : ',CREAM),('sans limite',GOLD)],
 'r9':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            table(dd,110,296)
            n=min(4,int(lt/0.55)+1)
            for k in range(n): book(dd,110,296-22*(k+1),BK[k%4])
            tagc(dd,cx,364,'DES LIVRES IDENTIQUES',GOLD)
        elif key=='s2':
            table(dd,110,296)
            m=min(1.0,lt/1.6)
            R=stackpos(4,110)
            for k in range(4,0,-1):
                book(dd,110+(R[k]-110)*m,296-22*(4-k+1),BK[(k-1)%4])
            tagc(dd,cx,364,'CHAQUE LIVRE DÉPASSE UN PEU',GOLD)
        elif key=='s3':
            table(dd,110,296); stack(dd,4,110,296); edgeline(dd,110,150,340)
            T(dd,'BORD',110,134,14,'silk7',10,CREAM,sp=1,align='c')
            if lt>0.4: stamp(dd,cx+62,170,'DANS LE VIDE',RED,11)
            tagc(dd,cx,364,'LE HAUT : ENTIÈREMENT DANS LE VIDE',RED)
        elif key=='s4':
            table(dd,110,296); stack(dd,4,110,296); edgeline(dd,110,150,340)
            qm(dd,cx+56,150,t,CORAL,38)
            tagc(dd,cx,364,'COMBIEN DE LIVRES AU MINIMUM ?',CORAL)
        elif key=='q':
            tile(dd,cx-120,122,240,40,'COMBIEN DE LIVRES ?',CORAL,12)
            if lt>0.08: opt(dd,180,'A','2 LIVRES',CREAM,11)
            if lt>1.16: opt(dd,228,'B','4 LIVRES',GOLD,11)
            if lt>2.33: opt(dd,276,'C','100 LIVRES',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-140,150,280,78,'B : 4 LIVRES',GOLD,20)
            if lt>0.5: stamp(dd,cx,284,'QUATRE LIVRES',CREAM,12)
            tagc(dd,cx,364,'RÉPONSE : B, 4 LIVRES',GOLD)
        elif key=='r1':
            table(dd,110,296); R=stack(dd,4,110,296); edgeline(dd,110,150,340)
            arrow_d(dd,164,150,44,GOLD) if lt>0.3 else None
            T(dd,'HAUT',cx+70,180,14,'silk7',10,GOLD,sp=1,align='c') if False else None
            tagc(dd,cx,364,'ON COMMENCE PAR LE HAUT',GOLD)
        elif key=='r2': partial(dd,1,lt,'1/2'); tagc(dd,cx,364,'LE 1ER : UNE DEMI-LONGUEUR',GOLD)
        elif key=='r3': partial(dd,2,lt,'1/4'); tagc(dd,cx,364,'LES 2 PREMIERS : UN QUART',GOLD)
        elif key=='r4': partial(dd,3,lt,'1/6'); tagc(dd,cx,364,'LES 3 PREMIERS : UN SIXIÈME',GOLD)
        elif key=='r5':
            table(dd,110,296); R=stack(dd,4,110,296); edgeline(dd,110,150,340)
            brk(dd,110,R[4],296-4*22-18,GOLD,'1/8')
            tagc(dd,cx,364,'LES 4 PREMIERS : UN HUITIÈME',GOLD)
        elif key=='r6':
            table(dd,110,296); R=stack(dd,4,110,296); edgeline(dd,110,150,340)
            brk(dd,110,R[1],296-4*22-18,GOLD,'TOTAL')
            y=324
            line(dd,(110,y),(210,y),CYAN,3); line(dd,(110,y-5),(110,y+5),CYAN,3); line(dd,(210,y-5),(210,y+5),CYAN,3)
            T(dd,'1 LIVRE',160,y+8,12,'silk7',9,CYAN,sp=1,align='c')
            if lt>1.0: tile(dd,cx-134,122,268,34,'1/2+1/4+1/6+1/8',CREAM,11)
            if lt>2.9: stamp(dd,236,270,'PLUS QUE 1',GOLD,10)
            tagc(dd,cx,364,'PLUS QU’UN LIVRE ENTIER',GOLD)
        elif key=='r7':
            table(dd,110,296); R=stack(dd,3,110,296); edgeline(dd,110,150,340)
            brk(dd,110,R[1],296-3*22-18,RED,'TROP COURT')
            if lt>0.6: stamp(dd,cx+62,160,'PAS ASSEZ',RED,12)
            tagc(dd,cx,364,'AVEC 3 LIVRES : PAS ASSEZ',RED)
        elif key=='r8':
            n=10; th=16
            table(dd,110,310); R=stack(dd,n,110,310,th=th); edgeline(dd,110,134,350)
            if lt>0.5: stamp(dd,240,238,'SANS LIMITE',GOLD,12)
            tagc(dd,cx,364,'ASSEZ DE LIVRES : AUTANT QU’ON VEUT',GOLD)
        elif key=='r9':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#136'
    def fn(lay,dd):
        T(dd,'COMBIEN DE LIVRES',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DANS LE VIDE ?',SW/2,52,46,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        table(dd,110,296); stack(dd,4,110,296); edgeline(dd,110,150,340)
        qm(dd,SW/2+56,140,t,CORAL,38)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="LA PILE QUI DÉPASSE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#137','ENVOIE-LA À QUELQU’UN')
