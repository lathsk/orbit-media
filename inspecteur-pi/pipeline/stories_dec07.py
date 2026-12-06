from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-07/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
def q1(lay,dd):
    numcard(dd,SW/2,120,'PÈRE = 4 x MOI',GOLD,16)
    numcard(dd,SW/2,176,'+ 20 ANS',CYAN,18)
    numcard(dd,SW/2,232,'PÈRE = 2 x MOI',CORAL,16)
    T(dd,'?',SW/2,296,36,'press',28,CORAL,align='c')
def a1(lay,dd):
    numcard(dd,SW/2,118,'10 ANS',GOLD,40)
    numcard(dd,SW/2,222,'PÈRE 40 + 20 = 60',CYAN,13); numcard(dd,SW/2,270,'MOI 10 + 20 = 30',CORAL,13)
def q2(lay,dd):
    vals=['2','3','5','9','17']
    for i,v in enumerate(vals): numcard(dd,56+i*50,150,v,GOLD if i<4 else CYAN,12) if False else None
    for i,v in enumerate(vals):
        numcard(dd,SW/2,108+i*38,v,CREAM,14)
    T(dd,'?',SW/2,306,36,'press',28,CORAL,align='c')
def a2(lay,dd):
    numcard(dd,SW/2,118,'33',GOLD,56)
    numcard(dd,SW/2,226,'+1 +2 +4 +8 +16',CYAN,12); numcard(dd,SW/2,276,'17 + 16 = 33',CORAL,14)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
NB='\u00a0'
mk(q1,[('Mon ',CREAM),('père',GOLD),(' a ',CREAM),('4 fois',CORAL),(' mon âge. Dans ',CREAM),('20 ans,',CYAN),(' le double. Mon âge'+NB+'?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('10 ans',GOLD)],'LA RÉPONSE',D+'a1.png',foot='PÈRE 40, MOI 10 : 60 = 2 x 30')
mk(q2,[('Quel est le ',CREAM),('nombre suivant',GOLD),(' de cette suite'+NB+'?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('33',GOLD)],'LA RÉPONSE',D+'a2.png',foot='ON AJOUTE 1, 2, 4, 8, 16')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.png').convert('RGB').resize((540,960)),(i*540,0))
sh.save('/tmp/claude-0/s/stories.png')
