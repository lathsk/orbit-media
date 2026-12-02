from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-03/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])

def snail(dd,x,y,k=1.0):
    box(dd,x-14*k,y+8*k,30*k,8*k,fill=rgb('#C9A36B'),border=DARK,bw=2)
    box(dd,x+12*k,y+0*k,6*k,10*k,fill=rgb('#C9A36B'),border=DARK,bw=2)
    box(dd,x+11*k,y-6*k,2*k,7*k,fill=DARK); box(dd,x+16*k,y-6*k,2*k,7*k,fill=DARK)
    disc(dd,x-2*k,y+2*k,11*k,DARK); disc(dd,x-2*k,y+2*k,9*k,CORAL); disc(dd,x-2*k,y+2*k,5*k,rgb('#FFB199'))
def wall(dd,x,y0,h,n=10):
    box(dd,x,y0,50,h,fill=rgb('#5B4636'),border=DARK,bw=3,shadow=(3,3,BLACK))
    for i in range(n+1):
        yy=y0+h-i*h/n; box(dd,x-6,yy-1,12,3,fill=GOLD)
        if i%5==0 or i==n: lbl(dd,x-34,yy-9,str(i),GOLD,9)
def q1(lay,dd):
    cx=SW/2
    wall(dd,cx+30,128,190); snail(dd,cx+55,290,1.3)
    numcard(dd,cx-84,150,'+3 M',GRN,14); lbl(dd,cx-84,196,'LE JOUR',CREAM,9)
    numcard(dd,cx-84,230,'-2 M',RED,14); lbl(dd,cx-84,276,'LA NUIT',CREAM,9)
def a1(lay,dd):
    cx=SW/2
    numcard(dd,cx,128,'7 JOURS = 7 M',CYAN,14)
    numcard(dd,cx,184,'JOUR 8 : 7 + 3',GOLD,14)
    vline(dd,50,SW-50,242)
    numcard(dd,cx,256,'= 10 M !',GRN,24)
    lbl(dd,cx,326,'IL ARRIVE AVANT LA NUIT',CORAL,9)
def q2(lay,dd):
    cx=SW/2
    nb(dd,cx-50,150,'2',CYAN,w=60,h=60,size=30); T(dd,'+',cx,164,28,'press',22,CREAM,align='c'); nb(dd,cx+50,150,'2',CYAN,w=60,h=60,size=30)
    numcard(dd,cx,260,'MOITIÉ = ?',CORAL,18)
def a2(lay,dd):
    cx=SW/2
    numcard(dd,cx,130,'2 + 2',CYAN,18)
    numcard(dd,cx,192,'MOITIÉ DE 2 : 1',GOLD,12);
    numcard(dd,cx,262,'1 + 2 = 3',GRN,22); lbl(dd,cx,326,'ON GARDE LE + 2',CORAL,9)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Un ',CREAM),('escargot',GOLD),(' monte de ',CREAM),('3\u00a0m',GRN),(' le jour, descend de ',CREAM),('2\u00a0m',RED),(' la nuit',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('8 jours',GOLD),(' (pas 10)',CREAM)],'LA RÉPONSE',D+'a1.png',foot='LE JOUR 8, IL ARRIVE EN HAUT AVANT LA NUIT')
mk(q2,[('Quelle est la ',CREAM),('moitié',GOLD),(' de ',CREAM),('2\u00a0+\u00a02',CYAN),(' ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('3',GOLD),(' (la moitié de 2, plus 2)',CREAM)],'LA RÉPONSE',D+'a2.png',foot='1 + 2 = 3 : LA MOITIÉ DE 2, PUIS + 2')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
sh=Image.new('RGB',(4*360,640))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.png').convert('RGB').resize((360,640)),(i*360,0))
sh.save('/tmp/stories.png')
