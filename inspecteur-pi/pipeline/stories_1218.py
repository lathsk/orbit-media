exec(open('stories_1216.py').read().split('def hexa')[0].replace('2026-12-16','2026-12-18'))
def tri_(dd,a,b,c,fill):
    dd.polygon([(x*S,y*S) for x,y in (a,b,c)],fill=fill)
def ln(dd,a,b,col,w=6): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=w*S)
def matchstick(dd,a,b):
    ln(dd,a,b,rgb('#E8C98A'),7); disc(dd,b[0],b[1],7,CORAL,DARK,2)
def q1(lay,dd):
    for i in range(6):
        x=56+i*40; matchstick(dd,(x,260),(x,132))
    lbl(dd,SW/2,286,'6 ALLUMETTES',GOLD,12)
    T(dd,'?',SW/2,314,48,'press',36,CORAL,align='c',shadow=(3,3,BLACK))
def a1(lay,dd):
    A=(64,268); B_=(250,268); C=(190,312); D=(158,126)
    tri_(dd,A,D,C,rgb('#27315C')); tri_(dd,C,D,B_,rgb('#1F2849'))
    for i in range(0,10):
        f0=i/10; f1=f0+0.06
        ln(dd,(A[0]+(B_[0]-A[0])*f0,268),(A[0]+(B_[0]-A[0])*f1,268),rgb('#B58A4A'),6)
    for p,q in ((A,C),(C,B_),(A,D),(C,D),(B_,D)): matchstick(dd,p,q)
    lbl(dd,SW/2,332,'UNE PYRAMIDE : 4 TRIANGLES',GOLD,10)
def q2(lay,dd):
    for i,n in enumerate((1,2,3,4,5,6)):
        r,c=divmod(i,3); nb(dd,76+c*80,140+r*72,str(n),[GOLD,CYAN,CORAL][c],w=58,h=56,size=28)
    lbl(dd,SW/2,304,'DIVISIBLE PAR TOUS LES SIX',CREAM,10)
def a2(lay,dd):
    nb(dd,SW/2,120,'60',GOLD,w=150,h=80,size=44)
    for i,(d,v) in enumerate(((1,60),(2,30),(3,20),(4,15),(5,12),(6,10))):
        r,c=divmod(i,2); T(dd,f'60÷{d}={v}',86+c*140,230+r*32,16,'press',12,CYAN if c==0 else CORAL,align='c')
mk(q1,[('6 allumettes : forme ',CREAM),('4 triangles égaux\u00a0!',GOLD)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : pense en ',CREAM),('3D\u00a0!',GOLD)],'LA RÉPONSE',D+'a1.png',foot='ON CONSTRUIT EN HAUTEUR')
mk(q2,[('Le plus petit nombre divisible par ',CREAM),('1, 2, 3, 4, 5 et 6\u00a0?',GOLD)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('60\u00a0!',GOLD)],'LA RÉPONSE',D+'a2.png',foot='PAS BESOIN DE 720')
