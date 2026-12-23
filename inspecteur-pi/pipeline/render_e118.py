from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#118'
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
HEADS_={'s1':[('Multiplie, ',CREAM),('ajoute 1',GOLD)],
 's2':[('Un carré ',CREAM),('parfait',GOLD)],
 's3':[('Encore un ',CREAM),('carré',CYAN)],
 'q':[('Le carré de ',CREAM),('quel nombre',GOLD),(NB+'?',CREAM)],
 'r0':[('71',GOLD),(NB+'!',CREAM)],
 'r1':[('Les deux ',CREAM),('bouts',CORAL)],
 'r2':[('Les deux du ',CREAM),('milieu',CYAN)],
 'r3':[('71 ',GOLD),('pile au milieu',CREAM)],
 'r4':[('Le carré ',CREAM),('moins 1',CORAL)],
 'r5':[('Plus 1 : ',CREAM),('le carré',GOLD)],
 'r6':[('Ça marche ',CREAM),('toujours',GOLD),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            row(dd,cx,140,[1,2,3,4],[GOLD,CYAN,CORAL,GRN],show=[lt>0.0,lt>0.4,lt>0.85,lt>1.3])
            if lt>2.6: atile(dd,cx,236,'+ 1',CREAM,30,56)
            tagc(dd,cx,364,'MULTIPLIE, PUIS AJOUTE 1',GOLD)
        elif key=='s2':
            atile(dd,cx,128,'1×2×3×4 + 1',CREAM,18,40)
            if lt>0.2: atile(dd,cx,182,'= 25',GOLD,28,52)
            if lt>1.0: grid(dd,cx,250,5,17,CYAN)
            if lt>1.0: T(dd,'5 × 5',cx+62+30,284,16,'press',13,CYAN,align='c')
            tagc(dd,cx,364,'25 = 5², UN CARRÉ PARFAIT',CYAN)
        elif key=='s3':
            row(dd,cx,128,[2,3,4,5],[GOLD,CYAN,CORAL,GRN],w=44,h=44,fs=20,gap=24,show=[lt>0.0,lt>0.44,lt>0.85,lt>1.2])
            if lt>1.8: atile(dd,cx,190,'= 121',GOLD,28,50)
            if lt>2.8: atile(dd,cx,250,'= 11²',CYAN,28,50)
            if lt>4.0: check(dd,cx,328,12,5,GRN)
            tagc(dd,cx,364,'ÇA MARCHE À CHAQUE FOIS',GOLD)
        elif key=='q':
            row(dd,cx,150,[7,8,9,10],[GOLD,CYAN,CORAL,GRN],w=54,h=46,fs=20,gap=20)
            if lt>0.0: atile(dd,cx,214,'+ 1',CREAM,26,48)
            if lt>0.5: atile(dd,cx,276,'= ?²',GOLD,32,54)
            tagc(dd,cx,364,'LE CARRÉ DE QUEL NOMBRE ?',GOLD)
        elif key=='r0':
            atile(dd,cx,130,'71',GOLD,48,84)
            if lt>0.8: stamp(dd,cx,254,'71² = 5041',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE : 71',GOLD)
        elif key in ('r1','r2'):
            hl=[CORAL,GOLD,GOLD,CORAL] if key=='r1' else [DIM,CYAN,CYAN,DIM]
            if key=='r1':
                cols=[CORAL if lt>0.9 else CREAM,CREAM,CREAM,CORAL if lt>0.9 else CREAM]
            else:
                cols=[CORAL,CREAM if lt<0.6 else CYAN,CREAM if lt<0.6 else CYAN,CORAL]
            row(dd,cx,128,[7,8,9,10],cols,w=54,h=46,fs=20,gap=20)
            if key=='r1':
                if lt>1.4: atile(dd,cx,206,'7×10 = 70',CORAL,22,50)
            else:
                atile(dd,cx,206,'7×10 = 70',CORAL,22,50)
                if lt>1.3: atile(dd,cx,268,'8×9 = 72',CYAN,22,50)
            tagc(dd,cx,364,'LES BOUTS : 70' if key=='r1' else 'LE MILIEU : 72',CORAL if key=='r1' else CYAN)
        elif key=='r3':
            tile(dd,28,170,70,60,'70',CORAL,28); 
            if lt>0.3: tile(dd,118,150,80,100,'71',GOLD,40)
            tile(dd,218,170,70,60,'72',CYAN,28)
            if lt>0.9 and blink(t): arrow_d(dd,cx,262,24,GOLD)
            tagc(dd,cx,364,'71 EST PILE ENTRE 70 ET 72',GOLD)
        elif key=='r4':
            atile(dd,cx,130,'70 × 72',CORAL,24,48)
            if lt>0.7: T(dd,'(71-1) × (71+1)',cx,200,18,'press',13,CREAM,align='c')
            if lt>1.7: atile(dd,cx,232,'= 71² - 1',GOLD,24,60)
            tagc(dd,cx,364,'70 × 72 = 71² - 1',GOLD)
        elif key=='r5':
            atile(dd,cx,128,'70 × 72 + 1',CREAM,20,46)
            if lt>1.0: atile(dd,cx,192,'= 71²',GOLD,30,56)
            if lt>2.3: atile(dd,cx,262,'= 5041',CYAN,30,56)
            tagc(dd,cx,364,'5041 = 71 × 71',CYAN)
        elif key=='r6':
            atile(dd,cx,140,'TOUJOURS',GOLD,26,70)
            if lt>0.4: check(dd,cx,262,16,6,GRN)
            tagc(dd,cx,364,'POUR TOUS LES NOMBRES',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#118'
    def fn(lay,dd):
        T(dd,'QUATRE NOMBRES',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'RÉSULTAT PARFAIT',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        row(dd,SW/2,150,[1,2,3,4],[GOLD,CYAN,CORAL,GRN],w=52,h=52,fs=24,gap=20)
        atile(dd,SW/2,222,'+ 1',CREAM,24,44)
        atile(dd,SW/2,280,'= 5²',GOLD,32,54)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="TOUJOURS UN CARRÉ PARFAIT ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#119','ENVOIE-LA À QUELQU’UN')
