exec(open('stories_1216.py').read().split('def hexa')[0].replace('2026-12-16','2026-12-21'))
import math
GRN=rgb('#8FE3A0')
def q1(lay,dd):
    nb(dd,SW/2-44,150,'?',CORAL,w=72,h=80,size=44); nb(dd,SW/2+44,150,'?',CORAL,w=72,h=80,size=44)
    lbl(dd,SW/2,258,'NOMBRE À 2 CHIFFRES',CREAM,10)
    T(dd,'= 3 x',SW/2,296,20,'press',16,GOLD,align='c')
    lbl(dd,SW/2,326,'LA SOMME DE SES CHIFFRES',CYAN,9)
def a1(lay,dd):
    nb(dd,SW/2-44,130,'2',GOLD,w=72,h=80,size=44); nb(dd,SW/2+44,130,'7',GOLD,w=72,h=80,size=44)
    nb(dd,SW/2,236,'2 + 7 = 9',CYAN,w=230,h=46,size=18)
    nb(dd,SW/2,296,'9 x 3 = 27',GOLD,w=230,h=46,size=18)
def dots5(dd,y,x0=44,gap=56):
    return [(x0+i*gap,y) for i in range(5)]
def q2(lay,dd):
    for x,y in dots5(dd,230): disc(dd,x,y,11,GOLD,DARK,3)
    dd.line([(44*S,230*S),((44+4*56)*S,230*S)],fill=CREAM,width=3*S)
    for x,y in dots5(dd,230): disc(dd,x,y,11,GOLD,DARK,3)
    T(dd,'?',SW/2,130,52,'press',40,CORAL,align='c',shadow=(4,4,BLACK))
    lbl(dd,SW/2,296,'5 POINTS SUR UNE DROITE',CREAM,10)
def a2(lay,dd):
    pts=dots5(dd,250); cols={1:CYAN,2:GOLD,3:CORAL,4:GRN}
    for i in range(5):
        for j in range(i+1,5):
            sp=j-i; xi=pts[i][0]; xj=pts[j][0]; h=sp*17
            dd.arc([xi*S,(250-h)*S,xj*S,(250+h)*S],180,360,fill=cols[sp],width=3*S)
    dd.line([(44*S,250*S),((44+4*56)*S,250*S)],fill=CREAM,width=2*S)
    for x,y in pts: disc(dd,x,y,10,GOLD,DARK,3)
    nb(dd,SW/2,282,'4+3+2+1 = 10',GOLD,w=270,h=42,size=18)
    lbl(dd,SW/2,330,'10 SEGMENTS POSSIBLES',CREAM,9)
mk(q1,[('Il vaut ',CREAM),('3 fois',GOLD),(' la somme de ses chiffres\u00a0: ',CREAM),('lequel\u00a0?',CORAL)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse\u00a0: ',CREAM),('27\u00a0!',GOLD),(' (2 + 7 = 9, et 9 x 3 = 27)',CREAM)],'LA RÉPONSE',D+'a1.png',foot='TU AVAIS TROUVÉ ?')
mk(q2,[('Combien de ',CREAM),('segments',GOLD),(' entre 5 points alignés\u00a0?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse\u00a0: ',CREAM),('10\u00a0!',GOLD),(' Une par paire de points',CREAM)],'LA RÉPONSE',D+'a2.png',foot='TU AVAIS TROUVÉ ?')
