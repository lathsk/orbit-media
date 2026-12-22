from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#115'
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

SQS=88; CY0_=210
DCY=rgb('#1E5870'); DCO=rgb('#7A3326')
def sqA(cx,cy,s): return [(cx-s/2,cy-s/2),(cx+s/2,cy-s/2),(cx+s/2,cy+s/2),(cx-s/2,cy+s/2)]
def sqB(ox,oy,s,a):
    a=math.radians(a); u=(math.cos(a),math.sin(a)); v=(-math.sin(a),math.cos(a))
    return [(ox,oy),(ox+s*u[0],oy+s*u[1]),(ox+s*(u[0]+v[0]),oy+s*(u[1]+v[1])),(ox+s*v[0],oy+s*v[1])]
def edges(dd,P,col,w=3):
    for i in range(len(P)): line(dd,P[i],P[(i+1)%len(P)],col,w)
def wedge(o,a0,a1,L=400):
    a0=math.radians(a0); a1=math.radians(a1)
    return [o,(o[0]+L*math.cos(a0),o[1]+L*math.sin(a0)),(o[0]+L*math.cos(a1),o[1]+L*math.sin(a1))]
def two(dd,cx,cy,s,a,showB=True,ovcol=GOLD,bfill=True):
    A=sqA(cx,cy,s); fillp(dd,A,DCY)
    if showB:
        Bp=sqB(cx,cy,s,a)
        if bfill: fillp(dd,Bp,DCO)
        fillp(dd,clip(A,Bp),ovcol)
        edges(dd,Bp,CORAL,3)
    edges(dd,A,CYAN,3)
    disc(dd,cx,cy,4,CREAM,DARK,2)
def osc(t,k=1.5): return 45+38*math.sin(t*k)
def arc(dd,cx,cy,r,a0,a1,col,w=3):
    n=14; pts=[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    for i in range(n): line(dd,pts[i],pts[i+1],col,w)
    e=pts[-1]; p=pts[-2]; ang=math.atan2(e[1]-p[1],e[0]-p[0]); L=9
    poly(dd,[e,(e[0]-L*math.cos(ang-0.5),e[1]-L*math.sin(ang-0.5)),(e[0]-L*math.cos(ang+0.5),e[1]-L*math.sin(ang+0.5))],col)
HEADS_={'s1':[('Deux carrés ',CREAM),('identiques',GOLD)],
 's2':[('Le carré ',CREAM),('cyan',CYAN),(' est fixe',CREAM)],
 's3':[('Un coin ',CREAM),('au centre',CORAL)],
 's4':[('Il ',CREAM),('tourne',GOLD),(' autour',CREAM)],
 'q':[('L’aire commune ',CREAM),('change',GOLD),(NB+'?',CREAM)],
 'r0':[('Elle ne ',CREAM),('bouge jamais',GOLD),(NB+'!',CREAM)],
 'r1':[('Toujours ',CREAM),('un quart',GOLD)],
 'r2':[('Quatre parts ',CREAM),('identiques',CYAN)],
 'r3':[('Un ',CREAM),('angle droit',CORAL)],
 'r4':[('Ce qu’il ',CREAM),('perd',CORAL),(', il le ',CREAM),('gagne',GRN)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2; cy=CY0_
        if key=='s1':
            two(dd,cx,cy,SQS,20)
            tagc(dd,cx,364,'DEUX CARRÉS IDENTIQUES',GOLD)
        elif key=='s2':
            A=sqA(cx,cy,SQS); fillp(dd,A,DCY); edges(dd,A,CYAN,5)
            disc(dd,cx,cy,4,CREAM,DARK,2)
            if lt>0.4: lbl(dd,cx,cy+SQS/2+26,'IL NE BOUGE PAS',CYAN,10)
            tagc(dd,cx,364,'LE CARRÉ CYAN RESTE FIXE',CYAN)
        elif key=='s3':
            two(dd,cx,cy,SQS,30)
            r=7+3*math.sin(t*8); disc(dd,cx,cy,r,GOLD,DARK,2)
            if lt>0.4: lbl(dd,cx,128,'CENTRE DU CYAN = COIN DU CORAIL',CORAL,8)
            tagc(dd,cx,364,'UN COIN AU CENTRE',CORAL)
        elif key=='s4':
            two(dd,cx,cy,SQS,osc(lt,1.7))
            arc(dd,cx,cy,SQS*1.18,8,78,GOLD,3)
            tagc(dd,cx,364,'IL TOURNE AUTOUR DU CENTRE',GOLD)
        elif key=='q':
            two(dd,cx,150,56,osc(lt,1.7))
            if lt>0.1: opt(dd,232,'A','VARIE BEAUCOUP',CORAL,11)
            if lt>1.7: opt(dd,280,'B','NE BOUGE JAMAIS',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'B',CYAN,48)
            if lt>1.0: stamp(dd,cx,254,'ELLE NE BOUGE JAMAIS',CYAN,10)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key=='r1':
            two(dd,cx,cy,SQS,osc(lt,1.6))
            if lt>1.3: tile(dd,12,134,84,46,'1/4',GOLD,22)
            if lt>1.3: lbl(dd,cx,128,'AIRE COMMUNE',GOLD,9)
            tagc(dd,cx,364,'TOUJOURS UN QUART DU CARRÉ',GOLD)
        elif key=='r2':
            A=sqA(cx,cy,SQS+8); O=(cx,cy); th=20
            cols=[GOLD,CYAN,CORAL,GRN]
            for k in range(4):
                if lt>0.3+k*0.45:
                    fillp(dd,clip(A,wedge(O,th+90*k,th+90*(k+1))),cols[k])
            edges(dd,A,DARK,3)
            for k in range(4):
                if lt>0.3+k*0.45: edges(dd,clip(A,wedge(O,th+90*k,th+90*(k+1))),DARK,2)
            disc(dd,cx,cy,4,CREAM,DARK,2)
            if lt>3.6: arc(dd,cx,cy,SQS*0.95,200,285,CREAM,3)
            tagc(dd,cx,364,'QUATRE PARTS IDENTIQUES',CYAN)
        elif key=='r3':
            a=osc(lt,1.4) if lt>2.0 else 30
            two(dd,cx,cy,SQS,a)
            ar=math.radians(a); u=(math.cos(ar),math.sin(ar)); v=(-math.sin(ar),math.cos(ar)); m=14
            if lt>1.5:
                p1=(cx+m*u[0],cy+m*u[1]); p2=(cx+m*(u[0]+v[0]),cy+m*(u[1]+v[1])); p3=(cx+m*v[0],cy+m*v[1])
                line(dd,p1,p2,CREAM,2); line(dd,p2,p3,CREAM,2)
                lbl(dd,cx,128,'ANGLE DE 90°',CREAM,10)
            tagc(dd,cx,364,'UN ANGLE DROIT = UNE PART',CORAL)
        elif key=='r4':
            a=30; d=24; O=(cx,cy); A=sqA(cx,cy,124)
            fillp(dd,A,DCY)
            fillp(dd,clip(A,wedge(O,a+d,a+90)),GOLD)
            lost=clip(A,wedge(O,a,a+d)); gain=clip(A,wedge(O,a+90,a+90+d))
            if lt>0.3: fillp(dd,lost,CORAL)
            if lt>1.3: fillp(dd,gain,GRN)
            edges(dd,A,CYAN,3)
            for p,txt,c,th in ((lost,'-',CORAL,0.3),(gain,'+',GRN,1.3)):
                if lt>th and p:
                    mx=sum(q[0] for q in p)/len(p); my=sum(q[1] for q in p)/len(p)
                    T(dd,txt,mx,cy+62+8,26,'press',20,c,align='c',shadow=(3,3,BLACK))
            disc(dd,cx,cy,4,CREAM,DARK,2)
            if lt>1.9: stamp(dd,cx,324,'PERDU = GAGNÉ',GOLD,10)
            tagc(dd,cx,364,'CE QU’IL PERD, IL LE GAGNE',GOLD)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#115'
    def fn(lay,dd):
        T(dd,'CE CARRÉ TOURNE :',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'L’AIRE CHANGE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        two(dd,SW/2,185,92,osc(t,1.2))
        arc(dd,SW/2,185,92*1.2,8,78,GOLD,3)
        qm(dd,SW/2+112,150,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="L’AIRE COMMUNE VARIE-T-ELLE ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#116','ENREGISTRE CETTE ÉNIGME')
