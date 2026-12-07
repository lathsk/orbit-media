from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#086'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
LEA=rgb('#FF7AB6'); MARC=rgb('#4DA3FF'); BALL=rgb('#FF8A2B')
PL=dict(MPAL,T='#FF7AB6'); PM=dict(MPAL,T='#4DA3FF')
def ln_(dd,a,b,col,w=3): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def ball(dd,x,y,r=11):
    disc(dd,x,y,r,BALL,DARK,2); ln_(dd,(x-r+2,y),(x+r-2,y),DARK,1.5); ln_(dd,(x,y-r+2),(x,y+r-2),DARK,1.5)
def hoop(dd,cx,y,k=1.0):
    box(dd,cx-32*k,y,64*k,44*k,fill=CREAM,border=DARK,bw=3); box(dd,cx-12*k,y+18*k,24*k,18*k,fill=None,border=CORAL,bw=3)
    box(dd,cx-20*k,y+36*k,40*k,6*k,fill=RED)
    for i in range(5): ln_(dd,(cx-18*k+i*9*k,y+42*k),(cx-10*k+i*5*k,y+66*k),CREAM,1.5)
def player(dd,cx,feet,t,pal,name,col,k=5.0,tagy=None):
    sprite(dd,MAN,pal,cx-5*k,feet-14*k+math.sin(t*3+cx)*1.2,k,10)
    if tagy is not None: tagc(dd,cx,tagy,name,col)
XL,XM=124,238
def table_(dd,rows_,pct=False,win=False,y0=136):
    tagc(dd,XL,y0-34,'LÉA',LEA); tagc(dd,XM,y0-34,'MARC',MARC)
    for i,(day,a,b) in enumerate(rows_):
        y=y0+i*76
        T(dd,day,38,y+14,14,'silk7',11,GOLD,align='c',sp=1)
        for x,v,c in ((XL,a,LEA),(XM,b,MARC)):
            if v: numcard(dd,x,y,v[0],c,15)
            else: numcard(dd,x,y,'..',c,15,dim=True)
            if pct and v:
                T(dd,v[1],x,y+42,19,'press',15,GOLD if (win and x==XL) else CREAM,align='c')
LUN=('LUNDI',('8/10','80%'),('63/90','70%'))
MAR=('MARDI',('36/90','40%'),('3/10','30%'))
HEADS_={'s1':[('Chacun lance ',CREAM),('100 ballons',GOLD)],
 's2':[('Lundi, ',CREAM),('Léa',LEA),(' : 8 sur 10',CREAM)],
 's3':[('Marc',MARC),(' : 63 sur 90',CREAM)],
 's4':[('Mardi, ',CREAM),('Léa',LEA),(' : 36 sur 90',CREAM)],
 's5':[('Marc',MARC),(' : 3 sur 10',CREAM)],
 's6':[('Chaque jour, ',CREAM),('Léa fait mieux',LEA)],
 'q':[('Sur les 2 jours, qui a le ',CREAM),('meilleur score',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('Marc',MARC),(NB+'!',CREAM)],
 'r1':[('Compte ',CREAM),('tous les paniers',GOLD)],
 'r2':[('Léa',LEA),(' : 44 sur 100',CREAM)],
 'r3':[('Marc',MARC),(' : 66 sur 100',CREAM)],
 'r4':[('Marc tire surtout le ',CREAM),('bon jour',GOLD)],
 'r5':[('Léa tire surtout le ',CREAM),('mauvais jour',CORAL)],
 'r6':[('C’est le ',CREAM),('paradoxe de Simpson',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def bars100(dd,y,name,col,a,b,labels=True):
    # barre des 100 tirs : part de lundi puis de mardi
    x0=26; W=260
    T(dd,name,x0,y,14,'silk7',11,col,sp=1)
    w1=W*a/100
    box(dd,x0,y+18,w1,34,fill=rgb('#7A5C12'),border=GOLD,bw=2); box(dd,x0+w1,y+18,W-w1,34,fill=rgb('#4A2230'),border=CORAL,bw=2)
    for x,w,v,c in ((x0,w1,a,GOLD),(x0+w1,W-w1,b,CORAL)):
        if w>40: T(dd,str(v),x+w/2,y+28,17,'press',14,CREAM,align='c')
        else: T(dd,str(v),x+w/2,y+30,13,'press',10,CREAM,align='c')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key in ('s2','s3','s4','s5'):
            who=XL if key in ('s2','s4') else XM
            player(dd,XL,346,t if key in ('s2','s4') else 0,PL,'',LEA,4.6); player(dd,XM,346,t if key in ('s3','s5') else 0,PM,'',MARC,4.6)
            p_=(t*1.4)%1.0
            ball(dd,who+32,318-60*math.sin(math.pi*p_),10)
        if key=='s1':
            hoop(dd,cx,96,1.4)
            p=(t*1.3)%1.0
            ball(dd,70+(cx-70)*p,250-150*p-70*math.sin(math.pi*p),12)
            q_=(t*1.3+0.5)%1.0
            ball(dd,242-(242-cx)*q_,250-150*q_-70*math.sin(math.pi*q_),12)
            player(dd,62,340,t,PL,'LÉA',LEA,6.0); player(dd,250,340,t,PM,'MARC',MARC,6.0)
            T(dd,'LÉA',62,238,14,'silk7',11,LEA,align='c'); T(dd,'MARC',250,238,14,'silk7',11,MARC,align='c')
            tagc(dd,cx,364,'DEUX JOURS DE MATCH',GOLD)
        elif key=='s2':
            table_(dd,[('LUNDI',LUN[1],None),('MARDI',None,None)]); tagc(dd,cx,364,'10 TIRS SEULEMENT',LEA)
        elif key=='s3':
            table_(dd,[LUN,('MARDI',None,None)]); tagc(dd,cx,364,'90 TIRS CE JOUR-LÀ',MARC)
        elif key=='s4':
            table_(dd,[LUN,('MARDI',MAR[1],None)]); tagc(dd,cx,364,'ELLE TIRE 90 FOIS',LEA)
        elif key=='s5':
            table_(dd,[LUN,MAR]); tagc(dd,cx,364,'LUI, SEULEMENT 10',MARC)
        elif key=='s6':
            table_(dd,[LUN,MAR],pct=True,win=True)
            if lt>0.4: star(dd,66,193,t,3); star(dd,66,269,t+1,3)
            tagc(dd,cx,364,'LÉA DEVANT LES DEUX FOIS',GOLD)
        elif key=='q':
            table_(dd,[LUN,MAR],pct=True,win=True)
            box(dd,24,290,264,4,fill=STEEL)
            T(dd,'TOTAL',50,316,14,'silk7',11,GOLD,align='c',sp=1)
            numcard(dd,XL,302,'?',LEA,18); numcard(dd,XM,302,'?',MARC,18)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            player(dd,cx,300,t,PM,'MARC',MARC,10.0); trophy(dd,58,214,1.3); hoop(dd,258,120,1.0)
            if lt>0.9: stamp(dd,cx,330,'MARC GAGNE',GOLD,15)
            if blink(t): star(dd,50,130,t,5)
            tagc(dd,cx,364,'ET LARGEMENT',GOLD)
        elif key=='r1':
            for i in range(100):
                r_,c_=divmod(i,10)
                if lt>i*0.011: ball(dd,66+c_*20,114+r_*23,8)
            tagc(dd,cx,364,'LES 100 TIRS DE CHACUN',GOLD)
        elif key=='r2':
            numcard(dd,cx,108,'8 + 36',LEA,24)
            if lt>1.7: arrow_d(dd,cx,168,28,GOLD)
            if lt>2.0: numcard(dd,cx,208,'44/100',LEA,30)
            if lt>2.0: T(dd,'44%',cx,286,36,'press',30,CREAM,align='c')
            tagc(dd,cx,364,'LE TOTAL DE LÉA',LEA)
        elif key=='r3':
            numcard(dd,cx,108,'63 + 3',MARC,24)
            if lt>1.6: arrow_d(dd,cx,168,28,GOLD)
            if lt>1.9: numcard(dd,cx,208,'66/100',MARC,30)
            if lt>1.9: T(dd,'66%',cx,286,36,'press',30,GOLD,align='c')
            if lt>2.2: star(dd,52,300,t,4); star(dd,260,300,t+1,4)
            tagc(dd,cx,364,'MARC LOIN DEVANT',MARC)
        elif key=='r4':
            lbl(dd,86,100,'LUNDI : BON',GOLD,11); lbl(dd,226,100,'MARDI : DUR',CORAL,11)
            bars100(dd,140,'MARC',MARC,90,10)
            if lt>0.5: arrow_d(dd,120,224,40,GOLD)
            T(dd,'90 TIRS LUNDI',cx,290,17,'press',14,GOLD,align='c')
            tagc(dd,cx,364,'LE JOUR OÙ ÇA RENTRE BIEN',GOLD)
        elif key=='r5':
            lbl(dd,86,100,'LUNDI : BON',GOLD,11); lbl(dd,226,100,'MARDI : DUR',CORAL,11)
            bars100(dd,128,'MARC',MARC,90,10)
            bars100(dd,208,'LÉA',LEA,10,90)
            T(dd,'90 TIRS MARDI',cx,298,17,'press',14,CORAL,align='c')
            tagc(dd,cx,364,'LE JOUR OÙ ÇA RENTRE MAL',CORAL)
        elif key=='r6':
            table_(dd,[LUN,MAR],pct=True,win=True,y0=134)
            box(dd,24,288,264,4,fill=STEEL)
            T(dd,'TOTAL',50,314,14,'silk7',11,GOLD,align='c',sp=1)
            numcard(dd,XL,300,'44%',LEA,17); numcard(dd,XM,300,'66%',GOLD,17)
            tagc(dd,cx,364,'GAGNER PARTOUT, PERDRE AU TOTAL',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#086'
    def fn(lay,dd):
        T(dd,'QUI A LE MEILLEUR',SW/2,12,36,'anton',28,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'SCORE AU TOTAL ?',SW/2,48,40,'anton',31,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        hoop(dd,SW/2,100,1.15); ball(dd,SW/2+4,128+math.sin(t*4)*6,12)
        player(dd,70,300,t,PL,'LÉA',LEA,7.0,tagy=312); player(dd,242,300,t,PM,'MARC',MARC,7.0,tagy=312)
        qm(dd,SW/2,236,t,GOLD,36)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LÉA GAGNE LES DEUX JOURS"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#087','ENVOIE-LA À QUELQU’UN')
