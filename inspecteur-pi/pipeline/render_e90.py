from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#090'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
BOY=rgb('#4DA3FF'); GIRL_=rgb('#FF7AB5'); SKIN=rgb('#F1C39B'); WALL=rgb('#D9E2F2')
def baby(dd,x,y,col,k=1.0):
    box(dd,x-6*k,y+7*k,12*k,10*k,fill=col,border=DARK,bw=1)
    disc(dd,x,y+4*k,5.5*k,SKIN,DARK,1)
    box(dd,x-5*k,y-3*k,10*k,4*k,fill=col)
    box(dd,x-3*k,y+3*k,1.6*k,1.6*k,fill=DARK); box(dd,x+1.6*k,y+3*k,1.6*k,1.6*k,fill=DARK)
def babies(dd,n,boys,y0,cols,gx=26,gy=26,k=1.0,shown=999,seed=5):
    idx=list(range(n)); random.Random(seed).shuffle(idx); bs=set(idx[:boys])
    x0=SW/2-(cols-1)*gx/2
    for i in range(min(n,shown)):
        r,c=divmod(i,cols)
        baby(dd,x0+c*gx,y0+r*gy,BOY if i in bs else GIRL_,k)
def hosp(dd,cx,base,w,h,col,floors=2):
    box(dd,cx-w/2,base-h,w,h,fill=WALL,border=DARK,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-w/2-4,base-h-8,w+8,10,fill=col,border=DARK,bw=2)
    box(dd,cx-11,base-h-32,22,22,fill=CREAM,border=DARK,bw=2)
    box(dd,cx-3,base-h-29,6,16,fill=RED); box(dd,cx-8,base-h-24,16,6,fill=RED)
    cols=max(2,int((w-12)//24))
    sx=cx-(cols*24-10)/2
    for r in range(floors):
        for c in range(cols):
            y=base-h+12+r*24
            if y+14<base-26: box(dd,sx+c*24,y,14,14,fill=BOY if (r+c)%2 else CYAN,border=DARK,bw=1)
    box(dd,cx-9,base-22,18,22,fill=col,border=DARK,bw=2)
def small(dd,cx,base,k=1.0): hosp(dd,cx,base,76*k,78*k,CORAL,2)
def big(dd,cx,base,k=1.0): hosp(dd,cx,base,128*k,128*k,CYAN,4)
def days(dd,count,col,y0,seed,shown=999):
    ids=list(range(365)); random.Random(seed).shuffle(ids); on=sorted(ids[:count])
    vis=set(on[:shown])
    x0=SW/2-25*11/2
    for i in range(365):
        r,c=divmod(i,25)
        box(dd,x0+c*11,y0+r*11,8,8,fill=col if i in vis else EDGE)
def sim(n,seed,days_=30):
    r=random.Random(seed)
    return [sum(r.random()<0.5 for _ in range(n))/n for _ in range(days_)]
def chart(dd,vals,col,y0,h,lt,lab=True):
    x0=34; x1=282
    def Y(v): return y0+h/2-(v-0.5)*h*1.55
    box(dd,x0-8,y0-6,x1-x0+16,h+12,fill=CARD,border=EDGE,bw=2)
    for i in range(int((x1-x0)/14)):
        box(dd,x0+i*14,Y(0.6),8,2,fill=GOLD)
    box(dd,x0,Y(0.5),x1-x0,1,fill=GREY)
    n=max(2,min(len(vals),int(lt*28)+2))
    pts=[((x0+i*(x1-x0)/(len(vals)-1))*S,Y(v)*S) for i,v in enumerate(vals[:n])]
    dd.line(pts,fill=col,width=3*S)
    for i,v in enumerate(vals[:n]):
        if v>0.6: disc(dd,x0+i*(x1-x0)/(len(vals)-1),Y(v),4,GOLD,DARK,1)
    if lab:
        lbl(dd,x1-22,Y(0.6)-16,'60 %',GOLD,8)
SMALLV=sim(15,1); BIGV=sim(45,9)
def calendar_(dd,y0,marks,shown=999):
    x0=SW/2-7*30/2
    k=0
    for i in range(28):
        r,c=divmod(i,7); x=x0+c*30; y=y0+r*28
        box(dd,x+1,y+1,26,24,fill=CREAM,border=DARK,bw=1)
        if i in marks:
            if k<shown: check(dd,x+14,y+13,8,4,rgb('#2E6FC0'))
            k+=1
def coin(dd,x,y,r,heads):
    disc(dd,x,y,r,GOLD if heads else STEEL,DARK,2)
    T(dd,'P' if heads else 'F',x,y-r*0.55,r+2,'press',int(r*0.9),DARK,align='c')
HEADS_={'s1':[('L’inspecteur surveille ',CREAM),('deux maternités',GOLD)],
 's2':[('La petite : ',CORAL),('15 naissances par jour',CREAM)],
 's3':[('La grande : ',CYAN),('45 naissances par jour',CREAM)],
 's4':[('Chaque bébé : ',CREAM),('1 chance sur 2',GOLD)],
 's5':[('Il coche les jours à ',CREAM),('plus de 60' + NB + '% de garçons',BOY)],
 'q':[('En un an, qui a ',CREAM),('le plus de jours cochés',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('la petite',CORAL),(NB+'!',CREAM)],
 'r1':[('La petite : environ ',CREAM),('55 jours par an',CORAL)],
 'r2':[('La grande : environ ',CREAM),('25 jours',CYAN)],
 'r3':[('Peu de naissances'+NB+': ',CREAM),('le hasard secoue',CORAL)],
 'r4':[('Avec beaucoup'+NB+': ',CREAM),('ça s’équilibre',CYAN)],
 'r5':[('7 piles sur 10 pièces : ',CREAM),('ça arrive',GOLD)],
 'r6':[('700 piles sur 1000 : ',CREAM),('jamais',CORAL),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            small(dd,76,244); big(dd,218,244)
            insp(dd,cx,346,t,4.0)
            tagc(dd,cx,364,'UNE PETITE, UNE GRANDE',GOLD)
        elif key=='s2':
            small(dd,cx,190)
            babies(dd,15,8,236,5,32,34,1.4,shown=int(lt*16)+1)
            tagc(dd,cx,364,'15 BÉBÉS CHAQUE JOUR',CORAL)
        elif key=='s3':
            big(dd,cx,205,0.66)
            babies(dd,45,22,216,9,26,28,1.1,shown=int(lt*40)+1,seed=9)
            tagc(dd,cx,364,'45 BÉBÉS CHAQUE JOUR',CYAN)
        elif key=='s4':
            qm(dd,cx,176,t,GOLD,34)
            baby(dd,84,150,BOY,4.2); baby(dd,228,150,GIRL_,4.2)
            numcard(dd,84,250,'50 %',BOY,18); numcard(dd,228,250,'50 %',GIRL_,18)
            lbl(dd,84,306,'GARÇON',BOY,11); lbl(dd,228,306,'FILLE',GIRL_,11)
            tagc(dd,cx,364,'COMME À PILE OU FACE',GOLD)
        elif key=='s5':
            numcard(dd,cx,88,'PLUS DE 60 %',BOY,17)
            calendar_(dd,152,(3,9,16,17,25),shown=int(max(0,lt-0.3)*4))
            lbl(dd,cx,282,'EXEMPLE : 10 GARÇONS SUR 15',CREAM,9)
            tagc(dd,cx,364,'UN JOUR COCHÉ',GOLD)
        elif key=='q':
            small(dd,78,252); big(dd,218,252)
            qm(dd,78,102,t,GOLD,32)
            numcard(dd,78,272,'15',CORAL,24); numcard(dd,218,272,'45',CYAN,24)
            lbl(dd,cx,332,'OU À PEU PRÈS PAREIL ?',CREAM,10)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            trophy(dd,cx,92,1.2)
            small(dd,cx,306,1.2)
            if lt>0.8: stamp(dd,cx,328,'LA PETITE',GOLD,18)
            if blink(t): star(dd,52,240,t,5); star(dd,262,240,t+1,5)
            tagc(dd,cx,364,'ET DE TRÈS LOIN',GOLD)
        elif key=='r1':
            numcard(dd,cx,88,'55 JOURS',CORAL,26)
            days(dd,55,CORAL,156,3,shown=int(lt*60))
            tagc(dd,cx,364,'LA PETITE, SUR UN AN',CORAL)
        elif key=='r2':
            numcard(dd,cx,88,'25 JOURS',CYAN,26)
            days(dd,25,CYAN,156,8,shown=int(lt*40))
            if lt>1.0: stamp(dd,cx,338,'2 FOIS MOINS',GOLD,14)
            tagc(dd,cx,364,'LA GRANDE, SUR UN AN',CYAN)
        elif key=='r3':
            lbl(dd,cx,96,'PART DE GARÇONS, JOUR APRÈS JOUR',GREY,8)
            chart(dd,SMALLV,CORAL,130,180,lt)
            lbl(dd,cx,326,'LA PETITE : 15 PAR JOUR',CORAL,10)
            tagc(dd,cx,364,'ÇA MONTE, ÇA DESCEND',CORAL)
        elif key=='r4':
            lbl(dd,cx,96,'PART DE GARÇONS, JOUR APRÈS JOUR',GREY,8)
            chart(dd,BIGV,CYAN,130,180,lt)
            lbl(dd,cx,326,'LA GRANDE : 45 PAR JOUR',CYAN,10)
            tagc(dd,cx,364,'PLUS PRÈS DE LA MOITIÉ',CYAN)
        elif key=='r5':
            numcard(dd,cx,96,'7 SUR 10',GOLD,24)
            for i in range(10):
                r,c=divmod(i,5); coin(dd,60+c*48,200+r*54,19,i in (0,1,3,4,5,7,9))
            lbl(dd,cx,316,'PILE = P, FACE = F',GREY,9)
            tagc(dd,cx,364,'PETIT NOMBRE : SURPRISES',GOLD)
        elif key=='r6':
            numcard(dd,cx,96,'700 SUR 1000',CORAL,18)
            rnd=random.Random(2)
            for i in range(200):
                r,c=divmod(i,20)
                box(dd,38+c*12,148+r*13,9,9,fill=GOLD if rnd.random()<0.5 else STEEL)
            if lt>0.7: stamp(dd,cx,302,'JAMAIS',CORAL,24)
            lbl(dd,cx,332,'ON RESTE PRÈS DE 500',CREAM,10)
            tagc(dd,cx,364,'GRAND NOMBRE : PAS DE SURPRISE',CORAL)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#090'
    def fn(lay,dd):
        T(dd,'TROP DE GARÇONS !',SW/2,8,42,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUEL HÔPITAL ?',SW/2,52,46,'anton',39,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        small(dd,76,270); big(dd,220,270)
        numcard(dd,76,286,'15',CORAL,18); numcard(dd,220,286,'45',CYAN,18)
        T(dd,'NAISSANCES PAR JOUR',SW/2,338,14,'silk7',10,GREY,align='c',sp=1)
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
end=make_end2('#091','ENVOIE-LA À QUELQU’UN')
