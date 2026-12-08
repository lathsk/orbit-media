from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#088'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB='\u00a0'
RCAR=rgb('#FF4D5E'); BCAR=rgb('#4DA3FF'); ROAD=rgb('#2A2F45')
def car(dd,cx,base,col,k=1.0,t=0.0,move=True):
    b=math.sin(t*11+cx)*0.9 if move else 0
    y=base+b-0
    dk=tuple(int(c*0.62) for c in col)
    box(dd,cx-26*k,y-46*k,48*k,20*k,fill=col,border=DARK,bw=2)
    box(dd,cx-21*k,y-42*k,17*k,13*k,fill=CYAN,border=DARK,bw=2); box(dd,cx,y-42*k,17*k,13*k,fill=CYAN,border=DARK,bw=2)
    box(dd,cx-44*k,y-28*k,90*k,18*k,fill=col,border=DARK,bw=2)
    box(dd,cx-44*k,y-15*k,90*k,5*k,fill=dk)
    box(dd,cx+38*k,y-25*k,7*k,7*k,fill=GOLD)
    for x in (cx-27*k,cx+27*k):
        disc(dd,x,base-10*k,10*k,DARK,CREAM,2); disc(dd,x,base-10*k,3*k,CREAM)
def road(dd,y,t,x0=3,x1=309):
    box(dd,x0,y,x1-x0,14,fill=ROAD)
    off=(t*60)%34
    for i in range(11):
        x=x0+i*34-off
        if x0<=x and x+16<=x1: box(dd,x,y+6,16,3,fill=CREAM)
def jerry(dd,x,y,col=GOLD,off=False,k=1.0):
    c=DIM if off else col
    box(dd,x+3*k,y,8*k,5*k,fill=c)
    box(dd,x,y+4*k,18*k,20*k,fill=c,border=DARK,bw=2)
    box(dd,x+7*k,y+9*k,4*k,10*k,fill=DARK)
def jerrys(dd,n,saved,y0,col,k=1.0,per=5,shown=99,show_saved=True):
    """n bidons de 1 litre, les 'saved' derniers sont économisés (grisés et barrés)"""
    gx=28*k; gy=31*k
    rows_=(n+per-1)//per
    x0=SW/2-(per*gx-10*k)/2
    for i in range(min(n,shown)):
        r,c=divmod(i,per); x=x0+c*gx; y=y0+r*gy
        off=show_saved and i>=n-saved
        jerry(dd,x,y,col,off,k)
        if off: cross(dd,x+9*k,y+14*k,8*k,3,GOLD)
def pill_(dd,x,y,txt,col,size=18): numcard(dd,x,y,txt,col,size)
def km(dd,cx,y,a,b,col,t,show_b=True):
    numcard(dd,cx-76,y,a,col,28)
    arrow_r(dd,cx-24,y+25,48,GOLD)
    numcard(dd,cx+76,y,b if show_b else '?',col,28)
HEADS_={'s1':[('Deux voitures : ',CREAM),('une rouge',CORAL),(', une bleue',CYAN)],
 's2':[('Chacune doit rouler ',CREAM),('100\u00a0km',GOLD)],
 's3':[('La rouge : ',CORAL),('4\u00a0km avec 1\u00a0litre',CREAM)],
 's4':[('Réparée : ',CREAM),('5\u00a0km',GOLD),(' avec 1\u00a0litre',CREAM)],
 's5':[('La bleue : ',CYAN),('20\u00a0km avec 1\u00a0litre',CREAM)],
 's6':[('Réparée : ',CREAM),('50\u00a0km',GOLD),(' avec 1\u00a0litre',CREAM)],
 'q':[('Quelle réparation ',CREAM),('économise le plus',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('la rouge',CORAL),(NB+'!',CREAM)],
 'r1':[('Compte les litres pour ',CREAM),('100\u00a0km',GOLD)],
 'r2':[('La rouge buvait ',CREAM),('25 litres',CORAL)],
 'r3':[('Maintenant : ',CREAM),('20 litres',GOLD)],
 'r4':[('La bleue buvait ',CREAM),('5 litres',CYAN)],
 'r5':[('Maintenant : ',CREAM),('2 litres',GOLD)],
 'r6':[('Compte les ',CREAM),('litres',GOLD),(', pas les\u00a0km',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            insp(dd,cx,214,t,5.0)
            road(dd,300,t)
            car(dd,80,304,RCAR,1.25,t); car(dd,232,304,BCAR,1.25,t)
            tagc(dd,cx,364,'LES DEUX VONT AU GARAGE',GOLD)
        elif key=='s2':
            box(dd,92,108,128,64,fill=rgb('#1F6B45'),border=CREAM,bw=3); T(dd,'100 km',cx,130,24,'press',18,CREAM,align='c')
            box(dd,150,172,12,40,fill=STEEL)
            road(dd,262,t); car(dd,92,266,RCAR,1.1,t)
            road(dd,328,t); car(dd,206,332,BCAR,1.1,t)
            tagc(dd,cx,364,'LA MÊME DISTANCE',GOLD)
        elif key in ('s3','s4'):
            road(dd,206,t); car(dd,cx,210,RCAR,1.7,t)
            if key=='s3':
                numcard(dd,cx,240,'4 km',CORAL,32)
                jerry(dd,34,254,GOLD,False,1.6); T(dd,'1 L',49,300,14,'press',12,GOLD,align='c')
                tagc(dd,cx,364,'AVANT LA RÉPARATION',CORAL)
            else:
                km(dd,cx,244,'4','5',CORAL,t,show_b=lt>0.8)
                if lt>1.0: T(dd,'+1 km',cx,316,24,'press',20,GOLD,align='c')
                tagc(dd,cx,364,'UN SEUL KILOMÈTRE DE PLUS',CORAL)
        elif key in ('s5','s6'):
            road(dd,206,t); car(dd,cx,210,BCAR,1.7,t)
            if key=='s5':
                numcard(dd,cx,240,'20 km',CYAN,32)
                tagc(dd,cx,364,'DÉJÀ TRÈS ÉCONOME',CYAN)
            else:
                km(dd,cx,244,'20','50',CYAN,t,show_b=lt>0.5)
                if lt>0.7: T(dd,'+30 km',cx,316,24,'press',20,GOLD,align='c')
                tagc(dd,cx,364,'UN BOND ÉNORME',CYAN)
        elif key=='q':
            box(dd,20,92,272,104,fill=CARD,border=CORAL,bw=3,shadow=(3,3,BLACK))
            car(dd,78,164,RCAR,0.95,t); T(dd,'4 PUIS 5',214,124,22,'press',13,CREAM,align='c'); T(dd,'+1 km',214,156,20,'press',16,CORAL,align='c')
            box(dd,20,208,272,104,fill=CARD,border=CYAN,bw=3,shadow=(3,3,BLACK))
            car(dd,78,280,BCAR,0.95,t); T(dd,'20 PUIS 50',214,240,22,'press',12,CREAM,align='c'); T(dd,'+30 km',214,272,20,'press',16,CYAN,align='c')
            T(dd,'SUR 100 km',cx,330,17,'press',13,GOLD,align='c')
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            road(dd,272,t); car(dd,cx,276,RCAR,2.0,t)
            trophy(dd,cx,104,1.6)
            if lt>0.8: stamp(dd,cx,318,'LA ROUGE',GOLD,18)
            if blink(t): star(dd,52,140,t,5); star(dd,262,140,t+1,5)
            tagc(dd,cx,364,'ET DE LOIN',GOLD)
        elif key=='r1':
            box(dd,92,100,128,56,fill=rgb('#1F6B45'),border=CREAM,bw=3); T(dd,'100 km',cx,118,24,'press',18,CREAM,align='c')
            jerry(dd,cx-27,180,GOLD,False,3.0); qm(dd,60,196,t,GOLD,34); qm(dd,258,196,t+0.5,GOLD,34)
            road(dd,326,t); car(dd,80,330,RCAR,0.9,t); car(dd,232,330,BCAR,0.9,t)
            tagc(dd,cx,364,'COMBIEN DE LITRES ?',GOLD)
        elif key=='r2':
            numcard(dd,cx,88,'100 ÷ 4 = 25 L',CORAL,17)
            jerrys(dd,25,0,142,RCAR,1.1,5,shown=int(lt*30)+1)
            tagc(dd,cx,364,'AVANT : 25 BIDONS D’UN LITRE',CORAL)
        elif key=='r3':
            numcard(dd,cx,88,'100 ÷ 5 = 20 L',GOLD,17)
            jerrys(dd,25,5,142,RCAR,1.1,5)
            if lt>1.2: stamp(dd,cx,328,'5 L DE MOINS',GOLD,18)
            tagc(dd,cx,364,'APRÈS : 20 LITRES',GOLD)
        elif key=='r4':
            numcard(dd,cx,96,'100 ÷ 20 = 5 L',CYAN,17)
            jerrys(dd,5,0,176,BCAR,1.8,5,show_saved=False)
            road(dd,300,t); car(dd,cx,304,BCAR,1.2,t)
            tagc(dd,cx,364,'AVANT : DÉJÀ PEU',CYAN)
        elif key=='r5':
            numcard(dd,cx,96,'100 ÷ 50 = 2 L',GOLD,17)
            jerrys(dd,5,3,176,BCAR,1.8,5)
            if lt>1.2: stamp(dd,cx,284,'3 L DE MOINS',GOLD,18)
            tagc(dd,cx,364,'APRÈS : 2 LITRES',GOLD)
        elif key=='r6':
            lbl(dd,cx,94,'LITRES ÉCONOMISÉS SUR 100 km',GOLD,10)
            base=318
            p=ease(min(1,lt/0.9))
            for x,v,c,col in ((90,5,RCAR,CORAL),(222,3,BCAR,CYAN)):
                h=max(8,int(v*30*p))
                box(dd,x-38,base-h,76,h,fill=c,border=DARK,bw=2)
                T(dd,str(v)+' L',x,base-h-30,24,'press',20,col,align='c')
                car(dd,x,base+34,c,0.75,t,False)
            if blink(t): star(dd,38,150,t,4)
            tagc(dd,cx,364,'5 CONTRE 3',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#088'
    def fn(lay,dd):
        T(dd,'QUI ÉCONOMISE',SW/2,10,40,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE PLUS ?',SW/2,50,44,'anton',37,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        for y,c,col,big,sm in ((184,RCAR,CORAL,'+1 km','4 PUIS 5'),(296,BCAR,CYAN,'+30 km','20 PUIS 50')):
            road(dd,y,t); car(dd,78,y+4,c,1.25,t)
            numcard(dd,226,y-72,big,col,18); T(dd,sm,226,y-26,14,'press',11,CREAM,align='c')
        T(dd,'OU',226,203,18,'press',15,GOLD,align='c')
        T(dd,'(KM AVEC 1 LITRE)',SW/2,322,16,'silk7',11,GREY,align='c',sp=1)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="ATTENTION, C’EST UN PIÈGE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#089','ENVOIE-LA À QUELQU’UN')
