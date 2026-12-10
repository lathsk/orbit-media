from render_e4x import *
import os, sys
from PIL import Image
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-11/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
NB=' '
def spots(dd,y,vals,col=CREAM,hi=None):
    w=88; x0=SW/2-w*1.5
    for i,v in enumerate(vals):
        x=x0+(i%3)*w; yy=y+(i//3)*92
        box(dd,x+3,yy,w-6,80,fill=CARD,border=(GOLD if i==hi else col),bw=3,shadow=(3,3,BLACK))
        if v=='CAR':
            box(dd,x+18,yy+36,52,22,fill=CORAL,border=DARK,bw=2); box(dd,x+28,yy+22,32,18,fill=CORAL,border=DARK,bw=2)
            box(dd,x+33,yy+26,22,10,fill=CYAN)
            for wx in (x+28,x+60): box(dd,wx-7,yy+55,14,12,fill=BLACK,border=CREAM,bw=1)
        else:
            T(dd,v,x+w/2,yy+18,44,'grot7',40,(GOLD if i==hi else CREAM),align='c')
def q1(lay,dd):
    spots(dd,108,['16','06','68','88','CAR','98'])
    lbl(dd,SW/2,298,'PLACES DE PARKING',CREAM,10)
    T(dd,'?',SW-34,312,34,'press',28,CORAL,align='c',shadow=(3,3,BLACK))
    insp(dd,48,GY,0.3,k=1.9)
def a1(lay,dd):
    numcard(dd,SW/2,84,'87',GOLD,34)
    spots(dd,150,['86','87','88','89','90','91'],hi=1)
    lbl(dd,SW/2,334,'86, 87, 88, 89, 90, 91',GOLD,10)
def sq(dd,cx,y,n=170,cut=False,marks=False):
    x=cx-n/2; c=58
    pts=[(x,y),(x+n-c,y),(x+n,y+c),(x+n,y+n),(x,y+n)] if cut else [(x,y),(x+n,y),(x+n,y+n),(x,y+n)]
    dd.polygon([(a*S,b*S) for a,b in pts],fill=rgb('#E0BC86'),outline=CREAM,width=4*S)
    if marks:
        for i,(a,b) in enumerate(pts):
            dd.ellipse([(a-13)*S,(b-13)*S,(a+13)*S,(b+13)*S],fill=GOLD,outline=DARK,width=2*S)
            T(dd,str(i+1),a+1,b-7,16,'press',13,DARK,align='c')
def q2(lay,dd):
    sq(dd,SW/2,140,160)
    x=SW/2+80-58; 
    for i in range(7):
        a=(x+i*12,126+i*12)
        dd.line([(a[0]*S,a[1]*S),((a[0]+7)*S,(a[1]+7)*S)],fill=CORAL,width=4*S)
    lbl(dd,SW/2,318,'UN CARRÉ : 4 COINS',CREAM,10)
def a2(lay,dd):
    numcard(dd,SW/2,90,'5 COINS',GOLD,24)
    sq(dd,SW/2,168,150,cut=True,marks=True)
    lbl(dd,SW/2,332,'1 COIN EN MOINS, 2 EN PLUS',CORAL,10)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Quel numéro est caché ',CREAM),('sous la voiture',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse'+NB+': ',CREAM),('87.',GOLD),(' Les places étaient à l’envers !',CREAM)],'LA RÉPONSE',D+'a1.png',foot='VU DE L’AUTRE CÔTÉ : 86, 87, 88…')
mk(q2,[('Tu coupes ',CREAM),('un seul coin',GOLD),(' d’un carré. Combien de coins reste-t-il ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse'+NB+': ',CREAM),('5 coins',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a2.png',foot='COUPER UN COIN EN CRÉE DEUX')
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').resize((1080,1920)).save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save(sys.argv[1])
