from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#108'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import random
WOODA=rgb('#2B2030'); WOODB=rgb('#352740'); LINEC=rgb('#B58A4A'); NDL=rgb('#8FE3FF')
def scatter(dd,y0,sp,rows=3,cnt=24,seed=1,show=24,cross_col=GOLD,mark=True):
    for i in range(rows):
        box(dd,12,y0+i*sp,288,sp,fill=WOODA if i%2==0 else WOODB)
    for i in range(rows+1): box(dd,12,y0+i*sp-1,288,3,fill=LINEC)
    r=random.Random(seed); lines=[y0+i*sp for i in range(rows+1)]
    for i in range(cnt):
        x=r.uniform(30,282); y=y0+sp*(0.5+(rows-1)*r.random()) if False else r.uniform(y0+0.5*sp,y0+(rows-0.5)*sp); a=r.uniform(0,math.pi)
        dy=sp/2*math.sin(a); dx=sp/2*math.cos(a)
        crossed=any(min(y-dy,y+dy)<=l<=max(y-dy,y+dy) for l in lines)
        if i>=show: continue
        col=cross_col if (crossed and mark) else NDL
        line(dd,(x-dx,y-dy),(x+dx,y+dy),col,4)
        disc(dd,x-dx,y-dy,3,CREAM); disc(dd,x+dx,y+dy,3,CREAM)
def one_needle(dd,x,y,a,L=64,col=GOLD):
    dx=L/2*math.cos(a); dy=L/2*math.sin(a)
    line(dd,(x-dx,y-dy),(x+dx,y+dy),col,5); disc(dd,x-dx,y-dy,4,CREAM); disc(dd,x+dx,y+dy,4,CREAM)
HEADS_={'s1':[('Des lattes ',CREAM),('de 5 cm',GOLD)],
 's2':[('Une ',CREAM),('aiguille de 5 cm',CYAN),(' tombe',CREAM)],
 's3':[('Au hasard, ',CREAM),('dans tous les sens',GOLD)],
 'q':[('Elle touche une ligne\u00a0: ',CREAM),('quelle chance',GOLD),(NB+'?',CREAM)],
 'r0':[('Presque ',CREAM),('2 chances sur 3',GOLD)],
 'r1':[('Exactement ',CREAM),('2 divisé par pi',CYAN)],
 'r2':[('Pi, le nombre ',CREAM),('des cercles',CORAL),(NB+'!',CREAM)],
 'r3':[('Une aiguille pointe dans ',CREAM),('toutes les directions',GOLD)],
 'r4':[('Voilà pourquoi ',CREAM),('pi s’invite',CORAL)],
 'r5':[('Des milliers d’aiguilles : ',CREAM),('on calcule pi',CYAN)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            scatter(dd,130,64,3,0,show=0)
            line(dd,(34,131),(34,193),CREAM,3); line(dd,(28,131),(40,131),CREAM,3); line(dd,(28,193),(40,193),CREAM,3)
            numcard(dd,150,146,'5 CM',CREAM,12)
            tagc(dd,cx,364,'DES LATTES LARGES DE 5 CM',GOLD)
        elif key=='s2':
            scatter(dd,130,64,3,0,show=0)
            y=118+min(1.0,lt/1.6)*130; a=0.5+min(1.0,lt/1.6)*1.0
            one_needle(dd,cx,y,a,64,GOLD)
            lbl(dd,cx,336,'AIGUILLE : 5 CM',CYAN,10)
            tagc(dd,cx,364,'ELLE TOMBE',CYAN)
        elif key=='s3':
            scatter(dd,130,64,3,24,show=int(min(24,1+lt*6)),mark=False)
            tagc(dd,cx,364,'AU HASARD, DANS TOUS LES SENS',GOLD)
        elif key=='q':
            one_needle(dd,cx,132,0.4,64,GOLD)
            for i,(l,txt,col) in enumerate((('A','1 CHANCE SUR 3',CORAL),('B','1 CHANCE SUR 2',GOLD),('C','PRESQUE 2 SUR 3',CYAN))):
                if lt>[2.6,4.1,5.2][i]-0.2:
                    y=178+i*46
                    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
                    T(dd,txt,180,y+12,16,'press',12,CREAM,align='c')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            T(dd,'64 %',cx,140,96,'press',64,GOLD,align='c',shadow=(5,5,BLACK))
            if lt>0.4: stamp(dd,cx,256,'RÉPONSE C',CYAN,15)
            tagc(dd,cx,364,'PRESQUE 2 CHANCES SUR 3',GOLD)
        elif key=='r1':
            numcard(dd,cx,128,'2 ÷ PI',CYAN,26)
            if lt>0.8: arrow_d(dd,cx,198,30,CREAM)
            if lt>1.4: numcard(dd,cx,240,'= 0,64',GOLD,22)
            tagc(dd,cx,364,'SOIT 64 %',GOLD)
        elif key=='r2':
            disc(dd,cx,198,66,CARD,CYAN,4)
            line(dd,(cx-66,198),(cx+66,198),GOLD,4)
            lbl(dd,cx,222,'PI = 3,14...',CREAM,12)
            if lt>0.8: lbl(dd,cx,290,'CERCLE ÷ DIAMÈTRE',CORAL,10)
            tagc(dd,cx,364,'LE NOMBRE DES CERCLES',CORAL)
        elif key=='r3':
            disc(dd,cx,200,70,CARD,CYAN,3)
            for i in range(12):
                a=math.pi*i/12; line(dd,(cx-30*math.cos(a),200-30*math.sin(a)),(cx+30*math.cos(a),200+30*math.sin(a)),DIM,2)
            one_needle(dd,cx,200,lt*1.8,64,GOLD)
            lbl(dd,cx,300,'TOUTES LES DIRECTIONS',CREAM,10)
            tagc(dd,cx,364,'UN CERCLE DE DIRECTIONS',GOLD)
        elif key=='r4':
            numcard(dd,cx,124,'DIRECTIONS = CERCLE',CYAN,12)
            arrow_d(dd,cx,174,30,CREAM)
            if lt>0.8: numcard(dd,cx,216,'DONC PI',CORAL,22)
            insp(dd,cx,346,t,2.4)
            tagc(dd,cx,364,'LE CERCLE FAIT ENTRER PI',CORAL)
        elif key=='r5':
            scatter(dd,130,64,3,24,show=int(min(24,1+lt*8)))
            lbl(dd,cx,336,'+ DE LANCERS = + DE PRÉCISION',CYAN,9)
            tagc(dd,cx,364,'ON RETROUVE PI',CYAN)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#108'
    def fn(lay,dd):
        T(dd,'CETTE AIGUILLE',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TOUCHE UNE LIGNE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        scatter(dd,118,56,3,9,seed=1,show=9,mark=False)
        one_needle(dd,SW/2,206,0.5,56,GOLD)
        qm(dd,SW/2,292,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="PLUS D’UNE CHANCE SUR DEUX ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^(\u00a0[?!]|,)',tx)
        if m and out:
            out[-1]=(out[-1][0]+m.group(1),out[-1][1]); tx=tx[m.end():]
        if tx: out.append((tx,c))
    return out
HEADS={k:_glue(v) for k,v in HEADS_.items()}
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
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
end=make_end2('#109','ENVOIE-LA À QUELQU’UN')
