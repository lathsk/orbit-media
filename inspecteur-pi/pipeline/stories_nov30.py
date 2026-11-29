from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-11-30/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
WAT=rgb('#16507A'); WATL=rgb('#3E8DE0')
def boat(dd,cx,wl,t=0.0):
    y=wl-14
    dd.polygon([((cx-70)*S,(y-50)*S),((cx+70)*S,(y-50)*S),((cx+52)*S,(y+14)*S),((cx-52)*S,(y+14)*S)],fill=rgb('#B5502F'),outline=DARK)
    box(dd,cx-72,y-54,144,6,fill=CREAM,border=DARK,bw=1)
    box(dd,cx-3,y-100,6,48,fill=rgb('#8A5A2E')); dd.polygon([((cx+4)*S,(y-98)*S),((cx+40)*S,(y-58)*S),((cx+4)*S,(y-58)*S)],fill=CREAM,outline=DARK)
    # échelle fixée au bateau : le barreau du bas touche l'eau
    x=cx+82; top=y-50
    box(dd,x-12,top,3,wl-top+6,fill=rgb('#C99A5B')); box(dd,x+9,top,3,wl-top+6,fill=rgb('#C99A5B'))
    n=10; gap=(wl-4-top-4)/(n-1)
    for i in range(n):
        yy=top+4+i*gap
        wet=(yy+3>=wl-1)
        box(dd,x-12,yy,24,3,fill=CYAN if wet else rgb('#E8C98A'),border=DARK,bw=1)
def water(dd,wl):
    box(dd,0,wl,312,396-wl+120,fill=WAT); box(dd,0,wl,312,3,fill=WATL)
def pole(dd,x,wl_a,wl_b):
    box(dd,x-3,185,6,250,fill=rgb('#6B4A2E'))
    for yy in range(195,330,20): box(dd,x-8,yy,16,2,fill=rgb('#B58A4A'))
def q1(lay,dd):
    cx=SW/2; wl=290
    pole(dd,26,0,0); water(dd,wl); boat(dd,126,wl)
    for i in range(3): arrow_d(dd,54+i*0,0,0,CYAN) if False else None
    numcard(dd,cx,326,'+ 2 M ?',CYAN,11) if False else None
def a1(lay,dd):
    cx=SW/2; wl=214
    pole(dd,26,0,0); water(dd,wl); boat(dd,126,wl)
    numcard(dd,cx,300,'TOUJOURS 1',GRN,14)
def train(dd,x,y,w,col=CORAL):
    box(dd,x,y,w,26,fill=col,border=DARK,bw=2)
    for i in range(int(w//24)):
        box(dd,x+6+i*24,y+5,14,10,fill=CYAN,border=DARK,bw=1)
    box(dd,x+w-2,y+8,10,18,fill=rgb('#C9553A'),border=DARK,bw=1)
    for i in (10,w-26): disc(dd,x+i+6,y+28,5,DARK)
def tunnel(dd,x0,x1,y):
    box(dd,x0,y-50,x1-x0,50,fill=rgb('#4A3A5C'),border=DARK,bw=2)
    box(dd,x0+10,y-38,x1-x0-20,38,fill=BLACK)
    box(dd,0,y,312,8,fill=STEEL if False else rgb('#8A93C0'))
def q2(lay,dd):
    cx=SW/2
    tunnel(dd,100,300,250)
    train(dd,10,224,70)
    lbl(dd,76,202,'TRAIN : 100 M',CORAL,9)
    lbl(dd,200,262,'TUNNEL : 200 M',CYAN,10)
    lbl(dd,cx,296,'VITESSE : 10 M PAR SECONDE',GOLD,10)
    numcard(dd,cx,320,'COMBIEN DE TEMPS ?',GOLD,10) if False else None
def a2(lay,dd):
    cx=SW/2
    tunnel(dd,10,210,250)
    train(dd,210,224,70)
    numcard(dd,cx,128,'30 SECONDES',GRN,18)
    lbl(dd,cx,290,'200 + 100 = 300 M',GOLD,10)
    lbl(dd,cx,314,'300 M ÷ 10 M/S = 30 S',CREAM,10)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Échelle de ',CREAM),('10 barreaux',GOLD),(' sur un bateau, l’eau touche le 1er. Marée : ',CREAM),('+\u00a02\u00a0m.',CYAN),(' Barreaux mouillés ?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : toujours ',CREAM),('1,',GOLD),(' le bateau monte avec l’eau',CREAM)],'LA RÉPONSE',D+'a1.png',foot='LE BATEAU FLOTTE ET MONTE AVEC LA MARÉE')
mk(q2,[('Train de ',CREAM),('100 m,',CORAL),(' tunnel de ',CREAM),('200 m,',CYAN),(' 10 m/s : combien de temps pour ',CREAM),('en sortir',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('30 secondes',GOLD)],'LA RÉPONSE',D+'a2.png',foot='LA QUEUE PARCOURT 300 M, PAS 200 M')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
