from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-05/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])


def bottle(dd,cx,col=GRN):
    box(dd,cx-11,134,22,14,fill=GOLD,border=DARK,bw=2)
    box(dd,cx-13,148,26,56,fill=col,border=DARK,bw=2)
    box(dd,cx-38,202,76,122,fill=col,border=DARK,bw=3,shadow=(4,4,BLACK))
    box(dd,cx-30,238,60,40,fill=CREAM,border=DARK,bw=2)
def sock(dd,x,y,col,edge):
    box(dd,x,y,26,48,fill=col,border=edge,bw=3); box(dd,x,y+45,48,24,fill=col,border=edge,bw=3)
    box(dd,x+3,y+40,20,10,fill=col)
def q1(lay,dd):
    T(dd,'?',60,190,44,'press',36,CORAL,align='c',shadow=(4,4,BLACK)); T(dd,'?',254,170,44,'press',36,GOLD,align='c',shadow=(4,4,BLACK))
    insp(dd,SW/2,GY,0.3,k=6.0)
def a1(lay,dd):
    bottle(dd,SW/2)
    if True: star(dd,70,180,0,5); star(dd,244,220,1,5)
def drawer(dd):
    box(dd,28,180,256,160,fill=CARD,border=CREAM,bw=3,shadow=(4,4,BLACK))
def q2(lay,dd):
    drawer(dd)
    sock(dd,50,200,rgb('#10131F'),rgb('#8A93C0')); sock(dd,128,200,CREAM,DARK); sock(dd,206,200,rgb('#10131F'),rgb('#8A93C0'))
    lbl(dd,SW/2,298,'10 NOIRES, 10 BLANCHES',CREAM,10)
def a2(lay,dd):
    numcard(dd,SW/2,134,'3',GOLD,60)
    sock(dd,46,240,CREAM,DARK); sock(dd,128,240,rgb('#10131F'),rgb('#8A93C0')); sock(dd,210,240,CREAM,DARK)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('J’ai un ',CREAM),('cou',GOLD),(' mais pas de ',CREAM),('tête.',CORAL),(' Qui suis-je ?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('une bouteille',GOLD)],'LA RÉPONSE',D+'a1.png',foot='UN GOULOT, UN COU, SANS TÊTE')
mk(q2,[('Dans le noir : combien de ',CREAM),('chaussettes',GOLD),(' prendre pour avoir une ',CREAM),('paire',CYAN),(' à coup sûr ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('3 chaussettes',GOLD)],'LA RÉPONSE',D+'a2.png',foot='SUR 3, AU MOINS 2 SONT PAREILLES')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
sh=Image.new('RGB',(4*360,640))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.png').convert('RGB').resize((360,640)),(i*360,0))
sh.save('/tmp/claude-0/stories.png')
