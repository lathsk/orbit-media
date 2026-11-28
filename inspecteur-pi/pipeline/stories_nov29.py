from render_e4x import *
import os
B.NUM='MINI-ÉNIGME'
D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)
def mk(fn,head,label,out,foot=None,t=0.0):
    def f(lay,dd):
        fn(lay,dd)
        if foot:
            B.band(lay,SH-44,40); d2=ImageDraw.Draw(lay); fs=11
            while fs>6 and tw(foot,F('silk4',fs),1)>SW-16: fs-=1
            f_=F('silk4',fs); T(d2,foot,SW/2-tw(foot,f_,1)/2,SH-30,14,'silk4',fs,CREAM,sp=1)
    lay=B.make_scene(f,t,head=head)
    B.frame_with(lay,label).save(out)
def nb(dd,cx,y,txt,col=GOLD,w=64,h=64,size=32):
    while size>8 and tw(txt,F('press',size),0)>w-18: size-=1
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+(h-size-4)/2+2,size+4,'press',size,col,align='c')



def eiffel(dd,cx,base,h=150,col=rgb('#8A93C0'),shadow=False):
    k=h/150.0
    if shadow:
        dd.polygon([((cx-40*k)*S,(base)*S),((cx+40*k)*S,(base)*S),((cx+230)*S,(base+36)*S),((cx+110)*S,(base+36)*S)],fill=rgb('#0B0D14'))
    dd.polygon([((cx-52*k)*S,base*S),((cx-6*k)*S,(base-h)*S),((cx+6*k)*S,(base-h)*S),((cx+52*k)*S,base*S)],fill=col,outline=DARK)
    dd.polygon([((cx-27*k)*S,base*S),((cx-15*k)*S,(base-34*k)*S),((cx+15*k)*S,(base-34*k)*S),((cx+27*k)*S,base*S)],fill=rgb('#10142A'))
    for (yy,w) in ((60,52),(100,30)):
        box(dd,cx-w*k/2,base-yy*k,w*k,6*k,fill=rgb('#B8C0E6'),border=DARK,bw=1)
    dd.line([(cx*S,(base-h)*S),(cx*S,(base-h-16*k)*S)],fill=col,width=2*S)
def q1(lay,dd):
    cx=SW/2
    eiffel(dd,cx,272,140)
    T(dd,'?',cx+86,140,40,'press',34,CORAL,align='c',shadow=(4,4,BLACK))
    numcard(dd,cx,292,'JE NE PÈSE RIEN',CYAN,11)
def a1(lay,dd):
    box(dd,10,252,292,40,fill=rgb('#3A4270'))
    eiffel(dd,70,252,130,shadow=True)
    numcard(dd,SW/2,298,'SON OMBRE',GRN,16)
def kid(dd,cx,feet,k,pal,t=0.0): sorted_man(dd,cx,feet,t,pal,k)
def q2(lay,dd):
    cx=SW/2
    kid(dd,96,300,6.0,CANDP[3]); kid(dd,226,300,3.0,CANDP[0])
    numcard(dd,96,312,'12 ANS',GOLD,12); numcard(dd,226,312,'4 ANS',CYAN,12)
def a2(lay,dd):
    cx=SW/2
    kid(dd,96,300,6.0,CANDP[3]); kid(dd,226,300,4.2,CANDP[0])
    numcard(dd,96,312,'16 ANS',GOLD,12); numcard(dd,226,312,'8 ANS',CYAN,12)
    numcard(dd,cx,118,'DANS 4 ANS',GRN,14)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Plus grande que la ',CREAM),('tour Eiffel,',GOLD),(' je ne pèse ',CREAM),('rien',CYAN),(' : qui suis-je ?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse : ',CREAM),('son ombre',GOLD)],'LA RÉPONSE',D+'a1.png',foot='L’OMBRE DE LA TOUR EST PLUS LONGUE QUE LA TOUR')
mk(q2,[('12 ans et 4 ans : dans ',CREAM),('combien d’années',GOLD),(' aurai-je le ',CREAM),('double',CORAL),(' de son âge ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse : ',CREAM),('dans 4 ans',GOLD)],'LA RÉPONSE',D+'a2.png',foot='16 ANS ET 8 ANS : LE DOUBLE')
from PIL import Image
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').save(D+k+'.jpg',quality=93)
