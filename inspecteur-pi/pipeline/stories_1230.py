from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C'); GRN=rgb('#8FE3A0')
D='../stories/2026-12-30/'; os.makedirs(D,exist_ok=True)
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
# --- énigme 1 : nombre à deux chiffres
def two(dd,a,b,col=GOLD,y=150,fs=40):
    tl(dd,SW/2-72,y,64,70,str(a),col,fs); tl(dd,SW/2+8,y,64,70,str(b),col,fs)
def q1(lay,dd):
    two(dd,'?','?',CORAL)
    T(dd,'SOMME DES CHIFFRES : 9',SW/2,238,16,'silk7',12,CREAM,align='c',sp=1)
    T(dd,'À L’ENVERS : + 27',SW/2,262,16,'silk7',12,CREAM,align='c',sp=1)
    nb2(dd,SW/2,296,'QUEL EST CE NOMBRE ?',GOLD,296,32)
def a1(lay,dd):
    two(dd,3,6,GOLD,138)
    T(dd,'36 : 3 + 6 = 9',SW/2,224,16,'silk7',12,CYAN,align='c',sp=1)
    T(dd,'À L’ENVERS : 63',SW/2,248,16,'silk7',12,CYAN,align='c',sp=1)
    nb2(dd,SW/2,282,'63 - 36 = 27',GOLD,260,32)
    T(dd,'LES 2 CONDITIONS SONT OK',SW/2,328,16,'silk7',11,CREAM,align='c',sp=1)
# --- énigme 2 : 1, 2, 4, 8, 16, ?
SEQ=[1,2,4,8,16]
def seq(dd,last):
    w=44; g=6; n=6; x0=SW/2-(n*w+(n-1)*g)/2
    for i in range(6):
        x=x0+i*(w+g)
        if i<5: tl(dd,x,150,w,50,str(SEQ[i]),CYAN,15)
        elif last is None: tl(dd,x,150,w,50,'?',CORAL,20)
        else: tl(dd,x,150,w,50,str(last),GOLD,15,fill=DGD)
    for i,n in enumerate(range(1,7)):
        T(dd,str(n),x0+i*(w+g)+w/2,226,16,'silk7',11,GREY,align='c',sp=1)
    T(dd,'POINTS SUR LE CERCLE :',SW/2,206,16,'silk7',10,GREY,align='c',sp=1)
def q2(lay,dd):
    seq(dd,None)
    T(dd,'RÉGIONS D’UN CERCLE',SW/2,262,16,'silk7',12,CREAM,align='c',sp=1)
    T(dd,'AVEC N POINTS TOUS RELIÉS',SW/2,284,16,'silk7',12,CREAM,align='c',sp=1)
    nb2(dd,SW/2,312,'NOMBRE SUIVANT ?',GOLD,296,32)
def a2(lay,dd):
    seq(dd,31)
    T(dd,'PAS 32 : LA SUITE SE CASSE',SW/2,262,16,'silk7',12,CORAL,align='c',sp=1)
    nb2(dd,SW/2,290,'1 + 15 + 15 = 31',GOLD,296,32)
    T(dd,'1 + CORDES + INTERSECTIONS',SW/2,334,16,'silk7',10,CREAM,align='c',sp=1)
mk(q1,[('Nombre à ',CREAM),('2 chiffres',GOLD),(' : ',CREAM),('lequel ?',CORAL)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('36',GOLD)],'LA RÉPONSE',D+'a1.png',foot='63 MOINS 36 FONT 27')
mk(q2,[('Suite : ',CREAM),('1, 2, 4, 8, 16',GOLD),(NB if False else ' ?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('31',GOLD)],'LA RÉPONSE',D+'a2.png',foot='LE PIÈGE DES 32')
