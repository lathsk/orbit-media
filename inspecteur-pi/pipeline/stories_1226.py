from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-26/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); f_=F('silk4',11); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def nb(dd,cx,y,txt,col=GOLD,w=64,h=64,size=32):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+(h-size-4)/2+2,size+4,'press',size,col,align='c')

def ln(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def q1(lay,dd):
    nb(dd,SW/2,118,'20 % DE 50',CYAN,w=250,h=46,size=18)
    T(dd,'+',SW/2,172,34,'press',28,CREAM,align='c')
    nb(dd,SW/2,206,'50 % DE 20',CORAL,w=250,h=46,size=18)
    T(dd,'=',SW/2,260,34,'press',28,CREAM,align='c')
    nb(dd,SW/2,298,'?',GOLD,w=64,h=40,size=24)
def a1(lay,dd):
    nb(dd,SW/2,118,'20 % DE 50 = 10',CYAN,w=270,h=46,size=15)
    T(dd,'+',SW/2,172,34,'press',28,CREAM,align='c')
    nb(dd,SW/2,206,'50 % DE 20 = 10',CORAL,w=270,h=46,size=15)
    T(dd,'=',SW/2,260,34,'press',28,CREAM,align='c')
    nb(dd,SW/2,294,'20',GOLD,w=110,h=48,size=26)
def nb2(dd,cx,y,txt,col,w,h):
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+h/2-8,16,'silk7',13,col,align='c',sp=1)
def train(dd,x,y,col,flip=False):
    box(dd,x,y,92,40,fill=col,border=DARK,bw=3,shadow=(3,3,BLACK))
    for i in range(3): box(dd,x+10+i*26,y+8,16,13,fill=CARD)
    disc(dd,x+20,y+44,6,CREAM,DARK,2); disc(dd,x+72,y+44,6,CREAM,DARK,2)
def q2(lay,dd):
    box(dd,20,250,272,6,fill=CREAM)
    T(dd,'PARIS',34,262,14,'press',11,CYAN); T(dd,'LYON',292,262,14,'press',11,CORAL,align='r')
    train(dd,26,200,CYAN); train(dd,194,200,CORAL)
    box(dd,122,218,30,5,fill=CYAN); dd.polygon([(152*S,211*S),(152*S,230*S),(162*S,220.5*S)],fill=CYAN); box(dd,160,218,30,5,fill=CORAL) if False else None; box(dd,162,218,30,5,fill=CORAL); dd.polygon([(162*S,211*S),(162*S,230*S),(152*S,220.5*S)],fill=CORAL) if False else None
    nb2(dd,SW/2,296,'AU CROISEMENT, LEQUEL EST',GOLD,290,26)
    nb2(dd,SW/2,326,'LE PLUS PRÈS DE PARIS ?',GOLD,290,26)
def a2(lay,dd):
    box(dd,20,250,272,6,fill=CREAM)
    T(dd,'PARIS',34,262,14,'press',11,CYAN); T(dd,'LYON',292,262,14,'press',11,CORAL,align='r')
    train(dd,92,196,CYAN); train(dd,124,214,CORAL)
    disc(dd,SW/2+2,254,5,GRN)
    nb2(dd,SW/2,296,'AUCUN : MÊME ENDROIT !',GOLD,290,34)
mk(q1,[('20 % de 50',CYAN),(' plus ',CREAM),('50 % de 20',CORAL),(' : ',CREAM),('combien ?',GOLD)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('20 !',GOLD)],'LA RÉPONSE',D+'a1.png',foot='LES DEUX FONT PILE 10')
mk(q2,[('Deux trains',GOLD),(' roulent l’un vers l’autre : ',CREAM),('Paris',CYAN),(' et ',CREAM),('Lyon.',CORAL)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('aucun !',GOLD)],'LA RÉPONSE',D+'a2.png',foot='ILS SE CROISENT AU MÊME POINT')
