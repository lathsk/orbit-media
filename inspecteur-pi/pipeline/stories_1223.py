exec(open('stories_1216.py').read().split('def hexa')[0].replace('2026-12-16','2026-12-23'))
import math
GRN=rgb('#8FE3A0')
def row(dd,vals,y,cols,subs=None,w=52):
    for i,v in enumerate(vals):
        x=10+i*61
        box(dd,x,y,w,50,fill=CARD,border=cols[i],bw=3,shadow=(3,3,BLACK)); T(dd,v,x+w/2,y+17,16,'press',11 if len(v)<4 else 9,cols[i],align='c')
        if subs: T(dd,subs[i],x+w/2,y+62,14,'press',9,CYAN,align='c')
def q1(lay,dd):
    row(dd,['1','4','27','256','?'],176,[CREAM,CREAM,CREAM,CREAM,CORAL])
    lbl(dd,SW/2,276,'QUEL EST LE NOMBRE SUIVANT ?',CREAM,10)
def a1(lay,dd):
    row(dd,['1','4','27','256','3125'],150,[CREAM,CREAM,CREAM,CREAM,GOLD],['1^1','2^2','3^3','4^4','5^5'])
    nb(dd,SW/2,262,'5 x 5 x 5 x 5 x 5 = 3125',GOLD,w=304,h=44,size=12)
    lbl(dd,SW/2,326,'CHAQUE NOMBRE EST MULTIPLIÉ PAR LUI-MÊME',CORAL,7)
def card(dd,x,y,txt,col,w=108,h=84,fs=24):
    box(dd,x,y,w,h,fill=CREAM,border=DARK,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.6,int(fs*1.3),'press',fs,col,align='c')
def q2(lay,dd):
    card(dd,28,150,'AS',DARK); card(dd,184,150,'COEUR',CORAL,fs=14)
    T(dd,'OU',SW/2,176,20,'press',14,GOLD,align='c')
    T(dd,'4 CARTES',82,246,14,'press',9,CYAN,align='c'); T(dd,'13 CARTES',238,246,14,'press',9,CYAN,align='c')
    nb(dd,SW/2,272,'COMBIEN EN TOUT ?',CORAL,w=280,h=40,size=14)
    lbl(dd,SW/2,332,'DANS UN JEU DE 52 CARTES',CREAM,9)
def a2(lay,dd):
    nb(dd,SW/2,120,'16',GOLD,w=110,h=70,size=40)
    nb(dd,SW/2,222,'4 + 13 - 1 = 16',CYAN,w=290,h=44,size=14)
    lbl(dd,SW/2,300,'L’AS DE COEUR EST COMPTÉ',CORAL,9); lbl(dd,SW/2,322,'DEUX FOIS',CORAL,9)
mk(q1,[('Suite\u00a0: 1, 4, 27, 256, ',CREAM),('quel nombre\u00a0?',CORAL)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse\u00a0: ',CREAM),('3\u00a0125',GOLD),('\u00a0!',CREAM)],'LA RÉPONSE',D+'a1.png',foot='1^1, 2^2, 3^3, 4^4, 5^5')
mk(q2,[('As ',CREAM),('ou',GOLD),(' cœur\u00a0: combien de ',CREAM),('cartes\u00a0?',CORAL)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse\u00a0: ',CREAM),('16',GOLD),(' cartes\u00a0!',CREAM)],'LA RÉPONSE',D+'a2.png',foot='TU AVAIS TROUVÉ ?')
