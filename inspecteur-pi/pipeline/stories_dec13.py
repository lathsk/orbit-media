from render_e4x import *
import os, sys
from PIL import Image
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-13/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
NB=' '
def hand(dd,cx,y,k=1.0,col=rgb('#F1C39B')):
    for i in range(4):
        x=cx-18*k+i*10*k
        h=[20,26,28,22][i]*k
        box(dd,x,y+30*k-h,8*k,h,fill=col,border=DARK,bw=1)
    dd.polygon([((cx+22*k)*S,(y+40*k)*S),((cx+31*k)*S,(y+21*k)*S),((cx+39*k)*S,(y+25*k)*S),((cx+30*k)*S,(y+49*k)*S),((cx+22*k)*S,(y+53*k)*S)],fill=col,outline=DARK,width=1*S)
    box(dd,cx-19*k,y+29*k,42*k,28*k,fill=col,border=DARK,bw=1)
def hands(dd,y0):
    for r in range(2):
        for c in range(5): hand(dd,38+c*57,y0+r*72,0.92)
def q1(lay,dd):
    hands(dd,112)
    numcard(dd,SW/2,274,'10 MAINS = ?',GOLD,18)
    lbl(dd,SW/2,332,'DOIGTS EN TOUT (POUCES COMPRIS)',CREAM,9)
def a1(lay,dd):
    numcard(dd,SW/2,88,'50 DOIGTS',GOLD,22)
    hands(dd,152)
    numcard(dd,SW/2,306,'10 x 5 = 50',CYAN,16)
def tree(dd,cx,cy,k=1.0):
    box(dd,cx-3*k,cy+6*k,6*k,11*k,fill=rgb('#8A5A32'),border=DARK,bw=1)
    disc(dd,cx,cy-2*k,11*k,rgb('#3FBF6F'),DARK,2)
    disc(dd,cx-3*k,cy-5*k,3*k,rgb('#8FF0A8'))
def q2(lay,dd):
    for i in range(10): tree(dd,62+(i%5)*47,140+(i//5)*56,1.35)
    numcard(dd,SW/2,240,'5 RANGÉES',GOLD,18)
    numcard(dd,SW/2,296,'DE 4 ARBRES',CYAN,18)
def a2(lay,dd):
    cx,cy,R=SW/2,204,114
    P=[(cx+R*math.cos(-math.pi/2+i*2*math.pi/5),cy+R*math.sin(-math.pi/2+i*2*math.pi/5)) for i in range(5)]
    r=R*math.cos(2*math.pi/5)/math.cos(math.pi/5)
    Q=[(cx+r*math.cos(math.pi/2+i*2*math.pi/5),cy+r*math.sin(math.pi/2+i*2*math.pi/5)) for i in range(5)]
    cols=[GOLD,CORAL,CYAN,CREAM,rgb('#B05CFF')]
    for i in range(5):
        a,b=P[i],P[(i+2)%5]
        dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=cols[i],width=4*S)
    for x,y in P+Q: tree(dd,x,y,1.15)
    lbl(dd,cx,328,'UNE ÉTOILE : 5 LIGNES DE 4',GOLD,10)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Combien de ',CREAM),('doigts',GOLD),(' dans 10 mains'+NB+'?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse'+NB+': ',CREAM),('50 doigts',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a1.png',foot='PAS 100 : UNE MAIN EN A 5')
mk(q2,[('Plante ',CREAM),('10 arbres',GOLD),(' en 5 rangées de 4'+NB+'?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse'+NB+': ',CREAM),('une étoile',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a2.png',foot='CHAQUE ARBRE COMPTE DEUX FOIS')
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').resize((1080,1920)).save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save(sys.argv[1])
