from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-04/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])

def cat(dd,x,y,col):
    for sx in (-1,1):
        dd.polygon([((x+sx*14)*S,(y-6)*S),((x+sx*15)*S,(y-24)*S),((x+sx*3)*S,(y-13)*S)],fill=col,outline=DARK)
    box(dd,x-13,y+8,26,24,fill=col,border=DARK,bw=2)
    box(dd,x-16,y-14,32,25,fill=col,border=DARK,bw=2)
    for sx in (-7,7): box(dd,x+sx-2,y-6,5,6,fill=DARK)
    box(dd,x-2,y+2,5,3,fill=CORAL)
CO=[rgb('#FF9F43'),rgb('#8A93C0'),rgb('#F3E6CF'),rgb('#C9A36B')]
def room4(dd):
    box(dd,40,132,232,190,fill=CARD,border=CREAM,bw=3,shadow=(4,4,BLACK))
    for i,(x,y) in enumerate(((66,164),(246,164),(66,282),(246,282))): cat(dd,x,y,CO[i])
def q1(lay,dd):
    room4(dd); T(dd,'?',SW/2,204,44,'press',36,CORAL,align='c',shadow=(4,4,BLACK))
def a1(lay,dd):
    room4(dd); T(dd,'4',SW/2,196,60,'press',50,GRN,align='c',shadow=(4,4,BLACK)); lbl(dd,SW/2,256,'CHATS',GRN,12)
def bubble_(dd,txt,col,y=150,size=26):
    numcard(dd,SW/2,y,txt,col,size)
def q2(lay,dd):
    insp(dd,SW/2,GY,0.3,k=4.6); T(dd,'?',60,170,40,'press',34,CORAL,align='c',shadow=(4,4,BLACK)); T(dd,'?',252,150,40,'press',34,GOLD,align='c',shadow=(4,4,BLACK))
def a2(lay,dd):
    numcard(dd,SW/2,140,'CHUT !',CYAN,26); insp(dd,SW/2,GY,0.3,k=4.4)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Un ',CREAM),('chat',GOLD),(' dans chaque coin, chacun en voit ',CREAM),('3.',CYAN),(' Combien de chats ?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('4 chats',GOLD),(' (pas\u00a012)',CREAM)],'LA RÉPONSE',D+'a1.png',foot='CHAQUE CHAT VOIT LES 3 AUTRES')
mk(q2,[('Dès qu’on me ',CREAM),('nomme,',GOLD),(' je ',CREAM),('disparais.',CORAL),(' Qui suis-je ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('le silence',GOLD)],'LA RÉPONSE',D+'a2.png',foot='DIRE « SILENCE », C’EST LE ROMPRE')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
sh=Image.new('RGB',(4*360,640))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.png').convert('RGB').resize((360,640)),(i*360,0))
sh.save('/tmp/stories.png')
