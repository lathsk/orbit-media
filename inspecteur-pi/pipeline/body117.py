DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C')
def arcpts(cx,cy,r,a0,a1,n=40):
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
UA=(-5,0); UB=(5,0); UC=(-1.4,4.8)
def PX(p,cx,cy,u): return (cx+u*(p[0]+0.2), cy-u*(p[1]-3.2))
def mp(pts,cx,cy,u): return [PX(p,cx,cy,u) for p in pts]
a_c=math.degrees(math.atan2(4.8,-1.4))
# croissants : arc extérieur petit demi-cercle + arc du grand cercle
LAC=arcpts(-3.2,2.4,3,233.13,53.13)+arcpts(0,0,5,a_c,180)
LBC=arcpts(1.8,2.4,4,-36.87,143.13)+arcpts(0,0,5,a_c,0)
BIG=arcpts(0,0,5,0,180,60)
SAC=arcpts(-3.2,2.4,3,233.13,53.13)
SBC=arcpts(1.8,2.4,4,-36.87,143.13)
def fig(dd,cx,cy,u=23,tri=True,trifill=CARD,lunes=(),bigfill=None,big=False,smalls=False,smallfill=None,wl=2,alpha=1.0,dash=False):
    if bigfill is not None: fillp(dd,mp(BIG,cx,cy,u),bigfill)
    if smallfill:
        fillp(dd,mp(SAC,cx,cy,u),smallfill[0]); fillp(dd,mp(SBC,cx,cy,u),smallfill[1])
    for k,col in lunes:
        fillp(dd,mp(LAC if k==0 else LBC,cx,cy,u),col)
    if tri: fillp(dd,mp([UA,UB,UC],cx,cy,u),trifill)
    if big:
        pts=mp(BIG,cx,cy,u)
        for i in range(len(pts)-1): line(dd,pts[i],pts[i+1],CREAM,wl)
        line(dd,mp([UA],cx,cy,u)[0],mp([UB],cx,cy,u)[0],CREAM,wl)
    if smalls:
        for S_ in (SAC,SBC):
            pts=mp(S_,cx,cy,u)
            for i in range(len(pts)-1): line(dd,pts[i],pts[i+1],CREAM,wl)
    if tri:
        P=mp([UA,UB,UC],cx,cy,u)
        for i in range(3): line(dd,P[i],P[(i+1)%3],GOLD,3)
def rmark(dd,cx,cy,u):
    c=PX(UC,cx,cy,u); ux=(UB[0]-UC[0],UB[1]-UC[1]); 
    # carré d'angle droit à C (côtés vers A et vers B)
    a=(UA[0]-UC[0],UA[1]-UC[1]); b=(UB[0]-UC[0],UB[1]-UC[1])
    la=math.hypot(*a); lb=math.hypot(*b); k=0.55
    pa=(UC[0]+a[0]/la*k,UC[1]+a[1]/la*k); pb=(UC[0]+b[0]/lb*k,UC[1]+b[1]/lb*k); pm=(pa[0]+pb[0]-UC[0],pa[1]+pb[1]-UC[1])
    P=mp([UC,pa,pm,pb],cx,cy,u)
    line(dd,P[1],P[2],CREAM,2); line(dd,P[2],P[3],CREAM,2)
def sidelabels(dd,cx,cy,u,lt6=0,lt8=0,lt10=0):
    if lt6: 
        p=PX((-2.2,2.9),cx,cy,u); T(dd,'6',p[0]-4,p[1]-8,14,'press',13,CORAL,align='c',shadow=(2,2,BLACK))
    if lt8:
        p=PX((1.0,2.0),cx,cy,u); T(dd,'8',p[0]+2,p[1]-8,14,'press',13,CYAN,align='c',shadow=(2,2,BLACK))
    if lt10:
        p=PX((0,-0.55),cx,cy,u); T(dd,'10',p[0],p[1]-7,14,'press',12,CREAM,align='c',shadow=(2,2,BLACK))
HEADS_={'s1':[('Un triangle ',CREAM),('rectangle',GOLD)],
 's2':[('Trois ',CREAM),('demi-cercles',CYAN)],
 's3':[('Deux ',CREAM),('croissants',CORAL)],
 'q':[('Quelle ',CREAM),('aire',GOLD),(NB+'?',CREAM)],
 'r0':[('24 cm²',GOLD),(NB+'!',CREAM)],
 'r1':[('Deux petits ',CORAL),('= un grand',GOLD)],
 'r2':[('Théorème de ',CREAM),('Pythagore',GOLD)],
 'r3':[('On enlève ',CREAM),('le grand',CYAN)],
 'r4':[('Il reste le ',CREAM),('triangle',GOLD)],
 'r5':[('6 × 8 ÷ 2 ',CREAM),('= 24',GOLD)],
 'r6':[('Sans ',CREAM),('pi',CORAL),(NB+'!',CREAM)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
CY=236
def semi(dd,cx,cy,r,col,fill=None,w=3):
    pts=[(cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a))) for a in [180*i/30 for i in range(31)]]
    if fill: fillp(dd,pts,fill)
    for i in range(30): line(dd,pts[i],pts[i+1],col,w)
    line(dd,(cx-r,cy),(cx+r,cy),col,w)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            fig(dd,cx,CY,22,trifill=CARD)
            if lt>0.4: rmark(dd,cx,CY,22)
            if lt>1.0: sidelabels(dd,cx,CY,22,lt6=1)
            if lt>1.6: sidelabels(dd,cx,CY,22,lt6=1,lt8=1)
            tagc(dd,cx,364,'TRIANGLE RECTANGLE : 6 SUR 8',GOLD)
        elif key=='s2':
            fig(dd,cx,CY,22,trifill=CARD,smalls=lt>1.9,big=lt>3.6)
            rmark(dd,cx,CY,22); sidelabels(dd,cx,CY,22,1,1)
            tagc(dd,cx,364,'UN DEMI-CERCLE SUR CHAQUE CÔTÉ',CYAN)
        elif key=='s3':
            fig(dd,cx,CY,22,trifill=CARD,lunes=[(0,CORAL)] if lt>0.7 else [],smalls=True,big=True)
            if lt>1.5: fig(dd,cx,CY,22,trifill=CARD,lunes=[(0,CORAL),(1,CYAN)],smalls=True,big=True)
            tagc(dd,cx,364,'DEUX CROISSANTS COLORÉS',CORAL)
        elif key=='q':
            fig(dd,cx,CY-6,22,trifill=CARD,lunes=[(0,CORAL),(1,CYAN)],smalls=True,big=True)
            if lt>0.1: stamp(dd,cx,318,'AIRE = ? CM²',GOLD,13)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-70,130,140,84,'24',GOLD,48)
            if lt>0.8: stamp(dd,cx,254,'CENTIMÈTRES CARRÉS',CYAN,10)
            tagc(dd,cx,364,'RÉPONSE : 24 CM²',GOLD)
        elif key=='r1':
            y0=268
            semi(dd,52,y0,18,CORAL,DCO,3)
            if lt>0.5: T(dd,'+',94,y0-30,20,'press',18,CREAM,align='c')
            if lt>0.6: semi(dd,142,y0,24,CYAN,DCY,3)
            if lt>1.4: T(dd,'=',198,y0-30,20,'press',18,CREAM,align='c')
            if lt>1.8: semi(dd,252,y0,30,GOLD,DGD,3)
            tagc(dd,cx,364,'DEUX PETITS = UN GRAND',GOLD)
        elif key=='r2':
            tile(dd,cx-88,128,176,50,'PYTHAGORE',GOLD,18)
            if lt>0.5: T(dd,'3² + 4² = 5²',cx,208,24,'press',20,CREAM,align='c',shadow=(3,3,BLACK))
            if lt>1.6: T(dd,'9 + 16 = 25',cx,258,24,'press',20,CORAL,align='c',shadow=(3,3,BLACK))
            if lt>2.2: check(dd,cx,320,12,5,GRN)
            tagc(dd,cx,364,'3² + 4² = 5²',GOLD)
        elif key=='r3':
            fig(dd,cx,CY,22,trifill=DGD,lunes=[(0,CORAL),(1,CYAN)],smalls=True,big=True,bigfill=DCY if lt>0.9 else None)
            if lt>0.9: stamp(dd,cx,330,'ON ENLÈVE LE GRAND',CYAN,10)
            tagc(dd,cx,364,'PETITS + TRIANGLE - GRAND',CORAL)
        elif key=='r4':
            fig(dd,cx,CY,22,trifill=GOLD,lunes=[],smalls=True,big=True)
            tagc(dd,cx,364,'IL NE RESTE QUE LE TRIANGLE',GOLD)
        elif key=='r5':
            tile(dd,cx-120,134,240,56,'6 × 8 ÷ 2',CREAM,26)
            if lt>0.9: tile(dd,cx-90,222,180,70,'= 24',GOLD,40)
            tagc(dd,cx,364,'CROISSANTS = TRIANGLE = 24',GOLD)
        elif key=='r6':
            tile(dd,cx-95,140,190,70,'PAS DE PI',CORAL,26)
            if lt>0.8: stamp(dd,cx,262,'AIRE EXACTE : 24',GOLD,12)
            if lt>1.2: check(dd,cx,320,12,5,GRN)
            tagc(dd,cx,364,'DES COURBES, SANS PI',CORAL)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#117'
    def fn(lay,dd):
        T(dd,'CALCULE L’AIRE',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DE CES CROISSANTS',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        fig(dd,SW/2,206,22,trifill=CARD,lunes=[(0,CORAL),(1,CYAN)],smalls=True,big=True)
        qm(dd,SW/2,262,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="UNE AIRE SIMPLE, VRAIMENT ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
