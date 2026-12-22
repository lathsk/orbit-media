from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#116'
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

DCY=rgb('#1E5870'); DCO=rgb('#7A3326')
PC=[GOLD,CYAN,CORAL,GRN,CREAM,rgb('#B38CFF')]
def hexp(cx,cy,r,n=6,off=-90): return [(cx+r*math.cos(math.radians(off+360*i/n)),cy+r*math.sin(math.radians(off+360*i/n))) for i in range(n)]
def node(dd,p,col,r=9): disc(dd,p[0],p[1],r,col,DARK,2)
def ed(dd,a,b,kind,w=3):
    if kind=='f': line(dd,a,b,CORAL,w)
    else: dline(dd,a,b,CYAN,2)
_rg=random.Random(11)
COL={(i,j):_rg.choice('fsfs') for i in range(6) for j in range(i+1,6)}
def mesh(dd,P,w=2,skip=()):
    for (i,j),k in COL.items():
        if (i,j) not in skip: ed(dd,P[i],P[j],k,w)
def tri(dd,P,idx,kind,fill):
    fillp(dd,[P[i] for i in idx],fill)
    for a,b in ((0,1),(1,2),(2,0)): ed(dd,P[idx[a]],P[idx[b]],kind,4 if kind=='f' else 3)
LEA=(160,222)
def lea_layout(R=78):
    return LEA,hexp(160,222,R,5,-90)
FR=(0,1,3); ST=(2,4)
HEADS_={'s1':[('Amis ',CORAL),('ou inconnus',CYAN)],
 's2':[('Trois qui se ',CREAM),('connaissent',CORAL)],
 's3':[('Ou trois ',CREAM),('inconnus',CYAN)],
 'q':[('Un trio ',CREAM),('à coup sûr',GOLD),(NB+'?',CREAM)],
 'r0':[('À coup sûr',GOLD),(NB+'!',CREAM)],
 'r1':[('Prends ',CREAM),('Léa',GOLD)],
 'r2':[('Trois du ',CREAM),('même côté',CYAN)],
 'r3':[('Deux amis',CORAL),(', un ',CREAM),('trio',GOLD)],
 'r4':[('Sinon\u00a0: ',CREAM),('trois inconnus',CYAN)],
 'r5':[('Le trio ',CREAM),('existe',GOLD),(NB+'!',CREAM)],
 'r6':[('À cinq',CORAL),(', ça échoue',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key in ('s1','s2','s3'):
            P=hexp(cx,214,66)
            if key=='s1':
                if lt>0.8: ed(dd,P[0],P[1],'f',4)
                if lt>1.5: ed(dd,P[3],P[4],'s')
                for i,p in enumerate(P): node(dd,p,PC[i])
                if lt>0.8:
                    line(dd,(24,312),(64,312),CORAL,4); T(dd,'SE CONNAISSENT',190,306,14,'press',9,CORAL,align='c')
                if lt>1.5:
                    dline(dd,(24,334),(64,334),CYAN,3); T(dd,'NE SE CONNAISSENT PAS',190,328,14,'press',9,CYAN,align='c')
                tagc(dd,cx,364,'CHAQUE PAIRE : AMIS OU INCONNUS',GOLD)
            elif key=='s2':
                if lt>1.8: tri(dd,P,(0,2,4),'f',DCO)
                for i,p in enumerate(P): node(dd,p,PC[i])
                if lt>1.8: lbl(dd,cx,128,'TOUS AMIS ENTRE EUX',CORAL,9)
                tagc(dd,cx,364,'TROIS QUI SE CONNAISSENT',CORAL)
            else:
                if lt>1.6: tri(dd,P,(1,3,5),'s',rgb('#1E5870'))
                for i,p in enumerate(P): node(dd,p,PC[i])
                if lt>1.6: lbl(dd,cx,128,'TOUS INCONNUS ENTRE EUX',CYAN,9)
                tagc(dd,cx,364,'OU TROIS INCONNUS ENTRE EUX',CYAN)
        elif key=='q':
            P=hexp(cx,160,40)
            mesh(dd,P,2)
            for i,p in enumerate(P): node(dd,p,PC[i],6)
            if lt>0.1: opt(dd,222,'A','PAS FORCÉMENT',CORAL,11)
            if lt>1.3: opt(dd,272,'B','À COUP SÛR',CYAN,12)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'B',CYAN,48)
            if lt>0.8: stamp(dd,cx,254,'TOUJOURS UN TRIO',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key in ('r1','r2','r3','r4'):
            L,P=lea_layout()
            th={'r1':(1.0,2.0,2.95),'r2':(0.0,0.0,0.0),'r3':(0,0,0),'r4':(0,0,0)}[key]
            nshow=5 if (key!='r1' or lt>th[0]) else 0
            fr_on = key!='r1' or lt>th[1]
            st_on = key!='r1' or lt>th[2]
            fade = key in ('r3','r4')
            if nshow:
                for i in FR:
                    if fr_on: ed(dd,L,P[i],'f',2 if fade else 3)
                for i in ST:
                    if st_on: ed(dd,L,P[i],'s')
            if key=='r2' and lt>0.7:
                for i in FR: disc(dd,P[i][0],P[i][1],15,GOLD) if blink(t) else None
            if key=='r3':
                if lt>0.9: ed(dd,P[0],P[1],'f',5)
                if lt>1.7: fillp(dd,[L,P[0],P[1]],DCO); ed(dd,L,P[0],'f',5); ed(dd,L,P[1],'f',5); ed(dd,P[0],P[1],'f',5)
            if key=='r4' and lt>0.5:
                fillp(dd,[P[0],P[1],P[3]],rgb('#1E5870'))
                for a,b in ((0,1),(1,3),(3,0)): ed(dd,P[a],P[b],'s')
            if nshow:
                for i in range(5):
                    c=PC[i+1]
                    node(dd,P[i],c)
            node(dd,L,GOLD,17); T(dd,'LÉA',L[0],L[1]-6,12,'press',9,DARK,align='c')
            if key=='r1': tg,tc_='5 AUTRES : AMIS OU INCONNUS',CREAM
            elif key=='r2': tg,tc_='AU MOINS TROIS DU MÊME CÔTÉ',GOLD
            elif key=='r3': tg,tc_='DEUX AMIS : TRIO AVEC LÉA',CORAL
            else: tg,tc_='SINON : TROIS INCONNUS',CYAN
            tagc(dd,cx,364,tg,tc_)
        elif key=='r5':
            tile(dd,cx-90,140,180,56,'TRIO !',GOLD,26)
            P1=hexp(80,262,34,3); P2=hexp(240,262,34,3)
            tri(dd,P1,(0,1,2),'f',DCO); tri(dd,P2,(0,1,2),'s',rgb('#1E5870'))
            for p in P1+P2: node(dd,p,CREAM,6)
            T(dd,'OU',cx,252,14,'press',12,CREAM,align='c')
            if lt>1.0: check(dd,cx,318,12,5,GRN)
            tagc(dd,cx,364,'DANS LES DEUX CAS, UN TRIO',GOLD)
        elif key=='r6':
            P=hexp(cx,222,72,5)
            for i in range(5): ed(dd,P[i],P[(i+1)%5],'f',3)
            for i in range(5): ed(dd,P[i],P[(i+2)%5],'s')
            for i,p in enumerate(P): node(dd,p,PC[i])
            if lt>1.3: stamp(dd,cx,326,'AUCUN TRIO',CORAL,12)
            tagc(dd,cx,364,'AVEC CINQ INVITÉS : PAS FORCÉMENT',CORAL)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#116'
    def fn(lay,dd):
        T(dd,'SIX INVITÉS',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UN TRIO FORCÉMENT ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        P=hexp(SW/2,190,70)
        mesh(dd,P,2)
        for i,p in enumerate(P): node(dd,p,PC[i])
        qm(dd,SW/2,266,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="ILS SE CONNAISSENT, OU PAS ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#117','ENVOIE-LA À QUELQU’UN')
