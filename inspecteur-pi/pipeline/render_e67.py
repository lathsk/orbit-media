from render_e4x import *
import inspect, math
import numpy as np
from PIL import Image
B.NUM='#067'
def sp(lt,a,b): return max(0.0,min(1.0,(lt-a)/(b-a)))
def blink(t): return int(t*2.5)%2==0
PURP=rgb('#B05CFF')
DCOL=[rgb('#8FE3FF'),CORAL,GOLD,GRN,PURP,RED,CREAM,rgb('#FF9ECF')]
PEGX=[62,156,250]
DH=10
def disc_h(dd,cx,y,s,gold=False):
    w=14+s*8
    if gold:
        f=(s-1)/7.0; col=tuple(int(a+(b-a)*f) for a,b in zip((255,226,110),(201,138,26)))
    else: col=DCOL[(s-1)%8]
    box(dd,cx-w/2,y,w,DH-1,fill=col,border=DARK,bw=1)
def hanoi(dd,towers,base_y=290,gold=False,lift=None):
    for x in PEGX:
        box(dd,x-3,base_y-112,6,112,fill=rgb('#8A93C0'),border=DARK,bw=1)
        box(dd,x-42,base_y,84,7,fill=rgb('#8A5E2E'),border=DARK,bw=2)
    for p,tw_ in enumerate(towers):
        for k,s in enumerate(tw_): disc_h(dd,PEGX[p],base_y-(k+1)*DH,s,gold)
    if lift: disc_h(dd,lift[1],lift[2],lift[0],gold)
def clockface(dd,cx,cy,R,sec):
    disc(dd,cx,cy,R+4,DARK); disc(dd,cx,cy,R,rgb('#1B2145'),outline=CREAM,w=3)
    for k in range(12):
        a=math.radians(k*30); x1,y1=cx+(R-4)*math.sin(a),cy-(R-4)*math.cos(a); x2,y2=cx+(R-11)*math.sin(a),cy-(R-11)*math.cos(a)
        dd.line([(x1*S,y1*S),(x2*S,y2*S)],fill=CREAM,width=2*S)
    a=math.radians(sec*6); x2,y2=cx+R*0.78*math.sin(a),cy-R*0.78*math.cos(a)
    dd.line([(cx*S,cy*S),(x2*S,y2*S)],fill=CORAL,width=3*S); disc(dd,cx,cy,4,GOLD)
def bookmark(dd,cx,cy,col=GOLD):
    box(dd,cx-22,cy-34,44,56,fill=col,border=DARK,bw=3)
    dd.polygon([((cx-22)*S,(cy+22)*S),((cx+22)*S,(cy+22)*S),(cx*S,(cy+2)*S)],fill=rgb('#07090F'))
    dd.polygon([((cx-19)*S,(cy+22)*S),((cx+19)*S,(cy+22)*S),(cx*S,(cy+4)*S)],fill=CARD)
def earth(dd,cx,cy,R,t,crack=0.0):
    disc(dd,cx,cy,R+3,DARK); disc(dd,cx,cy,R,rgb('#2E7DD1'))
    for (dx,dy,r_) in ((-0.35,-0.25,0.38),(0.30,0.15,0.30),(-0.1,0.45,0.2),(0.4,-0.45,0.16)):
        disc(dd,cx+dx*R,cy+dy*R,r_*R,rgb('#4CC36B'))
    if crack>0:
        pts=[(cx-0.1*R,cy-R),(cx+0.12*R,cy-0.55*R),(cx-0.15*R,cy-0.2*R),(cx+0.1*R,cy+0.2*R),(cx-0.12*R,cy+0.6*R),(cx+0.05*R,cy+R)]
        n=max(2,int(len(pts)*crack))
        dd.line([(x*S,y*S) for x,y in pts[:n]],fill=RED,width=4*S)
def temple(dd,cx=156):
    dd.polygon([((cx-120)*S,150*S),(cx*S,96*S),((cx+120)*S,150*S)],fill=rgb('#8A5E2E'),outline=DARK)
    dd.polygon([((cx-96)*S,146*S),(cx*S,106*S),((cx+96)*S,146*S)],fill=rgb('#A87A3E'))
    box(dd,cx-120,150,240,10,fill=rgb('#6B4A2E'),border=DARK,bw=2)
    for x in (cx-96,cx-32,cx+32,cx+96):
        box(dd,x-8,160,16,128,fill=rgb('#D9C9A6'),border=DARK,bw=2)
    box(dd,cx-120,288,240,10,fill=rgb('#6B4A2E'),border=DARK,bw=2)
def monk(dd,x,feet,t,ph=0.0): pri(dd,x,feet,t,k=3.2,ph=ph)
def envelope(dd,cx,by,t):
    bx=cx-46; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
HEADS={'s1':[('Fin du ',CREAM),('monde',RED),(' : combien de ',CREAM),('temps',GOLD),(' ?',CREAM)],
 's2':[('Dans un ',CREAM),('temple,',GOLD),(' des ',CREAM),('moines',CORAL)],
 's3':[('64 ',GOLD),('disques',CREAM),(' d’or',GOLD)],
 's4':[('Entre ',CREAM),('trois piliers',CYAN)],
 's5':[('Un seul ',CREAM),('disque',GOLD),(' à la fois',CREAM)],
 's6':[('Un déplacement ',CREAM),('par seconde',CORAL)],
 's7':[('Jamais un ',CREAM),('grand',RED),(' sur un ',CREAM),('petit',CYAN)],
 's8':[('Quand ils auront fini : ',CREAM),('fin du monde',RED)],
 'q':[('Combien ',CREAM),('d’années',GOLD),(' ?',CREAM)],
 'r0':[('La réponse : ',CREAM),('585 milliards',GRN),(' d’années',CREAM)],
 'r1':[('1 disque : ',CREAM),('1 coup',CYAN)],
 'r2':[('2 disques : ',CREAM),('3 coups',CYAN)],
 'r3':[('3 disques : ',CREAM),('7 coups',CYAN)],
 'r4':[('4 disques : ',CREAM),('15 coups',CYAN)],
 'r5':[('On ',CREAM),('double,',GOLD),(' on ajoute ',CREAM),('un',GOLD)],
 'r6':[('64 disques : ',CREAM),('18 milliards',GOLD),(' de milliards',CREAM)],
 'r7':[('1 coup par seconde',CREAM)],
 'r8':[('L’univers : ',CREAM),('14 milliards',CYAN),(' d’années',CREAM)],
 'r9':[('Enregistre-la !',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','s7','s8','q')
def tower_n(n): return list(range(n,0,-1))
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            hanoi(dd,[tower_n(8),[],[]],gold=True)
            if blink(t): star(dd,34,138,t,4); star(dd,282,150,t+1,4)
            numcard(dd,cx,306,'FIN DU MONDE ?',RED,13)
            tagc(dd,cx,364,'LA TOUR DE HANOÏ',GOLD)
        elif key=='s2':
            temple(dd)
            for i,x in enumerate((92,156,220)): monk(dd,x,284,t,i*1.3)
            tagc(dd,cx,364,'UN TEMPLE, DES MOINES',CORAL)
        elif key=='s3':
            hanoi(dd,[tower_n(8),[],[]],gold=True)
            numcard(dd,cx,306,'64 DISQUES D’OR',GOLD,12)
            tagc(dd,cx,364,'SOIXANTE-QUATRE DISQUES D’OR',GOLD)
        elif key=='s4':
            hanoi(dd,[tower_n(5),[],[]])
            for i,x in enumerate(PEGX):
                if lt>=0.2+0.4*i: T(dd,str(i+1),x,126,20,'press',16,GOLD,align='c')
            numcard(dd,cx,306,'3 PILIERS',CYAN,14)
            tagc(dd,cx,364,'TROIS PILIERS',CYAN)
        elif key=='s5':
            hanoi(dd,[[4,3,2],[],[]],lift=(1,62,150+int(math.sin(t*4)*3)))
            arrow_r(dd,92,150,56,GOLD) if blink(t) else None
            numcard(dd,cx,306,'1 SEUL DISQUE',GOLD,14)
            tagc(dd,cx,364,'UN SEUL DISQUE À LA FOIS',GOLD)
        elif key=='s6':
            clockface(dd,cx,196,70,int(lt+0.5))
            numcard(dd,cx,296,'1 COUP = 1 SECONDE',CORAL,11)
            tagc(dd,cx,364,'UN DÉPLACEMENT PAR SECONDE',CORAL)
        elif key=='s7':
            hanoi(dd,[[],[2,6],[]])
            xmark_(dd,156,218,22,5,RED)
            stamp(dd,cx,330,'INTERDIT',RED,12) if False else None
            numcard(dd,cx,306,'JAMAIS',RED,14)
            tagc(dd,cx,364,'JAMAIS UN GRAND SUR UN PETIT',RED)
        elif key=='s8':
            earth(dd,cx,196,70,t,crack=sp(lt,0.9,2.4))
            if blink(t) and lt>1.6: stamp(dd,cx,318,'FIN DU MONDE',RED,12)
            tagc(dd,cx,364,'QUAND ILS AURONT FINI',RED)
        elif key=='q':
            hanoi(dd,[tower_n(8),[],[]],gold=True)
            numcard(dd,cx,306,'? ANNÉES',GOLD,16)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            hanoi(dd,[[],[],tower_n(8)],gold=True)
            if blink(t): star(dd,34,138,t,4); star(dd,282,150,t+1,4)
            numcard(dd,cx,306,'585 MILLIARDS',GRN,13)
            tagc(dd,cx,364,'D’ANNÉES',GRN)
        elif key in ('r1','r2','r3','r4'):
            n=int(key[1]); m=2**n-1
            done=lt>0.9
            hanoi(dd,[[],[],tower_n(n)] if done else [tower_n(n),[],[]])
            if lt>0.5:
                txt='%d DISQUE%s = %d COUP%s'%(n,'S' if n>1 else '',m,'S' if m>1 else '')
                numcard(dd,cx,306,txt,GRN if n==4 else CYAN,11)
            tagc(dd,cx,364,'%d DISQUE%s : %d COUP%s'%(n,'S' if n>1 else '',m,'S' if m>1 else ''),CYAN)
        elif key=='r5':
            th=[0.1,1.2,2.0,2.8]; tot=[1,3,7,15]
            for i in range(4):
                if lt<th[i]: continue
                y=118+i*52
                lbl(dd,70,y+8,'%d DISQUE%s'%(i+1,'S' if i else ''),CYAN,10)
                if i: T(dd,'× 2 + 1',166,y+8,20,'press',13,GOLD,align='c')
                numcard(dd,250,y,str(tot[i]),GRN if i==3 else CORAL,16)
            tagc(dd,cx,364,'ON DOUBLE, ON AJOUTE UN',GOLD)
        elif key=='r6':
            numcard(dd,cx,116,'64 DISQUES',CYAN,13)
            arrow_d(dd,cx,158,22,CREAM)
            if lt>0.4: numcard(dd,cx,184,'18 MILLIARDS',GOLD,15)
            if lt>1.3: numcard(dd,cx,240,'DE MILLIARDS',GOLD,14)
            if lt>2.2: numcard(dd,cx,294,'DE COUPS',CORAL,14)
            tagc(dd,cx,364,'PLUS DE 18 MILLIARDS DE MILLIARDS',GOLD)
        elif key=='r7':
            clockface(dd,cx,176,54,int(lt+0.5))
            numcard(dd,cx,244,'1 COUP / SECONDE',CORAL,10)
            if lt>1.3: numcard(dd,cx,286,'585 MILLIARDS',GRN,13)
            tagc(dd,cx,364,'D’ANNÉES' if lt>1.3 else 'UN COUP PAR SECONDE',GRN if lt>1.3 else CORAL)
        elif key=='r8':
            lbl(dd,cx,118,'LES MOINES',CORAL,10)
            w=int(264*sp(lt,0.1,1.2)); 
            box(dd,24,142,264,24,fill=CARD,border=EDGE,bw=2)
            if w>2: box(dd,26,144,w-4 if w>6 else 2,20,fill=CORAL)
            if lt>1.2: T(dd,'585 MILLIARDS',156,148,16,'press',12,DARK,align='c')
            if lt>1.6:
                lbl(dd,cx,196,'L’UNIVERS',CYAN,10)
                box(dd,24,222,264,24,fill=CARD,border=EDGE,bw=2); box(dd,26,224,7,20,fill=CYAN)
                T(dd,'14 MILLIARDS',44,229,16,'press',12,CYAN)
            tagc(dd,cx,364,'L’UNIVERS : 14 MILLIARDS D’ANNÉES',CYAN)
        elif key=='r9':
            bookmark(dd,cx,206)
            if blink(t): arrow_d(dd,cx,262,30,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#067'
    def fn(lay,dd):
        cx=SW/2
        hanoi(dd,[tower_n(8),[],[]],base_y=294,gold=True)
        numcard(dd,cx,306,'? ANNÉES',GOLD,16)
        T(dd,'FIN DU MONDE',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DANS COMBIEN DE TEMPS ?',SW/2,48,36,'anton',24,RED,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LA TOUR DE HANOÏ"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
def make_decide2():
    ns=dict(vars(R14))
    src=inspect.getsource(R14.decide).replace('COMMENTE TON PLAN','RÉPONDS EN COMMENTAIRE').replace("[('Écris ton idée en ',CREAM),('commentaire',CORAL),(' !',CREAM)]","[('Écris ta ',CREAM),('réponse',CORAL),(' en commentaire !',CREAM)]").replace('def decide','def decide_')
    exec(src,ns)
    return lambda n,t,ft=None: ns['decide_'](n,t,ft)
def make_end2(num_next,pill):
    ns=dict(vars(R14))
    src=inspect.getsource(R14.end).replace("bulb(d,262,150,True,k=1.3,t=t,gk=1.0)","star(d,262,176,t,8)").replace("'#010 >>'","'%s >>'"%num_next).replace("'PARTAGE LA VIDÉO À UN AMI'",repr(pill)).replace('def end','def end_')
    ns['star']=star
    exec(src,ns)
    return lambda level,t: ns['end_'](level,t)
decide=make_decide2()
end=make_end2('#068','ENREGISTRE-LA POUR PLUS TARD')
