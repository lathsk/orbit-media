from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-06/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
def comb(dd,y=170,col=GOLD):
    box(dd,46,y,220,40,fill=col,border=DARK,bw=3,shadow=(4,4,BLACK))
    for i in range(15): box(dd,52+i*14,y+40,8,60,fill=col,border=DARK,bw=1)
def q1(lay,dd):
    T(dd,'?',SW/2,130,70,'press',60,CORAL,align='c',shadow=(4,4,BLACK))
    insp(dd,SW/2,GY,0.3,k=5.6)
def a1(lay,dd):
    comb(dd,150); star(dd,60,310,0,6); star(dd,252,310,1,6)
def q2(lay,dd):
    numcard(dd,SW/2,140,'1/2',GOLD,36); T(dd,'=',SW/2,206,36,'press',28,CREAM,align='c')
    numcard(dd,SW/2,250,'1/4 + 10',CYAN,24)
    T(dd,'?',SW/2,314,36,'press',28,CORAL,align='c')
def a2(lay,dd):
    numcard(dd,SW/2,132,'40',GOLD,56)
    numcard(dd,SW/2,238,'40/2 = 20',CYAN,18); numcard(dd,SW/2,290,'10+10 = 20',CORAL,18)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
NB='\u00a0'
mk(q1,[('J’ai des ',CREAM),('dents',GOLD),(' mais je ne ',CREAM),('mords',CORAL),(' jamais. Qui suis-je'+NB+'?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('un peigne',GOLD)],'LA RÉPONSE',D+'a1.png',foot='DES DENTS, MAIS PAS DE BOUCHE')
mk(q2,[('La ',CREAM),('moitié',GOLD),(' d’un nombre vaut son ',CREAM),('quart',CYAN),(' plus 10. Quel est ce nombre'+NB+'?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('40',GOLD)],'LA RÉPONSE',D+'a2.png',foot='MOITIÉ 20, QUART 10, PLUS 10')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.png').convert('RGB').resize((540,960)),(i*540,0))
sh.save('/tmp/claude-0/s/stories.png')
