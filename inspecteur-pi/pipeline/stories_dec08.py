from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-08/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
def seg(dd,a,b,col=CREAM,w=4): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=w*S)
AP=(156,108); BL=(40,340); BR_=(272,340)
def tri(dd):
    dd.polygon([(x*S,y*S) for x,y in (AP,BL,BR_)],fill=CARD)
    for x in (117,195): seg(dd,AP,(x,340),CYAN)
    # trait horizontal à mi-hauteur, d'un côté à l'autre
    seg(dd,(98,224),(214,224),GOLD)
    for a,b in ((AP,BL),(AP,BR_),(BL,BR_)): seg(dd,a,b,CREAM,5)
def q1(lay,dd):
    tri(dd)
def a1(lay,dd):
    numcard(dd,SW/2,108,'12',GOLD,48)
    numcard(dd,SW/2,208,'EN HAUT : 6',GOLD,16)
    numcard(dd,SW/2,256,'JUSQU’EN BAS : 6',CYAN,16)
    numcard(dd,SW/2,304,'6 + 6 = 12',CORAL,16)
def bottle(dd,cx,top,fill):
    box(dd,cx-9,top,18,10,fill=CORAL,border=DARK,bw=2); box(dd,cx-11,top+10,22,24,fill=DARK,border=CYAN,bw=3)
    box(dd,cx-30,top+32,60,100,fill=DARK,border=CYAN,bw=3)
    h=int(94*fill); box(dd,cx-27,top+129-h,54,h,fill=rgb('#2E78C0'))
def q2(lay,dd):
    bottle(dd,82,126,1.0); bottle(dd,230,126,0.5)
    numcard(dd,82,272,'1000 g',GOLD,16); numcard(dd,230,272,'600 g',CYAN,16)
    T(dd,'VIDE ?',SW/2,320,24,'press',18,CORAL,align='c')
def a2(lay,dd):
    numcard(dd,SW/2,110,'200 g',GOLD,36)
    numcard(dd,SW/2,200,'1000 - 600 = 400',CYAN,13)
    numcard(dd,SW/2,248,'MOITIÉ D’EAU = 400',CYAN,13)
    numcard(dd,SW/2,296,'600 - 400 = 200',CORAL,13)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
NB='\u00a0'
mk(q1,[('Combien de ',CREAM),('triangles',GOLD),(' vois-tu'+NB+'?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('12 triangles',GOLD)],'LA RÉPONSE',D+'a1.png',foot='N’OUBLIE PAS LES PETITS DU HAUT')
mk(q2,[('Pleine : ',CREAM),('1000 g.',GOLD),(' À moitié : ',CREAM),('600 g.',CYAN),(' La bouteille vide'+NB+'?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('200 g',GOLD)],'LA RÉPONSE',D+'a2.png',foot='LA MOITIÉ DE L’EAU PÈSE 400 G')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save('/tmp/claude-0/-home-claude/10a85de0-fdf0-5962-a3db-ca9db5aa07df/scratchpad/stories.png')
