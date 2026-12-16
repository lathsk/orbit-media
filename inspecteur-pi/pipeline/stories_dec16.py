from render_e2x import *
import os, math
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-17/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); f_=F('silk4',11); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def nb(dd,cx,y,txt,col=GOLD,w=64,h=64,size=32):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+(h-size-4)/2+2,size+4,'press',size,col,align='c')

def log(dd,x,y,w,h):
    box(dd,x,y,w,h,fill=rgb('#8A5A34'),border=DARK,bw=3,shadow=(3,3,BLACK))
    for k in range(3): box(dd,x+8,y+9+k*(h-18)/2,w-16,3,fill=rgb('#6B4428'))
def q1(lay,dd):
    log(dd,30,150,252,56)
    box(dd,196,112,56,26,fill=rgb('#8A93C0'),border=DARK,bw=3)
    for i in range(7): dd.polygon([((198+i*8)*S,138*S),((206+i*8)*S,138*S),((202+i*8)*S,146*S)],fill=rgb('#C9CFE4'))
    box(dd,252,108,18,22,fill=CORAL,border=DARK,bw=2)
    for yy in range(148,212,9): box(dd,223,yy,3,5,fill=CREAM)
    nb(dd,SW/2,240,'1 COUPE = 1 MIN',GOLD,w=280,h=46,size=15)
    lbl(dd,SW/2,306,'UNE BÛCHE, 10 MORCEAUX',CREAM,10)
def a1(lay,dd):
    for i in range(10):
        x=18+i*28.2; log(dd,x,132,22,56)
    for i in range(1,10):
        x=18+i*28.2-3; T(dd,str(i),x,198,14,'press',10,CYAN,align='c')
    nb(dd,SW/2,236,'9 MINUTES',GOLD,w=250,h=58,size=24)
    lbl(dd,SW/2,312,'9 COUPES FONT 10 MORCEAUX',CORAL,10)
VALS=[100,95,85,70,50]
def chips(dd,y,vals,col=CREAM):
    n=len(vals); w=48
    for i,v in enumerate(vals):
        x=SW/2+(i-(n-1)/2)*54
        nb(dd,x,y,str(v),GOLD if v=='?' else col,w=w,h=44,size=12)
def q2(lay,dd):
    chips(dd,160,VALS[:3]); chips(dd,218,[70,50,'?'])
    lbl(dd,SW/2,296,'TROUVE LE NOMBRE SUIVANT',CREAM,10)
def a2(lay,dd):
    chips(dd,120,VALS[:3],CYAN); chips(dd,174,[70,50,25],CYAN)
    nb(dd,SW/2,246,'-5  -10  -15  -20  -25',CORAL,w=290,h=40,size=10)
    nb(dd,SW/2,306,'25',GOLD,w=110,h=44,size=26)
mk(q1,[('Une coupe par minute : combien de ',CREAM),('temps',GOLD),(' pour 10 ',CREAM),('morceaux',CORAL),(' ?',CREAM)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('9 minutes',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a1.png',foot='LA DERNIÈRE COUPE EN DONNE DEUX')
mk(q2,[('100, 95, 85, 70, 50 : et ',CREAM),('après',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('25',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a2.png',foot='ON ENLÈVE 5 DE PLUS À CHAQUE FOIS')
