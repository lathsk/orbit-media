from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C'); GRN=rgb('#8FE3A0')
D='../stories/2026-12-29/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); f_=F('silk4',11); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def ln(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def nb2(dd,cx,y,txt,col,w,h):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+h/2-8,16,'silk7',13,col,align='c',sp=1)
def tl(dd,x,y,w,h,txt,col,fs,fill=CARD):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,col,align='c')
# --- énigme 1 : suite 3, 6, 11, 18, 27, ?
SEQ=[3,6,11,18,27]
def seq(dd,last,diffs=False):
    w=44; g=6; n=6; x0=SW/2-(n*w+(n-1)*g)/2
    for i in range(6):
        x=x0+i*(w+g)
        if i<5: tl(dd,x,160,w,50,str(SEQ[i]),CYAN,15)
        elif last is None: tl(dd,x,160,w,50,'?',CORAL,20)
        else: tl(dd,x,160,w,50,str(last),GOLD,15,fill=DGD)
    if diffs:
        for i in range(5):
            xa=x0+i*(w+g)+w/2; xb=xa+(w+g)
            d=[3,5,7,9,11][i]
            T(dd,'+%d'%d,(xa+xb)/2,226,16,'press',10,(GOLD if i==4 else CORAL),align='c')
def q1(lay,dd):
    seq(dd,None)
    nb2(dd,SW/2,270,'NOMBRE SUIVANT ?',GOLD,296,32)
def a1(lay,dd):
    seq(dd,38,True)
    nb2(dd,SW/2,270,'ON AJOUTE 3, 5, 7, 9, 11',GOLD,296,32)
    T(dd,'DE 2 EN 2 À CHAQUE FOIS',SW/2,324,16,'silk7',11,CREAM,align='c',sp=1)
# --- énigme 2 : 3 chats, 3 souris, 3 minutes ; 100 souris en 100 minutes
def cat(dd,cx,y,col=GOLD):
    box(dd,cx-14,y,28,22,fill=col,border=DARK,bw=2)
    poly(dd,[(cx-14,y),(cx-14,y-9),(cx-6,y)],col,DARK); poly(dd,[(cx+14,y),(cx+14,y-9),(cx+6,y)],col,DARK)
    box(dd,cx-8,y+7,4,4,fill=DARK); box(dd,cx+4,y+7,4,4,fill=DARK)
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)
def mouse(dd,cx,y):
    disc(dd,cx,y,7,rgb('#B9B9C8'),DARK,2); disc(dd,cx-5,y-6,3,rgb('#B9B9C8'),DARK,1); disc(dd,cx+5,y-6,3,rgb('#B9B9C8'),DARK,1)
def row3(dd,y):
    for i in range(3): cat(dd,SW/2-80+i*80,y); mouse(dd,SW/2-80+i*80+34,y+14)
def q2(lay,dd):
    row3(dd,150)
    T(dd,'3 CHATS : 3 SOURIS EN 3 MIN',SW/2,206,16,'silk7',12,CREAM,align='c',sp=1)
    nb2(dd,SW/2,248,'100 SOURIS EN 100 MIN :',GOLD,296,30)
    nb2(dd,SW/2,290,'COMBIEN DE CHATS ?',CORAL,260,30)
def a2(lay,dd):
    row3(dd,138)
    T(dd,'1 CHAT : 1 SOURIS EN 3 MIN',SW/2,194,16,'silk7',12,CYAN,align='c',sp=1)
    T(dd,'EN 100 MIN : 33 SOURIS',SW/2,222,16,'silk7',12,CYAN,align='c',sp=1)
    tl(dd,SW/2-90,254,180,56,'3 CHATS',GOLD,24,fill=DGD)
    T(dd,'À 3 CHATS : 100 SOURIS',SW/2,326,16,'silk7',11,CREAM,align='c',sp=1)
mk(q1,[('Suite : ',CREAM),('3, 6, 11, 18, 27',GOLD)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('38',GOLD)],'LA RÉPONSE',D+'a1.png',foot='LES ÉCARTS AUGMENTENT DE 2')
mk(q2,[('Des ',CREAM),('chats',GOLD),(' et des ',CREAM),('souris',CYAN),(' : ',CREAM),('combien ?',CORAL)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('3 chats',GOLD)],'LA RÉPONSE',D+'a2.png',foot='LE NOMBRE DE CHATS NE CHANGE PAS')
