from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#127'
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


def pw(dd,cx,y,base,exp,s,col,ecol=None,es=None):
    es=es or max(8,int(s*0.62)); ecol=ecol or col
    wb=len(base)*s; we=len(exp)*es; x0=cx-(wb+we)/2
    T(dd,base,x0,y,int(s*1.3),'press',s,col,shadow=(3,3,BLACK))
    T(dd,exp,x0+wb+1,y-int(s*0.5),int(es*1.3),'press',es,ecol,shadow=(2,2,BLACK))
def tower(dd,cx,y,s,c1=GOLD,c2=GOLD,c3=GOLD):
    s2=int(s*0.64); s3=int(s*0.44); w=s+s2+s3; x0=cx-w/2
    T(dd,'9',x0,y,int(s*1.3),'press',s,c1,shadow=(3,3,BLACK))
    T(dd,'9',x0+s,y-int(s*0.5),int(s2*1.3),'press',s2,c2,shadow=(3,3,BLACK))
    T(dd,'9',x0+s+s2,y-int(s*0.5)-int(s2*0.55),int(s3*1.3),'press',s3,c3,shadow=(2,2,BLACK))
def opt2(dd,y,l,col,fn):
    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
    fn(dd,180,y)
HEADS_={'s1':[('Trois ',CREAM),('chiffres 9',GOLD)],
 's2':[('Tu peux les ',CREAM),('coller',CORAL)],
 's3':[('Ou utiliser les ',CREAM),('exposants',CYAN)],
 's4':[('9 exposant 9 = ',CREAM),('9 x … x 9',GOLD)],
 'q':[('Le plus ',CREAM),('grand',GOLD),(' nombre'+NB+'?',CREAM)],
 'r0':[('La ',CREAM),('tour',GOLD),(' de neuf'+NB+'!',CREAM)],
 'r1':[('On la lit ',CREAM),('de haut en bas',CYAN)],
 'r2':[('D’abord ',CREAM),('le haut',CYAN)],
 'r3':[('Puis ',CREAM),('9 exposant ce nombre',GOLD)],
 'r4':[('Plus de ',CREAM),('369 millions',GOLD),(' de chiffres',CREAM)],
 'r5':[('Un chiffre par ',CREAM),('seconde',CORAL)],
 'r6':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            w=64; g=14; x0=cx-(3*w+2*g)/2
            for i,tt in enumerate((1.2,1.55,1.9)):
                if lt>tt: tile(dd,x0+i*(w+g),160,w,76,'9',GOLD,30)
            if lt>2.7: stamp(dd,cx,276,'PAS UN DE PLUS',RED,11)
            tagc(dd,cx,364,'TROIS CHIFFRES 9 SEULEMENT',GOLD)
        elif key=='s2':
            if lt<1.1:
                w=64; g=14; x0=cx-(3*w+2*g)/2
                for i in range(3): tile(dd,x0+i*(w+g),160,w,76,'9',GOLD,30)
            else:
                tile(dd,cx-120,160,240,76,'999',GOLD,38)
            if lt>1.9: T(dd,'COLLÉS',cx,262,16,'press',13,CREAM,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'ON COLLE LES TROIS 9',CORAL)
        elif key=='s3':
            pw(dd,cx-10,170,'9','9',64,GOLD,CYAN,40)
            if lt>0.6: T(dd,'EXPOSANT',cx+40,84,16,'press',12,CYAN,align='c',shadow=(3,3,BLACK)); arrow_d(dd,cx+40,102,30,CYAN)
            tagc(dd,cx,364,'LES EXPOSANTS',CYAN)
        elif key=='s4':
            pw(dd,cx,128,'9','9',44,GOLD,CYAN,28)
            w=22; g=10; x0=cx-(9*w+8*g)/2
            for i in range(9):
                if lt>1.9+0.14*i:
                    tile(dd,x0+i*(w+g),230,w,30,'9',GOLD,12)
                    if i<8: T(dd,'×',x0+i*(w+g)+w+g/2,236,12,'press',8,CREAM,align='c')
            if lt>3.2: T(dd,'9 FOIS',cx,284,16,'press',13,CORAL,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'9 X 9 X 9 ... (9 FOIS)',GOLD)
        elif key=='q':
            qm(dd,cx,124,t,GOLD,34)
            if lt>2.66: opt2(dd,196,'A',CORAL,lambda d,x,y: T(d,'999',x,y+11,20,'press',15,CREAM,align='c'))
            if lt>3.95: opt2(dd,244,'B',GOLD,lambda d,x,y: pw(d,x,y+13,'9','99',15,CREAM,CREAM,10))
            if lt>5.9: opt2(dd,292,'C',CYAN,lambda d,x,y: tower(d,x-8,y+17,18,CREAM,CREAM,CREAM))
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tower(dd,cx,200,60,GOLD,GOLD,GOLD)
            if lt>0.5: stamp(dd,cx,296,'LA TOUR DE NEUF !',GOLD,11)
            tagc(dd,cx,364,'RÉPONSE : LA TOUR DE NEUF',GOLD)
        elif key=='r1':
            tower(dd,cx-30,196,50,GOLD if lt<2.2 else CYAN,GOLD if lt<2.2 else CYAN,GOLD)
            arrow_d(dd,cx+78,150,110,CREAM)
            T(dd,'HAUT',cx+78,132,14,'press',10,CREAM,align='c'); T(dd,'BAS',cx+78,266,14,'press',10,CREAM,align='c')
            if lt>1.0: stamp(dd,cx,306,'DE HAUT EN BAS',GOLD,11)
            tagc(dd,cx,364,'UNE TOUR SE LIT DE HAUT EN BAS',CYAN)
        elif key=='r2':
            pw(dd,cx,140,'9','9',50,CYAN,CYAN,32)
            if lt>1.6: T(dd,'=',cx,214,20,'press',16,CREAM,align='c')
            if lt>2.4: tile(dd,cx-118,240,236,54,'387 420 489',GOLD,17)
            if lt>3.4: stamp(dd,cx,316,'PLUS DE 387 MILLIONS',CORAL,10)
            tagc(dd,cx,364,'LE HAUT : 9 EXPOSANT 9',CYAN)
        elif key=='r3':
            pw(dd,cx,176,'9','387 420 489',46,GOLD,CYAN,16)
            if lt>1.0: T(dd,'9 EXPOSANT CE NOMBRE',cx,284,18,'press',11,CREAM,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'9 EXPOSANT CE GROS NOMBRE',GOLD)
        elif key=='r4':
            rows=['4 2 8 1 2 4 7 7','3 1 7 5 7 4 7 0','4 8 0 3 6 9 8 7']
            for i,rw in enumerate(rows):
                if lt>0.2+0.35*i: T(dd,rw+(' ...' if i==2 else ''),cx,134+i*28,20,'press',14,CYAN,align='c',shadow=(2,2,BLACK))
            if lt>1.6: tile(dd,cx-125,236,250,58,'369 MILLIONS',GOLD,19)
            if lt>2.4: T(dd,'DE CHIFFRES',cx,306,18,'press',14,CREAM,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'PLUS DE 369 MILLIONS DE CHIFFRES',GOLD)
        elif key=='r5':
            if lt>0.4: tile(dd,cx-135,140,270,52,'1 CHIFFRE / SEC',CORAL,15)
            if lt>1.6: arrow_d(dd,cx,204,34,CREAM)
            if lt>2.9: tile(dd,cx-130,252,260,62,'+ DE 11 ANS',GOLD,20)
            tagc(dd,cx,364,'PLUS DE 11 ANS POUR L’ÉCRIRE',GOLD)
        elif key=='r6':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#127'
    def fn(lay,dd):
        T(dd,'TROIS 9 SEULEMENT :',SW/2,8,44,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'PLUS GRAND NOMBRE ?',SW/2,52,46,'anton',31,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        w=70; g=14; x0=SW/2-(3*w+2*g)/2
        for i in range(3): tile(dd,x0+i*(w+g),150,w,92,'9',GOLD,40)
        qm(dd,SW/2,288,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="LES EXPOSANTS SONT PERMIS"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#128','ENREGISTRE CETTE ÉNIGME')
