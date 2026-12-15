from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#102'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB=' '
def nlbl(dd,x,y,txt,col=CREAM,size=9):
    f=F('press',size); w=tw(txt,f,0)+12; box(dd,x-w/2,y,w,18,fill=CARD,border=col,bw=2); T(dd,txt,x-w/2+6,y+4,size+3,'press',size,col)

def letter(dd,cx,y,ch,col):
    box(dd,cx-13,y,26,24,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,ch,cx,y+4,18,'press',14,col,align='c')
X0,X1=28,284; L_=X1-X0
PC=[CORAL,CYAN,GOLD]
def stick(dd,y,cuts=(),h=16,gap=0,cols=PC,labels=None,alpha=False):
    pts=[0.0]+list(cuts)+[1.0]
    for i in range(len(pts)-1):
        a=X0+pts[i]*L_+(gap*i if gap else 0); b=X0+pts[i+1]*L_+(gap*i if gap else 0)
        col=cols[i%len(cols)] if cuts else WOOD
        box(dd,a,y,b-a-(2 if gap else 0),h,fill=col,border=DARK,bw=2)
        if labels and i<len(labels): T(dd,labels[i],(a+b)/2,y+h+6,14,'press',10,col,align='c')
def tri_ok(dd,cx,y,k=1.0,col=GOLD,w=5):
    p=[(cx-70*k,y+80*k),(cx+70*k,y+80*k),(cx+20*k,y)]
    dd.polygon([(a*S,b*S) for a,b in p],outline=col,fill=None)
    dd.line([(p[0][0]*S,p[0][1]*S),(p[1][0]*S,p[1][1]*S),(p[2][0]*S,p[2][1]*S),(p[0][0]*S,p[0][1]*S)],fill=col,width=w*S)
SQ=170; SX=71; SY=118
def sq_(dd,pts=(),good=False,t=0,hl=False,lab=True):
    box(dd,SX,SY,SQ,SQ,fill=CARD,border=CREAM,bw=3)
    box(dd,SX+SQ/2-1,SY,2,SQ,fill=GREY); box(dd,SX,SY+SQ/2-1,SQ,2,fill=GREY)
    if hl:
        for tri in (((0,.5),(.5,.5),(.5,1)),((.5,0),(.5,.5),(1,.5))):
            dd.polygon([((SX+x*SQ)*S,(SY+y*SQ)*S) for x,y in tri],fill=rgb('#7A5F10'),outline=GOLD)
    for (x,y,ok) in pts:
        c=GOLD if (ok and good) else (CYAN if not good else rgb('#3A4268'))
        box(dd,SX+x*SQ-2,SY+y*SQ-2,4,4,fill=c)
    if lab:
        lbl(dd,SX+SQ/2,SY+SQ+8,'1RE CASSURE  >',CREAM,8)
        T(dd,'2E',SX-16,SY+SQ/2-8,12,'press',8,CREAM,align='c')
def okpt(x,y): return (x<.5 and y>.5 and y-x<.5) or (y<.5 and x>.5 and x-y<.5)
def cloud(n,seed=5):
    rg=random.Random(seed); out=[]
    for i in range(n):
        x,y=rg.random(),rg.random(); out.append((x,y,okpt(x,y)))
    return out
CLOUD=cloud(420)
HEADS_={'s1':[('Un bâton, ',CREAM),('un mètre',GOLD)],
 's2':[('Deux cassures ',CREAM),('au hasard',CORAL)],
 's3':[('Trois ',CREAM),('morceaux',GOLD),(NB+'!',CREAM)],
 's4':[('Peut-on fermer un ',CREAM),('triangle',GOLD),(NB+'?',CREAM)],
 's5':[('Un morceau ',CREAM),('trop long',CORAL),(' : impossible',CREAM)],
 'q':[('Quelle est la ',CREAM),('chance',GOLD),(' de réussir'+NB+'?',CREAM)],
 'r0':[('Une sur quatre',GOLD),(', soit ',CREAM),('25 %',CORAL)],
 'r1':[('Aucun morceau ',CREAM),('au-dessus de 50 cm',GOLD)],
 'r2':[('Deux cassures = ',CREAM),('un point',CYAN),(' du carré',CREAM)],
 'r3':[('Les bons points : ',CREAM),('deux petits triangles',GOLD)],
 'r4':[('Ensemble : ',CREAM),('un quart',GOLD),(' du carré',CREAM)],
 'r5':[('Un triangle ',CREAM),('une fois sur quatre',CORAL)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            stick(dd,196,h=22)
            lbl(dd,cx,236,'1 MÈTRE',CREAM,11)
            box(dd,X0,168,3,20,fill=CREAM); box(dd,X1-3,168,3,20,fill=CREAM); dd.line([((X0+2)*S,178*S),((X1-2)*S,178*S)],fill=CREAM,width=2*S)
            tagc(dd,cx,364,'UN BÂTON DE BOIS',GOLD)
        elif key=='s2':
            c1,c2=0.27,0.66
            rg=random.Random(int(t*6))
            a=c1 if lt>1.4 else rg.uniform(.1,.9); b=c2 if lt>2.2 else rg.uniform(.1,.9)
            stick(dd,196,(),h=22)
            for c,col in ((a,RED),(b,RED)):
                x=X0+c*L_; box(dd,x-2,170,4,74,fill=col)
                T(dd,'✂' if False else 'v',x,150,12,'press',8,col,align='c') if False else None
            if lt>1.4: stamp(dd,cx,290,'AU HASARD',CORAL,14)
            tagc(dd,cx,364,'DEUX COUPS, AU HASARD',CORAL)
        elif key=='s3':
            sep=min(1,lt/0.6)*10
            pts=[0,.27,.66,1]
            for i in range(3):
                a=X0+pts[i]*L_+sep*(i-1); b=X0+pts[i+1]*L_+sep*(i-1)
                box(dd,a,200,b-a-3,22,fill=PC[i],border=DARK,bw=2)
            for i,l in enumerate('ABC'):
                a=X0+pts[i]*L_+sep*(i-1); b=X0+pts[i+1]*L_+sep*(i-1); letter(dd,(a+b)/2,240,l,PC[i])
            tagc(dd,cx,364,'TROIS MORCEAUX',GOLD)
        elif key=='s4':
            tri_ok(dd,cx,150,1.2,GOLD)
            qm(dd,cx,262,t,GOLD,36)
            if lt>0.5: stick(dd,320,(.27,.66),h=14)
            tagc(dd,cx,364,'UN TRIANGLE AVEC ?',GOLD)
        elif key=='s5':
            # longue base, deux côtés courts qui ne se rejoignent pas
            bx0,bx1=44,268; y0=290
            box(dd,bx0,y0,bx1-bx0,14,fill=CORAL,border=DARK,bw=2)
            mv=min(1,lt/0.9)
            dd.line([(bx0*S,y0*S),((bx0+34*mv+12)*S,(y0-62*mv)*S)],fill=CYAN,width=10*S)
            dd.line([(bx1*S,y0*S),((bx1-34*mv-12)*S,(y0-62*mv)*S)],fill=GOLD,width=10*S)
            if lt>0.9:
                cross(dd,cx,196,22,7,RED)
                lbl(dd,cx,328,'TROP LONG',CORAL,10)
            tagc(dd,cx,364,'ILS NE SE REJOIGNENT JAMAIS',CORAL)
        elif key=='q':
            tri_ok(dd,cx,112,0.9,GOLD,4); qm(dd,cx+10,134,t,GOLD,26)
            for y,txt,col,at_ in ((222,'A : 1 SUR 2',CREAM,1.7),(266,'B : 1 SUR 3',CYAN,2.5),(310,'C : 1 SUR 4',CORAL,3.4)):
                if lt>at_: numcard(dd,cx,y,txt,col,13)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            numcard(dd,cx,104,'1 SUR 4',GOLD,28)
            nlbl(dd,cx,184,'SEULEMENT 25 %',CORAL,10)
            insp(dd,cx,346,t,3.6)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            stick(dd,190,(.25,.62),h=22,labels=('25','37','38'))
            hx=X0+0.5*L_
            for yy in range(160,262,10): box(dd,hx-1,yy,3,6,fill=GOLD)
            lbl(dd,hx,140,'50 CM',GOLD,10)
            if lt>1.0: numcard(dd,cx,286,'TOUS < 50',CREAM,14)
            tagc(dd,cx,364,'AUCUN AU-DESSUS DE LA MOITIÉ',GOLD)
        elif key=='r2':
            n=int(min(1,lt/2.6)*len(CLOUD)); sq_(dd,CLOUD[:n],good=False,t=t)
            tagc(dd,cx,364,'TOUTES LES CASSURES = UN CARRÉ',CYAN)
        elif key=='r3':
            sq_(dd,CLOUD,good=True,t=t,hl=lt>0.4,lab=False)
            if lt>1.0: stamp(dd,cx,350 if False else 336,'BONS CAS EN OR',GOLD,11)
            tagc(dd,cx,364,'LES BONNES : DEUX TRIANGLES',GOLD)
        elif key=='r4':
            sq_(dd,CLOUD,good=True,t=t,hl=True,lab=False)
            numcard(dd,cx,300 if False else 304,'1/4 DU CARRÉ',GOLD,14)
            tagc(dd,cx,364,'UN QUART SEULEMENT',GOLD)
        elif key=='r5':
            stick(dd,170,(.27,.66),h=22)
            tri_ok(dd,cx,220,0.9,GOLD,4)
            numcard(dd,cx,318,'1 FOIS SUR 4',CORAL,12)
            tagc(dd,cx,364,'TU AVAIS TROUVÉ ?',CORAL)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#102'
    def fn(lay,dd):
        T(dd,'BÂTON CASSÉ EN 3',SW/2,6,42,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UN TRIANGLE ?!',SW/2,48,46,'anton',32,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        pts=[0,.27,.66,1]
        for i in range(3):
            a=X0+pts[i]*L_+8*(i-1); b=X0+pts[i+1]*L_+8*(i-1)
            box(dd,a,262,b-a-3,22,fill=PC[i],border=DARK,bw=2)
        tri_ok(dd,SW/2,110,1.3,GOLD,6)
        qm(dd,SW/2+14,150,t,CORAL,30)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TU VAS TE TROMPER"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^( [?!]|,)',tx)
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
end=make_end2('#103','ENVOIE-LA À QUELQU’UN')
