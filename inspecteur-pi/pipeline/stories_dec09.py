from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-09/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
TOPC=rgb('#FF9C82'); LEFTC=rgb('#FF7A59'); RIGHTC=rgb('#C85A40')
def cube3(dd,cx,top,e=38,mark=False):
    """cube 3x3x3 en vue isométrique ; mark : colore en or les petits cubes d'arête visibles"""
    ux=(e*0.866,e*0.5); uy=(-e*0.866,e*0.5); uz=(0,e)
    def P(a,b,c): return ((cx+a*ux[0]+b*uy[0])*S,(top+a*ux[1]+b*uy[1]+c*uz[1])*S)
    def edge(i,j,k): return sum(v in (0,2) for v in (i,j,k))==2
    for i in range(3):
        for j in range(3):
            c=GOLD if mark and edge(i,j,0) else TOPC
            dd.polygon([P(i,j,0),P(i+1,j,0),P(i+1,j+1,0),P(i,j+1,0)],fill=c,outline=DARK,width=3*S)
            # face gauche (b=3), i = colonne, j = hauteur
            c=GOLD if mark and edge(i,2,j) else LEFTC
            dd.polygon([P(i,3,j),P(i+1,3,j),P(i+1,3,j+1),P(i,3,j+1)],fill=c,outline=DARK,width=3*S)
            c=GOLD if mark and edge(2,i,j) else RIGHTC
            dd.polygon([P(3,i,j),P(3,i+1,j),P(3,i+1,j+1),P(3,i,j+1)],fill=c,outline=DARK,width=3*S)
def q1(lay,dd):
    cube3(dd,SW/2,112,32)
    numcard(dd,SW/2,350-34,'27 PETITS CUBES',CYAN,13)
def a1(lay,dd):
    numcard(dd,SW/2,70,'12',GOLD,36)
    cube3(dd,SW/2,136,27,mark=True)
    numcard(dd,SW/2,306,'1 x 12 = 12',CORAL,14)
def seq(dd,vals,y,size=22,w=40,last=CORAL):
    gap=6; x0=SW/2-(len(vals)*(w+gap)-gap)/2
    for i,v in enumerate(vals):
        c=last if i==len(vals)-1 else CREAM
        box(dd,x0+i*(w+gap),y,w,50,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
        T(dd,v,x0+i*(w+gap)+w/2,y+(50-size-4)/2+2,size+4,'press',size,c,align='c')
def q2(lay,dd):
    seq(dd,['2','4','5'],140,28,64,CREAM)
    seq(dd,['6','4','3'],206,28,64,CREAM)
    seq(dd,['?'],272,30,64,CORAL)
    insp(dd,52,350,0.3,k=2.9)
def a2(lay,dd):
    numcard(dd,SW/2,66,'4',GOLD,36)
    rows=[('UN','2'),('DEUX','4'),('TROIS','5'),('QUATRE','6'),('CINQ','4'),('SIX','3'),('SEPT','4')]
    for i,(w_,n_) in enumerate(rows):
        y=132+i*30; col=GOLD if i==6 else CREAM
        box(dd,52,y,208,26,fill=CARD,border=col if i==6 else EDGE,bw=2)
        T(dd,w_,66,y+6,18,'press',13,col); T(dd,n_,246,y+6,18,'press',13,col,align='r')
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
NB=' '
mk(q1,[('Cube peint, coupé en 27. Combien ont ',CREAM),('2 faces peintes'+NB+'?',GOLD)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('12 cubes',GOLD)],'LA RÉPONSE',D+'a1.png',foot='UN AU MILIEU DE CHAQUE ARÊTE')
mk(q2,[('Quel nombre ',CREAM),('vient ensuite'+NB+'?',GOLD)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('4',GOLD)],'LA RÉPONSE',D+'a2.png',foot='LE NOMBRE DE LETTRES DE CHAQUE CHIFFRE')
from PIL import Image
import sys
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save(sys.argv[1])
