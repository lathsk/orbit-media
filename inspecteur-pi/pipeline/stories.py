from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-24/'; os.makedirs(D,exist_ok=True)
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
    nb(dd,84,150,'PAPA 33',GOLD,w=140,h=56,size=15); nb(dd,228,150,'FILS 3',CYAN,w=140,h=56,size=15)
    lbl(dd,SW/2,226,'DANS COMBIEN D’ANNÉES ?',CREAM,11)
    nb(dd,SW/2,254,'3 FOIS SON ÂGE',CORAL,w=250,h=44,size=16)
    insp(dd,SW/2,GY,0.3,k=2.3)
def a1(lay,dd):
    nb(dd,SW/2,128,'DANS 12 ANS',GOLD,w=260,h=56,size=20)
    nb(dd,92,204,'PAPA 45',GOLD,w=130,h=50,size=16); nb(dd,226,204,'FILS 15',CYAN,w=130,h=50,size=16)
    nb(dd,SW/2,270,'45 = 3 x 15',CORAL,w=230,h=44,size=18)
    lbl(dd,SW/2,326,'L’ÉCART DE 30 ANS NE BOUGE PAS',CREAM,9)
def q2(lay,dd):
    nb(dd,84,144,'10 BÊTES',GOLD,w=136,h=50,size=13); nb(dd,228,144,'68 PATTES',CORAL,w=136,h=50,size=13)
    lbl(dd,84,210,'ARAIGNÉE = 8',CYAN,9); lbl(dd,228,210,'CAFARD = 6',CREAM,9)
    nb(dd,SW/2,248,'COMBIEN D’ARAIGNÉES ?',GOLD,w=290,h=40,size=13)
    insp(dd,SW/2,GY,0.3,k=2.1)
def a2(lay,dd):
    nb(dd,SW/2,124,'4 ARAIGNÉES',GOLD,w=270,h=52,size=20)
    lbl(dd,SW/2,188,'10 CAFARDS = 60 PATTES',CREAM,10)
    lbl(dd,SW/2,214,'IL EN MANQUE 8',CORAL,11)
    lbl(dd,SW/2,240,'CHAQUE ARAIGNÉE AJOUTE 2',CYAN,10)
    nb(dd,SW/2,276,'8 : 2 = 4',CYAN,w=200,h=44,size=20)
mk(q1,[('Papa ',CREAM),('33 ans,',GOLD),(' fils ',CREAM),('3 ans.',CYAN),(' Dans combien d’années aura-t-il ',CREAM),('3 fois',CORAL),(' son âge ?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('12 ans !',GOLD)],'LA RÉPONSE',D+'a1.png',foot='PAPA 45 ANS, FILS 15 ANS')
mk(q2,[('10 bêtes,',GOLD),(' ',CREAM),('68 pattes.',CORAL),(' Combien d’',CREAM),('araignées ?',GOLD)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('4 araignées !',GOLD)],'LA RÉPONSE',D+'a2.png',foot='4 x 8 + 6 x 6 = 68')
