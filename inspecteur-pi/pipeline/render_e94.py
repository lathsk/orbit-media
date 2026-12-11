from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#094'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
SKIN=rgb('#F1C39B'); SACK=rgb('#9C7A4A'); PAPER=rgb('#F3E6CF'); LCD=rgb('#06170C'); LCDG=rgb('#7CFF9B')
def frac(dd,cx,y,a,b,col,size=20):
    T(dd,a,cx,y,size+3,'press',size,col,align='c')
    w=max(len(a),len(b))*size+8
    box(dd,cx-w/2,y+size+5,w,3,fill=col)
    T(dd,b,cx,y+size+10,size+3,'press',size,col,align='c')

def slip(dd,x,y,w=24,h=30,fill=None,border=DARK,txt=None,tc=DARK,dim=False):
    f=DIM if dim else (fill or PAPER)
    box(dd,x,y,w,h,fill=f,border=border,bw=2,shadow=(2,2,BLACK))
    box(dd,x+w-7,y,7,7,fill=rgb('#CDBB97') if not dim else DIM)
    if txt: T(dd,txt,x+w/2,y+h/2-4,11,'press',8,tc,align='c')
def row(dd,y,n=10,hl=(),dim=(),gold=None,nums=True,w=22,h=28,gap=6,hlcol=CORAL):
    x0=SW/2-(n*w+(n-1)*gap)/2; cs=[]
    for i in range(n):
        x=x0+i*(w+gap); cs.append(x+w/2)
        slip(dd,x,y,w,h,fill=GOLD if i==gold else None,border=hlcol if i in hl else DARK,dim=i in dim,txt='L' if i==gold else None)
        if i in hl: box(dd,x-3,y-3,w+6,3,fill=hlcol); box(dd,x-3,y+h,w+6,3,fill=hlcol)
        if nums: T(dd,str(i+1),x+w/2,y+h+6,10,'press',8,hlcol if i in hl else CREAM,align='c')
    return cs
def sack(dd,cx,y,k=1.0,n=10):
    box(dd,cx-44*k,y+20*k,88*k,70*k,fill=SACK,border=DARK,bw=3,shadow=(3,3,BLACK))
    box(dd,cx-24*k,y+6*k,48*k,18*k,fill=SACK,border=DARK,bw=3)
    box(dd,cx-27*k,y+22*k,54*k,5*k,fill=rgb('#6A4E2A'))
    for i in range(min(n,4)): slip(dd,cx-30*k+i*16*k,y-8*k-(i%2)*5*k,14*k,18*k)
    T(dd,str(n),cx,y+50*k,20*k,'press',int(18*k),CREAM,align='c',shadow=(2,2,BLACK))
def pris(dd,x,y,k=1.0,col=CREAM,num=None):
    box(dd,x-8*k,y+13*k,16*k,17*k,fill=rgb('#3A4060'),border=DARK,bw=2)
    for i in range(3): box(dd,x-8*k,y+16*k+i*5*k,16*k,2*k,fill=col)
    disc(dd,x,y+6*k,7*k,SKIN,DARK,2)
    if num: T(dd,str(num),x,y+34*k,10,'press',8,col,align='c')
def prow(dd,y,hl=None,cur=None,done=0):
    for i in range(10):
        x=SW/2-135+i*30
        pris(dd,x,y,1.0,CORAL if i==hl else (GOLD if i==cur else (DIM if i<done else CREAM)),i+1)
HEADS_={'s1':[('Dix détenus, ',CREAM),('dix papiers',GOLD),(' dans un sac',CREAM)],
 's2':[('Un seul papier dit ',CREAM),('libre',GOLD)],
 's3':[('Chacun pioche ',CREAM),('à son tour',GOLD)],
 's4':[('Tu choisis ta place : ',CREAM),('premier',CORAL),(' ou ',CREAM),('dernier',CYAN),(NB+'?',CREAM)],
 's5':[('Le dernier reçoit ',CREAM),('ce qui reste',GOLD)],
 'q':[('Alors, ',CREAM),('quelle place',GOLD),(' choisis-tu',CREAM),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('c’est pareil',GOLD),(NB+'!',CREAM)],
 'r1':[('Le premier : ',CREAM),('1 sur 10',GOLD)],
 'r2':[('Le deuxième : ',CREAM),('9 chances sur 10',CORAL)],
 'r3':[('Puis : ',CREAM),('1 chance sur 9',CYAN)],
 'r4':[('9/10 x 1/9 = ',CREAM),('1/10',GOLD)],
 'r5':[('Le dernier : ',CREAM),('1 sur 10 aussi',GOLD)],
 'r6':[('Papiers mélangés d’avance : ',CREAM),('même chance',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            sack(dd,cx,112,1.5,10)
            row(dd,280,gap=6,nums=False)
            tagc(dd,cx,364,'DIX PAPIERS PLIÉS',GOLD)
        elif key=='s2':
            row(dd,112,nums=False)
            box(dd,cx-70,176,140,110,fill=GOLD,border=DARK,bw=3,shadow=(4,4,BLACK))
            T(dd,'LIBRE',cx,218,30,'press',24,DARK,align='c')
            if blink(t): star(dd,52,230,t,5); star(dd,262,230,t+1,5)
            tagc(dd,cx,364,'UN SEUL GAGNANT',GOLD)
        elif key=='s3':
            k=min(9,int(lt/0.5))
            sack(dd,cx,106,1.1,10-k)
            prow(dd,222,cur=k,done=k)
            arrow_d(dd,SW/2-135+k*30,196,18,GOLD)
            lbl(dd,cx,300,'SANS REMETTRE LE PAPIER',CREAM,10)
            tagc(dd,cx,364,'UN PAR UN, À TOUR DE RÔLE',GOLD)
        elif key=='s4':
            pris(dd,64,150,2.4,CORAL); pris(dd,248,150,2.4,CYAN)
            numcard(dd,64,246,'N°1',CORAL,16); numcard(dd,248,246,'N°10',CYAN,16)
            insp(dd,cx,350,t,3.4)
            tagc(dd,cx,364,'PREMIER OU DERNIER ?',GOLD)
        elif key=='s5':
            sack(dd,64,130,1.1,1)
            arrow_r(dd,118,190,60,GOLD)
            pris(dd,236,132,3.0,CYAN)
            slip(dd,262,180,28,36,txt='?')
            lbl(dd,cx,300,'IL NE RESTE QU’UN PAPIER',CREAM,10)
            tagc(dd,cx,364,'LE DERNIER A-T-IL PERDU ?',CYAN)
        elif key=='q':
            qm(dd,cx,92,t,GOLD,34)
            row(dd,170,hl=(0,9),hlcol=GOLD)
            insp(dd,cx,350,t,3.4)
            tagc(dd,cx,364,'ÉCRIS TA PLACE',GOLD)
        elif key=='r0':
            trophy(dd,cx,92,1.2)
            for i in range(10):
                box(dd,cx-137+i*28,196,22,70,fill=GOLD,border=DARK,bw=2)
                T(dd,str(i+1),cx-126+i*28,272,10,'press',8,CREAM,align='c')
            lbl(dd,cx,304,'10 % POUR CHAQUE PLACE',GOLD,11)
            tagc(dd,cx,364,'AUCUNE PLACE N’EST MEILLEURE',GOLD)
        elif key=='r1':
            row(dd,112,hl=(0,),hlcol=CORAL)
            arrow_d(dd,cx-137+11,84,18,CORAL)
            frac(dd,cx,190,'1','10',CORAL,34)
            tagc(dd,cx,364,'LE PREMIER : 10 %',CORAL)
        elif key=='r2':
            row(dd,112,dim=(0,),nums=True)
            frac(dd,cx,184,'9','10',CORAL,32)
            lbl(dd,cx,300,'LE LIBRE EST ENCORE DANS LE SAC',CREAM,10)
            tagc(dd,cx,364,'APRÈS LE PREMIER TIRAGE',CORAL)
        elif key=='r3':
            for i in range(9):
                slip(dd,cx-57+(i%3)*42,112+(i//3)*50,30,38,fill=GOLD if i==4 else None,border=CYAN if i==4 else DARK,txt='L' if i==4 else None)
            frac(dd,cx,276,'1','9',CYAN,26)
            tagc(dd,cx,364,'NEUF PAPIERS RESTANTS',CYAN)
        elif key=='r4':
            frac(dd,44,150,'9','10',CORAL,24); T(dd,'x',90,162,26,'press',22,CREAM,align='c')
            frac(dd,134,150,'1','9',CYAN,24); T(dd,'=',182,162,26,'press',22,CREAM,align='c')
            frac(dd,258,150,'1','10',GOLD,24)
            if lt>0.8:
                box(dd,22,158,44,5,fill=RED); box(dd,112,187,44,5,fill=RED)
            if lt>1.4: stamp(dd,cx,262,'NEUF SE SIMPLIFIE',GOLD,13)
            tagc(dd,cx,364,'9 SUR 10 FOIS 1 SUR 9',GOLD)
        elif key=='r5':
            xs=[28+i*43 for i in range(7)]
            frac(dd,xs[0],140,'9','10',CORAL,16); T(dd,'x',xs[1],146,18,'press',14,CREAM,align='c')
            frac(dd,xs[2],140,'8','9',CYAN,16); T(dd,'x',xs[3],146,18,'press',14,CREAM,align='c')
            frac(dd,xs[4],140,'1','8',CORAL,16); T(dd,'=',xs[5],146,18,'press',14,CREAM,align='c')
            frac(dd,xs[6],140,'1','10',GOLD,16)
            lbl(dd,cx,214,'TROISIÈME PLACE',CREAM,10)
            if lt>1.4:
                for x in (xs[0],xs[2],xs[4]): pass
                stamp(dd,cx,276,'TOUT SE SIMPLIFIE',GOLD,13)
            tagc(dd,cx,364,'LE DERNIER AUSSI : 1 SUR 10',GOLD)
        elif key=='r6':
            g=int(t*3)%10
            row(dd,126,hl=(g,),gold=g,hlcol=GOLD)
            T(dd,'?',cx,196,34,'press',28,GOLD,align='c')
            lbl(dd,cx,252,'MÊME CHANCE PARTOUT',CREAM,11)
            insp(dd,cx,350,t,3.0)
            tagc(dd,cx,364,'10 % À CHAQUE PLACE',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#094'
    def fn(lay,dd):
        T(dd,'DERNIER À PIOCHER',SW/2,8,46,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TU AS DÉJÀ PERDU ?',SW/2,54,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        row(dd,140,hl=(9,),hlcol=CORAL)
        arrow_d(dd,SW/2+137-11,112,18,CORAL)
        insp(dd,SW/2,346,t,4.6)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="UN SEUL PAPIER : LIBRE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#095','ENVOIE-LA À QUELQU’UN')
