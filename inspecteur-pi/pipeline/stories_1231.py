from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C'); GRN=rgb('#8FE3A0')
D='../stories/2026-12-31/'; os.makedirs(D,exist_ok=True)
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
# --- énigme 1 : demi-douzaine de douzaines
def q1(lay,dd):
    tl(dd,SW/2-120,138,240,54,'1/2 DOUZAINE',CYAN,18)
    T(dd,'DE DOUZAINES',SW/2,206,16,'silk7',13,CREAM,align='c',sp=1)
    T(dd,'UNE DOUZAINE = 12',SW/2,248,16,'silk7',13,CREAM,align='c',sp=1)
    nb2(dd,SW/2,306,'COMBIEN EN TOUT ?',GOLD,296,32)
def a1(lay,dd):
    w=40;g=6;x0=SW/2-(6*w+5*g)/2
    for i in range(6): tl(dd,x0+i*(w+g),140,w,56,'12',GOLD if i%2==0 else CYAN,14)
    T(dd,'6 DOUZAINES',SW/2,212,16,'silk7',12,CREAM,align='c',sp=1)
    nb2(dd,SW/2,250,'6 x 12 = 72',GOLD,260,34)
    T(dd,'PAS 6 : UNE DEMI-DOUZAINE',SW/2,306,16,'silk7',11,CORAL,align='c',sp=1)
    T(dd,'DE DOUZAINES, C’EST 72',SW/2,328,16,'silk7',11,CORAL,align='c',sp=1)
# --- énigme 2 : A Z E R T ?
KEYS=['A','Z','E','R','T']
def keys(dd,last):
    w=40;g=6;n=6;x0=SW/2-(n*w+(n-1)*g)/2
    for i in range(6):
        x=x0+i*(w+g)
        if i<5: tl(dd,x,150,w,52,KEYS[i],CYAN,18)
        elif last is None: tl(dd,x,150,w,52,'?',CORAL,22)
        else: tl(dd,x,150,w,52,last,GOLD,18,fill=DGD)
def q2(lay,dd):
    keys(dd,None)
    T(dd,'A, Z, E, R, T, ?',SW/2,230,16,'silk7',13,CREAM,align='c',sp=1)
    T(dd,'QUELLE EST LA LETTRE SUIVANTE ?',SW/2,258,16,'silk7',11,CREAM,align='c',sp=1)
    nb2(dd,SW/2,300,'LETTRE SUIVANTE ?',GOLD,296,32)
def a2(lay,dd):
    keys(dd,'Y')
    T(dd,'LA 1RE LIGNE DU CLAVIER',SW/2,230,16,'silk7',12,CYAN,align='c',sp=1)
    T(dd,'AZERTY : A Z E R T Y',SW/2,256,16,'silk7',12,CYAN,align='c',sp=1)
    nb2(dd,SW/2,296,'C’EST LE Y',GOLD,260,32)
mk(q1,[('Demi-douzaine ',CREAM),('de douzaines',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('72',GOLD)],'LA RÉPONSE',D+'a1.png',foot='6 FOIS 12 FONT 72')
mk(q2,[('Quelle ',CREAM),('lettre',GOLD),(' ensuite ?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('Y',GOLD)],'LA RÉPONSE',D+'a2.png',foot='REGARDE TON CLAVIER')
