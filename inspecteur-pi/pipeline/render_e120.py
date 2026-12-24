from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#120'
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
HEADS_={'s1':[('Va-t-il ',CREAM),('déborder',CORAL),(NB+'?',CREAM)],
 's2':[('Verre ',CREAM),('à ras bord',GOLD)],
 's3':[('Un glaçon ',CREAM),('flotte',CYAN)],
 's4':[('Il fond ',CREAM),('doucement',GOLD)],
 'q':[('Le niveau de ',CREAM),('l’eau',CYAN),(NB+'?',CREAM)],
 'r0':[('Il ne ',CREAM),('bouge pas',GOLD),(NB+'!',CREAM)],
 'r1':[('Il pousse ',CREAM),('son poids',CORAL)],
 'r2':[('30 g',CYAN),(' pour ',CREAM),('30 g',GOLD)],
 'r3':[('Il devient ',CREAM),('30 g d’eau',CYAN)],
 'r4':[('L’eau prend ',CREAM),('sa place',GOLD)],
 'r5':[('Même ',CREAM),('niveau',GOLD)],
 'r6':[('Sur terre : ',CREAM),('ça monte',CORAL)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
GW=112; GT=136; GH=170; WL=GT+22
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            glass(dd,cx,GT,GW,GH,WL,44)
            if lt>0.6: qm(dd,cx+96,WL+40,t,CORAL,40)
            tagc(dd,cx,364,'UN GLAÇON DANS UN VERRE PLEIN',GOLD)
        elif key=='s2':
            glass(dd,cx,GT,GW,GH,WL)
            if lt>0.8: lvl(dd,cx,GW,WL)
            if lt>0.8: T(dd,'NIVEAU',cx+GW/2+20,WL-16,14,'press',9,GOLD)
            tagc(dd,cx,364,'VERRE D’EAU REMPLI À RAS BORD',CYAN)
        elif key=='s3':
            glass(dd,cx,GT,GW,GH,WL,44); lvl(dd,cx,GW,WL)
            if lt>1.0: T(dd,'DÉPASSE',cx+GW/2+20,WL-28,14,'press',9,CORAL)
            tagc(dd,cx,364,'LE GLAÇON FLOTTE',CYAN)
        elif key=='s4':
            k=min(1.0,lt/3.0)
            glass(dd,cx,GT,GW,GH,WL,44*(1-0.45*k)); lvl(dd,cx,GW,WL)
            for i in range(3):
                if lt>0.5+0.4*i: disc(dd,cx-12+i*12,WL-30+((lt*40+i*13)%20),2.5,CYAN)
            tagc(dd,cx,364,'IL FOND TOUT DOUCEMENT',GOLD)
        elif key=='q':
            glass(dd,cx,118,64,86,118+14,26); lvl(dd,cx,64,118+14)
            if lt>1.0: opt(dd,222,'A','IL MONTE',CORAL,12)
            if lt>1.9: opt(dd,266,'B','IL DESCEND',GOLD,12)
            if lt>2.7: opt(dd,310,'C','IL NE BOUGE PAS',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'C',CYAN,48)
            if lt>0.8: stamp(dd,cx,254,'IL NE BOUGE PAS',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE C',CYAN)
        elif key=='r1':
            glass(dd,cx,GT,GW,GH,WL,44); lvl(dd,cx,GW,WL)
            if lt>0.7:
                bx=cx-22; by=WL-0.12*44+ (0.12*44+0.0)  # waterline
                box(dd,bx-3,WL-1,50,0.88*44+5,border=GOLD,bw=3)
            if lt>1.3: T(dd,'EAU',cx,WL+60,14,'press',11,GOLD,align='c')
            tagc(dd,cx,364,'LE GLAÇON POUSSE SON POIDS D’EAU',GOLD)
        elif key=='r2':
            tile(dd,26,150,260,56,'GLAÇON : 30 G',CYAN,14)
            if lt>0.6: arrow_d(dd,cx,214,26,GOLD)
            if lt>1.3: tile(dd,26,250,260,56,'EAU : 30 G',GOLD,14)
            tagc(dd,cx,364,'MÊME POIDS',GOLD)
        elif key=='r3':
            tile(dd,26,150,260,56,'GLACE : 30 G',CYAN,14)
            if lt>0.6: arrow_d(dd,cx,214,26,GOLD)
            if lt>1.3: tile(dd,26,250,260,56,'EAU : 30 G',GOLD,14)
            tagc(dd,cx,364,'EN FONDANT : 30 G D’EAU',CYAN)
        elif key=='r4':
            k=min(1.0,lt/1.6)
            glass(dd,cx,GT,GW,GH,WL,44*(1-k))
            ex=cx-22
            if k>=1.0 or lt>0.3: dline(dd,(ex-3,WL+0.88*44),(ex+47,WL+0.88*44),GOLD,2,dash=4,gap=3); dline(dd,(ex-3,WL),(ex-3,WL+0.88*44),GOLD,2,dash=4,gap=3); dline(dd,(ex+47,WL),(ex+47,WL+0.88*44),GOLD,2,dash=4,gap=3)
            lvl(dd,cx,GW,WL)
            if lt>1.4: T(dd,'ELLE PREND SA PLACE',cx,322,14,'press',10,GOLD,align='c')
            tagc(dd,cx,364,'L’EAU REMPLIT LE TROU',CYAN)
        elif key=='r5':
            glass(dd,cx-62,GT+10,84,130,WL+10,34); lvl(dd,cx-62,84,WL+10)
            glass(dd,cx+62,GT+10,84,130,WL+10,0); lvl(dd,cx+62,84,WL+10)
            T(dd,'AVANT',cx-62,GT+150,14,'press',10,CREAM,align='c'); T(dd,'APRÈS',cx+62,GT+150,14,'press',10,CREAM,align='c')
            if lt>1.0: check(dd,cx,330,12,5,GRN)
            tagc(dd,cx,364,'LE NIVEAU NE CHANGE PAS',GOLD)
        elif key=='r6':
            tile(dd,26,140,260,48,'GLACE QUI FLOTTE',CYAN,12)
            T(dd,'MER : PRESQUE RIEN',cx,200,14,'press',10,CYAN,align='c')
            if lt>2.5:
                tile(dd,26,244,260,48,'GLACE SUR TERRE',CORAL,12)
                T(dd,'MER : ÇA MONTE',cx,304,14,'press',10,CORAL,align='c')
            tagc(dd,cx,364,'BANQUISE : FLOTTE OU PAS',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#120'
    def fn(lay,dd):
        T(dd,'CE GLAÇON FOND',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE VERRE DÉBORDE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        glass(dd,SW/2,128,120,168,150,48); lvl(dd,SW/2,120,150)
        qm(dd,SW/2+102,214,t,CORAL,40)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="ÇA MONTE, ÇA DESCEND, OU PAS ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#121','ENVOIE-LA À QUELQU’UN')
