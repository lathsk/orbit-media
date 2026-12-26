from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C'); GRN=rgb('#8FE3A0')
D='../stories/2026-12-27/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); f_=F('silk4',11); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)
def ln(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def nb2(dd,cx,y,txt,col,w,h):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+h/2-8,16,'silk7',13,col,align='c',sp=1)
def coin(dd,cx,cy,lab,col=GOLD,r=21):
    disc(dd,cx,cy,r,col,DARK,3); disc(dd,cx,cy,r-6,None,DARK,2)
    T(dd,lab,cx,cy-9,16,'press',14,DARK,align='c')
def coins(dd,last):
    xs=[40+i*46 for i in range(6)]
    for i in range(5): coin(dd,xs[i]+2,190,'P')
    if last is None:
        disc(dd,xs[5]+2,190,21,CARD,CORAL,3); T(dd,'?',xs[5]+2,180,26,'press',20,CORAL,align='c')
    else: coin(dd,xs[5]+2,190,last,CYAN)
    T(dd,'5 PILES D’AFFILÉE',SW/2,236,16,'silk7',12,CREAM,align='c',sp=1)
def q1(lay,dd):
    coins(dd,None)
    nb2(dd,SW/2,276,'6e LANCER : PILE OU FACE ?',GOLD,290,30)
def a1(lay,dd):
    coins(dd,'?')
    nb2(dd,SW/2,270,'1 CHANCE SUR 2',GOLD,250,40)
    T(dd,'LA PIÈCE N’A PAS DE MÉMOIRE',SW/2,324,16,'silk7',11,CREAM,align='c',sp=1)
A=(156,138); Bp=(52,318); Cc=(260,318)
mAB=((A[0]+Bp[0])/2,(A[1]+Bp[1])/2); mAC=((A[0]+Cc[0])/2,(A[1]+Cc[1])/2); mBC=((Bp[0]+Cc[0])/2,(Bp[1]+Cc[1])/2)
def tri_base(dd,fills=False):
    if fills:
        poly(dd,[A,mAB,mAC],DCY); poly(dd,[mAB,Bp,mBC],DCO); poly(dd,[mAC,mBC,Cc],DGD); poly(dd,[mAB,mAC,mBC],rgb('#1F5A3A'))
    ln(dd,A,Bp,CREAM,3); ln(dd,Bp,Cc,CREAM,3); ln(dd,Cc,A,CREAM,3)
    ln(dd,mAB,mAC,GOLD,3); ln(dd,mAC,mBC,GOLD,3); ln(dd,mBC,mAB,GOLD,3)
def q2(lay,dd):
    tri_base(dd)
    nb2(dd,SW/2,324,'COMBIEN DE TRIANGLES ?',GOLD,290,0+28)
def a2(lay,dd):
    tri_base(dd,True)
    T(dd,'1',A[0],A[1]+52,16,'press',14,CYAN,align='c'); T(dd,'2',mAB[0]-6,mBC[1]-22,16,'press',14,CORAL,align='c')
    T(dd,'3',mAC[0]+6,mBC[1]-22,16,'press',14,GOLD,align='c'); T(dd,'4',SW/2,mAB[1]+26,16,'press',14,GRN,align='c')
    nb2(dd,SW/2,324,'4 PETITS + 1 GRAND = 5',GOLD,290,28)
mk(q1,[('Cinq ',CREAM),('piles',GOLD),(' d’affilée : ',CREAM),('et après ?',CORAL)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('50 %',GOLD)],'LA RÉPONSE',D+'a1.png',foot='CHAQUE LANCER EST INDÉPENDANT')
mk(q2,[('Compte les ',CREAM),('triangles',GOLD),(' : ',CREAM),('combien ?',CORAL)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('cinq !',GOLD)],'LA RÉPONSE',D+'a2.png',foot='N’OUBLIE PAS LE GRAND')
