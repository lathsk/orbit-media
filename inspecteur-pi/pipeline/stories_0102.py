from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C'); GRN=rgb('#8FE3A0'); DIM=rgb('#2A3358')
D='../stories/2027-01-02/'; os.makedirs(D,exist_ok=True)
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

SEQ=['1','2','4','7','11','?']
def seqrow(dd,y,show_ans=False):
    w=40;g=6;x0=SW/2-(6*w+5*g)/2
    for i,v in enumerate(SEQ):
        x=x0+i*(w+g)
        if i==5:
            tl(dd,x,y,w,w,'16' if show_ans else '?',GOLD if show_ans else CORAL,16 if show_ans else 20,fill=(DGD if show_ans else CARD))
        else: tl(dd,x,y,w,w,v,CYAN,16 if len(v)==1 else 14)
    return x0,w,g
def q1(lay,dd):
    seqrow(dd,170)
    T(dd,'QUEL EST LE NOMBRE SUIVANT ?',SW/2,250,16,'silk7',12,CREAM,align='c',sp=1)
    nb2(dd,SW/2,326,'1, 2, 4, 7, 11, ?',GOLD,296,32)
def a1(lay,dd):
    x0,w,g=seqrow(dd,160,True)
    for i,p in enumerate(['+1','+2','+3','+4','+5']):
        cx=x0+i*(w+g)+w+g/2
        T(dd,p,cx,214,14,'press',11,CORAL,align='c')
    T(dd,'ON AJOUTE 1, 2, 3, 4, 5',SW/2,262,16,'silk7',12,CYAN,align='c',sp=1)
    nb2(dd,SW/2,322,'RÉPONSE : 16',GOLD,260,34)
def q2(lay,dd):
    for i,l in enumerate(['UN NOMBRE AVEC','EXACTEMENT 3 DIVISEURS.','LE PLUS PETIT ?']):
        T(dd,l,SW/2,140+i*30,16,'silk7',13,CREAM,align='c',sp=1)
    T(dd,'?',SW/2,236,60,'press',44,CORAL,align='c',shadow=(4,4,BLACK))
    nb2(dd,SW/2,326,'QUEL EST-IL ?',GOLD,260,32)
def a2(lay,dd):
    tl(dd,SW/2-40,130,80,80,'4',GOLD,40,fill=DGD)
    for i,v in enumerate(['1','2','4']):
        tl(dd,SW/2-78+i*56,232,50,40,v,CYAN,18)
    T(dd,'SES 3 DIVISEURS',SW/2,284,16,'silk7',12,CYAN,align='c',sp=1)
    nb2(dd,SW/2,322,'RÉPONSE : 4',GOLD,240,34)
mk(q1,[('Quel est le nombre ',CREAM),('suivant',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('16',GOLD)],'LA RÉPONSE',D+'a1.png',foot='+1, +2, +3, +4, +5')
mk(q2,[('Trois ',CREAM),('diviseurs',GOLD),(' seulement',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('4',GOLD)],'LA RÉPONSE',D+'a2.png',foot='1, 2 ET 4 : PAS UN DE PLUS')
