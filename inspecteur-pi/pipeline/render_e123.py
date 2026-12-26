from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#123'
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

def divs(n): return [d for d in range(1,n+1) if n%d==0]
def divline(dd,cx,y,n,hl=(),col=CREAM,gap=22):
    ds=divs(n); x0=cx-(len(ds)-1)*gap/2
    for i,d_ in enumerate(ds): T(dd,str(d_),x0+i*gap,y,16,'press',12,(GOLD if d_ in hl else col),align='c')
def cell(dd,x,y,w,h,l1,l2,mode):
    # mode: 'dim','hl','bad','ok'
    col={'dim':GREY,'hl':GOLD,'bad':RED,'ok':GRN}[mode]
    fill={'dim':CARD,'hl':DGD,'bad':DCO,'ok':CARD}[mode]
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK))
    if l1: T(dd,l1,x+w/2,y+h/2-17,14,'silk7',11,CREAM,align='c',sp=1); T(dd,l2,x+w/2,y+h/2+3,14,'silk7',11,CREAM,align='c',sp=1)
def frac(dd,cx,y,num,den,col=GOLD,fs=22,w=None):
    w=w or max(len(num),len(den))*fs*1.0+16
    T(dd,num,cx,y,fs+8,'press',fs,col,align='c',shadow=(3,3,BLACK))
    box(dd,cx-w/2,y+fs+8,w,5,fill=CREAM)
    T(dd,den,cx,y+fs+18,fs+8,'press',fs,col,align='c',shadow=(3,3,BLACK))
def rnd2(t,k): r=random.Random(int(t*7)+k); return r.randint(11,99)
HEADS_={'s1':[('Deux ',CREAM),('entiers',GOLD),(' au hasard',CREAM)],
 's2':[('Aucun diviseur ',CREAM),('commun',GOLD)],
 's3':[('8 et 9 : ',CREAM),('aucun',GOLD)],
 's4':[('6 et 9 : ',CREAM),('le 3',CORAL)],
 'q':[('Quelle ',CREAM),('chance',GOLD),(NB+'?',CREAM)],
 'r0':[('Environ ',CREAM),('61 %',GOLD),(NB+'!',CREAM)],
 'r1':[('Deux ',CREAM),('pairs',CYAN),(' : ',CREAM),('1 sur 4',GOLD)],
 'r2':[('Éviter le ',CREAM),('2',CYAN),(' : ',CREAM),('3 sur 4',GOLD)],
 'r3':[('Éviter le ',CREAM),('3',CORAL),(' : ',CREAM),('8 sur 9',GOLD)],
 'r4':[('Puis ',CREAM),('5, 7, 11',GOLD),('...',CREAM)],
 'r5':[('On ',CREAM),('multiplie',GOLD),(' tout',CREAM)],
 'r6':[('Six sur ',CREAM),('pi',GOLD),(' au carré',CREAM)],
 'r7':[('Pi dans des ',CREAM),('entiers',CYAN),(NB+'!',CREAM)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            tile(dd,cx-112,150,80,80,str(rnd2(t,1)),CYAN,28); tile(dd,cx+32,150,80,80,str(rnd2(t,2)),CORAL,28)
            T(dd,'ET',cx,178,22,'press',16,CREAM,align='c')
            if lt>0.5: T(dd,'AU HASARD',cx,262,16,'silk7',13,GOLD,align='c',sp=1)
            tagc(dd,cx,364,'DEUX ENTIERS AU HASARD',GOLD)
        elif key=='s2':
            tile(dd,cx-108,150,86,80,'?',CYAN,32); tile(dd,cx+22,150,86,80,'?',CORAL,32)
            if lt>0.6: stamp(dd,cx,276,'AUCUN DIVISEUR COMMUN',GOLD,10)
            if lt>1.6: T(dd,'SAUF LE 1',cx,312,16,'silk7',13,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'AUCUN DIVISEUR COMMUN ?',GOLD)
        elif key=='s3':
            tile(dd,cx-108,132,86,70,'8',CYAN,28); tile(dd,cx+22,132,86,70,'9',CORAL,28)
            divline(dd,cx-65,222,8,hl=(1,)); divline(dd,cx+65,222,9,hl=(1,))
            T(dd,'DIVISEURS',cx,250,16,'silk7',11,GREY,align='c',sp=1)
            if lt>1.3: check(dd,cx,300,18,6,GRN)
            if lt>1.3: T(dd,'SEUL LE 1 EN COMMUN',cx,330,16,'silk7',12,GRN,align='c',sp=1)
            tagc(dd,cx,364,'HUIT ET NEUF : AUCUN',GRN)
        elif key=='s4':
            tile(dd,cx-108,132,86,70,'6',CYAN,28); tile(dd,cx+22,132,86,70,'9',CORAL,28)
            divline(dd,cx-65,222,6,hl=(3,)); divline(dd,cx+65,222,9,hl=(3,))
            T(dd,'DIVISEURS',cx,250,16,'silk7',11,GREY,align='c',sp=1)
            if lt>1.0:
                disc(dd,cx-65+22*0.5+11*0,236,0.1,GOLD)
                xmark_(dd,cx,300,16,6,RED); T(dd,'LE 3 EST COMMUN',cx,330,16,'silk7',12,RED,align='c',sp=1)
            tagc(dd,cx,364,'SIX ET NEUF : LE 3',CORAL)
        elif key=='q':
            tile(dd,cx-70,120,66,52,'?',CYAN,24); tile(dd,cx+4,120,66,52,'?',CORAL,24)
            if lt>0.0: opt(dd,196,'A','UNE CHANCE SUR 2',CORAL,10)
            if lt>0.95: opt(dd,244,'B','TROIS SUR QUATRE',GOLD,10)
            if lt>1.9: opt(dd,292,'C','UN TRUC AVEC PI',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            frac(dd,cx,122,'6','PI x PI',GOLD,20,w=150)
            if lt>0.5: T(dd,'SOIT',cx,204,16,'silk7',12,CREAM,align='c',sp=1)
            if lt>0.9: tile(dd,cx-56,228,112,54,'61 %',CYAN,26)
            if lt>1.5: stamp(dd,cx,316,'PI DANS DES ENTIERS !',GOLD,10)
            tagc(dd,cx,364,'6 SUR PI AU CARRÉ',GOLD)
        elif key=='r1':
            x0=cx-77; y0=130
            cell(dd,x0,y0,76,56,'PAIR','PAIR','hl' if lt>0.5 else 'dim'); cell(dd,x0+80,y0,76,56,'PAIR','IMPAIR','dim')
            cell(dd,x0,y0+60,76,56,'IMPAIR','PAIR','dim'); cell(dd,x0+80,y0+60,76,56,'IMPAIR','IMPAIR','dim')
            if lt>0.5: T(dd,'LES DEUX PAIRS',cx,y0+128,16,'silk7',12,GOLD,align='c',sp=1)
            if lt>1.3: tile(dd,cx-34,296,68,46,'1/4',GOLD,18)
            tagc(dd,cx,364,'DEUX PAIRS : 1 CAS SUR 4',GOLD)
        elif key=='r2':
            x0=cx-77; y0=130
            cell(dd,x0,y0,76,56,'','','bad');
            for (a,b_,l1,l2) in ((1,0,'PAIR','IMPAIR'),(0,1,'IMPAIR','PAIR'),(1,1,'IMPAIR','IMPAIR')):
                if lt>0.3*(a+2*b_): cell(dd,x0+80*a,y0+60*b_,76,56,l1,l2,'ok')
            xmark_(dd,x0+38,y0+28,12,5,RED)
            if lt>1.2: T(dd,'PAS DEUX PAIRS',cx,y0+128,16,'silk7',12,GRN,align='c',sp=1)
            if lt>1.6: tile(dd,cx-34,296,68,46,'3/4',GOLD,18)
            tagc(dd,cx,364,'ÉVITER LE 2 : 3 SUR 4',CYAN)
        elif key=='r3':
            cs=46; x0=cx-cs*1.5-4; y0=126
            for i in range(3):
                for j in range(3):
                    bad=(i==0 and j==0)
                    col=RED if bad else GRN
                    box(dd,x0+j*(cs+4),y0+i*(cs+4),cs,cs,fill=(DCO if bad else CARD),border=col,bw=3,shadow=(2,2,BLACK))
            xmark_(dd,x0+cs/2,y0+cs/2,11,5,RED)
            T(dd,'MULTIPLES DE 3 TOUS LES DEUX',cx,y0+3*(cs+4)+8,16,'silk7',10,CREAM,align='c',sp=1)
            if lt>1.2: tile(dd,cx-34,300,68,44,'8/9',GOLD,18)
            tagc(dd,cx,364,'ÉVITER LE 3 : 8 SUR 9',CORAL)
        elif key=='r4':
            ps=[('5','24/25'),('7','48/49'),('11','120/121'),('13','168/169')]
            for i,(p,fr) in enumerate(ps):
                if lt>0.15+0.55*i:
                    xx=cx-134+i*68
                    tile(dd,xx,150,60,56,p,GOLD if i%2==0 else CYAN,20); T(dd,fr,xx+30,218,16,'silk7',9,CREAM,align='c')
            if lt>2.6: T(dd,'...',cx,268,26,'press',20,CREAM,align='c')
            tagc(dd,cx,364,'TOUS LES NOMBRES PREMIERS',GOLD)
        elif key=='r5':
            tile(dd,cx-136,170,72,56,'3/4',CYAN,16)
            if lt>0.5: T(dd,'x',cx-50,184,22,'press',16,CREAM,align='c'); tile(dd,cx-36,170,72,56,'8/9',CORAL,16)
            if lt>1.0: T(dd,'x',cx+50,184,22,'press',16,CREAM,align='c'); tile(dd,cx+64,170,72,56,'24/25',GOLD,12)
            if lt>1.6: T(dd,'x  48/49  x  120/121  x ...',cx,262,16,'silk7',11,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'ON MULTIPLIE TOUT',GOLD)
        elif key=='r6':
            frac(dd,cx,128,'6','PI x PI',GOLD,36,w=190)
            if lt>1.2: tile(dd,cx-60,270,120,56,'61 %',CYAN,24)
            tagc(dd,cx,364,'SIX SUR PI AU CARRÉ',GOLD)
        elif key=='r7':
            tile(dd,cx-108,140,86,70,str(rnd2(t,3)),CYAN,26); tile(dd,cx+22,140,86,70,str(rnd2(t,4)),CORAL,26)
            if lt>0.6: arrow_d(dd,cx,222,30,CREAM)
            if lt>1.0: tile(dd,cx-52,258,104,66,'PI',GOLD,36)
            if lt>1.0: star(dd,cx-84,290,t,5); star(dd,cx+84,290,t+1,5)
            tagc(dd,cx,364,'PI SE CACHE PARTOUT',GOLD)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#123'
    def fn(lay,dd):
        T(dd,'DEUX NOMBRES',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'AU HASARD : PI !',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        tile(dd,SW/2-120,140,80,70,'27',CYAN,26); tile(dd,SW/2+40,140,80,70,'35',CORAL,26)
        T(dd,'ET',SW/2,166,22,'press',16,CREAM,align='c')
        qm(dd,SW/2,250,t,GOLD,52)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="AUCUN DIVISEUR COMMUN ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#124','ENREGISTRE CETTE ÉNIGME')
