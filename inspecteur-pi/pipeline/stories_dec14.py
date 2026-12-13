from render_e4x import *
import os, sys
from PIL import Image
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-14/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
NB=' '
def sponge(dd,cx,cy,wet=False):
    box(dd,cx-78,cy-50,156,100,fill=rgb('#FFD23F'),border=DARK,bw=3,shadow=(5,5,BLACK))
    box(dd,cx-78,cy-50,156,18,fill=rgb('#4CC36B'),border=DARK,bw=3)
    for x,y,r in ((-52,-12,11),(-14,4,8),(28,-16,13),(56,14,9),(-44,26,8),(6,30,11),(40,34,6),(-18,-20,5)):
        disc(dd,cx+x,cy+y,r,rgb('#C99A1E'),DARK,2)
    if wet:
        for x,y in ((-50,66),(-6,74),(44,64)):
            dd.polygon([((cx+x)*S,(cy+y-14)*S),((cx+x-6)*S,(cy+y)*S),((cx+x+6)*S,(cy+y)*S)],fill=CYAN)
            disc(dd,cx+x,cy+y,6,CYAN)
def q1(lay,dd):
    T(dd,'?',SW/2,96,56,'press',46,GOLD,align='c',shadow=(4,4,BLACK))
    numcard(dd,SW/2,178,'PLEIN DE TROUS',GOLD,16)
    numcard(dd,SW/2,240,'ET POURTANT',CREAM,16)
    numcard(dd,SW/2,302,'IL GARDE L’EAU',CYAN,16)
def a1(lay,dd):
    numcard(dd,SW/2,100,'UNE ÉPONGE',GOLD,22)
    sponge(dd,SW/2,222,True)
def cub(dd,x,y,n,a=13):
    d=a*0.45
    for z in range(n-1,-1,-1):
        for r in range(n):
            for c in range(n):
                X=x+c*a+z*d; Y=y-(r+1)*a-z*d
                def P(p,col): dd.polygon([(u*S,v*S) for u,v in p],fill=col,outline=DARK,width=1*S)
                P([(X,Y),(X+a,Y),(X+a,Y+a),(X,Y+a)],rgb('#FF7A59'))
                P([(X,Y),(X+d,Y-d),(X+a+d,Y-d),(X+a,Y)],rgb('#FFB59F'))
                P([(X+a,Y),(X+a+d,Y-d),(X+a+d,Y+a-d),(X+a,Y+a)],rgb('#A84A33'))
def q2(lay,dd):
    for x,y,t,c in ((86,128,'1',GOLD),(226,128,'8',CYAN),(86,206,'27',CORAL),(226,206,'64',CREAM)):
        numcard(dd,x,y,t,c,26)
    numcard(dd,SW/2,290,'?',GOLD,30)
def a2(lay,dd):
    numcard(dd,SW/2,92,'125',GOLD,34)
    cub(dd,30,226,1); cub(dd,76,226,2); cub(dd,148,226,3); cub(dd,226,226,4)
    numcard(dd,SW/2,248,'1 8 27 64 125',CYAN,13)
    lbl(dd,SW/2,310,'1x1x1, 2x2x2, 3x3x3, 4x4x4, 5x5x5',GOLD,9)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Plein de ',CREAM),('trous,',GOLD),(' mais il garde l’eau'+NB+'?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse'+NB+': ',CREAM),('une éponge',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a1.png',foot='LES TROUS RETIENNENT L’EAU')
mk(q2,[('Trouve le ',CREAM),('suivant'+NB+'!',GOLD)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse'+NB+': ',CREAM),('125',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a2.png',foot='CE SONT LES CUBES')
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').resize((1080,1920)).save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save(sys.argv[1])
