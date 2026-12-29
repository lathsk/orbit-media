from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#129'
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


MOIS=['JAN','FÉV','MAR','AVR','MAI','JUIN','JUIL','AOÛT','SEP','OCT','NOV','DÉC']
JS=['LU','MA','ME','JE','VE','SA','DI']
D27=[4,0,0,3,5,1,3,6,2,4,0,2]
def mgrid(dd,cx,y0,k,col=CREAM,show13=0,wd=0,hl=None):
    w=64;h=56;g=10;x0=cx-(4*w+3*g)/2
    for i in range(12):
        if i>=k: break
        x=x0+(i%4)*(w+g); y=y0+(i//4)*(h+g)
        c=col
        if hl is not None and i in hl: c=hl[i]
        box(dd,x,y,w,h,fill=CARD,border=c,bw=2,shadow=(3,3,BLACK))
        T(dd,MOIS[i],x+w/2,y+6,12,'press',9,CREAM,align='c')
        if show13 and show13>i: T(dd,'13',x+w/2,y+26,22,'press',17,GOLD,align='c',shadow=(2,2,BLACK))
        if wd and wd>i: T(dd,JS[D27[i]],x+w/2,y+28,20,'press',14,CYAN if D27[i]!=4 else CORAL,align='c',shadow=(2,2,BLACK))
def calpage(dd,cx,y,txt='13',sub='VE',col=CORAL,w=150,h=150):
    box(dd,cx-w/2,y,w,h,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    box(dd,cx-w/2,y,w,30,fill=col,border=DARK,bw=3)
    T(dd,sub,cx,y+8,16,'press',12,CREAM,align='c')
    T(dd,txt,cx,y+52,60,'press',46,DARK,align='c')
def bigx(dd,cx,cy,r=60,col=RED):
    line(dd,(cx-r,cy-r),(cx+r,cy+r),col,9); line(dd,(cx-r,cy+r),(cx+r,cy-r),col,9)
HEADS_={'s1':[('12 ',GOLD),('mois',CREAM),(' par an',CREAM)],
 's2':[('12 dates ',CREAM),('13',GOLD)],
 's3':[('L’inspecteur ',CREAM),('enquête',CYAN)],
 's4':[('Un an sans ',CREAM),('vendredi 13',CORAL),(NB+'?',CREAM)],
 's5':[('Tous les ',CREAM),('calendriers',GOLD)],
 'q':[('Possible',GOLD),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('C',GOLD)],
 'r1':[('Le 1er du mois',CREAM),(' change',CYAN)],
 'r2':[('Les ',CREAM),('7 jours',GOLD),(' sont là',CREAM)],
 'r3':[('Donc ',CREAM),('vendredi 13',CORAL),(NB+'!',CREAM)],
 'r4':[('1 à 3',GOLD),(' par an',CREAM)],
 'r5':[('2027 : ',CREAM),('un seul',CYAN)],
 'r6':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            mgrid(dd,cx,118,int(lt/0.18)+1)
            tagc(dd,cx,364,'DOUZE MOIS PAR AN',GOLD)
        elif key=='s2':
            mgrid(dd,cx,118,12,show13=int(lt/0.16)+1)
            tagc(dd,cx,364,'DOUZE FOIS UN 13',GOLD)
        elif key=='s3':
            insp(dd,cx-40,330,t,4.6)
            qm(dd,cx+82,150,t,GOLD,34)
            if lt>0.8: tile(dd,cx+30,236,110,52,'VE 13',CORAL,20)
            tagc(dd,cx,364,'L’INSPECTEUR ENQUÊTE',CYAN)
        elif key=='s4':
            calpage(dd,cx,128,'13','VENDREDI',CORAL,170,150)
            if lt>0.9: bigx(dd,cx,208,72)
            if lt>1.6: stamp(dd,cx,308,'AUCUN VENDREDI 13 ?',CORAL,10)
            tagc(dd,cx,364,'UNE ANNÉE SANS VENDREDI 13 ?',CORAL)
        elif key=='s5':
            ys=[2024,2025,2026,2027,2028,2029]
            w=88;h=70;g=12;x0=cx-(3*w+2*g)/2
            for i,yy in enumerate(ys):
                if lt>0.15*i:
                    x=x0+(i%3)*(w+g); y=130+(i//3)*(h+g+10)
                    box(dd,x,y,w,h,fill=CARD,border=CYAN,bw=2,shadow=(3,3,BLACK))
                    T(dd,str(yy),x+w/2,y+10,16,'press',12,CREAM,align='c')
                    T(dd,'?',x+w/2,y+34,26,'press',20,GOLD,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'TOUTES LES ANNÉES POSSIBLES',GOLD)
        elif key=='q':
            tile(dd,cx-85,122,170,50,'VE 13 ?',CORAL,20)
            if lt>0.1: opt(dd,196,'A','OUI, FRÉQUENT',CORAL,11)
            if lt>2.1: opt(dd,244,'B','OUI, TRÈS RARE',GOLD,11)
            if lt>4.4: opt(dd,292,'C','NON, JAMAIS',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-120,150,240,78,'C : JAMAIS',GOLD,20)
            if lt>0.5: stamp(dd,cx,284,'UN VENDREDI 13 CHAQUE ANNÉE',GRN,9)
            tagc(dd,cx,364,'RÉPONSE : C, JAMAIS',GOLD)
        elif key=='r1':
            mgrid(dd,cx,118,12,wd=int(lt/0.28)+1)
            tagc(dd,cx,364,'LE 1ER DU MOIS : JOUR DIFFÉRENT',CYAN)
        elif key=='r2':
            w=36;g=4;x0=cx-(7*w+6*g)/2
            for i,j in enumerate(JS):
                lit=lt>0.5+0.55*i
                box(dd,x0+i*(w+g),170,w,56,fill=(GOLD if lit else CARD),border=(DARK if lit else GREY),bw=2,shadow=(3,3,BLACK))
                T(dd,j,x0+i*(w+g)+w/2,190,16,'press',12,(DARK if lit else GREY),align='c')
            T(dd,'LE 1ER DU MOIS TOMBE SUR',cx,120,16,'press',10,CREAM,align='c',shadow=(2,2,BLACK))
            if lt>4.4: stamp(dd,cx,290,'7 JOURS SUR 7',GRN,12)
            tagc(dd,cx,364,'LES 7 JOURS APPARAISSENT',GOLD)
        elif key=='r3':
            w=36;g=4;x0=cx-(7*w+6*g)/2
            for i,j in enumerate(JS):
                v=(j=='VE')
                box(dd,x0+i*(w+g),130,w,50,fill=(CORAL if v else CARD),border=(DARK if v else GREY),bw=2,shadow=(3,3,BLACK))
                T(dd,j,x0+i*(w+g)+w/2,148,16,'press',12,(CREAM if v else GREY),align='c')
            if lt>0.5: arrow_d(dd,cx,190,40,CREAM)
            if lt>1.2: calpage(dd,cx,236,'13','VENDREDI',CORAL,150,112)
            tagc(dd,cx,364,'DONC UN VENDREDI 13 EXISTE',CORAL)
        elif key=='r4':
            for i,(v,c) in enumerate((('1',CYAN),('2',CREAM),('3',CORAL))):
                if lt>0.3+0.5*i: tile(dd,cx-120+i*84,160,72,80,v,c,34)
            if lt>0.4: T(dd,'MINI',cx-84,252,16,'press',10,CYAN,align='c',shadow=(2,2,BLACK))
            if lt>1.4: T(dd,'MAXI',cx+84,252,16,'press',10,CORAL,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'DE 1 À 3 VENDREDIS 13 PAR AN',GOLD)
        elif key=='r5':
            tile(dd,cx-70,130,140,56,'2027',CYAN,26)
            if lt>0.8: arrow_d(dd,cx,198,34,CREAM)
            if lt>1.4: tile(dd,cx-120,242,240,66,'AOÛT : VE 13',CORAL,14)
            tagc(dd,cx,364,'EN 2027 : UN SEUL, EN AOÛT',CYAN)
        elif key=='r6':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#129'
    def fn(lay,dd):
        T(dd,'VENDREDI 13 :',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UNE ANNÉE SANS ?',SW/2,52,46,'anton',34,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        calpage(dd,SW/2,128,'13','VENDREDI',CORAL,170,150)
        bigx(dd,SW/2,208,66)
        qm(dd,SW/2,296,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="PEUT-ON Y ÉCHAPPER ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#130','ENREGISTRE CETTE ÉNIGME')
