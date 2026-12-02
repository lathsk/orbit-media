from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
B.NUM='#076'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def lerpc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def cardn(dd,cx,y,txt,col=GOLD,size=22,dim=False): return numcard(dd,cx,y,txt,col,size,dim=dim)
def ln(dd,x1,y1,x2,y2,col,w=3): dd.line([(x1*S,y1*S),(x2*S,y2*S)],fill=col,width=int(w*S))

WATER=rgb('#1E4F8F'); WATERL=rgb('#2C6BB8'); PADC=rgb('#3FA45B'); PADD=rgb('#216B38')
LX,LY,LW,LH=36,152,240,134
POS=[(LX+22+i*29,LY+17+j*34) for j in range(4) for i in range(8)]
def lake(dd,n=0,full=False,t=0.0,y=LY,h=LH):
    box(dd,LX,y,LW,h,fill=WATER,border=DARK,bw=3,shadow=(4,4,BLACK))
    for i in range(3): ln(dd,LX+20+i*70,y+h-14,LX+44+i*70,y+h-14,WATERL,2)
    nn=32 if full else n
    for i in range(min(nn,32)):
        px,py=POS[i]; pad(dd,px,py+(y-LY)*h/LH*0,9)
def pad(dd,x,y,r=9):
    disc(dd,x,y,r+2,DARK); disc(dd,x,y,r,PADC); disc(dd,x,y,r-4,PADD,None,0)
    disc(dd,x,y,r-4,PADC)
    dd.polygon([(x*S,y*S),((x+r)*S,(y-3)*S),((x+r)*S,(y+3)*S)],fill=WATER)
def padrow(dd,cx,y,n,r=10,gap=30):
    x0=cx-(n-1)*gap/2
    for i in range(n): pad(dd,x0+i*gap,y,r)
HEADS={'s1':[('Deux ',CREAM),('nénuphars',GRN),(' au lieu d’un : ',CREAM),('quelle différence',GOLD),(' ?',CREAM)],
 's2':[('Chaque jour, il ',CREAM),('double',GOLD),(' sa ',CREAM),('surface',CYAN)],
 's3':[('Seul : le lac couvert en ',CREAM),('48 jours',CORAL)],
 's4':[('Maintenant, on en pose ',CREAM),('deux',GOLD)],
 's5':[('Dès le ',CREAM),('premier jour',CYAN)],
 's6':[('Deux fois plus vite : ',CREAM),('24 jours',CORAL),(' ?',CREAM)],
 's7':[('Attention au ',CREAM),('piège',CORAL),(' !',CREAM)],
 'q':[('Le lac est couvert en ',CREAM),('combien',GOLD),(' de jours ?',CREAM)],
 'r0':[('La réponse : ',CREAM),('47 jours',GOLD)],
 'r1':[('Un seul jour de ',CREAM),('moins',CORAL)],
 'r2':[('1 jour',CYAN),(' pour devenir ',CREAM),('2',GOLD)],
 'r3':[('2 nénuphars',GRN),(' = ',CREAM),('1 jour d’avance',GOLD)],
 'r4':[('47 jours,',GOLD),(' pas ',CREAM),('24',CORAL)],
 'r5':[('La veille : lac à ',CREAM),('moitié',CYAN)],
 'r6':[('La moitié du travail : le ',CREAM),('dernier jour',GOLD)],
 'r7':[('Envoie-la !',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','s7','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            lake(dd,2); qm(dd,cx,296,t,CORAL,30)
            cardn(dd,cx-62,102,'1',CYAN,14); T(dd,'OU',cx,110,20,'press',14,CREAM,align='c'); cardn(dd,cx+62,102,'2',CORAL,14)
            tagc(dd,cx,364,'UN OU DEUX NÉNUPHARS ?',GOLD)
        elif key=='s2':
            padrow(dd,cx-104,190,1,12); T(dd,'x2',cx-72,176,24,'press',14,CREAM,align='c')
            padrow(dd,cx-24,190,2,12,30); T(dd,'x2',cx+22,176,24,'press',14,CREAM,align='c')
            padrow(dd,cx+82,174,2,11,30); padrow(dd,cx+82,206,2,11,30)
            lbl(dd,cx-104,232,'JOUR 1',CYAN,9); lbl(dd,cx-24,232,'JOUR 2',CYAN,9); lbl(dd,cx+82,236,'JOUR 3',CYAN,9)
            tagc(dd,cx,364,'ELLE DOUBLE CHAQUE JOUR',CYAN)
        elif key=='s3':
            n=int(min(32,1+lt*14)); lake(dd,n,full=(lt>2.2))
            cardn(dd,cx,300,'48 JOURS',CORAL,14)
            tagc(dd,cx,364,'TOUT LE LAC EN 48 JOURS',CORAL)
        elif key=='s4':
            lake(dd,2); cardn(dd,cx,300,'2 NÉNUPHARS',GOLD,12)
            tagc(dd,cx,364,'ON EN POSE DEUX',GOLD)
        elif key=='s5':
            lake(dd,2); lbl(dd,cx,104,'JOUR 1',CYAN,12); cardn(dd,cx,300,'DÈS LE DÉPART',CYAN,12)
            tagc(dd,cx,364,'DÈS LE PREMIER JOUR',CYAN)
        elif key=='s6':
            lake(dd,2); cardn(dd,cx-84,100,'48',CYAN,14); T(dd,'/ 2',cx,108,20,'press',14,CREAM,align='c'); cardn(dd,cx+84,100,'24 ?',CORAL,14)
            cardn(dd,cx,300,'DEUX FOIS PLUS VITE ?',GOLD,10)
            tagc(dd,cx,364,'DEUX FOIS PLUS VITE ?',GOLD)
        elif key=='s7':
            dd.polygon([((cx)*S,128*S),((cx+56)*S,226*S),((cx-56)*S,226*S)],fill=GOLD)
            dd.polygon([((cx)*S,142*S),((cx+44)*S,218*S),((cx-44)*S,218*S)],fill=rgb('#10142A'))
            T(dd,'!',cx,166,44,'press',34,GOLD,align='c')
            if blink(t): star(dd,50,170,t,5); star(dd,262,170,t+1,5)
            lbl(dd,cx,262,'UN PIÈGE SE CACHE',CORAL,10)
            tagc(dd,cx,364,'ATTENTION AU PIÈGE',CORAL)
        elif key=='q':
            lake(dd,2); qm(dd,cx,296,t,CORAL,30); lbl(dd,cx,106,'? JOURS',GOLD,12)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            cardn(dd,cx,150,'47 JOURS',GOLD,22)
            if blink(t): star(dd,26,172,t,4); star(dd,286,172,t+1,4)
            padrow(dd,cx,262,2,12,34)
            tagc(dd,cx,364,'QUARANTE-SEPT JOURS',GOLD)
        elif key=='r1':
            cardn(dd,cx-62,150,'48',CORAL,24); cardn(dd,cx+62,150,'47',GOLD,24)
            lbl(dd,cx-62,214,'UN SEUL',CORAL,10); lbl(dd,cx+62,214,'DEUX',GOLD,10)
            T(dd,'-1',cx,262,36,'press',26,GRN,align='c',shadow=(4,4,BLACK))
            tagc(dd,cx,364,'UN SEUL JOUR DE MOINS',CORAL)
        elif key=='r2':
            padrow(dd,cx-70,200,1,16); arrow_r(dd,cx-30,200,60,CREAM); padrow(dd,cx+66,200,2,14,40)
            lbl(dd,cx-70,244,'JOUR 1',CYAN,9); lbl(dd,cx+66,244,'JOUR 2',CYAN,9)
            cardn(dd,cx,128,'+ 1 JOUR',GOLD,16)
            tagc(dd,cx,364,'UN JOUR POUR DEVENIR DEUX',CYAN)
        elif key=='r3':
            padrow(dd,cx-84,170,1,12); arrow_r(dd,cx-60,170,40,CREAM); padrow(dd,cx-8,170,2,12,32)
            lbl(dd,cx-84,200,'SEUL',CYAN,9); lbl(dd,cx-8,200,'JOUR 2',CYAN,9)
            T(dd,'=',cx+48,160,28,'press',22,GOLD,align='c'); padrow(dd,cx+84,170,2,10,26)
            lbl(dd,cx+84,200,'À DEUX',GOLD,9)
            cardn(dd,cx,262,'1 JOUR D’AVANCE',GOLD,13)
            tagc(dd,cx,364,'DEUX = UN JOUR D’AVANCE',GOLD)
        elif key=='r4':
            cardn(dd,cx-76,140,'48-1',CYAN,14); T(dd,'=',cx,150,24,'press',18,CREAM,align='c'); cardn(dd,cx+70,140,'47',GOLD,22)
            cardn(dd,cx,226,'24',DIM,24,dim=True); cross(dd,cx,248,34,7,RED)
            tagc(dd,cx,364,'47, PAS 24',GOLD)
        elif key=='r5':
            lake(dd,16); lbl(dd,cx,104,'LA VEILLE DE LA FIN',CYAN,10)
            cardn(dd,cx,300,'MOITIÉ COUVERT',CORAL,11)
            tagc(dd,cx,364,'LA VEILLE : LAC À MOITIÉ',CORAL)
        elif key=='r6':
            box(dd,40,150,232,34,fill=CARD,border=CREAM,bw=3); box(dd,43,153,113,28,fill=PADC)
            lbl(dd,cx-62,192,'JOUR 47 : MOITIÉ',CYAN,9)
            arrow_d(dd,cx,222,26,CREAM) if lt>0.8 else None
            if lt>1.2: box(dd,40,258,232,34,fill=CARD,border=CREAM,bw=3); box(dd,43,261,226,28,fill=PADC); lbl(dd,cx,300,'JOUR 48 : TOUT LE LAC',CORAL,9)
            tagc(dd,cx,364,'LA MOITIÉ SE FAIT AU DERNIER JOUR',CORAL)
        elif key=='r7':
            bx=cx-46; by=150; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            if blink(t): arrow_r(dd,cx-20,260,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#076'
    def fn(lay,dd):
        lake(dd,2,y=150,h=150) if False else lake(dd,2)
        qm(dd,SW/2,296,t,CORAL,30)
        T(dd,'DEUX NÉNUPHARS, UN LAC',SW/2,14,36,'anton',22,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMBIEN DE JOURS ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="UN SEUL : 48 JOURS. À DEUX ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#077','ENVOIE-LA À QUELQU’UN')
