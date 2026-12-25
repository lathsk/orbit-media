from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#121'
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

HOLEC=rgb('#0A0E1C')
def outline(dd,x,y,w,h,col,bw=2):
    box(dd,x,y,w,bw,fill=col); box(dd,x,y+h-bw,w,bw,fill=col); box(dd,x,y,bw,h,fill=col); box(dd,x+w-bw,y,bw,h,fill=col)
def rc(r): return (r[0]+r[2]/2, r[1]+r[3]/2)
def rect_poly(r): x,y,w,h=r; return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def line_ends(P,Q,r):
    dx,dy=Q[0]-P[0],Q[1]-P[1]; x,y,w,h=r; t0,t1=-1e9,1e9
    for p,d,lo,hi in ((P[0],dx,x,x+w),(P[1],dy,y,y+h)):
        if abs(d)<1e-9:
            if p<lo or p>hi: return None
        else:
            a,b=(lo-p)/d,(hi-p)/d
            if a>b: a,b=b,a
            t0=max(t0,a); t1=min(t1,b)
    return (P[0]+dx*t0,P[1]+dy*t0),(P[0]+dx*t1,P[1]+dy*t1)
def halfpoly(P,Q,side,big=700):
    dx,dy=Q[0]-P[0],Q[1]-P[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy*side,ux*side
    A=(P[0]-ux*big,P[1]-uy*big); Bq=(P[0]+ux*big,P[1]+uy*big)
    return [A,Bq,(Bq[0]+nx*big,Bq[1]+ny*big),(A[0]+nx*big,A[1]+ny*big)]
CK=(46,156,220,120); HL=(178,166,60,32)
def cake(dd,r=CK,hole=HL,hole_on=True,split=None,hlcake=False,hlhole=False,t=0.0):
    x,y,w,h=r
    box(dd,x,y,w,h,fill=BROWN,border=BROWN3,bw=3,shadow=(4,4,BLACK))
    box(dd,x+5,y+5,w-10,h-10,fill=CREAM)
    for cx_,cy_ in ((x+22,y+h-20),(x+w/2-14,y+h-20),(x+w/2+30,y+h-20),(x+22,y+h/2+4),(x+w-24,y+h-20)):
        if not (hole_on and hole and hole[0]-8<cx_<hole[0]+hole[2]+8 and hole[1]-8<cy_<hole[1]+hole[3]+8): disc(dd,cx_,cy_,4.5,CORAL)
    if split:
        P,Q,c1,c2=split
        fillp(dd,clip(rect_poly(r),halfpoly(P,Q,1)),c1); fillp(dd,clip(rect_poly(r),halfpoly(P,Q,-1)),c2)
        outline(dd,x,y,w,h,BROWN3,3)
    if hole_on and hole:
        box(dd,hole[0],hole[1],hole[2],hole[3],fill=HOLEC,border=(GOLD if hlhole else CORAL),bw=2)
def cline(dd,P,Q,r,col=GOLD,w=3,prog=1.0,ext=14):
    e=line_ends(P,Q,r)
    if not e: return
    (a,b)=e; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    a=(a[0]-ux*ext,a[1]-uy*ext); b2=(b[0]+ux*ext,b[1]+uy*ext)
    tgt=(a[0]+(b2[0]-a[0])*prog,a[1]+(b2[1]-a[1])*prog)
    line(dd,a,tgt,col,w)
def knife(dd,cx,y):
    poly(dd,[(cx-62,y+8),(cx+8,y),(cx+14,y+14),(cx-62,y+14)],rgb('#D8DEEB'),DARK)
    box(dd,cx+14,y+2,46,14,fill=BROWN2,border=BROWN3,bw=2)

HEADS_={'s1':[('Un seul ',CREAM),('coup',CORAL),(NB+'!',CREAM)],
 's2':[('Un gâteau ',CREAM),('rectangulaire',GOLD)],
 's3':[('Un morceau ',CREAM),('a disparu',CORAL)],
 's4':[('Un seul ',CREAM),('coup droit',CYAN)],
 'q':[('Où passe le ',CREAM),('couteau',GOLD),(NB+'?',CREAM)],
 'r0':[('Par les ',CREAM),('deux centres',GOLD),(NB+'!',CREAM)],
 'r1':[('Le centre ',CREAM),('coupe en deux',CYAN)],
 'r2':[('Gâteau et ',CREAM),('morceau',GOLD)],
 'r3':[('Une droite, ',CREAM),('deux centres',CORAL)],
 'r4':[('Moitié ',CREAM),('moins',GOLD),(' moitié',CREAM)],
 'r5':[('Deux parts ',CREAM),('égales',GOLD)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
CC=rc(CK); HC=rc(HL)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            cake(dd)
            if lt>0.5: qm(dd,cx,300,t,GOLD,36)
            tagc(dd,cx,364,'UN SEUL COUP, DEUX PARTS ÉGALES',GOLD)
        elif key=='s2':
            cake(dd,hole_on=False)
            tagc(dd,cx,364,'UN GÂTEAU RECTANGULAIRE',CYAN)
        elif key=='s3':
            cake(dd,hole_on=lt>0.9)
            if lt<0.9: box(dd,HL[0],HL[1]-int(lt*20),HL[2],HL[3],fill=CREAM,border=GOLD,bw=2)
            if lt>0.9 and blink(t): pass
            if lt>1.2: T(dd,'UN MORCEAU',cx,294,16,'silk7',13,GOLD,align='c',sp=1)
            tagc(dd,cx,364,'UN MORCEAU A DISPARU',CORAL)
        elif key=='s4':
            cake(dd)
            knife(dd,cx-20,310)
            tagc(dd,cx,364,'UN SEUL COUP DROIT',CYAN)
        elif key=='q':
            cake(dd)
            ang=lt*1.9; P=(CC[0]+42*math.sin(lt*2.3),CC[1]+26*math.cos(lt*1.7)); Q=(P[0]+math.cos(ang),P[1]+math.sin(ang))
            cline(dd,P,Q,CK,GOLD,2,ext=10)
            qm(dd,cx,300,t,CORAL,36)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            cake(dd,hlhole=lt>0.9)
            if lt>0.3: disc(dd,CC[0],CC[1],6,CYAN,DARK,2)
            if lt>0.9: disc(dd,HC[0],HC[1],6,GOLD,DARK,2)
            if lt>1.4: cline(dd,CC,HC,CK,GOLD,3,prog=min(1,(lt-1.4)/0.6))
            tagc(dd,cx,364,'LA DROITE PAR LES DEUX CENTRES',GOLD)
        elif key=='r1':
            R_=(66,150,180,110); c=rc(R_)
            angs=[0.35,1.2,2.1]; k=min(2,int(lt/1.35)); a=angs[k]
            P=c; Q=(c[0]+math.cos(a),c[1]+math.sin(a))
            box(dd,R_[0],R_[1],R_[2],R_[3],fill=BROWN,border=BROWN3,bw=3,shadow=(4,4,BLACK))
            fillp(dd,clip(rect_poly(R_),halfpoly(P,Q,1)),CYAN); fillp(dd,clip(rect_poly(R_),halfpoly(P,Q,-1)),GOLD)
            outline(dd,R_[0],R_[1],R_[2],R_[3],BROWN3,3)
            cline(dd,P,Q,R_,CREAM,2,ext=10)
            disc(dd,c[0],c[1],6,CORAL,DARK,2)
            if lt>0.3: T(dd,'MOITIÉ',cx,290,16,'silk7',13,CYAN,align='c',sp=1)
            tagc(dd,cx,364,'CENTRE : DEUX MOITIÉS ÉGALES',GOLD)
        elif key=='r2':
            cake(dd,hlcake=lt>0.8,hlhole=lt>2.3)
            if lt>0.8:
                outline(dd,CK[0]-4,CK[1]-4,CK[2]+8,CK[3]+8,CYAN,2); disc(dd,CC[0],CC[1],6,CYAN,DARK,2); T(dd,'GÂTEAU',cx,126,16,'silk7',13,CYAN,align='c',sp=1)
            if lt>2.3:
                disc(dd,HC[0],HC[1],6,GOLD,DARK,2); T(dd,'TROU',cx,298,16,'silk7',13,GOLD,align='c',sp=1)
            tagc(dd,cx,364,'GÂTEAU ENTIER, MORCEAU MANGÉ',CYAN)
        elif key=='r3':
            cake(dd,hlhole=True)
            disc(dd,CC[0],CC[1],6,CYAN,DARK,2); disc(dd,HC[0],HC[1],6,GOLD,DARK,2)
            cline(dd,CC,HC,CK,GOLD,3,prog=min(1,lt/1.6))
            tagc(dd,cx,364,'TRACE LA DROITE : DEUX CENTRES',GOLD)
        elif key=='r4':
            cake(dd,split=(CC,HC,CYAN,GOLD) if lt>0.4 else None)
            disc(dd,CC[0],CC[1],5,CORAL,DARK,2); disc(dd,HC[0],HC[1],5,CORAL,DARK,2)
            cline(dd,CC,HC,CK,CREAM,2,ext=10)
            if lt>1.5: T(dd,'MOITIÉ DU GÂTEAU',cx,292,16,'silk7',12,CREAM,align='c',sp=1)
            if lt>3.2: T(dd,'MOINS MOITIÉ DU TROU',cx,316,16,'silk7',12,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'DE CHAQUE CÔTÉ : MÊME RESTE',GOLD)
        elif key=='r5':
            cake(dd,split=(CC,HC,CYAN,GOLD))
            disc(dd,CC[0],CC[1],5,CORAL,DARK,2); disc(dd,HC[0],HC[1],5,CORAL,DARK,2)
            cline(dd,CC,HC,CK,CREAM,2,ext=10)
            if lt>0.5: stamp(dd,cx,306,'DEUX PARTS IDENTIQUES',GOLD,10)
            if lt>1.0: check(dd,cx,336,12,5,GRN)
            tagc(dd,cx,364,'DEUX PARTS IDENTIQUES',GOLD)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#121'
    def fn(lay,dd):
        T(dd,'GÂTEAU TROUÉ',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UN SEUL COUP !',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cake(dd,r=(46,126,220,130),hole=(178,138,60,34))
        qm(dd,SW/2,276,t,CORAL,48)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="DEUX PARTS ÉGALES ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#122','ENREGISTRE CETTE ÉNIGME')
