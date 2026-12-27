from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#126'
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

X0=38; PXM=10.4; AY=250
def bx(m): return X0+m*PXM
BUSM=[0,2,20,22]
def bus(dd,x,y,k=1.0,col=None,t=0.0):
    col=col or GOLD
    box(dd,x-13*k,y-16*k,26*k,16*k,fill=col,border=DARK,bw=2)
    for i in range(3): box(dd,x-10*k+i*7.5*k,y-13*k,6*k,6*k,fill=rgb('#BFEFFF'),border=DARK,bw=1)
    disc(dd,x-7*k,y,3.2*k,DARK); disc(dd,x+7*k,y,3.2*k,DARK)
def axis(dd,upto=5,hl=None):
    line(dd,(X0-8,AY),(bx(24.5),AY),CREAM,3)
    for i,m in enumerate(BUSM):
        if i<upto:
            line(dd,(bx(m),AY-4),(bx(m),AY+8),CREAM,2); bus(dd,bx(m),AY-6,0.8)
def brace(dd,m1,m2,y,txt,col):
    line(dd,(bx(m1),y),(bx(m2),y),col,3); line(dd,(bx(m1),y-5),(bx(m1),y+5),col,3); line(dd,(bx(m2),y-5),(bx(m2),y+5),col,3)
    T(dd,txt,(bx(m1)+bx(m2))/2,y-24,16,'press',12,col,align='c',shadow=(3,3,BLACK))
HEADS_={'s1':[('Il passe ',CREAM),('en alternance',GOLD)],
 's2':[('D’abord ',CREAM),('2 minutes',CORAL),(' après',CREAM)],
 's3':[('Puis ',CREAM),('18 minutes',CYAN),(' après',CREAM)],
 's4':[('Puis ',CREAM),('2',CORAL),(', puis ',CREAM),('18',CYAN),(', en boucle',CREAM)],
 's5':[('Moyenne : ',CREAM),('10 minutes',GOLD)],
 's6':[('Tu arrives ',CREAM),('au hasard',GOLD)],
 'q':[('Ton attente ',CREAM),('moyenne',GOLD),(NB+'?',CREAM)],
 'r0':[('Environ ',CREAM),('8 minutes',GOLD),(NB+'!',CREAM)],
 'r1':[('Un cycle de ',CREAM),('20 minutes',GOLD)],
 'r2':[('18',CYAN),(' dans le ',CREAM),('grand écart',CYAN)],
 'r3':[('9 chances',GOLD),(' sur ',CREAM),('10',GOLD)],
 'r4':[('Attente moyenne : ',CREAM),('9 min',CYAN)],
 'r5':[('Petit écart : ',CREAM),('1 min',CORAL)],
 'r6':[('Au total : ',CREAM),('8,2 min',GOLD)],
 'r7':[('Irrégulier : ',CREAM),('plus d’attente',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
RND=[0.12,0.53,0.31,0.86,0.47,0.7,0.95,0.2]
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            axis(dd,min(4,int(lt/0.45)+1))
            if lt>1.0: T(dd,'TEMPS',bx(24.5),AY+16,14,'silk7',10,GREY,align='r',sp=1)
            tagc(dd,cx,364,'UN BUS EN ALTERNANCE',GOLD)
        elif key=='s2':
            axis(dd,4); brace(dd,0,2,200,'2 MIN',CORAL)
            tagc(dd,cx,364,'PETIT ÉCART : 2 MINUTES',CORAL)
        elif key=='s3':
            axis(dd,4); brace(dd,0,2,200,'2',CORAL); brace(dd,2,20,200,'18 MIN',CYAN)
            tagc(dd,cx,364,'GRAND ÉCART : 18 MINUTES',CYAN)
        elif key=='s4':
            axis(dd,4); brace(dd,0,2,200,'2',CORAL); brace(dd,2,20,200,'18',CYAN); brace(dd,20,22,200,'2',CORAL); T(dd,'...',bx(23.6),188,16,'press',14,CREAM,align='c')
            if lt>0.5: T(dd,'EN BOUCLE...',cx,296,16,'press',13,GOLD,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'2 PUIS 18, EN BOUCLE',GOLD)
        elif key=='s5':
            tile(dd,cx-120,150,64,56,'2',CORAL,24); T(dd,'+',cx-44,166,22,'press',16,CREAM,align='c'); tile(dd,cx-30,150,76,56,'18',CYAN,24)
            if lt>0.5: T(dd,': 2',cx+72,166,22,'press',16,CREAM,align='c')
            if lt>1.0: arrow_d(dd,cx,214,30,CREAM)
            if lt>1.3: tile(dd,cx-95,256,190,60,'10 MIN',GOLD,22)
            tagc(dd,cx,364,'MOYENNE : 10 MINUTES',GOLD)
        elif key=='s6':
            axis(dd,4)
            m=RND[int(lt*3)%len(RND)]*21+0.5
            T(dd,'TOI',bx(m),150,22,'press',16,GOLD,align='c',shadow=(3,3,BLACK)); arrow_d(dd,bx(m),176,34,GOLD)
            tagc(dd,cx,364,'TU ARRIVES AU HASARD',GOLD)
        elif key=='q':
            bus(dd,cx-30,168,1.8); qm(dd,cx+50,128,t,GOLD,34)
            if lt>1.96: opt(dd,196,'A','CINQ MINUTES',CORAL,10)
            if lt>2.78: opt(dd,244,'B','HUIT MINUTES',GOLD,10)
            if lt>3.6: opt(dd,292,'C','DIX MINUTES',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            bus(dd,cx,190,2.2)
            if lt>0.4: tile(dd,cx-95,214,190,60,'8,2 MIN',GOLD,22)
            if lt>1.1: stamp(dd,cx,306,'PAS 5 MINUTES !',RED,11)
            tagc(dd,cx,364,'RÉPONSE : ENVIRON 8 MIN',GOLD)
        elif key in ('r1','r2'):
            W=252; x0=cx-W/2; u=W/20
            T(dd,'UN CYCLE : 20 MIN',cx,150,18,'press',13,CREAM,align='c')
            box(dd,x0,200,2*u,46,fill=DCO,border=CORAL,bw=3); box(dd,x0+2*u,200,18*u,46,fill=(DGD if key=='r2' else DCY),border=(GOLD if key=='r2' else CYAN),bw=3)
            T(dd,'2',x0+u,214,16,'press',12,CORAL,align='c'); T(dd,'18',x0+11*u,214,18,'press',16,(GOLD if key=='r2' else CYAN),align='c')
            if key=='r2' and lt>0.5: stamp(dd,cx,290,'18 SUR 20 !',GOLD,13)
            tagc(dd,cx,364,'18 MINUTES SUR 20' if key=='r2' else 'UN CYCLE DE 20 MINUTES',GOLD if key=='r2' else CREAM)
        elif key=='r3':
            for i in range(10):
                x=cx-5*30+i*30+2
                box(dd,x,176,26,48,fill=(DCO if i==9 else DCY),border=(CORAL if i==9 else CYAN),bw=3)
            if lt>0.5: tile(dd,cx-85,252,170,56,'9 / 10',GOLD,22)
            tagc(dd,cx,364,'9 CHANCES SUR 10',GOLD)
        elif key=='r4':
            W=252; x0=cx-W/2
            box(dd,x0,196,W,46,fill=DCY,border=CYAN,bw=3)
            T(dd,'ÉCART DE 18 MIN',cx,160,18,'press',12,CYAN,align='c')
            if lt>0.4: arrow_d(dd,cx,150+0,0,CREAM) if False else None
            if lt>0.6: line(dd,(cx,190),(cx,250),GOLD,3); T(dd,'MILIEU',cx,258,16,'press',11,GOLD,align='c')
            if lt>1.3: tile(dd,cx-76,286,152,48,'9 MIN',GOLD,22)
            tagc(dd,cx,364,'EN MOYENNE : LA MOITIÉ = 9 MIN',CYAN)
        elif key=='r5':
            W=252; x0=cx-W/2
            box(dd,x0+100,196,52,46,fill=DCO,border=CORAL,bw=3)
            T(dd,'ÉCART DE 2 MIN',cx,160,18,'press',12,CORAL,align='c')
            if lt>0.5: line(dd,(cx,190),(cx,250),GOLD,3)
            if lt>1.0: tile(dd,cx-60,276,120,48,'1 MIN',GOLD,22)
            tagc(dd,cx,364,'ÉCART DE 2 MIN : 1 MIN',CORAL)
        elif key=='r6':
            T(dd,'0,9 x 9 = 8,1',cx,150,20,'press',16,CYAN,align='c')
            if lt>1.2: T(dd,'0,1 x 1 = 0,1',cx,196,20,'press',16,CORAL,align='c')
            if lt>2.8: line(dd,(cx-110,238),(cx+110,238),CREAM,3); tile(dd,cx-95,252,190,60,'8,2 MIN',GOLD,22)
            tagc(dd,cx,364,'TOTAL : 8,2 MINUTES',GOLD)
        elif key=='r7':
            T(dd,'BUS RÉGULIERS',cx,138,18,'press',12,CREAM,align='c')
            box(dd,28,160,int(256*5/10),32,fill=DCY,border=CYAN,bw=3); T(dd,'5 MIN',28+256*5/20,168,18,'press',13,CYAN,align='c')
            if lt>0.8:
                T(dd,'BUS IRRÉGULIERS',cx,222,18,'press',12,CREAM,align='c')
                box(dd,28,244,int(256*8.2/10),32,fill=DGD,border=GOLD,bw=3); T(dd,'8,2 MIN',28+256*8.2/20,252,18,'press',13,GOLD,align='c')
            tagc(dd,cx,364,'PLUS IRRÉGULIER, PLUS TU ATTENDS',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#126'
    def fn(lay,dd):
        T(dd,'BUS TOUTES LES 10 MIN',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TU ATTENDS COMBIEN ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        bus(dd,SW/2-40,250,3.0,GOLD)
        qm(dd,SW/2+76,150,t,CORAL,48)
        tile(dd,SW/2-120,288,100,44,'2 MIN',CORAL,16); tile(dd,SW/2+20,288,100,44,'18 MIN',CYAN,16)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="2 MIN PUIS 18 MIN, EN BOUCLE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#127','ENVOIE-LA À QUELQU’UN')
