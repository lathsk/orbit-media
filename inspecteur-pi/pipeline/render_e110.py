from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#110'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import math
CT=rgb('#BFEFFF'); CL=rgb('#5BB5D6'); CR=rgb('#3A86A8'); HOLEC=rgb('#070A14')
def hexpts(cx,cy,s): return [(cx,cy-s),(cx+.866*s,cy-.5*s),(cx+.866*s,cy+.5*s),(cx,cy+s),(cx-.866*s,cy+.5*s),(cx-.866*s,cy-.5*s)]
def cube_iso(dd,cx,cy,s,top=CT,left=CL,right=CR,edge=DARK):
    poly(dd,[(cx,cy-s),(cx+.866*s,cy-.5*s),(cx,cy),(cx-.866*s,cy-.5*s)],top)
    poly(dd,[(cx-.866*s,cy-.5*s),(cx,cy),(cx,cy+s),(cx-.866*s,cy+.5*s)],left)
    poly(dd,[(cx,cy),(cx+.866*s,cy-.5*s),(cx+.866*s,cy+.5*s),(cx,cy+s)],right)
    h=hexpts(cx,cy,s)
    for i in range(6): line(dd,h[i],h[(i+1)%6],edge,2)
    for a in ((cx-.866*s,cy-.5*s),(cx+.866*s,cy-.5*s),(cx,cy+s)): line(dd,(cx,cy),a,edge,2)
def top_hole(dd,cx,cy,s,k=0.5):
    mx,my=cx,cy-.5*s
    pts=[(mx+(x-mx)*k,my+(y-my)*k) for x,y in [(cx,cy-s),(cx+.866*s,cy-.5*s),(cx,cy),(cx-.866*s,cy-.5*s)]]
    poly(dd,pts,HOLEC)
    for i in range(4): line(dd,pts[i],pts[(i+1)%4],DARK,2)
def sq(dd,cx,cy,h,col,w=3,fill=None):
    pts=[(cx-h,cy-h),(cx+h,cy-h),(cx+h,cy+h),(cx-h,cy+h)]
    if fill: poly(dd,pts,fill)
    for i in range(4): line(dd,pts[i],pts[(i+1)%4],col,w)
HEADS_={'s1':[('Un cube plein ',CREAM),('de 10 cm',GOLD)],
 's2':[('Il y perce ',CREAM),('un trou',GOLD)],
 's3':[('Un cube ',CREAM),('identique',CYAN),(' doit le traverser',CREAM)],
 'q':[('Le 2e cube ',CREAM),('passe-t-il',GOLD),(NB+'?',CREAM)],
 'r0':[('Oui, ',CREAM),('avec de la marge',GOLD),(NB+'!',CREAM)],
 'r1':[('Regarde le cube ',CREAM),('en diagonale',CYAN)],
 'r2':[('Son ombre\u00a0: ',CREAM),('un hexagone',GOLD)],
 'r3':[('Dedans, un carré ',CREAM),('plus grand qu’une face',CORAL)],
 'r4':[('On perce ',CREAM),('dans cette direction',GOLD)],
 'r5':[('Le cube ',CREAM),('traverse',CYAN),(' le cube',CREAM)],
 'r6':[('Même un cube ',CREAM),('6 % plus grand',GOLD)],
 'r7':[('Le cube du ',CREAM),('prince Rupert',CORAL)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            cube_iso(dd,cx,222,62)
            numcard(dd,cx,122,'10 CM',CREAM,14)
            tagc(dd,cx,364,'UN CUBE PLEIN DE 10 CM',GOLD)
        elif key=='s2':
            cube_iso(dd,cx,222,62)
            if lt>0.5: top_hole(dd,cx,222,62,min(0.55,0.15+lt*0.25))
            tagc(dd,cx,364,'IL PERCE UN TROU',GOLD)
        elif key=='s3':
            cube_iso(dd,cx,262,50); top_hole(dd,cx,262,50,0.55)
            by=140+min(1.0,lt/2.0)*0
            cube_iso(dd,cx,by,50,CT,CL,CR)
            if blink(t): arrow_d(dd,cx,196,34,GOLD)
            lbl(dd,cx,334,'UN 2E CUBE IDENTIQUE',CYAN,10)
            tagc(dd,cx,364,'IL DOIT TRAVERSER',CYAN)
        elif key=='q':
            cube_iso(dd,cx,134,30); top_hole(dd,cx,134,30,0.55)
            for i,(l,txt,col) in enumerate((('A','IMPOSSIBLE',CORAL),('B','OUI, AVEC MARGE',GOLD),('C','OUI, MAIS IL CASSE',CYAN))):
                if lt>[0.1,1.5,3.3][i]:
                    y=178+i*46
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+13,16,'press',11,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'OUI!',cx,140,90,'press',54,GOLD,align='c',shadow=(5,5,BLACK))
            if lt>0.4: stamp(dd,cx,252,'RÉPONSE B',CYAN,15)
            tagc(dd,cx,364,'ÇA PASSE, AVEC DE LA MARGE',GOLD)
        elif key=='r1':
            cube_iso(dd,cx,214,68)
            line(dd,(cx-.5*68,214-1.4*68*0.5),(cx+.5*68,214+1.4*68*0.5),GOLD,3) if False else None
            if lt>0.5:
                disc(dd,cx,214,6,GOLD,DARK,2)
                lbl(dd,cx,320,'REGARD DANS L’AXE DE LA DIAGONALE',GOLD,8)
            tagc(dd,cx,364,'EN DIAGONALE',CYAN)
        elif key=='r2':
            h=hexpts(cx,206,78)
            poly(dd,h,CARD)
            for i in range(6): line(dd,h[i],h[(i+1)%6],GOLD,4)
            if lt>0.6: lbl(dd,cx,318,'HEXAGONE RÉGULIER',GOLD,10)
            tagc(dd,cx,364,'SON OMBRE : UN HEXAGONE',GOLD)
        elif key=='r3':
            R=78; h=hexpts(cx,206,R)
            poly(dd,h,CARD)
            for i in range(6): line(dd,h[i],h[(i+1)%6],DIM,3)
            g=min(1,lt/1.2)
            sq(dd,cx,206,0.6339*R*g,GOLD,4)
            if lt>1.4: sq(dd,cx,206,0.6124*R,CYAN,2)
            if lt>1.6: lbl(dd,cx,318,'PLUS GRAND QU’UNE FACE',CORAL,9)
            tagc(dd,cx,364,'UN CARRÉ PLUS GRAND QU’UNE FACE',CORAL)
        elif key=='r4':
            cube_iso(dd,cx,214,68)
            g=min(1,lt/1.0)
            sq(dd,cx,214,0.625*68*g,GOLD,2,HOLEC)
            tagc(dd,cx,364,'ON PERCE DANS CETTE DIRECTION',GOLD)
        elif key=='r5':
            cube_iso(dd,cx,206,68); sq(dd,cx,206,0.625*68,GOLD,2,HOLEC)
            g=min(1,lt/2.0); y=60+(206-60)*g
            sq(dd,cx,y,0.6124*68,CYAN,4,rgb('#2A6C8A'))
            lbl(dd,cx,318,'LE CUBE PASSE PAR LE TROU',CYAN,10)
            tagc(dd,cx,364,'IL TRAVERSE !',CYAN)
        elif key=='r6':
            numcard(dd,cx,150,'+ 6 %',GOLD,40)
            if lt>0.8: lbl(dd,cx,252,'UN CUBE PLUS GRAND PASSE AUSSI',CREAM,9)
            tagc(dd,cx,364,'JUSQU’À 6 % PLUS GRAND',GOLD)
        elif key=='r7':
            x=cx-52; y=150
            poly(dd,[(x,y+70),(x,y+8),(x+26,y+38),(x+52,y),(x+78,y+38),(x+104,y+8),(x+104,y+70)],GOLD,DARK)
            for i in range(3): disc(dd,x+22+i*30,y+54,5,[CORAL,CYAN,CORAL][i],DARK,2)
            insp(dd,cx,344,t,2.6) if False else None
            lbl(dd,cx,262,'UN PARI DU 17E SIÈCLE',CREAM,8)
            tagc(dd,cx,364,'LE CUBE DU PRINCE RUPERT',CORAL)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#110'
    def fn(lay,dd):
        T(dd,'UN CUBE TRAVERSE',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UN CUBE IDENTIQUE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cube_iso(dd,SW/2,246,50); top_hole(dd,SW/2,246,50,0.55)
        cube_iso(dd,SW/2,150,40)
        arrow_d(dd,SW/2+52,150,34,GOLD)
        qm(dd,SW/2-70,150,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="SANS LE CASSER EN DEUX"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#111','ENVOIE-LA À QUELQU’UN')
