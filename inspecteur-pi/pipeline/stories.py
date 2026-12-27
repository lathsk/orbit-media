from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C')
D='../stories/2026-12-28/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); f_=F('silk4',11); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def nb(dd,cx,y,txt,col=GOLD,w=64,h=64,size=32):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+(h-size-4)/2+2,size+4,'press',size,col,align='c')
def q1(lay,dd):
    box(dd,34,176,60,34,fill=DCY,border=CYAN,bw=3); lbl(dd,64,152,'AVANT',CYAN,9)
    T(dd,'x2',124,180,22,'press',14,GOLD,align='c')
    box(dd,154,150,130,72,fill=DGD,border=GOLD,bw=3); lbl(dd,219,232,'APRÈS : 2 FOIS PLUS',GOLD,8)
    nb(dd,SW/2,262,'AIRE x ?',CORAL,w=220,h=44,size=18)
    insp(dd,SW/2,GY,0.3,k=2.1)
def a1(lay,dd):
    nb(dd,SW/2,124,'AIRE x 4',GOLD,w=240,h=54,size=22)
    x0,y0,w,h=SW/2-70,196,70,40
    for i in range(2):
        for j in range(2):
            box(dd,x0+j*w+1,y0+i*h+1,w-2,h-2,fill=(DCY if (i+j)%2==0 else DGD),border=(CYAN if (i+j)%2==0 else GOLD),bw=3); T(dd,'1',x0+j*w+w/2,y0+i*h+h/2-9,18,'press',16,CREAM,align='c')
    lbl(dd,SW/2,296,'2 x 2 = 4 PETITS RECTANGLES',CREAM,9)
    lbl(dd,SW/2,322,'PAS x 2 : x 4 !',CORAL,11)
def q2(lay,dd):
    nb(dd,78,144,'MOI : 6 ANS',GOLD,w=140,h=50,size=10); nb(dd,234,144,'SŒUR : 3 ANS',CYAN,w=148,h=50,size=10)
    lbl(dd,SW/2,210,'ELLE A LA MOITIÉ DE MON ÂGE',CREAM,9)
    nb(dd,SW/2,236,'MOI : 70 ANS. ELLE ?',GOLD,w=290,h=40,size=13)
    insp(dd,SW/2,GY,0.3,k=2.1)
def a2(lay,dd):
    nb(dd,SW/2,124,'67 ANS',GOLD,w=240,h=54,size=22)
    lbl(dd,SW/2,200,'3 ANS D’ÉCART, POUR TOUJOURS',CREAM,9)
    nb(dd,92,232,'MOI 70',GOLD,w=120,h=48,size=14); nb(dd,226,232,'ELLE 67',CYAN,w=130,h=48,size=14)
    nb(dd,SW/2,296,'70 - 3 = 67',CORAL,w=230,h=44,size=18)
mk(q1,[('On ',CREAM),('double',GOLD),(' longueur et largeur d’un rectangle. L’',CREAM),('aire',CORAL),(' est multipliée par ?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('x 4 !',GOLD)],'LA RÉPONSE',D+'a1.png',foot='2 x 2 = 4 PETITS RECTANGLES')
mk(q2,[('À ',CREAM),('6 ans,',GOLD),(' ma sœur avait ',CREAM),('3 ans.',CYAN),(' J’ai ',CREAM),('70 ans :',GOLD),(' et elle ?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('67 ans !',GOLD)],'LA RÉPONSE',D+'a2.png',foot='3 ANS D’ÉCART TOUJOURS')
