from render_e2x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-25/'; os.makedirs(D,exist_ok=True)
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
import math
def clock(dd,cx,cy,r,hh,mm,hcol=CREAM,mcol=GOLD):
    disc(dd,cx,cy,r,CARD,CREAM,3)
    for k in range(12):
        a=math.radians(k*30-90); ln(dd,(cx+(r-8)*math.cos(a),cy+(r-8)*math.sin(a)),(cx+(r-2)*math.cos(a),cy+(r-2)*math.sin(a)),CREAM,2)
    ah=math.radians((hh%12)*30+mm*0.5-90); am=math.radians(mm*6-90)
    ln(dd,(cx,cy),(cx+r*0.5*math.cos(ah),cy+r*0.5*math.sin(ah)),hcol,4)
    ln(dd,(cx,cy),(cx+r*0.78*math.cos(am),cy+r*0.78*math.sin(am)),mcol,3)
    disc(dd,cx,cy,3,CORAL)
def q1(lay,dd):
    clock(dd,SW/2,196,62,3,0)
    lbl(dd,SW/2,276,'ANGLE DROIT : 90 DEGRÉS',CYAN,10)
    nb(dd,62,304,'24',CREAM,w=70,h=44,size=18); nb(dd,SW/2,304,'44',GOLD,w=70,h=44,size=18); nb(dd,250,304,'48',CORAL,w=70,h=44,size=18)
    insp(dd,SW/2,GY,0.3,k=1.6) if False else None
def a1(lay,dd):
    clock(dd,SW/2,176,50,3,0)
    nb(dd,SW/2,240,'44 FOIS',GOLD,w=250,h=52,size=22)
    lbl(dd,SW/2,302,'EN 12 H : 11 TOURS D’ÉCART',CREAM,10)
    lbl(dd,SW/2,324,'CHAQUE TOUR : 2 ANGLES DROITS',CYAN,10)
def book(dd,x,y,w,h,txt,col):
    box(dd,x,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-8,18,'press',14,col,align='c')
def q2(lay,dd):
    for i,c in enumerate([CYAN,GOLD,CORAL]): book(dd,52+i*72,150,64,120,'T%d'%(i+1),c)
    ln(dd,(60,300),(250,300),GRN,3)
    lbl(dd,SW/2,286,'DOS VERS TOI, DANS L’ORDRE',CREAM,9)
    nb(dd,SW/2,312,'COMBIEN DE TOMES ?',GOLD,w=280,h=40,size=14)
def a2(lay,dd):
    for i,c in enumerate([CYAN,GOLD,CORAL]): book(dd,52+i*72,126,64,110,'T%d'%(i+1),c)
    ln(dd,(52+64-4,150),(52+72*2+4,150),GRN,4)
    disc(dd,52+64-4,150,5,GRN); disc(dd,52+72*2+4,150,5,GRN)
    lbl(dd,SW/2,254,'1RE PAGE DU T1 : À DROITE',CYAN,9)
    lbl(dd,SW/2,276,'DERNIÈRE PAGE DU T3 : À GAUCHE',CORAL,9)
    nb(dd,SW/2,300,'UN SEUL : LE T2',GOLD,w=290,h=34,size=14)
mk(q1,[('Les aiguilles d’une horloge',CREAM),(' forment un ',CREAM),('angle droit',GOLD),(' combien de fois en ',CREAM),('24 h ?',CYAN)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : ',CREAM),('44 fois !',GOLD)],'LA RÉPONSE',D+'a1.png',foot='2 PAR TOUR x 22 TOURS')
mk(q2,[('Trois tomes',GOLD),(' rangés. Un ver mange de la ',CREAM),('1re page du T1',CYAN),(' à la ',CREAM),('dernière du T3.',CORAL),(' Combien de tomes ?',CREAM)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('un seul tome !',GOLD)],'LA RÉPONSE',D+'a2.png',foot='SEUL LE TOME 2 EST TRAVERSÉ')
