from render_e4x import *
import os, sys
from PIL import Image
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-15/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
NB=' '
def candle(dd,x,base,h,lit=True):
    box(dd,x-10,base-h,20,h,fill=CREAM,border=DARK,bw=2)
    box(dd,x-10,base-h+10,20,5,fill=CORAL); box(dd,x-10,base-h+28,20,5,fill=CORAL)
    box(dd,x-1,base-h-9,3,9,fill=DARK)
    if lit:
        dd.polygon([(x*S,(base-h-36)*S),((x+9)*S,(base-h-18)*S),(x*S,(base-h-8)*S),((x-9)*S,(base-h-18)*S)],fill=GOLD,outline=CORAL,width=2*S)
def q1(lay,dd):
    for i in range(7): candle(dd,36+i*40,232,80,True)
    box(dd,14,232,284,10,fill=rgb('#6B4A2E'),border=DARK,bw=2)
    numcard(dd,SW/2,284,'À LA FIN ?',GOLD,18)
def a1(lay,dd):
    numcard(dd,SW/2,92,'3 BOUGIES',GOLD,22)
    for i in range(3): candle(dd,100+i*56,262,90,False)
    box(dd,14,262,284,10,fill=rgb('#6B4A2E'),border=DARK,bw=2)
    for x in (34,56,238,262,280):
        box(dd,x-11,258,22,5,fill=CREAM,border=DARK,bw=1)
    lbl(dd,SW/2,290,'LES ALLUMÉES ONT FONDU',CORAL,10)
    lbl(dd,SW/2,318,'LES 3 ÉTEINTES RESTENT',CYAN,10)
def q2(lay,dd):
    for x,y,t,c in ((86,128,'1',GOLD),(226,128,'2',CYAN),(86,206,'6',CORAL),(226,206,'24',CREAM)):
        numcard(dd,x,y,t,c,26)
    numcard(dd,SW/2,290,'?',GOLD,30)
def a2(lay,dd):
    numcard(dd,SW/2,92,'120',GOLD,34)
    for i,(a,c) in enumerate((('1 x 2 = 2',CYAN),('2 x 3 = 6',CORAL),('6 x 4 = 24',CREAM),('24 x 5 = 120',GOLD))):
        numcard(dd,SW/2,168+i*46,a,c,13)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('7 bougies allumées, ',CREAM),('tu en souffles 3.',GOLD),(' Combien à la fin'+NB+'?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse'+NB+': ',CREAM),('3 bougies',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a1.png',foot='LES AUTRES FONDENT EN ENTIER')
mk(q2,[('Trouve le ',CREAM),('suivant'+NB+'!',GOLD)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse'+NB+': ',CREAM),('120',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a2.png',foot='ON MULTIPLIE PAR 2, 3, 4, 5')
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').resize((1080,1920)).save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save(sys.argv[1])
