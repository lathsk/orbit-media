from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-01/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
PINK=dict(MPAL,T='#FF8FC7')
def kid2(dd,cx,feet,pal,name,col=CREAM):
    sorted_man(dd,cx,feet,0.0,pal,3.4); lbl(dd,cx,feet+8,name,col,9)
def q1(lay,dd):
    cx=SW/2
    kid2(dd,60,250,PINK,'LÉA',GOLD); kid2(dd,156,250,CANDP[0],'FRÈRE'); kid2(dd,252,250,CANDP[0],'FRÈRE')
    T(dd,'?',cx,120,48,'press',40,CORAL,align='c',shadow=(4,4,BLACK))
    numcard(dd,cx,300,'COMBIEN D’ENFANTS ?',CYAN,10)
def a1(lay,dd):
    cx=SW/2
    kid2(dd,44,250,PINK,'LÉA',GOLD); kid2(dd,118,250,PINK,'SŒUR',CORAL); kid2(dd,196,250,CANDP[0],'FRÈRE'); kid2(dd,270,250,CANDP[0],'FRÈRE')
    numcard(dd,cx,130,'4 ENFANTS',GRN,18)
    lbl(dd,cx,300,'CHAQUE FRÈRE A 2 SŒURS',GOLD,10)
def q2(lay,dd):
    cx=SW/2
    for i,v in enumerate(('1','3','6','10','15')):
        nb(dd,34+i*61,170,v,CYAN if i%2 else GOLD,w=54,h=54,size=20)
    nb(dd,cx,260,'?',CORAL,w=64,h=64,size=32)
def a2(lay,dd):
    cx=SW/2
    for i,v in enumerate(('1','3','6','10','15')):
        nb(dd,34+i*61,150,v,CYAN if i%2 else GOLD,w=54,h=54,size=20)
    for i,v in enumerate(('+2','+3','+4','+5')):
        lbl(dd,64+i*61,212,v,CREAM,10)
    lbl(dd,34+5*61-20,212,'+6',CORAL,10) if False else None
    nb(dd,cx,256,'21',GRN,w=84,h=64,size=32)
    lbl(dd,cx,330,'ON AJOUTE 2, 3, 4, 5, 6',GOLD,10)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Léa a ',CREAM),('2 frères.',CYAN),(' Chaque frère a ',CREAM),('2 sœurs.',CORAL),(' Combien d’enfants ?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('4 enfants',GOLD),(' : Léa, sa sœur et 2 frères',CREAM)],'LA RÉPONSE',D+'a1.png',foot='2 FILLES ET 2 GARÇONS EN TOUT')
mk(q2,[('Suite : ',CREAM),('1, 3, 6, 10, 15,',GOLD),(' quel est le ',CREAM),('nombre suivant',CORAL),(' ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('21,',GOLD),(' on ajoute ',CREAM),('2, 3, 4, 5, 6',CYAN)],'LA RÉPONSE',D+'a2.png',foot='CHAQUE ÉTAPE AJOUTE 1 DE PLUS')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
sh=Image.new('RGB',(4*360,640))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.png').convert('RGB').resize((360,640)),(i*360,0))
sh.save('/tmp/claude-0/-home-claude/63bd115a-6f49-5907-9ba0-3db34f009891/scratchpad/stories.png')
