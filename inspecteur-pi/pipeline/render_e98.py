from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#098'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')

NB=' '

JUICE=rgb('#FF9B2F'); JUICEL=rgb('#FFC56B'); GLASS=rgb('#BFEFFF'); BARC=rgb('#6B4A2E'); BARD=rgb('#4A3220')
def glass(dd,cx,ya,H,W,f=0.0,stem=34,outline=GLASS,dash_half=False,small=False):
    """verre conique : pointe en (cx,ya), hauteur H, demi-largeur W en haut, rempli à la fraction f de la hauteur"""
    if stem:
        box(dd,cx-3,ya,6,stem,fill=GLASS); box(dd,cx-W*0.45,ya+stem,W*0.9,7,fill=GLASS,border=DARK,bw=2)
    dd.polygon([(cx*S,ya*S),((cx-W)*S,(ya-H)*S),((cx+W)*S,(ya-H)*S)],fill=rgb('#1C2A4A'))
    if f>0.03:
        dd.polygon([(cx*S,ya*S),((cx-W*f)*S,(ya-H*f)*S),((cx+W*f)*S,(ya-H*f)*S)],fill=JUICE)
        box(dd,cx-W*f,ya-H*f,2*W*f,3,fill=JUICEL)
    for a,b in (((cx,ya),(cx-W,ya-H)),((cx,ya),(cx+W,ya-H)),((cx-W,ya-H),(cx+W,ya-H))):
        dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=outline,width=3*S)
def dashline(dd,x0,x1,y,col=GOLD):
    x=x0
    while x<x1: box(dd,x,y-1,min(7,x1-x),3,fill=col); x+=12
def vdim(dd,x,y0,y1,col=GOLD):
    box(dd,x,y0,3,y1-y0,fill=col)
    for y in (y0,y1-3): box(dd,x-6,y,15,3,fill=col)
def counter(dd,y): box(dd,8,y,296,14,fill=BARC,border=BARD,bw=2)
def cube(dd,x,y,a,col):
    d=a*0.45
    def P(p,c): dd.polygon([(u*S,v*S) for u,v in p],fill=c,outline=DARK,width=2*S)
    dk=tuple(int(c*0.65) for c in col); lt_=tuple(min(255,int(c*1.2)) for c in col)
    P([(x,y),(x+a,y),(x+a,y+a),(x,y+a)],col)
    P([(x,y),(x+d,y-d),(x+a+d,y-d),(x+a,y)],lt_)
    P([(x+a,y),(x+a+d,y-d),(x+a+d,y+a-d),(x+a,y+a)],dk)
def eight(dd,x0,y0,a,t,n=8):
    d=a*0.45; k=0
    for z in (1,0):          # fond puis devant
        for row in (1,0):    # bas puis haut
            for c in (0,1):
                if k<n: cube(dd,x0+c*a+z*d,y0+row*a-z*d,a,JUICE if (z==0 and row==1 and c==0) else STEEL)
                k+=1
HEADS_={'s1':[('Un verre en forme de ',CREAM),('cône',CYAN)],
 's2':[('Rempli jusqu’à ',CREAM),('mi-hauteur',GOLD)],
 's3':[('Le serveur'+NB+': « ',CREAM),('à moitié plein',GOLD),(NB+'! »',CREAM)],
 's4':[('L’inspecteur ',CREAM),('a un doute',CORAL)],
 'q':[('Quelle ',CREAM),('part du verre',GOLD),(' a-t-il reçue'+NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('un huitième',GOLD),(' seulement'+NB+'!',CREAM)],
 'r1':[('Regarde le ',CREAM),('petit cône',GOLD),(' de jus',CREAM)],
 'r2':[('Deux fois ',CREAM),('moins haut',GOLD)],
 'r3':[('Moins ',CREAM),('large',CYAN),(' et moins ',CREAM),('profond',CORAL)],
 'r4':[('2 × 2 × 2 = ',GOLD),('8 fois moins',CREAM)],
 'r5':[('La vraie moitié : aux ',CREAM),('4/5 de la hauteur',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
GY_=296; H=170; W=88
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            insp(dd,62,328,t,5.4); glass(dd,206,GY_,H,W,0.0); counter(dd,330)
            box(dd,226,GY_-2,26,5,fill=GOLD); dd.polygon([(228*S,(GY_-8)*S),(214*S,(GY_+0.5)*S),(228*S,(GY_+9)*S)],fill=GOLD); lbl(dd,270,GY_-9,'POINTE',GOLD,10)
            tagc(dd,cx,364,'UN JUS, S’IL VOUS PLAÎT',GOLD)
        elif key=='s2':
            f=0.5*ease(min(1,lt/1.8))
            if lt<1.8:
                box(dd,152,96,8,GY_-96-H*f,fill=JUICE)
            glass(dd,156,GY_,H,W,f)
            if lt>1.6:
                dashline(dd,40,272,GY_-H*0.5); vdim(dd,268,int(GY_-H*0.5),GY_); vdim(dd,268,GY_-H,int(GY_-H*0.5),CYAN)
                lbl(dd,54,GY_-H*0.5-22,'MILIEU',GOLD,10)
            tagc(dd,cx,364,'PILE À LA MOITIÉ DE LA HAUTEUR',GOLD)
        elif key=='s3':
            glass(dd,206,GY_,H,W,0.5); insp(dd,62,328,t,5.4); counter(dd,330)
            box(dd,12,84,128,34,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            T(dd,'ET VOILÀ !',76,94,16,'press',11,GOLD,align='c')
            tagc(dd,cx,364,'VRAIMENT ?',CORAL)
        elif key=='s4':
            glass(dd,206,GY_,H,W,0.5); insp(dd,76,328,t,6.6); counter(dd,330)
            qm(dd,76,110,t,CORAL,36)
            tagc(dd,cx,364,'IL SORT SA LOUPE',CORAL)
        elif key=='q':
            glass(dd,86,286,150,66,0.5,stem=30)
            for y,txt,col,at_ in ((128,'A : 1/2',CREAM,2.7),(188,'B : 1/4',CYAN,3.5),(248,'C : 1/8',CORAL,4.2)):
                if lt>at_: numcard(dd,230,y,txt,col,13)
            qm(dd,230,88,t,GOLD,22)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,96,1.3)
            numcard(dd,cx,178,'1/8',GOLD,40)
            if lt>0.8: glass(dd,cx,326,70,40,0.5,stem=0)
            if blink(t): star(dd,48,150,t,5); star(dd,264,150,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            glass(dd,156,GY_,H,W,0.5)
            if blink(t):
                for a,b in (((156,GY_),(112,GY_-85)),((156,GY_),(200,GY_-85)),((112,GY_-85),(200,GY_-85))):
                    dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=GOLD,width=5*S)
            lbl(dd,64,268,'PETIT CÔNE',GOLD,10); lbl(dd,250,96,'GRAND CÔNE',CYAN,10)
            tagc(dd,cx,364,'MÊME FORME, EN PLUS PETIT',GOLD)
        elif key=='r2':
            glass(dd,156,GY_,H,W,0.5)
            vdim(dd,44,GY_-H,GY_,CYAN); vdim(dd,268,GY_-85,GY_,GOLD)
            dashline(dd,200,262,GY_-85)
            lbl(dd,58,330,'HAUTEUR 2',CYAN,10); lbl(dd,254,330,'HAUTEUR 1',GOLD,10)
            tagc(dd,cx,364,'PREMIÈRE DIVISION PAR 2',GOLD)
        elif key=='r3':
            lbl(dd,cx,96,'LA SURFACE, VUE DE DESSUS',CREAM,10)
            disc(dd,cx,216,88,rgb('#1C2A4A'),GLASS,3); disc(dd,cx,216,44,JUICE,JUICEL,3)
            box(dd,cx-88,215,176,3,fill=CYAN); box(dd,cx-44,214,88,6,fill=GOLD)
            if lt>1.0:
                box(dd,cx-2,128,3,176,fill=CORAL); box(dd,cx-3,172,6,88,fill=GOLD)
            lbl(dd,cx,314,'LARGEUR ÷ 2',CYAN,10)
            if lt>1.0: lbl(dd,cx,336,'PROFONDEUR ÷ 2',CORAL,10)
            tagc(dd,cx,364,'DEUX AUTRES DIVISIONS PAR 2',CYAN)
        elif key=='r4':
            numcard(dd,cx,96,'2 x 2 x 2 = 8',GOLD,15)
            n=min(8,1+int(lt*6))
            eight(dd,84,208,60,t,n)
            tagc(dd,cx,364,'1 PETIT SUR 8',GOLD)
        elif key=='r5':
            f=0.5+0.294*ease(min(1,max(0,(lt-1.2)/1.8)))
            glass(dd,156,GY_,H,W,f)
            dashline(dd,40,272,GY_-85,CREAM); lbl(dd,48,GY_-85+6,'1/8',CREAM,10)
            if lt>2.8:
                dashline(dd,40,272,GY_-H*0.794); lbl(dd,48,GY_-H*0.794-22,'MOITIÉ',GOLD,10)
                vdim(dd,268,int(GY_-H*0.794),GY_)
            tagc(dd,cx,364,'PRESQUE AUX 4/5 DE HAUT',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#098'
    def fn(lay,dd):
        T(dd,'À MOITIÉ PLEIN ?',SW/2,6,48,'anton',38,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'VRAIMENT ?',SW/2,52,54,'anton',48,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        glass(dd,196,296,166,86,0.5); insp(dd,62,336,t,6.0); counter(dd,336)
        dashline(dd,108,290,296-83,GOLD if int(t*4)%2==0 else CREAM)
        T(dd,'?',196,146+math.sin((t-1.0)*9)*5,40,'press',34,CORAL,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TON ŒIL TE TROMPE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#099','ENVOIE-LA À QUELQU’UN')
