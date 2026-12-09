from render_e4x import *
import os, sys
from PIL import Image
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-10/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
NB=' '
def grid(dd,y,hl=None):
    x0=SW/2-3*72/2
    for r in range(2):
        for c in range(3):
            box(dd,x0+c*72,y+r*72,72,72,fill=CARD)
    for i in range(3): box(dd,x0-2,y+i*72-2,3*72+5,5,fill=CREAM)
    for i in range(4): box(dd,x0+i*72-2,y-2,5,2*72+5,fill=CREAM)
def q1(lay,dd):
    grid(dd,128)
    insp(dd,SW/2,GY,0.3,k=2.8)
    T(dd,'?',SW-46,296,48,'press',40,CORAL,align='c',shadow=(4,4,BLACK))
def a1(lay,dd):
    numcard(dd,SW/2,62,'18',GOLD,30)
    grid(dd,138)
    numcard(dd,SW/2,300,'3 x 6 = 18',CORAL,17)
def eq(dd,vals,y,size=26,hi=None,col=GOLD):
    w=[size*len(v)+8 for v in vals]
    x=SW/2-sum(w)/2
    for i,v in enumerate(vals):
        T(dd,v,x+w[i]/2,y,size+4,'press',size,col if i==hi else CREAM,align='c')
        x+=w[i]
def q2(lay,dd):
    box(dd,18,150,276,72,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
    eq(dd,['5','+','5','+','5','=','550'],174,21)
    lbl(dd,SW/2,244,'UN SEUL TRAIT À AJOUTER',CREAM,9)
    insp(dd,SW/2,GY,0.3,k=2.9)
def a2(lay,dd):
    box(dd,18,120,276,72,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
    eq(dd,['5','4','5','+','5','=','550'],144,21,hi=1)
    lbl(dd,SW/2,214,'LE 1ER + DEVIENT UN 4',GOLD,10)
    # gros « + » avec le trait ajouté en or
    cx=SW/2; cy=292
    box(dd,cx-34,cy-5,68,10,fill=CREAM); box(dd,cx+8,cy-34,10,68,fill=CREAM)
    dd.line([((cx-31)*S,(cy-1)*S),((cx+12)*S,(cy-33)*S)],fill=GOLD,width=10*S)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Combien de ',CREAM),('rectangles',GOLD),(' vois-tu ? (les carrés comptent)',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse'+NB+': ',CREAM),('18 rectangles',GOLD)],'LA RÉPONSE',D+'a1.png',foot='3 CHOIX EN HAUTEUR, 6 EN LARGEUR')
mk(q2,[('Ajoute ',CREAM),('un seul trait',GOLD),(' pour que ce soit vrai (sans barrer le =)',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse'+NB+': ',CREAM),('545 + 5 = 550',GOLD)],'LA RÉPONSE',D+'a2.png',foot='UN TRAIT CHANGE LE + EN 4')
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').resize((1080,1920)).save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save(sys.argv[1])
