from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C'); GRN=rgb('#8FE3A0'); DIM=rgb('#2A3358')
D='../stories/2027-01-01/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); f_=F('silk4',11); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def nb2(dd,cx,y,txt,col,w,h):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+h/2-8,16,'silk7',13,col,align='c',sp=1)
def tl(dd,x,y,w,h,txt,col,fs,fill=CARD,tc=None):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,tc or col,align='c')
MOIS=[('JAN',31),('FÉV',28),('MAR',31),('AVR',30),('MAI',31),('JUN',30),('JUI',31),('AOÛ',31),('SEP',30),('OCT',31),('NOV',30),('DÉC',31)]
def months(dd,hl):
    w=60;g=8;x0=SW/2-(4*w+3*g)/2
    for i,(m,n) in enumerate(MOIS):
        x=x0+(i%4)*(w+g); y=132+(i//4)*52
        if hl and n==31: tl(dd,x,y,w,44,m,GOLD,12,fill=DGD)
        elif hl: tl(dd,x,y,w,44,m,GREY,12,tc=GREY)
        else: tl(dd,x,y,w,44,m,CYAN,12)
def q1(lay,dd):
    months(dd,False)
    T(dd,'LES 12 MOIS DE L’ANNÉE',SW/2,300,16,'silk7',13,CREAM,align='c',sp=1)
    nb2(dd,SW/2,326,'COMBIEN DE MOIS ?',GOLD,296,32)
def a1(lay,dd):
    months(dd,True)
    T(dd,'JAN MAR MAI JUI AOÛ OCT DÉC',SW/2,296,16,'silk7',11,CYAN,align='c',sp=1)
    nb2(dd,SW/2,322,'7 MOIS (PAS 6)',GOLD,260,34)
def stampimg(dd,cx,y,w=84,h=100,col=CORAL):
    box(dd,cx-w/2,y,w,h,fill=CREAM,border=DARK,bw=3,shadow=(3,3,BLACK))
    for i in range(int(w//8)):
        box(dd,cx-w/2+4+i*8,y-3,4,4,fill=CARD); box(dd,cx-w/2+4+i*8,y+h-1,4,4,fill=CARD)
    box(dd,cx-w/2+10,y+10,w-20,h-20,fill=col,border=DARK,bw=2)
    disc(dd,cx,y+h*0.42,13,GOLD,DARK,2); box(dd,cx-14,y+h*0.42+14,28,10,fill=GOLD)
def q2(lay,dd):
    for i,l in enumerate(['JE VOYAGE AUTOUR','DU MONDE EN RESTANT','DANS MON COIN.']):
        T(dd,l,SW/2,140+i*30,16,'silk7',13,CREAM,align='c',sp=1)
    T(dd,'?',SW/2,236,60,'press',44,CORAL,align='c',shadow=(4,4,BLACK))
    nb2(dd,SW/2,326,'QUI SUIS-JE ?',GOLD,260,32)
def a2(lay,dd):
    box(dd,SW/2-100,150,200,124,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([((SW/2-100)*S,150*S),((SW/2)*S,222*S),((SW/2+100)*S,150*S)],fill=DARK,width=3*S)
    stampimg(dd,SW/2+56,134,50,60)
    nb2(dd,SW/2,290,'UN TIMBRE',GOLD,240,34)
    T(dd,'COLLÉ SUR L’ENVELOPPE',SW/2,334,16,'silk7',11,CYAN,align='c',sp=1)
mk(q1,[('Combien de mois ont ',CREAM),('31 jours',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('7',GOLD)],'LA RÉPONSE',D+'a1.png',foot='PAS 6, IL EN FAUT 7')
mk(q2,[('Qui ',CREAM),('suis-je',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('un timbre',GOLD)],'LA RÉPONSE',D+'a2.png',foot='BRAVO SI TU AS TROUVÉ')
