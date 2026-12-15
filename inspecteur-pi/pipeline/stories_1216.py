from render_e2x import *
import os, math
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-16/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); f_=F('silk4',11); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def nb(dd,cx,y,txt,col=GOLD,w=64,h=64,size=32):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+(h-size-4)/2+2,size+4,'press',size,col,align='c')
def hexa(cx,cy,r): return [(cx+r*math.cos(math.pi/6+i*math.pi/3),cy+r*math.sin(math.pi/6+i*math.pi/3)) for i in range(6)]
def poly(dd,pts,col,w=4):
    p=[(x*S,y*S) for x,y in pts]+[(pts[0][0]*S,pts[0][1]*S)]
    dd.line(p,fill=col,width=w*S)
def dots(dd,cx,cy,r,col=CORAL):
    for x,y in ((0,0),(1,1)) if False else ():
        pass
def q1(lay,dd):
    pts=hexa(SW/2,215,92); poly(dd,pts,GOLD,5)
    for x,y in pts: box(dd,x-5,y-5,10,10,fill=CREAM,border=DARK,bw=2)
    T(dd,'?',SW/2,186,60,'press',50,CORAL,align='c',shadow=(4,4,BLACK))
    lbl(dd,SW/2,330,'UN HEXAGONE : 6 SOMMETS',CREAM,10)
def a1(lay,dd):
    pts=hexa(SW/2,180,78)
    for i in range(6):
        for j in range(i+2,6):
            if i==0 and j==5: continue
            dd.line([(pts[i][0]*S,pts[i][1]*S),(pts[j][0]*S,pts[j][1]*S)],fill=CYAN,width=2*S)
    poly(dd,pts,GOLD,4)
    for x,y in pts: box(dd,x-4,y-4,8,8,fill=CREAM,border=DARK,bw=2)
    nb(dd,SW/2,274,'6 x 3 ÷ 2 = 9',GOLD,w=290,h=46,size=16)
    lbl(dd,SW/2,332,'CHAQUE DIAGONALE COMPTÉE 2 FOIS',CORAL,9)
PIPS={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}
def die(dd,cx,cy,n,col=CREAM,s=58):
    box(dd,cx-s/2,cy-s/2,s,s,fill=col,border=DARK,bw=3,shadow=(3,3,BLACK))
    for px,py in PIPS[n]:
        if n==6 and py==0: x=cx+px*s*0.22; y=cy
        x=cx+px*s*0.27; y=cy+py*s*0.27
        disc(dd,x,y,s*0.075,DARK)
def q2(lay,dd):
    die(dd,92,170,4,CREAM,76); die(dd,220,170,3,CREAM,76)
    T(dd,'+',SW/2,150,40,'press',30,GOLD,align='c')
    nb(dd,SW/2,246,'QUELLE SOMME ?',CORAL,w=270,h=46,size=18)
    lbl(dd,SW/2,306,'DEUX DÉS ÉQUILIBRÉS',CREAM,10)
def a2(lay,dd):
    nb(dd,SW/2,112,'7',GOLD,w=80,h=70,size=40)
    combos=((1,6),(2,5),(3,4),(4,3),(5,2),(6,1))
    for i,(a,b) in enumerate(combos):
        r,c=divmod(i,3); x=62+c*94; y=228+r*44
        T(dd,f'{a}+{b}',x+22,y,16,'press',14,CYAN if i<3 else CORAL,align='c')
    nb(dd,SW/2,322,'6 CAS SUR 36',GOLD,w=240,h=30,size=12)
    lbl(dd,SW/2,198,'6 FAÇONS DE FAIRE 7',CREAM,9)
mk(q1,[('Combien de ',CREAM),('diagonales',GOLD),(' dans un ',CREAM),('hexagone',CORAL),(' ?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('9',GOLD),(' diagonales !',CREAM)],'LA RÉPONSE',D+'a1.png',foot='3 PAR SOMMET, DIVISÉ PAR 2')
mk(q2,[('Deux dés : quelle ',CREAM),('somme',GOLD),(' sort le ',CREAM),('plus souvent',CORAL),(' ?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('le 7',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a2.png',foot='LE 7 A LE PLUS DE COMBINAISONS')
