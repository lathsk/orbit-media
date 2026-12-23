from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#117'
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
def arcpts(cx,cy,r,a0,a1,n=40):
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
UA=(-5,0); UB=(5,0); UC=(-1.4,4.8)
def PX(p,cx,cy,u): return (cx+u*(p[0]+0.2), cy-u*(p[1]-3.2))
def mp(pts,cx,cy,u): return [PX(p,cx,cy,u) for p in pts]
a_c=math.degrees(math.atan2(4.8,-1.4))
# croissants : arc extérieur petit demi-cercle + arc du grand cercle
LAC=arcpts(-3.2,2.4,3,233.13,53.13)+arcpts(0,0,5,a_c,180)
LBC=arcpts(1.8,2.4,4,-36.87,143.13)+arcpts(0,0,5,a_c,0)
BIG=arcpts(0,0,5,0,180,60)
SAC=arcpts(-3.2,2.4,3,233.13,53.13)
SBC=arcpts(1.8,2.4,4,-36.87,143.13)
def fig(dd,cx,cy,u=23,tri=True,trifill=CARD,lunes=(),bigfill=None,big=False,smalls=False,smallfill=None,wl=2,alpha=1.0,dash=False):
    if bigfill is not None: fillp(dd,mp(BIG,cx,cy,u),bigfill)
    if smallfill:
        fillp(dd,mp(SAC,cx,cy,u),smallfill[0]); fillp(dd,mp(SBC,cx,cy,u),smallfill[1])
    for k,col in lunes:
        fillp(dd,mp(LAC if k==0 else LBC,cx,cy,u),col)
    if tri: fillp(dd,mp([UA,UB,UC],cx,cy,u),trifill)
    if big:
        pts=mp(BIG,cx,cy,u)
        for i in range(len(pts)-1): line(dd,pts[i],pts[i+1],CREAM,wl)
        line(dd,mp([UA],cx,cy,u)[0],mp([UB],cx,cy,u)[0],CREAM,wl)
    if smalls:
        for S_ in (SAC,SBC):
            pts=mp(S_,cx,cy,u)
            for i in range(len(pts)-1): line(dd,pts[i],pts[i+1],CREAM,wl)
    if tri:
        P=mp([UA,UB,UC],cx,cy,u)
        for i in range(3): line(dd,P[i],P[(i+1)%3],GOLD,3)
def rmark(dd,cx,cy,u):
    c=PX(UC,cx,cy,u); ux=(UB[0]-UC[0],UB[1]-UC[1]); 
    # carré d'angle droit à C (côtés vers A et vers B)
    a=(UA[0]-UC[0],UA[1]-UC[1]); b=(UB[0]-UC[0],UB[1]-UC[1])
    la=math.hypot(*a); lb=math.hypot(*b); k=0.55
    pa=(UC[0]+a[0]/la*k,UC[1]+a[1]/la*k); pb=(UC[0]+b[0]/lb*k,UC[1]+b[1]/lb*k); pm=(pa[0]+pb[0]-UC[0],pa[1]+pb[1]-UC[1])
    P=mp([UC,pa,pm,pb],cx,cy,u)
    line(dd,P[1],P[2],CREAM,2); line(dd,P[2],P[3],CREAM,2)
def sidelabels(dd,cx,cy,u,lt6=0,lt8=0,lt10=0):
    if lt6: 
        p=PX((-2.2,2.9),cx,cy,u); T(dd,'6',p[0]-4,p[1]-8,14,'press',13,CORAL,align='c',shadow=(2,2,BLACK))
    if lt8:
        p=PX((1.0,2.0),cx,cy,u); T(dd,'8',p[0]+2,p[1]-8,14,'press',13,CYAN,align='c',shadow=(2,2,BLACK))
    if lt10:
        p=PX((0,-0.55),cx,cy,u); T(dd,'10',p[0],p[1]-7,14,'press',12,CREAM,align='c',shadow=(2,2,BLACK))
HEADS_={'s1':[('Un triangle ',CREAM),('rectangle',GOLD)],
 's2':[('Trois ',CREAM),('demi-cercles',CYAN)],
 's3':[('Deux ',CREAM),('croissants',CORAL)],
 'q':[('Quelle ',CREAM),('aire',GOLD),(NB+'?',CREAM)],
 'r0':[('24 cm²',GOLD),(NB+'!',CREAM)],
 'r1':[('Deux petits ',CORAL),('= un grand',GOLD)],
 'r2':[('Théorème de ',CREAM),('Pythagore',GOLD)],
 'r3':[('On enlève ',CREAM),('le grand',CYAN)],
 'r4':[('Il reste le ',CREAM),('triangle',GOLD)],
 'r5':[('6 × 8 ÷ 2 ',CREAM),('= 24',GOLD)],
 'r6':[('Sans ',CREAM),('pi',CORAL),(NB+'!',CREAM)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
CY=252
def semi(dd,cx,cy,r,col,fill=None,w=3):
    pts=[(cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a))) for a in [180*i/30 for i in range(31)]]
    if fill: fillp(dd,pts,fill)
    for i in range(30): line(dd,pts[i],pts[i+1],col,w)
    line(dd,(cx-r,cy),(cx+r,cy),col,w)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            fig(dd,cx,CY,23,trifill=CARD)
            if lt>0.4: rmark(dd,cx,CY,23)
            if lt>1.0: sidelabels(dd,cx,CY,23,lt6=1)
            if lt>1.6: sidelabels(dd,cx,CY,23,lt6=1,lt8=1)
            tagc(dd,cx,364,'TRIANGLE RECTANGLE : 6 SUR 8',GOLD)
        elif key=='s2':
            fig(dd,cx,CY,23,trifill=CARD,smalls=lt>1.6,big=lt>2.2)
            rmark(dd,cx,CY,23); sidelabels(dd,cx,CY,23,1,1)
            tagc(dd,cx,364,'UN DEMI-CERCLE SUR CHAQUE CÔTÉ',CYAN)
        elif key=='s3':
            ln=[]
            if lt>2.2: ln.append((0,CORAL))
            if lt>2.8: ln.append((1,CYAN))
            fig(dd,cx,CY,23,trifill=CARD,lunes=ln,smalls=True,big=True)
            tagc(dd,cx,364,'DEUX CROISSANTS COLORÉS',CORAL)
        elif key=='q':
            fig(dd,cx,CY-8,23,trifill=CARD,lunes=[(0,CORAL),(1,CYAN)],smalls=True,big=True)
            if lt>0.1: stamp(dd,cx,318,'AIRE = ? CM²',GOLD,13)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-70,130,140,84,'24',GOLD,48)
            if lt>0.8: stamp(dd,cx,254,'CENTIMÈTRES CARRÉS',CYAN,10)
            tagc(dd,cx,364,'RÉPONSE : 24 CM²',GOLD)
        elif key=='r1':
            y0=262
            semi(dd,40,y0,24,CORAL,DCO,3)
            if lt>0.5: T(dd,'+',84,y0-34,20,'press',18,CREAM,align='c')
            if lt>0.6: semi(dd,134,y0,32,CYAN,DCY,3)
            if lt>1.4: T(dd,'=',190,y0-34,20,'press',18,CREAM,align='c')
            if lt>1.8: semi(dd,252,y0,40,GOLD,DGD,3)
            tagc(dd,cx,364,'DEUX PETITS = UN GRAND',GOLD)
        elif key=='r2':
            tile(dd,cx-88,128,176,50,'PYTHAGORE',GOLD,18)
            if lt>0.5: T(dd,'3² + 4² = 5²',cx,208,24,'press',20,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>1.6: T(dd,'9 + 16 = 25',cx,258,24,'press',20,CORAL,align='c',shadow=(3,3,BLACK))
            if lt>2.2: check(dd,cx,320,12,5,GRN)
            tagc(dd,cx,364,'3² + 4² = 5²',GOLD)
        elif key=='r3':
            fig(dd,cx,CY,23,trifill=DGD,lunes=[(0,CORAL),(1,CYAN)],smalls=True,big=True,bigfill=DCY if lt>0.9 else None)
            if lt>0.9: stamp(dd,cx,330,'ON ENLÈVE LE GRAND',CYAN,10)
            tagc(dd,cx,364,'PETITS + TRIANGLE - GRAND',CORAL)
        elif key=='r4':
            fig(dd,cx,CY,23,trifill=GOLD,lunes=[],smalls=True,big=True)
            tagc(dd,cx,364,'IL NE RESTE QUE LE TRIANGLE',GOLD)
        elif key=='r5':
            tile(dd,cx-120,134,240,56,'6 × 8 ÷ 2',CREAM,26)
            if lt>0.9: tile(dd,cx-90,222,180,70,'= 24',GOLD,40)
            tagc(dd,cx,364,'CROISSANTS = TRIANGLE = 24',GOLD)
        elif key=='r6':
            tile(dd,cx-95,140,190,70,'PAS DE PI',CORAL,26)
            if lt>0.8: stamp(dd,cx,262,'AIRE EXACTE : 24',GOLD,12)
            if lt>1.2: check(dd,cx,320,12,5,GRN)
            tagc(dd,cx,364,'DES COURBES, SANS PI',CORAL)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#117'
    def fn(lay,dd):
        T(dd,'CALCULE L’AIRE',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DE CES CROISSANTS',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        fig(dd,SW/2,214,23,trifill=CARD,lunes=[(0,CORAL),(1,CYAN)],smalls=True,big=True)
        qm(dd,SW/2,228,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="UNE AIRE SIMPLE, VRAIMENT ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#118','ENREGISTRE CETTE ÉNIGME')
