exec(open('stories_1216.py').read().split('def hexa')[0].replace('2026-12-16','2026-12-22'))
import math
GRN=rgb('#8FE3A0')
def hand(dd,ups,labels=None,palm_col=rgb('#C98F6A')):
    box(dd,34,248,244,58,fill=palm_col,border=DARK,bw=3)
    for i in range(5):
        x=42+i*47; up=ups[i]; h=84 if up else 36
        box(dd,x,248-h,36,h+4,fill=palm_col,border=DARK,bw=3)
        if labels: T(dd,labels[i],x+18,248-h+14,16,'press',13,DARK,align='c')
def q1(lay,dd):
    hand(dd,[1,0,1,1,0])
    T(dd,'?',SW/2,116,36,'press',28,CORAL,align='c',shadow=(4,4,BLACK))
    lbl(dd,SW/2,326,'CHAQUE DOIGT : LEVÉ OU BAISSÉ',CREAM,9)
def a1(lay,dd):
    hand(dd,[1,1,1,1,1],['1','2','4','8','16'])
    nb(dd,SW/2,118,'1+2+4+8+16 = 31',GOLD,w=280,h=40,size=14)
    lbl(dd,SW/2,326,'0 À 31 : 32 COMBINAISONS',CYAN,9)
def jug(dd,x,y,w,h,col,label,fill=0.0):
    box(dd,x,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
    if fill>0: box(dd,x+4,y+h-4-(h-8)*fill,w-8,(h-8)*fill,fill=rgb('#3A8FD0'))
    T(dd,label,x+w/2,y+h+10,16,'press',13,col,align='c')
def q2(lay,dd):
    jug(dd,60,166,90,106,GOLD,'5 L'); jug(dd,176,202,70,70,CYAN,'3 L')
    T(dd,'?',SW/2,114,36,'press',28,CORAL,align='c',shadow=(4,4,BLACK))
    nb(dd,SW/2,312,'MESURER 4 LITRES',CORAL,w=270,h=32,size=12)
def a2(lay,dd):
    steps=[('1  REMPLIS LE 5 L',CREAM),('2  VERSE DANS LE 3 L : IL RESTE 2',CYAN),('3  VIDE LE 3 L, VERSE-Y LES 2',CREAM),('4  REMPLIS LE 5 L',CYAN),('5  COMPLÈTE LE 3 L (+ 1 L)',CREAM)]
    for i,(s,c) in enumerate(steps): lbl(dd,SW/2,122+i*34,s,c,8)
    nb(dd,SW/2,300,'IL RESTE 4 L !',GOLD,w=250,h=38,size=14)
mk(q1,[('Une main, ',CREAM),('5 doigts',GOLD),(' levés ou baissés\u00a0: ',CREAM),('jusqu’où compter\u00a0?',CORAL)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse\u00a0: ',CREAM),('31\u00a0!',GOLD),(' (comme en binaire)',CREAM)],'LA RÉPONSE',D+'a1.png',foot='1, 2, 4, 8, 16')
mk(q2,[('Un bidon de ',CREAM),('5 L',GOLD),(' et un de ',CREAM),('3 L',CYAN),('\u00a0: comment ',CREAM),('mesurer 4\u00a0L\u00a0?',CORAL)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse\u00a0: ',CREAM),('en 5 étapes',GOLD),(NB if False else '\u00a0!',CREAM)],'LA RÉPONSE',D+'a2.png',foot='TU AVAIS TROUVÉ ?')
