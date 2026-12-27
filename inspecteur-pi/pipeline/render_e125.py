from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#125'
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

TC=(156,224); TR=88; CR=13
WOOD=rgb('#8A5A34'); WOOD2=rgb('#A86B3F'); WOODD=rgb('#4A2A16')
def table(dd,r=TR,c=TC):
    disc(dd,c[0],c[1],r+6,WOODD); disc(dd,c[0],c[1],r,WOOD2); disc(dd,c[0],c[1],r-8,WOOD)
def mir(p): return (2*TC[0]-p[0],2*TC[1]-p[1])
def pol(a,rr): a=math.radians(a); return (TC[0]+rr*math.cos(a),TC[1]+rr*math.sin(a))
CROWD=[pol(a,rr) for a,rr in ((0,0),(0,44),(60,44),(120,44),(180,44),(240,44),(300,44),(20,72),(80,72),(140,72),(200,72),(260,72),(320,72))]
HEADS_={'s1':[('Une pièce ',CREAM),('chacun',GOLD),(' à son tour',CREAM)] if False else [('Chacun ',CREAM),('son tour',GOLD)],
 's2':[('Ni ',CREAM),('contact',CORAL),(', ni ',CREAM),('débord',CYAN)],
 's3':[('Plus de place : ',CREAM),('perdu',RED)],
 'q':[('Ta ',CREAM),('première',GOLD),(' pièce : où'+NB+'?',CREAM)],
 'r0':[('Au ',CREAM),('centre',GOLD),(NB+'!',CREAM)],
 'r1':[('Pile au ',CREAM),('milieu',GOLD)],
 'r2':[('Juste ',CREAM),('en face',CORAL),(' de lui',CREAM)],
 'r3':[('Pourquoi ça ',CREAM),('marche',GOLD),(NB+'?',CREAM)],
 'r4':[('Il trouve une ',CREAM),('place',CYAN)],
 'r5':[('La ',CREAM),('symétrique',GOLD),(' est libre',CREAM)],
 'r6':[('Tu as ',CREAM),('toujours',GOLD),(' un coup',CREAM)],
 'r7':[('Lui est ',CREAM),('bloqué',RED),(NB+'!',CREAM)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
PAIRS=[pol(35,50),pol(150,62),pol(250,40)]
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            table(dd)
            seq=[(pol(300,52),CYAN),(pol(100,56),CORAL),(pol(190,40),CYAN),(pol(20,66),CORAL),(pol(235,66),CYAN),(pol(140,34),CORAL)]
            for i,(p,c) in enumerate(seq):
                if lt>0.15+0.45*i: pcoin(dd,p[0],p[1],CR,c)
            tagc(dd,cx,364,'À TOUR DE RÔLE, UNE PIÈCE',GOLD)
        elif key=='s2':
            table(dd)
            a=pol(210,50); pcoin(dd,a[0],a[1],CR,CYAN)
            if lt<1.6 or int(lt*3)%2==0:
                b=(a[0]+16,a[1]+12); pcoin(dd,b[0],b[1],CR,CORAL)
                xmark_(dd,b[0]+4,b[1],20,6,RED)
            if lt>0.9:
                e=pol(330,TR); pcoin(dd,e[0],e[1],CR,CORAL); xmark_(dd,e[0],e[1],18,6,RED)
            tagc(dd,cx,364,'NI CONTACT, NI DÉBORD',CORAL)
        elif key=='s3':
            table(dd)
            for i,p in enumerate(CROWD): pcoin(dd,p[0],p[1],CR,CYAN if i%2==0 else CORAL)
            if lt>0.3: stamp(dd,cx,TC[1]+104,'PLUS DE PLACE = PERDU',RED,10)
            if lt>1.9: stamp(dd,cx,TC[1]-20,'TU COMMENCES !',GOLD,11)
            tagc(dd,cx,364,'LE PREMIER BLOQUÉ PERD',RED)
        elif key=='q':
            table(dd,36,(cx,152)); qm(dd,cx,136,t,GOLD,30)
            if lt>1.3: opt(dd,196,'A','AU CENTRE',CORAL,11)
            if lt>1.99: opt(dd,244,'B','SUR LE BORD',GOLD,11)
            if lt>2.85: opt(dd,292,'C','AU HASARD',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD) if False else None
        elif key=='r0':
            table(dd)
            pcoin(dd,TC[0],TC[1],CR,GOLD,ring=GOLD if blink(t) else None)
            if lt>0.5: stamp(dd,cx,TC[1]+104,'AU CENTRE !',GOLD,12)
            tagc(dd,cx,364,'RÉPONSE : AU CENTRE',GOLD)
        elif key=='r1':
            table(dd)
            dline(dd,(TC[0]-TR,TC[1]),(TC[0]+TR,TC[1]),CREAM,2,dash=5,gap=4); dline(dd,(TC[0],TC[1]-TR),(TC[0],TC[1]+TR),CREAM,2,dash=5,gap=4)
            pcoin(dd,TC[0],TC[1],CR,GOLD)
            if lt>0.8: stamp(dd,cx,TC[1]+104,'PILE AU MILIEU',GOLD,11)
            tagc(dd,cx,364,'PREMIÈRE PIÈCE : LE CENTRE',GOLD)
        elif key=='r2':
            table(dd); pcoin(dd,TC[0],TC[1],CR,GOLD)
            tms=[(0.4,1.4),(2.7,3.7),(4.8,5.8)]
            for (ta,tb),p in zip(tms,PAIRS):
                if lt>ta: pcoin(dd,p[0],p[1],CR,CYAN)
                if lt>tb:
                    q_=mir(p); pcoin(dd,q_[0],q_[1],CR,CORAL)
                    dline(dd,p,q_,CREAM,1.5,dash=3,gap=4)
            tagc(dd,cx,364,'SA PIÈCE, LA TIENNE EN FACE',CORAL)
        elif key in ('r3','r4','r5'):
            table(dd); pcoin(dd,TC[0],TC[1],CR,GOLD)
            p=PAIRS[0]; q_=mir(p)
            if key!='r3' or lt>0.2: pcoin(dd,p[0],p[1],CR,CYAN)
            if key=='r3':
                qm(dd,q_[0],q_[1]-14,t,GOLD,24)
            else:
                dd.ellipse([(q_[0]-CR-3)*S,(q_[1]-CR-3)*S,(q_[0]+CR+3)*S,(q_[1]+CR+3)*S],outline=(GRN if key=='r5' else GOLD),width=3*S)
                dline(dd,p,q_,CREAM,1.5,dash=3,gap=4)
                if key=='r4':
                    T(dd,'PLACE TROUVÉE',p[0]+CR+6,p[1]-30,14,'silk7',10,CYAN,sp=1) if False else None
                    stamp(dd,cx,TC[1]+104,'ET SA JUMELLE ?',GOLD,11)
                else:
                    check(dd,q_[0],q_[1],10,4,GRN)
                    stamp(dd,cx,TC[1]+104,'ELLE EST LIBRE !',GRN,11)
            tagc(dd,cx,364,{'r3':'LA SYMÉTRIE FAIT TOUT','r4':'IL PLACE UNE PIÈCE','r5':'SA JUMELLE EST LIBRE'}[key],{'r3':GOLD,'r4':CYAN,'r5':GRN}[key])
        elif key=='r6':
            table(dd); pcoin(dd,TC[0],TC[1],CR,GOLD)
            for p in PAIRS:
                pcoin(dd,p[0],p[1],CR,CYAN); q_=mir(p); pcoin(dd,q_[0],q_[1],CR,CORAL)
            if lt>0.6: stamp(dd,cx,TC[1]+104,'TOUJOURS UN COUP',GOLD,11)
            tagc(dd,cx,364,'TU AS TOUJOURS UNE RÉPONSE',CORAL)
        elif key=='r7':
            table(dd)
            for i,p in enumerate(CROWD): pcoin(dd,p[0],p[1],CR,CYAN if i%2==1 else CORAL) if i>0 else pcoin(dd,p[0],p[1],CR,GOLD)
            if lt>0.4: stamp(dd,cx,TC[1]+104,'L’ADVERSAIRE PERD',RED,10)
            tagc(dd,cx,364,'C’EST LUI QUI EST BLOQUÉ',RED)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#125'
    def fn(lay,dd):
        T(dd,'TABLE RONDE, PIÈCES :',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TU GAGNES TOUJOURS',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        c=(SW/2,226); table(dd,82,c)
        for a,rr,col in ((300,50,CYAN),(110,48,CORAL),(200,30,CYAN)):
            p=(c[0]+rr*math.cos(math.radians(a)),c[1]+rr*math.sin(math.radians(a))); pcoin(dd,p[0],p[1],CR,col)
        pcoin(dd,c[0],c[1],CR,GOLD)
        qm(dd,SW/2+98,150,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="COMMENT GAGNER À COUP SÛR ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#126','ENREGISTRE CETTE ÉNIGME')
