from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#130'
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


WATER=rgb('#1E5870'); WAVE=rgb('#3C8BA8'); BOARD=rgb('#7B4A2B')
BX=150; K=80   # pont à x=150, 1 km = 80 px
def river(dd,t,y0=200,y1=292):
    dd.rectangle([0,y0*S,SW*S,y1*S],fill=WATER)
    for i in range(9):
        for r in range(3):
            x=((i*44+r*17+t*22)%(SW+30))-15; yy=y0+16+r*26
            dd.rectangle([x*S,yy*S,(x+14)*S,(yy+2)*S],fill=WAVE)
    dd.rectangle([0,(y0-6)*S,SW*S,y0*S],fill=BROWN3); dd.rectangle([0,y1*S,SW*S,(y1+6)*S],fill=BROWN3)
def bridge(dd,cx=BX):
    box(dd,cx-34,154,10,50,fill=BROWN2,border=DARK,bw=2); box(dd,cx+24,154,10,50,fill=BROWN2,border=DARK,bw=2)
    box(dd,cx-52,140,104,16,fill=BROWN,border=DARK,bw=2,shadow=(3,3,BLACK))
    T(dd,'PONT',cx,122,14,'press',9,CREAM,align='c',shadow=(2,2,BLACK))
def boat(dd,x,y,flip=False):
    poly(dd,[(x-24,y-8),(x+24,y-8),(x+16,y+6),(x-16,y+6)],CORAL,DARK)
    box(dd,x-8,y-22,16,14,fill=CREAM,border=DARK,bw=2); box(dd,x-3,y-18,6,6,fill=CYAN)
    box(dd,x+(-24 if not flip else 18),y-12,6,4,fill=GOLD)
def bottle(dd,x,y):
    box(dd,x-4,y-9,8,16,fill=GRN,border=DARK,bw=2); box(dd,x-2,y-14,4,6,fill=GRN,border=DARK,bw=1); box(dd,x-2,y-16,4,3,fill=BROWN2)
def arrl(dd,x,y,w=24,col=CREAM):
    box(dd,x+6,y-2,w-6,5,fill=col); dd.polygon([((x+7)*S,(y-7)*S),((x+7)*S,(y+8)*S),((x)*S,(y+0.5)*S)],fill=col)
def brk(dd,xa,xb,y,txt,col=GOLD):
    line(dd,(xa,y),(xb,y),col,3); line(dd,(xa,y-6),(xa,y+6),col,3); line(dd,(xb,y-6),(xb,y+6),col,3)
    T(dd,txt,(xa+xb)/2,y+10,14,'press',11,col,align='c',shadow=(2,2,BLACK))
HEADS_={'s1':[('Un bateau ',CREAM),('remonte',CORAL),(' la rivière',CREAM)],
 's2':[('Sous le ',CREAM),('pont',GOLD),(', splash',CREAM),(NB+'!',CREAM)],
 's3':[('10 min',GOLD),(' plus tard',CREAM)],
 's4':[('Demi-tour',CORAL),(' !',CREAM)],
 's5':[('Rattrapée à ',CREAM),('1 km',GOLD),(' du pont',CREAM)],
 's6':[('Vitesse du bateau ',CREAM),('inconnue',CORAL)],
 'q':[('Vitesse du ',CREAM),('courant',CYAN),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('B',GOLD)],
 'r1':[('Place-toi ',CREAM),('dans l’eau',CYAN)],
 'r2':[('La bouteille ',CREAM),('ne bouge pas',GOLD)],
 'r3':[('Aller ',CREAM),('10 min',CYAN),(', retour ',CREAM),('10',CYAN)],
 'r4':[('20 minutes',GOLD),(' en tout',CREAM)],
 'r5':[('Le courant : ',CREAM),('1 km',GOLD)],
 'r6':[('3 km',GOLD),(' par heure',CREAM)],
 'r7':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            river(dd,t); bridge(dd)
            bx=300-min(lt,4)*40; boat(dd,bx,210); arrl(dd,bx-22,244,44,CREAM)
            if lt>0.8: T(dd,'CONTRE LE COURANT',cx,312,16,'press',10,CREAM,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'LE BATEAU REMONTE LA RIVIÈRE',CORAL)
        elif key=='s2':
            river(dd,t); bridge(dd)
            boat(dd,BX,210)
            by=min(196+max(lt-0.6,0)*30,262)
            if lt>0.6: bottle(dd,BX+4+max(lt-1.4,0)*6,by)
            if lt>1.6: stamp(dd,cx,326,'SPLASH !',CYAN,11)
            tagc(dd,cx,364,'UNE BOUTEILLE TOMBE À L’EAU',GOLD)
        elif key=='s3':
            river(dd,t); bridge(dd)
            boat(dd,70,210); bottle(dd,BX+40,256)
            tile(dd,cx-64,306,128,40,'10 MIN',GOLD,16)
            T(dd,'!',70,134,40,'press',30,CORAL,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'LE CAPITAINE S’EN APERÇOIT',CORAL)
        elif key=='s4':
            river(dd,t); bridge(dd)
            boat(dd,70+min(lt,3)*20,210,flip=True); bottle(dd,BX+40+lt*4,256)
            arrow_r(dd,24,172,44,GOLD)
            if lt>0.6: tile(dd,cx-120,306,240,40,'MÊME VITESSE DANS L’EAU',CYAN,9)
            tagc(dd,cx,364,'DEMI-TOUR !',GOLD)
        elif key=='s5':
            river(dd,t); bridge(dd)
            boat(dd,BX+K*1.0+20,210); bottle(dd,BX+K*1.0+20,258)
            if lt>0.3: brk(dd,BX,BX+K+20,300,'1 KM',GOLD)
            tagc(dd,cx,364,'RATTRAPÉE 1 KM PLUS BAS',GOLD)
        elif key=='s6':
            boat(dd,cx,260); T(dd,'?',cx,140,60,'press',48,CORAL,align='c',shadow=(4,4,BLACK))
            tile(dd,cx-110,290,220,44,'VITESSE DU BATEAU ?',CORAL,10)
            tagc(dd,cx,364,'VITESSE DU BATEAU : INCONNUE',CORAL)
        elif key=='q':
            river(dd,t,128,184); bottle(dd,cx-30,172); arrow_r(dd,cx+10,156,50,GOLD)
            tile(dd,cx-60,112,0,0,'',GOLD,1) if False else None
            if lt>1.3: opt(dd,206,'A','1,5 KM/H',CORAL,11)
            if lt>3.0: opt(dd,252,'B','3 KM/H',GOLD,11)
            if lt>4.5: opt(dd,298,'C','6 KM/H',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-120,150,240,78,'B : 3 KM/H',GOLD,20)
            if lt>0.5: stamp(dd,cx,284,'LE COURANT',CYAN,12)
            tagc(dd,cx,364,'RÉPONSE : B, 3 KM PAR HEURE',GOLD)
        elif key=='r1':
            river(dd,t,170,300); insp(dd,cx,240,t,3.0)
            T(dd,'DANS L’EAU',cx,314,16,'press',11,CYAN,align='c',shadow=(2,2,BLACK))
            tagc(dd,cx,364,'PLACE-TOI DANS L’EAU',CYAN)
        elif key=='r2':
            river(dd,t,170,300); bottle(dd,cx,236)
            if lt>0.5: tile(dd,cx-90,122,180,40,'0 KM/H',GOLD,18)
            if lt>1.2: stamp(dd,cx,324,'IMMOBILE',GRN,11)
            tagc(dd,cx,364,'POUR TOI, ELLE NE BOUGE PAS',GOLD)
        elif key=='r3':
            tile(dd,cx-140,150,130,70,'ALLER',CORAL,18) 
            tile(dd,cx+10,150,130,70,'RETOUR',CYAN,16)
            if lt>0.4: T(dd,'10 MIN',cx-75,236,18,'press',14,GOLD,align='c',shadow=(2,2,BLACK)); arrl(dd,cx-102,276,44,CORAL)
            if lt>1.4: T(dd,'10 MIN',cx+75,236,18,'press',14,GOLD,align='c',shadow=(2,2,BLACK)); arrow_r(dd,cx+58,276,44,CYAN)
            tagc(dd,cx,364,'ALLER 10 MIN, RETOUR 10 MIN',CYAN)
        elif key=='r4':
            T(dd,'10 + 10',cx,140,30,'press',22,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>0.6: tile(dd,cx-120,200,240,86,'20 MIN',GOLD,34)
            tagc(dd,cx,364,'VINGT MINUTES EN TOUT',GOLD)
        elif key=='r5':
            river(dd,t); bridge(dd)
            bottle(dd,BX+min(lt/3.0,1)*(K+20),258)
            if lt>1.0: brk(dd,BX,BX+K+20,300,'1 KM',GOLD)
            tagc(dd,cx,364,'LE COURANT A EMPORTÉ LA BOUTEILLE',GOLD)
        elif key=='r6':
            tile(dd,cx-60,126,120,46,'1 KM',CREAM,20)
            line(dd,(cx-90,188),(cx+90,188),CREAM,3)
            if lt>0.3: tile(dd,cx-70,200,140,46,'20 MIN',CREAM,20)
            if lt>1.2: T(dd,'=',cx,262,24,'press',20,CREAM,align='c')
            if lt>1.8: tile(dd,cx-120,290,240,56,'3 KM/H',GOLD,26)
            tagc(dd,cx,364,'1 KM EN 20 MIN = 3 KM/H',GOLD)
        elif key=='r7':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#130'
    def fn(lay,dd):
        T(dd,'UNE BOUTEILLE TOMBE :',SW/2,8,44,'anton',28,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE COURANT ?',SW/2,52,46,'anton',38,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        river(dd,t,196,290); bridge(dd); boat(dd,230,212); bottle(dd,BX+10,252); arrow_r(dd,BX+30,270,50,GOLD)
        qm(dd,SW-56,118,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="QUELLE EST SA VITESSE ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#131','ENVOIE-LA À QUELQU’UN')
