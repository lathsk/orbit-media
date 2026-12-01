from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-02/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
PINK=dict(MPAL,T='#FF8FC7')
def kid2(dd,cx,feet,pal,name,col=CREAM):
    sorted_man(dd,cx,feet,0.0,pal,3.4); lbl(dd,cx,feet+8,name,col,9)
def apple(dd,cx,cy,r=7,col=RED):
    disc(dd,cx,cy,r+2,DARK); disc(dd,cx,cy,r,col); box(dd,cx-1,cy-r-4,3,5,fill=GRN)
def basket(dd,cx,y,w=64,h=34,full=True):
    box(dd,cx-w/2,y,w,h,fill=rgb('#B07A3C'),border=DARK,bw=3,shadow=(3,3,BLACK))
    for k in range(1,4): box(dd,cx-w/2+k*w/4,y+3,2,h-6,fill=rgb('#8A5A28'))
    if full: apple(dd,cx,y-4,9)
def q1(lay,dd):
    cx=SW/2
    basket(dd,cx,206)
    for i in range(5): sorted_man(dd,36+i*60,300,0.0,CANDP[i%6],2.8)
    numcard(dd,cx,312,'COMMENT ?',CYAN,12)
def a1(lay,dd):
    cx=SW/2
    for i in range(4):
        sorted_man(dd,36+i*60,300,0.0,CANDP[i%6],2.8); apple(dd,36+i*60+14,256,6)
    sorted_man(dd,270,300,0.0,CANDP[4],2.8); basket(dd,270,196,48,26)
    numcard(dd,cx,120,'LE PANIER AUSSI !',GRN,13)
    lbl(dd,cx,324,'LE DERNIER PREND LE PANIER',GOLD,9)
def q2(lay,dd):
    cx=SW/2
    for r_ in range(2):
        for i in range(4):
            nb(dd,52+i*70,130+r_*76,'8',CYAN if (i+r_)%2 else GOLD,w=60,h=60,size=28)
    numcard(dd,cx,290,'= 1000 ?',CORAL,22)
def a2(lay,dd):
    cx=SW/2
    numcard(dd,cx,130,'888 + 88',GOLD,22)
    numcard(dd,cx,190,'+ 8 + 8 + 8',CYAN,22)
    vline(dd,40,SW-40,252)
    numcard(dd,cx,266,'1000',GRN,34)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('5 pommes,',GOLD),(' 5 personnes : ',CYAN),('chacune en prend 1',CREAM),(' et ',CREAM),('1 pomme',CORAL),(' reste dans le panier',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('le dernier',GOLD),(' a pris le ',CREAM),('panier',CORAL),(' avec la pomme',CREAM)],'LA RÉPONSE',D+'a1.png',foot='LA POMME EST RESTÉE DANS LE PANIER')
mk(q2,[('Huit 8',GOLD),(' et des +',CREAM),(' pour faire ',CREAM),('1000',CORAL)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('888 + 88 + 8 + 8 + 8',GOLD),(' = ',CREAM),('1000',CYAN)],'LA RÉPONSE',D+'a2.png',foot='HUIT 8 AU TOTAL : 3 + 2 + 1 + 1 + 1')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
sh=Image.new('RGB',(4*360,640))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.png').convert('RGB').resize((360,640)),(i*360,0))
sh.save('/tmp/claude-0/-home-claude/252b1ca7-a163-56dd-a9f1-ccbd7cd537c9/scratchpad/stories.png')
