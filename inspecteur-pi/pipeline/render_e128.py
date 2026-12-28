from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#128'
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


WBC=CREAM; BBC=rgb('#05050A')
def ball(dd,x,y,r,white=True):
    disc(dd,x,y,r+1.5,DARK if white else rgb('#9AA0C8')); disc(dd,x,y,r,WBC if white else BBC)
def urn(dd,cx,y,w=96,h=96,col=CREAM,ring=None):
    if ring is not None: box(dd,cx-w/2-8,y-12,w+16,h+20,fill=None,border=ring,bw=3) if False else dd.rectangle([(cx-w/2-8)*S,(y-12)*S,(cx+w/2+8)*S,(y+h+8)*S],outline=ring,width=3*S)
    box(dd,cx-w/2,y,w,h,fill=rgb('#1B2142'),border=col,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-w/2-6,y-8,w+12,10,fill=col,border=DARK,bw=2)
def heap(dd,cx,y,nw,nb,r=4.2,perrow=10,seed=3):
    rnd=random.Random(seed); n=nw+nb; items=[True]*nw+[False]*nb; rnd.shuffle(items)
    rows=(n+perrow-1)//perrow
    for i,wh in enumerate(items):
        rr,cc=divmod(i,perrow); 
        x=cx-(perrow-1)*(2*r+1)/2+cc*(2*r+1)+(r if rr%2 else 0)*0
        yy=y-rr*(2*r+0.8)
        ball(dd,x,yy,r,wh)
def inurn(dd,cx,y,w,h,nw,nb,r=3.6,seed=5,show_white_only=False):
    perrow=int((w-10)/(2*r+1))
    heap(dd,cx,y+h-r-4,nw,nb,r,perrow,seed)
def bars(dd,cx,y):
    box(dd,cx-70,y,140,110,fill=rgb('#0D1226'),border=GREY,bw=3)
    for i in range(5): box(dd,cx-56+i*28,y,8,110,fill=GREY)
def padlock(dd,cx,y,open_=False,col=GOLD):
    box(dd,cx-20,y+22,40,32,fill=col,border=DARK,bw=3,shadow=(3,3,BLACK))
    if open_:
        line(dd,(cx+14,y+22),(cx+14,y+6),CREAM,5); line(dd,(cx+14,y+6),(cx+2,y-2),CREAM,5) if False else None
        line(dd,(cx+14,y+6),(cx+14,y),CREAM,5); line(dd,(cx+14,y),(cx-2,y),CREAM,5)
    else:
        line(dd,(cx-12,y+22),(cx-12,y+6),CREAM,5); line(dd,(cx+12,y+22),(cx+12,y+6),CREAM,5); line(dd,(cx-12,y+6),(cx+12,y+6),CREAM,5)
    disc(dd,cx,y+36,4,DARK)
def face(dd,cx,y,blind=True):
    disc(dd,cx,y,24,DARK); disc(dd,cx,y,22,rgb('#F2C9A0'))
    if blind: box(dd,cx-24,y-9,48,12,fill=rgb('#111111'))
    box(dd,cx-8,y+10,16,3,fill=rgb('#7B3F2B'))
HEADS_={'s1':[('Tu es ',CREAM),('prisonnier',CORAL)],
 's2':[('50 ',CREAM),('blanches',CREAM),(', 50 ',CREAM),('noires',GREY)],
 's3':[('Et ',CREAM),('2 urnes',GOLD)],
 's4':[('Tu répartis ',CREAM),('comme tu veux',GOLD)],
 's5':[('Le gardien choisit ',CREAM),('au hasard',CORAL)],
 's6':[('Tu pioches ',CREAM),('les yeux bandés',CYAN)],
 's7':[('Blanche',GOLD),(' : tu es ',CREAM),('libre',GRN)],
 'q':[('Comment ',CREAM),('répartir',GOLD),(NB+'?',CREAM)],
 'r0':[('Une ',CREAM),('seule blanche',GOLD),(' seule',CREAM)],
 'r1':[('Urne 1 : ',CREAM),('libre à coup sûr',GRN)],
 'r2':[('Urne 2 : ',CREAM),('presque 1 sur 2',CYAN)],
 'r3':[('Au total : ',CREAM),('environ 75 %',GOLD)],
 'r4':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','s7','q')
UA=84; UB=228
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            bars(dd,cx,150); padlock(dd,cx,196)
            tagc(dd,cx,364,'TU ES ENFERMÉ',CORAL)
        elif key=='s2':
            if lt>0.2: heap(dd,cx-72,262,50,0,5,8,seed=2)
            if lt>0.9: tile(dd,cx-130,274,116,44,'50',CREAM,20)
            if lt>1.4: heap(dd,cx+72,262,0,50,5,8,seed=4)
            if lt>1.9: tile(dd,cx+14,274,116,44,'50',GREY,20)
            tagc(dd,cx,364,'50 BLANCHES ET 50 NOIRES',GOLD)
        elif key=='s3':
            urn(dd,UA,190); urn(dd,UB,190)
            if lt>0.4: T(dd,'URNE 1',UA,150,14,'press',10,CREAM,align='c'); T(dd,'URNE 2',UB,150,14,'press',10,CREAM,align='c')
            tagc(dd,cx,364,'DEUX URNES',GOLD)
        elif key=='s4':
            urn(dd,UA,170); urn(dd,UB,170)
            if lt>0.5: inurn(dd,UA,170,96,96,int(min(lt-0.5,2)*7),int(min(lt-0.5,2)*3),seed=1)
            if lt>0.8: inurn(dd,UB,170,96,96,int(min(lt-0.8,2)*9),int(min(lt-0.8,2)*9),seed=6)
            if lt>2.3: stamp(dd,cx,306,'AUCUNE URNE VIDE',CORAL,10)
            tagc(dd,cx,364,'TU RÉPARTIS COMME TU VEUX',GOLD)
        elif key=='s5':
            pick=int(lt*4)%2
            urn(dd,UA,170,ring=(CORAL if pick==0 else None)); urn(dd,UB,170,ring=(CORAL if pick==1 else None))
            inurn(dd,UA,170,96,96,12,12,seed=1); inurn(dd,UB,170,96,96,38,38,seed=6)
            T(dd,'?',cx,214,40,'press',30,GOLD,align='c',shadow=(3,3,BLACK))
            if lt>1.6: stamp(dd,cx,306,'AU HASARD',CORAL,12)
            tagc(dd,cx,364,'UNE URNE AU HASARD',CORAL)
        elif key=='s6':
            urn(dd,cx+50,190,w=96,h=96); inurn(dd,cx+50,190,96,96,26,26,seed=2)
            face(dd,cx-70,230)
            by=170-int(min(lt,1.5)*14)
            if lt>0.4: ball(dd,cx+50,by,8,True)
            if lt>0.4: arrow_d(dd,cx+50,120+0,26,GOLD) if False else None
            tagc(dd,cx,364,'LES YEUX BANDÉS',CYAN)
        elif key=='s7':
            ball(dd,cx-60,200,26,True); padlock(dd,cx+60,172,open_=True,col=GRN)
            if lt>0.5: stamp(dd,cx,300,'TU ES LIBRE !',GRN,12)
            tagc(dd,cx,364,'BLANCHE = LIBRE',GRN)
        elif key=='q':
            urn(dd,cx-46,126,w=60,h=52); urn(dd,cx+46,126,w=60,h=52)
            qm(dd,cx,108,t,GOLD,26) if False else None
            if lt>1.4: opt(dd,196,'A','MOITIÉ-MOITIÉ',CORAL,11)
            if lt>2.68: opt(dd,244,'B','BLANCHES ENSEMBLE',GOLD,10)
            if lt>4.1: opt(dd,292,'C','UNE BLANCHE SEULE',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key in ('r0','r1','r2'):
            ra=GRN if key=='r1' else None; rb=CYAN if key=='r2' else None
            urn(dd,UA,162,ring=ra); urn(dd,UB,162,ring=rb)
            T(dd,'URNE 1',UA,128,14,'press',10,CREAM,align='c'); T(dd,'URNE 2',UB,128,14,'press',10,CREAM,align='c')
            ball(dd,UA,162+96-8,5.5,True)
            inurn(dd,UB,162,96,96,49,50,r=3.6,seed=9)
            if key=='r0' and lt>1.0: stamp(dd,cx,300,'UNE SEULE BLANCHE',GOLD,10)
            if key=='r1' and lt>1.8: tile(dd,UA-44,282,88,42,'100 %',GRN,16)
            if key=='r2':
                if lt>1.0: tile(dd,UB-66,280,132,42,'49 / 99',CYAN,16)
                if lt>3.4: T(dd,'PRESQUE 1 SUR 2',UB,330,14,'press',10,CYAN,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,{'r0':'UNE BLANCHE SEULE, URNE 1','r1':'URNE 1 : LIBRE À COUP SÛR','r2':'URNE 2 : PRESQUE UNE CHANCE SUR DEUX'}[key],{'r0':GOLD,'r1':GRN,'r2':CYAN}[key])
        elif key=='r3':
            T(dd,'50 % + 25 %',cx,150,22,'press',17,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>0.7: line(dd,(cx-110,196),(cx+110,196),CREAM,3); tile(dd,cx-125,214,250,62,'ENV. 75 %',GOLD,24)
            if lt>2.3:
                T(dd,'AU LIEU DE 50 %',cx,300,18,'press',12,CORAL,align='c',shadow=(3,3,BLACK))
                line(dd,(cx-90,306),(cx+90,306),RED,2) if False else None
            tagc(dd,cx,364,'ENVIRON 3 CHANCES SUR 4',GOLD)
        elif key=='r4':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#128'
    def fn(lay,dd):
        T(dd,'UNE BILLE BLANCHE',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ET TU ES LIBRE ?',SW/2,52,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        urn(dd,SW/2-70,196,w=100,h=92); urn(dd,SW/2+70,196,w=100,h=92)
        inurn(dd,SW/2-70,196,100,92,13,13,seed=1); inurn(dd,SW/2+70,196,100,92,13,13,seed=6)
        qm(dd,SW/2,128,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="COMMENT RÉPARTIR LES BILLES ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#129','ENVOIE-LA À QUELQU’UN')
