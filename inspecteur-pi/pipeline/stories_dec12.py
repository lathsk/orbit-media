from render_e4x import *
import os, sys
from PIL import Image
B.NUM='MINI-ÉNIGME'
D='../stories/2026-12-12/'; os.makedirs(D,exist_ok=True)
exec(open('stories_nov29.py').read().split('def eiffel')[0].split("D='../stories/2026-11-29/'; os.makedirs(D,exist_ok=True)")[1])
NB=' '
def hexa(dd,cx,cy,r,hl=False):
    A=[(cx+r*math.cos(-math.pi/2+i*2*math.pi/3),cy+r*math.sin(-math.pi/2+i*2*math.pi/3)) for i in range(3)]
    Bt=[(cx+r*math.cos(math.pi/2+i*2*math.pi/3),cy+r*math.sin(math.pi/2+i*2*math.pi/3)) for i in range(3)]
    for P,col in ((A,GOLD),(Bt,CYAN)):
        dd.polygon([(x*S,y*S) for x,y in P],fill=None,outline=col,width=5*S)
    return A,Bt
def q1(lay,dd):
    hexa(dd,SW/2,212,112)
    lbl(dd,SW/2,332,'UNE ÉTOILE À SIX BRANCHES',CREAM,10)
def a1(lay,dd):
    numcard(dd,SW/2,84,'8 TRIANGLES',GOLD,22)
    cx,cy,r=SW/2,228,96
    A,Bt=hexa(dd,cx,cy,r)
    # 6 petites pointes
    for i in range(6):
        a=-math.pi/2+i*math.pi/3
        tip=(cx+r*math.cos(a),cy+r*math.sin(a))
        k=1/3
        p1=(cx+r*0.5*math.cos(a-math.pi/3)*0+tip[0]+(cx-tip[0])*k*1.0,tip[1]+(cy-tip[1])*k*1.0)
        e=r*0.58
        b1=(cx+e*math.cos(a-0.5236*1.0)*0+0,0)
    for i in range(6):
        a=-math.pi/2+i*math.pi/3
        tip=(cx+r*math.cos(a),cy+r*math.sin(a))
        s=r*0.5774/1.0
        pa=(cx+(r*0.5774)*math.cos(a-math.pi/6),cy+(r*0.5774)*math.sin(a-math.pi/6))
        pb=(cx+(r*0.5774)*math.cos(a+math.pi/6),cy+(r*0.5774)*math.sin(a+math.pi/6))
        dd.polygon([(tip[0]*S,tip[1]*S),(pa[0]*S,pa[1]*S),(pb[0]*S,pb[1]*S)],fill=CORAL,outline=DARK,width=2*S)
    lbl(dd,SW/2,334,'6 PETITS + 2 GRANDS = 8',GOLD,10)
def plane(dd,cx,cy,k=1.0):
    box(dd,cx-70*k,cy-9*k,140*k,18*k,fill=CREAM,border=DARK,bw=2)
    dd.polygon([((cx+70*k)*S,(cy-9*k)*S),((cx+96*k)*S,(cy+1*k)*S),((cx+70*k)*S,(cy+9*k)*S)],fill=CREAM,outline=DARK,width=2*S)
    dd.polygon([((cx-8*k)*S,(cy)*S),((cx-34*k)*S,(cy+46*k)*S),((cx+8*k)*S,(cy+46*k)*S),((cx+22*k)*S,(cy)*S)],fill=CYAN,outline=DARK,width=2*S)
    dd.polygon([((cx-70*k)*S,(cy-9*k)*S),((cx-84*k)*S,(cy-34*k)*S),((cx-58*k)*S,(cy-9*k)*S)],fill=CORAL,outline=DARK,width=2*S)
    for i in range(6): box(dd,cx-52*k+i*14*k,cy-4*k,7*k,6*k,fill=DARK)
def q2(lay,dd):
    plane(dd,SW/2,150,1.3)
    box(dd,16,196,SW-32,5,fill=GREY)
    lbl(dd,SW/2,222,'FRONTIÈRE FRANCE-ESPAGNE',GOLD,10)
    lbl(dd,SW/2,300,'UN AVION S’ÉCRASE',CORAL,10)
    T(dd,'?',SW-34,312,34,'press',28,CORAL,align='c',shadow=(3,3,BLACK))
def a2(lay,dd):
    numcard(dd,SW/2,90,'NULLE PART',GOLD,22)
    plane(dd,SW/2,190,1.1)
    lbl(dd,SW/2,266,'ON N’ENTERRE PAS LES SURVIVANTS',CREAM,9)
    check(dd,SW/2,312,14,6)
FOOT='RÉPONDS-MOI EN MESSAGE, JE TE DIS SI C’EST BON'
mk(q1,[('Combien de ',CREAM),('triangles',GOLD),(' dans cette étoile'+NB+'?',CREAM)],'LE DÉFI',D+'q1.png',foot=FOOT)
mk(a1,[('Réponse'+NB+': ',CREAM),('8 triangles',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a1.png',foot='N’OUBLIE PAS LES DEUX GRANDS')
mk(q2,[('Où enterre-t-on les ',CREAM),('survivants',GOLD),(' ?',CREAM)],'LE DÉFI',D+'q2.png',foot=FOOT)
mk(a2,[('Réponse'+NB+': ',CREAM),('nulle part',GOLD),(' !',CREAM)],'LA RÉPONSE',D+'a2.png',foot='ON N’ENTERRE PAS DES SURVIVANTS')
for k in ('q1','a1','q2','a2'):
    Image.open(D+k+'.png').convert('RGB').resize((1080,1920)).save(D+k+'.jpg',quality=93)
    print(k,Image.open(D+k+'.jpg').size)
sh=Image.new('RGB',(4*540,960))
for i,k in enumerate(('q1','a1','q2','a2')): sh.paste(Image.open(D+k+'.jpg').resize((540,960)),(i*540,0))
sh.save(sys.argv[1])
