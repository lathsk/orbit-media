from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#112'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import math
AX,AY,RR_=36,132,76.4
def cyc(th): return (AX+RR_*(th-math.sin(th)),AY+RR_*(1-math.cos(th)))
BX,BY=cyc(math.pi)
def path(dd,pts,col,w=4):
    dd.line([(x*S,y*S) for x,y in pts],fill=col,width=int(w*S))
def curve_pts(n=40,k=1.0,ox=0,oy=0,sc=1.0):
    return [(ox+(cyc(math.pi*i/n)[0]-AX)*sc,oy+(cyc(math.pi*i/n)[1]-AY)*sc) for i in range(n+1)]
def tracks(dd,ox,oy,sc,straight=True,curve=True,w=4):
    if straight: path(dd,[(ox,oy),(ox+(BX-AX)*sc,oy+(BY-AY)*sc)],CORAL,w)
    if curve: path(dd,curve_pts(40,1,ox,oy,sc),CYAN,w)
    box(dd,ox-6,oy-6,12,12,fill=CREAM,border=DARK,bw=2); box(dd,ox+(BX-AX)*sc-6,oy+(BY-AY)*sc-6,12,12,fill=GOLD,border=DARK,bw=2)
def ball(dd,x,y,col,r=7): disc(dd,x,y,r,col,DARK,2)
TC_=1.0
def ball_curve(f): return cyc(math.pi*min(1,f))
def ball_line(f):
    f=min(1,f); return (AX+(BX-AX)*f,AY+(BY-AY)*f)
HEADS_={'s1':[('Deux billes ',CREAM),('lâchées',GOLD),(' ensemble',CREAM)],
 's2':[('Piste ',CREAM),('toute droite',CORAL)],
 's3':[('Piste ',CREAM),('courbée',CYAN),(', qui plonge',CREAM)],
 'q':[('Quelle bille ',CREAM),('gagne',GOLD),(NB+'?',CREAM)],
 'r0':[('La courbe ',CREAM),('gagne',CYAN),(NB+'!',CREAM)],
 'r1':[('Droite\u00a0: ',CREAM),('le plus court',CORAL)],
 'r2':[('La courbe ',CREAM),('plonge d’abord',CYAN)],
 'r3':[('16\u00a0%',GOLD),(' de temps en moins',CREAM)],
 'r4':[('Cette courbe\u00a0: ',CREAM),('cycloïde',CYAN)],
 'r5':[('Le plus court',CORAL),(' n’est pas ',CREAM),('le plus rapide',CYAN)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            box(dd,AX-6,AY-6,12,12,fill=CREAM,border=DARK,bw=2)
            ball(dd,AX-9,AY-14,GOLD); ball(dd,AX+9,AY-14,CREAM)
            if lt>2.0: lbl(dd,AX+36,AY-42,'DÉPART',CREAM,8)
            if lt>2.8:
                box(dd,BX-6,BY-6,12,12,fill=GOLD,border=DARK,bw=2); lbl(dd,BX-40,BY+14,'ARRIVÉE',GOLD,8)
            tagc(dd,cx,364,'MÊME DÉPART, MÊME ARRIVÉE',GOLD)
        elif key=='s2':
            tracks(dd,AX,AY,1.0,True,False)
            ball(dd,AX,AY-12,CREAM)
            if lt>0.5: lbl(dd,cx+30,150,'PISTE DROITE',CORAL,9)
            tagc(dd,cx,364,'UNE PISTE TOUTE DROITE',CORAL)
        elif key=='s3':
            tracks(dd,AX,AY,1.0,True,True)
            ball(dd,AX,AY-12,CREAM)
            if lt>0.5: lbl(dd,AX+170,AY+40,'PISTE COURBÉE',CYAN,9)
            if lt>1.2 and blink(t): arrow_d(dd,AX+4,AY+34,30,GOLD)
            tagc(dd,cx,364,'UNE PISTE COURBÉE',CYAN)
        elif key=='q':
            tracks(dd,AX+26,114,0.6,True,True,3)
            for i,(l,txt,col) in enumerate((('A','LA DROITE GAGNE',CORAL),('B','LA COURBE GAGNE',CYAN),('C','ÉGALITÉ',GOLD))):
                if lt>[0.1,1.2,2.5][i]:
                    y=216+i*44
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+13,16,'press',11,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'B',cx,126,100,'press',74,CYAN,align='c',shadow=(5,5,BLACK))
            if lt>0.3: stamp(dd,cx,252,'LA COURBE GAGNE',CYAN,13)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key=='r1':
            tracks(dd,AX,AY,1.0,True,False,5)
            path(dd,[(AX,AY),(BX,BY)],GOLD,2)
            if lt>0.5: lbl(dd,cx+34,AY+34,'LE PLUS COURT',CORAL,9)
            tagc(dd,cx,364,'LA DROITE : LE PLUS COURT',CORAL)
        elif key=='r2':
            tracks(dd,AX,AY,1.0,False,True,4)
            for i,th in enumerate((0.15,0.5,0.9,1.4,2.0,2.6)):
                if lt>0.5+i*0.45:
                    x,y=cyc(th); L=14+i*7
                    arrow_r(dd,x+8,y-14,L,GOLD)
            ball(dd,AX,AY-12,CYAN) if lt<0.4 else None
            if lt>0.4: ball(dd,*cyc(min(math.pi,0.2+max(0,lt-0.4)*0.55)),CYAN)
            if lt>0.6: lbl(dd,cx,AY+176,'VITESSE QUI MONTE',GOLD,8)
            tagc(dd,cx,364,'ELLE PLONGE : ELLE ACCÉLÈRE',CYAN)
        elif key=='r3':
            tracks(dd,AX,AY,1.0,True,True,3)
            r0=max(0.0,lt-0.2)
            fc=r0/1.6; fl=(r0/1.6)**2/1.1855**2*0+ (r0/(1.6*1.1855))**2
            xc,yc=ball_curve(fc); xl,yl=ball_line(fl)
            ball(dd,xl,yl,CORAL,7); ball(dd,xc,yc,CYAN,7)
            if fc>=1.0:
                stamp(dd,cx,326,'- 16 % DE TEMPS',GOLD,11)
            tagc(dd,cx,364,'LA COURBE ARRIVE LA PREMIÈRE',CYAN)
        elif key=='r4':
            # roue qui roule sous un plafond : le point trace la cycloïde (échelle réduite)
            sc=0.6; rs=RR_*sc; ox=cx-math.pi*rs/2; oy=150
            box(dd,ox-rs-10,oy-8,int(math.pi*rs+2*rs+20),6,fill=CREAM)
            g=min(1.0,max(0.0,(lt-0.2)/2.6)); th=math.pi*g
            wx=ox+rs*th; wy=oy+rs
            path(dd,[(wx+rs*math.cos(a*math.pi/20),wy+rs*math.sin(a*math.pi/20)) for a in range(41)],DIM,2)
            def cp(q): return (ox+rs*(q-math.sin(q)),oy+rs*(1-math.cos(q)))
            px,py=cp(th)
            if th>0.02: path(dd,[cp(th*i/30) for i in range(31)],CYAN,4)
            path(dd,[(wx,wy),(px,py)],GOLD,2)
            disc(dd,wx,wy,3,CREAM); ball(dd,px,py,GOLD,6)
            if lt>2.4: lbl(dd,cx,oy+2*rs+30,'AUSSI : BRACHISTOCHRONE',CREAM,7)
            tagc(dd,cx,364,'UNE ROUE QUI ROULE : UNE CYCLOÏDE',CYAN)
        elif key=='r5':
            tracks(dd,AX,AY,1.0,True,True,4)
            if lt>0.2: lbl(dd,AX+150,AY+22,'LE PLUS COURT',CORAL,9)
            if lt>1.0: lbl(dd,AX+60,AY+130,'LE PLUS RAPIDE',CYAN,9)
            tagc(dd,cx,364,'COURT N’EST PAS RAPIDE',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#112'
    def fn(lay,dd):
        T(dd,'DROITE OU COURBE ?',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUI GAGNE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        tracks(dd,36,126,0.9,True,True,4)
        ball(dd,36,112,CREAM); ball(dd,50,106,GOLD)
        qm(dd,SW/2-30,288,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="MÊME DÉPART, MÊME ARRIVÉE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#113','ENVOIE-LA À QUELQU’UN')
