exec(open('stories_1216.py').read().split('def hexa')[0].replace('2026-12-16','2026-12-20'))
def pl(dd,pts,col,w=4):
    p=[(x*S,y*S) for x,y in pts]+[(pts[0][0]*S,pts[0][1]*S)]
    dd.line(p,fill=col,width=w*S)
def fillp(dd,pts,col): dd.polygon([(x*S,y*S) for x,y in pts],fill=col)
def row(dd,y,vals,last_col=CORAL):
    for i,v in enumerate(vals):
        c=GOLD if i<4 else last_col
        nb(dd,44+i*56,y,v,c,w=48,h=56,size=(18 if len(v)>1 else 22))
def q1(lay,dd):
    row(dd,140,['2','6','14','30','?'])
    lbl(dd,SW/2,250,'QUEL EST LE SUIVANT ?',CREAM,11)
    T(dd,'?',SW/2,284,48,'press',36,CORAL,align='c',shadow=(3,3,BLACK))
def a1(lay,dd):
    row(dd,128,['2','6','14','30','62'],GOLD)
    for i in range(4): lbl(dd,72+i*56,196,'x2+2',CYAN,8)
    nb(dd,SW/2,240,'x 2 + 2',GOLD,w=210,h=52,size=22)
    lbl(dd,SW/2,318,'30 x 2 + 2 = 62',CREAM,10)
def sqpts(cx,cy,h): return [(cx-h,cy-h),(cx+h,cy-h),(cx+h,cy+h),(cx-h,cy+h)]
def q2(lay,dd):
    cx,cy,h=SW/2,206,86; p=sqpts(cx,cy,h)
    pl(dd,p,GOLD,5)
    dd.line([(p[0][0]*S,p[0][1]*S),(p[2][0]*S,p[2][1]*S)],fill=CYAN,width=4*S)
    dd.line([(p[1][0]*S,p[1][1]*S),(p[3][0]*S,p[3][1]*S)],fill=CYAN,width=4*S)
    T(dd,'?',cx,cy-8,52,'press',40,CORAL,align='c',shadow=(4,4,BLACK)) if False else None
    lbl(dd,cx,326,'UN CARRÉ ET SES 2 DIAGONALES',CREAM,9)
def a2(lay,dd):
    cx,cy,h=SW/2,176,74; p=sqpts(cx,cy,h); c=(cx,cy)
    cols=[CORAL,CYAN,GOLD,rgb('#8FE3A0')]
    tris=[[p[0],p[1],c],[p[1],p[2],c],[p[2],p[3],c],[p[3],p[0],c]]
    for t_,col in zip(tris,cols): fillp(dd,t_,col)
    pl(dd,p,CREAM,4)
    dd.line([(p[0][0]*S,p[0][1]*S),(p[2][0]*S,p[2][1]*S)],fill=DARK,width=3*S)
    dd.line([(p[1][0]*S,p[1][1]*S),(p[3][0]*S,p[3][1]*S)],fill=DARK,width=3*S)
    nb(dd,SW/2,276,'4 + 4 = 8',GOLD,w=220,h=46,size=20)
    lbl(dd,SW/2,334,'4 PETITS + 4 GRANDS (2 PETITS COLLÉS)',CREAM,8)
mk(q1,[('Suite logique\u00a0: ',CREAM),('2, 6, 14, 30,',GOLD),(' puis\u00a0?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse\u00a0: ',CREAM),('62\u00a0!',GOLD),(' (x2 puis +2)',CREAM)],'LA RÉPONSE',D+'a1.png',foot='TU AVAIS TROUVÉ ?')
mk(q2,[('Combien de ',CREAM),('triangles',GOLD),(' dans un carré et ses 2 diagonales\u00a0?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse\u00a0: ',CREAM),('8\u00a0!',GOLD),(' (4 petits + 4 grands)',CREAM)],'LA RÉPONSE',D+'a2.png',foot='TU AVAIS TROUVÉ ?')
