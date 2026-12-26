from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#124'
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

PC=(156,240); PR=64
ICEW=rgb('#EAF6FF'); ICES=rgb('#B9D4EA')
def bear(dd,cx,feet,k=1.0,col=None,shade=None):
    col=col or ICEW; shade=shade or ICES
    bx=cx-41*k; by=feet-38*k
    box(dd,bx+4*k,by+26*k,10*k,12*k,fill=shade,border=DARK,bw=2); box(dd,bx+40*k,by+26*k,10*k,12*k,fill=shade,border=DARK,bw=2)
    box(dd,bx,by,56*k,30*k,fill=col,border=DARK,bw=3)
    box(dd,bx+50*k,by-8*k,26*k,24*k,fill=col,border=DARK,bw=3)
    box(dd,bx+52*k,by-13*k,8*k,8*k,fill=col,border=DARK,bw=2)
    box(dd,bx+70*k,by+3*k,13*k,11*k,fill=shade,border=DARK,bw=2)
    box(dd,bx+78*k,by+3*k,5*k,4*k,fill=DARK); disc(dd,bx+66*k,by,2.2*k,DARK)
IL1=rgb('#1E88C8'); IL2=rgb('#D49A00'); IL3=rgb('#E0452B'); ITX=rgb('#14425E')
def pole_view(dd,show_rings=True):
    disc(dd,PC[0],PC[1],104,rgb('#16304A'),CYAN,3)
    disc(dd,PC[0],PC[1],98,ICEW)
    for rr in (32,64,96): disc(dd,PC[0],PC[1],rr,None,ICES,1)
def arcpt(a_deg,r=PR): a=math.radians(a_deg); return (PC[0]+r*math.cos(a),PC[1]+r*math.sin(a))
def hunter(dd,p,t,k=2.0): pri(dd,p[0],p[1]+13,t,k)
def pole_flag(dd):
    line(dd,(PC[0],PC[1]),(PC[0],PC[1]-22),DARK,2); poly(dd,[(PC[0],PC[1]-22),(PC[0]+14,PC[1]-17),(PC[0],PC[1]-12)],CORAL,DARK)
def compass(dd,x,y):
    T(dd,'N',x,y-24,14,'press',11,CREAM,align='c'); arrow_d(dd,x,y-8,22,CREAM) if False else None
    line(dd,(x,y+14),(x,y-10),CREAM,2); poly(dd,[(x-5,y-8),(x+5,y-8),(x,y-17)],CREAM)
    T(dd,'S',x,y+16,14,'press',11,CREAM,align='c')
HEADS_={'s1':[('Un kilomètre ',CREAM),('vers le sud',CYAN)],
 's2':[('Un kilomètre ',CREAM),('vers l’est',GOLD)],
 's3':[('Un kilomètre ',CREAM),('vers le nord',CORAL)],
 's4':[('Retour au ',CREAM),('départ',GOLD),(NB+'?',CREAM)],
 'q':[('Ours : quelle ',CREAM),('couleur',GOLD),(NB+'?',CREAM)],
 'r0':[('Un ours ',CREAM),('blanc',GOLD),(NB+'!',CREAM)],
 'r1':[('Il est au ',CREAM),('pôle Nord',CYAN)],
 'r2':[('Du pôle, tout va ',CREAM),('au sud',GOLD)],
 'r3':[('Un kilomètre ',CREAM),('vers le sud',CYAN)],
 'r4':[('Vers l’est : il ',CREAM),('tourne',GOLD)],
 'r5':[('Puis tout droit ',CREAM),('au nord',CORAL)],
 'r6':[('Retour au ',CREAM),('départ',GOLD),(NB+'!',CREAM)],
 'r7':[('Au pôle Nord : ',CREAM),('ours blanc',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
A0=(112,150); L_=80
def flat(dd,t,lt,upto,gap=False):
    # plan : départ A0, sud puis est puis nord
    P1=(A0[0],A0[1]+L_); P2=(A0[0]+L_,A0[1]+L_); P3=(A0[0]+L_,A0[1])
    pts=[A0,P1,P2,P3]
    for i in range(upto):
        a,b_=pts[i],pts[i+1]
        p=min(1,max(0,lt/1.3)) if i==upto-1 else 1
        e=(a[0]+(b_[0]-a[0])*p,a[1]+(b_[1]-a[1])*p)
        line(dd,a,e,[CYAN,GOLD,CORAL][i],4)
    disc(dd,A0[0],A0[1],6,GRN,DARK,2); T(dd,'DÉPART',A0[0]-12,A0[1]-4,14,'silk7',10,GRN,align='r',sp=1)
    return pts
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key in ('s1','s2','s3','s4'):
            box(dd,40,118,232,232,fill=rgb('#10203A'),border=EDGE,bw=2)
            for k_ in range(1,6):
                box(dd,40+k_*232//6,118,1,232,fill=rgb('#1A3050')); box(dd,40,118+k_*232//6,232,1,fill=rgb('#1A3050'))
            compass(dd,262,150) if False else None
            up={'s1':1,'s2':2,'s3':3,'s4':3}[key]
            pts=flat(dd,t,lt if key!='s4' else 9,up)
            cur=pts[up]
            if key=='s1':
                e=(A0[0],A0[1]+L_*min(1,lt/1.3)); hunter(dd,e,t)
                if lt>0.6: T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN)
            elif key=='s2':
                hunter(dd,(A0[0]+L_*min(1,lt/1.3),A0[1]+L_),t); T(dd,'1 KM',A0[0]+34,A0[1]+L_+16,14,'press',11,GOLD)
                T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN)
            elif key=='s3':
                hunter(dd,(A0[0]+L_,A0[1]+L_-L_*min(1,lt/1.3)),t); T(dd,'1 KM',A0[0]+L_+10,A0[1]+34,14,'press',11,CORAL)
                T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN); T(dd,'1 KM',A0[0]+34,A0[1]+L_+16,14,'press',11,GOLD)
            else:
                hunter(dd,pts[3],t)
                dline(dd,pts[3],A0,RED,3,dash=5,gap=4)
                if blink(t): T(dd,'?',(A0[0]+pts[3][0])/2,A0[1]-26,30,'press',22,RED,align='c')
                T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN); T(dd,'1 KM',A0[0]+34,A0[1]+L_+16,14,'press',11,GOLD); T(dd,'1 KM',A0[0]+L_+10,A0[1]+34,14,'press',11,CORAL)
                if lt>0.8: stamp(dd,cx,318,'RETOUR AU DÉPART ?!',GOLD,10)
            T(dd,'N',256,128,14,'press',11,CREAM,align='c'); line(dd,(256,166),(256,142),CREAM,2); poly(dd,[(250,144),(262,144),(256,134)],CREAM); T(dd,'S',256,170,14,'press',11,CREAM,align='c')
            tagc(dd,cx,364,{'s1':'UN KILOMÈTRE VERS LE SUD','s2':'PUIS VERS L’EST','s3':'PUIS VERS LE NORD','s4':'IL REVIENT AU DÉPART'}[key],{'s1':CYAN,'s2':GOLD,'s3':CORAL,'s4':GOLD}[key])
        elif key=='q':
            cols=[rgb('#8A5A34'),rgb('#2A2A30'),ICEW]; shs=[rgb('#6B4220'),rgb('#14141A'),ICES]
            i=int(t*1.3)%3
            bear(dd,cx,262,1.55,cols[i],shs[i])
            if lt>0.4: qm(dd,cx+10,126,t,CORAL,40)
            tagc(dd,cx,364,'MARRON, NOIR OU BLANC ?',GOLD)
        elif key=='r0':
            bear(dd,cx,250,1.6)
            if lt>0.5: stamp(dd,cx,290,'L’OURS EST BLANC',GOLD,11)
            if lt>1.0: check(dd,cx,330,16,6,GRN)
            tagc(dd,cx,364,'RÉPONSE : BLANC',GOLD)
        elif key=='r1':
            disc(dd,cx,244,92,rgb('#1F5E8C'),CYAN,3)
            disc(dd,cx-22,226,26,rgb('#2E8B57')); disc(dd,cx+30,262,34,rgb('#2E8B57')); disc(dd,cx-30,282,18,rgb('#2E8B57'))
            disc(dd,cx,166,24,ICEW,ICES,2)
            hunter(dd,(cx,170),t,1.2)
            if lt>0.5:
                line(dd,(cx+14,160),(cx+38,130),GOLD,2); T(dd,'PÔLE NORD',cx+40,118,14,'press',10,GOLD)
            tagc(dd,cx,364,'LE CHASSEUR EST AU PÔLE NORD',CYAN)
        elif key=='r2':
            pole_view(dd)
            disc(dd,PC[0],PC[1],5,GOLD,DARK,2)
            for i in range(8):
                if lt>0.15+0.18*i:
                    a=math.radians(i*45+22); e=(PC[0]+80*math.cos(a),PC[1]+80*math.sin(a)); s_=(PC[0]+10*math.cos(a),PC[1]+10*math.sin(a))
                    line(dd,s_,e,CORAL,3)
                    poly(dd,[(e[0]+9*math.cos(a),e[1]+9*math.sin(a)),(e[0]+4*math.cos(a+1.57),e[1]+4*math.sin(a+1.57)),(e[0]+4*math.cos(a-1.57),e[1]+4*math.sin(a-1.57))],CORAL)
            tagc(dd,cx,364,'DU PÔLE : TOUT VA VERS LE SUD',GOLD)
        elif key in ('r3','r4','r5','r6'):
            pole_view(dd); P1=arcpt(90)
            p1=min(1,lt/1.4) if key=='r3' else 1
            e1=(PC[0],PC[1]+PR*p1); line(dd,PC,e1,IL1,4)
            hp=e1
            if key in ('r4','r5','r6'):
                pa=min(1,max(0,(lt-0.2)/2.4)) if key=='r4' else 1
                n=int(40*pa)+1
                pts_=[arcpt(90-57.3*(i/40)) for i in range(n)]
                for i in range(len(pts_)-1): line(dd,pts_[i],pts_[i+1],IL2,4)
                hp=pts_[-1]
            if key in ('r5','r6'):
                P2=arcpt(90-57.3); pn=min(1,lt/2.0) if key=='r5' else 1
                e3=(P2[0]+(PC[0]-P2[0])*pn,P2[1]+(PC[1]-P2[1])*pn); line(dd,P2,e3,IL3,4); hp=e3
            pole_flag(dd)
            disc(dd,PC[0],PC[1],5,GRN,DARK,2)
            hunter(dd,hp,t,1.8) if key!='r6' else None
            if key=='r3' and lt>0.7: T(dd,'1 KM',PC[0]+10,PC[1]+34,14,'press',11,ITX)
            if key=='r4' and lt>1.0: T(dd,'1 KM',PC[0]-26,PC[1]+80,14,'press',11,ITX)
            if key=='r6':
                if lt>0.3: check(dd,PC[0]+4,PC[1]+34,16,6,GRN)
            tg={'r3':('1 KM VERS LE SUD',CYAN),'r4':('1 KM VERS L’EST : UN ARC',GOLD),'r5':('1 KM VERS LE NORD',CORAL),'r6':('DÉPART = ARRIVÉE',GOLD)}[key]
            tagc(dd,cx,364,tg[0],tg[1])
        elif key=='r7':
            box(dd,0,276,SW,60,fill=ICEW); box(dd,0,276,SW,4,fill=ICES)
            bear(dd,cx-30,284,1.4); hunter(dd,(cx+92,284),t,1.4)
            if lt>0.6: stamp(dd,cx,148,'OURS POLAIRE = BLANC',GOLD,10)
            if lt>1.4: check(dd,cx,190,14,6,GRN)
            tagc(dd,cx,364,'AU PÔLE NORD : UN OURS BLANC',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#124'
    def fn(lay,dd):
        T(dd,'UN CHASSEUR, UN OURS',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUELLE COULEUR ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        bear(dd,SW/2+26,262,1.4,rgb('#3A4270'),rgb('#2A3050'))
        pri(dd,SW/2-110,262,t,2.6,PRI,0.0,True)
        qm(dd,SW/2+36,130,t,CORAL,46)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="1 KM SUD, EST, NORD : RETOUR ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#125','ENVOIE-LA À QUELQU’UN')
