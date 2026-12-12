from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#096'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')

NB=' '

TRK=rgb('#3A2A40'); LEA=rgb('#FF7A59'); MARC=rgb('#8FE3FF')
def X(m): return 56+m*2.2
def runner(dd,x,base,col,t,run=True,k=1.0):
    p=math.sin(t*14) if run else 0.6
    def L(a,b,c=col,w=5): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=c,width=int(w*k*S))
    hip=(x,base-20*k); sh=(x+3*k,base-38*k)
    L(hip,(x+10*k*p,base)); L(hip,(x-10*k*p,base))
    L(hip,sh,col,8); L(sh,(x+3*k+11*k*p,base-27*k),col,4); L(sh,(x+3*k-11*k*p,base-27*k),col,4)
    disc(dd,x+4*k,base-47*k,8*k,rgb('#F1C39B'),DARK,2)
    box(dd,x-4*k,base-56*k,16*k,6*k,fill=col,border=DARK,bw=1)
def track(dd,base,finish=True,start_m=None):
    box(dd,8,base,296,10,fill=TRK)
    for m in (0,100):
        x=X(m)
        box(dd,x-1,base-64,3,74,fill=CREAM if m==0 else GOLD)
    if start_m is not None: box(dd,X(start_m)-1,base-30,3,40,fill=LEA)
    for i in range(4):
        for j in range(3): box(dd,X(100)+2+j*6,base-64+i*6,6,6,fill=CREAM if (i+j)%2==0 else DARK)
def names(dd,x1,y1,x2,y2):
    lbl(dd,x1,y1,'LÉA',LEA,10); lbl(dd,x2,y2,'MARC',MARC,10)
def two(dd,t,ml,mm,y1=186,y2=292,run=True,start_m=None):
    track(dd,y1,start_m=start_m); track(dd,y2)
    runner(dd,X(ml),y1,LEA,t,run); runner(dd,X(mm),y2,MARC,t+0.4,run)
    lbl(dd,32,y1-78,'LÉA',LEA,10); lbl(dd,32,y2-70,'MARC',MARC,10)
def dist(dd,m0,m1,y,txt,col=GOLD):
    x0,x1=X(m0),X(m1)
    box(dd,x0,y,x1-x0,3,fill=col); box(dd,x0,y-6,3,15,fill=col); box(dd,x1-3,y-6,3,15,fill=col)
    T(dd,txt,(x0+x1)/2,y+8,14,'press',10,col,align='c')
HEADS_={'s1':[('Léa',CORAL),(' et ',CREAM),('Marc',CYAN),(' courent un 100'+NB+'m',CREAM)],
 's2':[('Léa gagne : Marc est à ',CREAM),('10'+NB+'m',GOLD),(' derrière',CREAM)],
 's3':[('Revanche : Léa part ',CREAM),('10'+NB+'m derrière',CORAL)],
 's4':[('Elle court ',CREAM),('110'+NB+'m',CORAL),(', lui ',CREAM),('100'+NB+'m',CYAN)],
 's5':[('Chacun garde ',CREAM),('la même vitesse',GOLD)],
 'q':[('Qui ',CREAM),('gagne la revanche',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('Léa gagne encore',GOLD),(NB+'!',CREAM)],
 'r1':[('1re course : ',CREAM),('100'+NB+'m contre 90'+NB+'m',GOLD)],
 'r2':[('Revanche : ',CREAM),('même rapport',GOLD)],
 'r3':[('Ils sont ',CREAM),('côte à côte',GOLD),(NB+'!',CREAM)],
 'r4':[('Reste un sprint : ',CREAM),('Léa est plus rapide',CORAL)],
 'r5':[('Marc finit à ',CREAM),('1'+NB+'m',GOLD),(' de la ligne',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            m=min(40,lt*14)
            two(dd,t,m,m*0.9)
            tagc(dd,cx,364,'LA PREMIÈRE COURSE',GOLD)
        elif key=='s2':
            k=ease(min(1,lt/1.3))
            two(dd,t,100*k,90*k,run=k<1)
            if k>=1:
                dist(dd,90,100,310,'10 m')
                if blink(t): star(dd,X(100)-20,112,t,5)
            tagc(dd,cx,364,'LÉA GAGNE DE 10 m',CORAL)
        elif key=='s3':
            k=ease(min(1,max(0,(lt-0.8)/1.2)))
            two(dd,t,-10*k,0,run=False,start_m=-10*k)
            if lt>2.0: dist(dd,-10,0,197,'10 m',CORAL)
            tagc(dd,cx,364,'ELLE RECULE SON DÉPART',CORAL)
        elif key=='s4':
            two(dd,t,-10,0,run=False,start_m=-10)
            dist(dd,-10,100,197,'110 m',CORAL); dist(dd,0,100,312,'100 m',CYAN)
            tagc(dd,cx,364,'DIX MÈTRES DE PLUS POUR ELLE',GOLD)
        elif key=='s5':
            numcard(dd,cx,100,'MÊMES VITESSES',GOLD,14)
            runner(dd,88,290,LEA,t,True,2.0); runner(dd,224,290,MARC,t+0.4,True,2.0)
            box(dd,8,292,296,8,fill=TRK)
            lbl(dd,88,312,'LÉA',LEA,11); lbl(dd,224,312,'MARC',MARC,11)
            tagc(dd,cx,364,'PERSONNE NE FATIGUE',CREAM)
        elif key=='q':
            qm(dd,cx,88,t,GOLD,30)
            numcard(dd,cx,148,'A : ÉGALITÉ',CREAM,14)
            numcard(dd,cx,200,'B : MARC GAGNE',CYAN,14)
            numcard(dd,cx,252,'C : LÉA GAGNE',CORAL,14)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,96,1.5)
            runner(dd,cx,306,LEA,t,True,2.0); box(dd,8,308,296,8,fill=TRK)
            stamp(dd,cx,336,'RÉPONSE C',GOLD,14)
            if blink(t): star(dd,48,150,t,5); star(dd,264,150,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            k=ease(min(1,lt/2.4))
            two(dd,t,100*k,90*k,run=k<1)
            if k>=1: dist(dd,0,100,197,'100 m',CORAL)
            if lt>3.0: dist(dd,0,90,312,'90 m',CYAN)
            tagc(dd,cx,364,'PENDANT LE MÊME TEMPS',GOLD)
        elif key=='r2':
            k=ease(min(1,lt/3.4))
            two(dd,t,-10+100*k,90*k,run=k<1,start_m=-10)
            if lt>1.6: dist(dd,-10,90,197,'100 m',CORAL)
            if lt>3.2: dist(dd,0,90,312,'90 m',CYAN)
            tagc(dd,cx,364,'LÉA : 100 m. MARC : 90 m.',GOLD)
        elif key=='r3':
            two(dd,t,90,90,run=False,start_m=-10)
            x=X(90)
            for i in range(8): box(dd,x-1,108+i*26,2,12,fill=GOLD)
            dist(dd,90,100,197,'10 m'); dist(dd,90,100,312,'10 m')
            tagc(dd,cx,364,'À 10 m DE L’ARRIVÉE',GOLD)
        elif key=='r4':
            k=min(1,max(0,(lt-0.8)/2.4))
            two(dd,t,90+6*k,90+5.4*k,start_m=-10)
            numcard(dd,160,100,'+ VITE',CORAL,12)
            tagc(dd,cx,364,'QUI FINIT LA PREMIÈRE ?',CORAL)
        elif key=='r5':
            two(dd,t,100,99,run=False,start_m=-10)
            arrow_d(dd,X(99)-2,208,24,GOLD)
            box(dd,150,312,142,40,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            T(dd,'1 m !',221,322,22,'press',18,GOLD,align='c')
            if blink(t): star(dd,X(100)-30,112,t,5)
            tagc(dd,cx,364,'LÉA GAGNE D’UN MÈTRE',CORAL)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#096'
    def fn(lay,dd):
        T(dd,'10 m DE HANDICAP :',SW/2,6,46,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ÉGALITÉ ?',SW/2,52,54,'anton',48,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        track(dd,206,start_m=-10); track(dd,314)
        runner(dd,X(-10),206,LEA,0.11,True,1.3); runner(dd,X(0),314,MARC,0.11,True,1.3)
        dist(dd,-10,0,222,'10 m',CORAL)
        lbl(dd,150,128,'LÉA',LEA,11); lbl(dd,150,240,'MARC',MARC,11)
        T(dd,'?',226,146,40,'press',34,CORAL,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TU VAS PERDRE TON PARI"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#097','ENVOIE-LA À QUELQU’UN')
