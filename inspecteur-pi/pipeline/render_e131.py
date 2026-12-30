from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#131'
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

CX0=156; CY0=232; RB=96; RS=60
HW=math.sqrt(RB**2-RS**2)
def cring(dd,col=DCO,edge=DARK):
    disc(dd,CX0,CY0,RB,col,edge,3); disc(dd,CX0,CY0,RS,HOLE,edge,3)
def twocirc(dd,lt=9,chord=False,tang=False,dot=True,hlb=CORAL,hls=CYAN):
    circ(dd,CX0,CY0,RB,hlb,4)
    if lt>0.7: circ(dd,CX0,CY0,RS,hls,4)
    if chord: line(dd,(CX0-HW,CY0-RS),(CX0+HW,CY0-RS),GOLD,5)
    if tang: disc(dd,CX0,CY0-RS,5,CREAM,DARK,2)
    if dot: disc(dd,CX0,CY0,4,CREAM)
HEADS_={'s1':[('Deux ',CREAM),('cercles',CORAL)],
 's2':[('Une ',CREAM),('corde',GOLD),(' de ',CREAM),('10 cm',GOLD)],
 's3':[('Elle touche le ',CREAM),('petit',CYAN),(' cercle',CREAM)],
 's4':[('L’aire de la ',CREAM),('couronne',CORAL),(NB+'?',CREAM)],
 'q':[('Aire de la ',CREAM),('couronne',CORAL),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('A',GOLD)],
 'r1':[('Relie le ',CREAM),('centre',CYAN),(' à la corde',CREAM)],
 'r2':[('Un triangle ',CREAM),('rectangle',GOLD)],
 'r3':[('Les ',CREAM),('2 rayons',CORAL),(' et ',CREAM),('5',GOLD)],
 'r4':[('Grand² ',CORAL),('moins',CREAM),(' petit²',CYAN),(' = 25',GOLD)],
 'r5':[('Aire = ',CREAM),('pi',GOLD),(' × la différence',CREAM)],
 'r6':[('25 pi',GOLD),(' ~ 78,5 cm²',CREAM)],
 'r7':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            twocirc(dd,lt)
            tagc(dd,cx,364,'DEUX CERCLES, MÊME CENTRE',CORAL)
        elif key=='s2':
            twocirc(dd,9)
            if lt>0.4: line(dd,(CX0-HW,CY0-RS),(CX0+HW,CY0-RS),GOLD,5)
            if lt>0.9: brk(dd,CX0-HW,CX0+HW,CY0-RS-34,'10 CM',GOLD)
            tagc(dd,cx,364,'UNE CORDE DE 10 CM',GOLD)
        elif key=='s3':
            twocirc(dd,9,chord=True,tang=lt>0.6)
            brk(dd,CX0-HW,CX0+HW,CY0-RS-34,'10 CM',GOLD)
            if lt>1.0: stamp(dd,CX0,CY0+22,'ELLE TOUCHE JUSTE',CYAN,9)
            tagc(dd,cx,364,'ELLE TOUCHE LE PETIT CERCLE',CYAN)
        elif key=='s4':
            cring(dd)
            circ(dd,CX0,CY0,RB,CORAL,4); circ(dd,CX0,CY0,RS,CYAN,4)
            line(dd,(CX0-HW,CY0-RS),(CX0+HW,CY0-RS),GOLD,4)
            if lt>0.5: stamp(dd,CX0,CY0+RS-6,'AIRE ?',CORAL,13) if False else None
            if lt>0.5: T(dd,'?',CX0,CY0-RS-96+0,0,'press',1,CREAM) if False else None
            tagc(dd,cx,364,'LA COURONNE : QUELLE AIRE ?',CORAL)
        elif key=='q':
            tile(dd,cx-120,122,240,40,'AIRE DE LA COURONNE',CORAL,11)
            # petit anneau en haut, options en dessous
            if lt>0.3: opt(dd,170,'A','25 PI CM²',GOLD,11)
            if lt>1.9: opt(dd,218,'B','IMPOSSIBLE',CORAL,11)
            if lt>4.5: opt(dd,266,'C','100 PI CM²',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            box(dd,cx-120,150,240,78,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            T(dd,'A :',cx-100,176,26,'press',20,GOLD)
            pitxt(dd,cx+34,176,'25',20,GOLD)
            if lt>0.5: stamp(dd,cx,284,'≈ 78,5 CM²'.replace('≈','~'),CYAN,12)
            tagc(dd,cx,364,'RÉPONSE : A',GOLD)
        elif key=='r1':
            twocirc(dd,9,chord=True,tang=True)
            if lt>0.6: line(dd,(CX0,CY0),(CX0,CY0-RS),CYAN,4)
            if lt>2.0: line(dd,(CX0,CY0),(CX0+HW,CY0-RS),CORAL,4)
            tagc(dd,cx,364,'CENTRE, MILIEU, PUIS BOUT',CYAN)
        elif key=='r2':
            twocirc(dd,9,chord=True,tang=True,dot=False)
            poly(dd,[(CX0,CY0),(CX0,CY0-RS),(CX0+HW,CY0-RS)],DGD)
            line(dd,(CX0,CY0),(CX0,CY0-RS),CYAN,4); line(dd,(CX0,CY0),(CX0+HW,CY0-RS),CORAL,4); line(dd,(CX0,CY0-RS),(CX0+HW,CY0-RS),GOLD,4)
            box(dd,CX0-12,CY0-RS,12,12,fill=None,border=CREAM,bw=2)
            if lt>0.8: stamp(dd,CX0-4,CY0+44,'ANGLE DROIT',GRN,9)
            tagc(dd,cx,364,'UN TRIANGLE RECTANGLE',GOLD)
        elif key=='r3':
            twocirc(dd,9,chord=True,tang=True,dot=False)
            poly(dd,[(CX0,CY0),(CX0,CY0-RS),(CX0+HW,CY0-RS)],DGD)
            line(dd,(CX0,CY0),(CX0,CY0-RS),CYAN,4); line(dd,(CX0,CY0),(CX0+HW,CY0-RS),CORAL,4); line(dd,(CX0,CY0-RS),(CX0+HW,CY0-RS),GOLD,4)
            if lt>0.3: T(dd,'r',CX0-14,CY0-RS/2-8,16,'press',12,CYAN,align='c',shadow=(2,2,BLACK))
            if lt>1.6: T(dd,'5',CX0+HW/2,CY0-RS-18,20,'press',14,GOLD,align='c',shadow=(2,2,BLACK))
            if lt>3.0: T(dd,'R',CX0+HW/2+12,CY0-RS/2+8,16,'press',12,CORAL,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'r, 5 ET R',GOLD)
        elif key=='r4':
            T(dd,'R² - r² = 5²',cx,132,26,'press',17,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>0.7: T(dd,'R² - r² = 25',cx,184,26,'press',17,GOLD,align='c',shadow=(3,3,BLACK))
            if lt>1.6: tile(dd,cx-110,244,220,70,'= 25',GOLD,30)
            tagc(dd,cx,364,'LA DIFFÉRENCE DES CARRÉS : 25',GOLD)
        elif key=='r5':
            cring(dd)
            pitxt(dd,cx,336,'',16,GOLD,post=' × (R² - r²)')
            T(dd,'AIRE = π × (R² − r²)'.replace('π','P'),cx,0,0,'press',1,CREAM) if False else None
            if lt>0.6: stamp(dd,cx,184,'COURONNE',CORAL,12)
            if lt>1.4: pitxt(dd,cx,330,'π × 25',16,CREAM) if False else None
            tagc(dd,cx,364,'AIRE = PI × LA DIFFÉRENCE',GOLD)
        elif key=='r6':
            box(dd,cx-120,150,240,78,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            pitxt(dd,cx,176,'25',24,GOLD)
            if lt>0.8: tile(dd,cx-110,252,220,56,'≈ 78,5 CM²'.replace('≈','~'),CYAN,16)
            tagc(dd,cx,364,'25 PI = 78,5 CM² ENVIRON',CYAN)
        elif key=='r7':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#131'
    def fn(lay,dd):
        T(dd,'AUCUN RAYON DONNÉ :',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'CALCULE L’AIRE !',SW/2,52,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cy=232; cring(dd); circ(dd,CX0,cy,RB,CORAL,4); circ(dd,CX0,cy,RS,CYAN,4)
        line(dd,(CX0-HW,cy-RS),(CX0+HW,cy-RS),GOLD,5)
        brk(dd,CX0-HW,CX0+HW,cy-RS-34,'10 CM',GOLD)
        qm(dd,CX0,cy+RS+8-60,t,CORAL,40) if False else qm(dd,CX0,cy+14,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="IL MANQUE LES RAYONS. OU PAS ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#132','ENREGISTRE CETTE ÉNIGME')
