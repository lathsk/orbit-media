from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re
B.NUM='#079'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def lerpc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def cardn(dd,cx,y,txt,col=GOLD,size=22,dim=False): return numcard(dd,cx,y,txt,col,size,dim=dim)
def ln(dd,x1,y1,x2,y2,col,w=3): dd.line([(x1*S,y1*S),(x2*S,y2*S)],fill=col,width=int(w*S))


def card(dd,cx,y,txt,col=GOLD,size=22,w=None):
    w=w or len(txt)*size+26; h=size+22
    box(dd,cx-w/2,y,w,h,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,cx,y+11,size+4,'press',size,col,align='c')
def double(dd,y,size=34):
    cx=SW/2; w=size*6+34; h=size+30
    box(dd,cx-w/2,y,w,h,fill=CARD,border=CREAM,bw=3,shadow=(4,4,BLACK))
    T(dd,'482',cx-size*1.5,y+15,size+4,'press',size,GOLD,align='c'); T(dd,'482',cx+size*1.5,y+15,size+4,'press',size,CYAN,align='c')
def steps(dd,n,res=False):
    double(dd,104,28)
    for i,v in enumerate(('÷ 7','÷ 11','÷ 13')[:n]):
        card(dd,SW/2,176+i*54,v,CORAL if i==n-1 else CREAM,20,150)
HEADS_={'s1':[('Je devine ton ',CREAM),('résultat',GOLD),(' sans calculer !',CREAM)],
 's2':[('Choisis un nombre à ',CREAM),('3 chiffres',GOLD)],
 's3':[('Par exemple : ',CREAM),('482',GOLD)],
 's4':[('Écris-le ',CREAM),('deux fois',CYAN),(' de suite',CREAM)],
 's5':[('Divise-le par ',CREAM),('7',CORAL)],
 's6':[('Puis par ',CREAM),('11',CORAL)],
 's7':[('Puis par ',CREAM),('13',CORAL)],
 's8':[('Ça devrait tomber ',CREAM),('de travers',CORAL),('...',CREAM)],
 's9':[('Pourtant : ',CREAM),('ton nombre',GOLD),(' de départ !',CREAM)],
 'q':[('Quel est le ',CREAM),('secret',GOLD),(' ?',CREAM)],
 'r0':[('La réponse : le nombre ',CREAM),('1001',GOLD)],
 'r1':[('L’écrire 2 fois, c’est ',CREAM),('×\u00a01001',GOLD)],
 'r2':[('482 000 ',GOLD),('+ ',CREAM),('482',CYAN)],
 'r3':[('1001',GOLD),(' = 7 × 11 × 13',CREAM)],
 'r4':[('× 1001, puis ',CREAM),('÷ 1001',CORAL)],
 'r5':[('Tout ',CREAM),('s’annule',GOLD),(' !',CREAM)],
 'r6':[('Enregistre-la !',CREAM)]}
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^(\u00a0[?!]|,)',tx)
        if m and out:
            out[-1]=(out[-1][0]+m.group(1),out[-1][1]); tx=tx[m.end():]
        if tx: out.append((tx,c))
    return out
HEADS={k:_glue(v) for k,v in HEADS_.items()}

STORY=('s1','s2','s3','s4','s5','s6','s7','s8','s9','q')
def hook(dd,t):
    double(dd,108,38); card(dd,SW/2,196,'÷7  ÷11  ÷13',CORAL,17,280)
    T(dd,'= ?',SW/2,262,60,'press',50,GOLD,align='c',shadow=(4,4,BLACK))
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1': hook(dd,t); tagc(dd,cx,364,'UN TOUR À TESTER',GOLD)
        elif key=='s2':
            for i in range(3): card(dd,cx-76+i*76,150,'?',[GOLD,CYAN,CORAL][i],36,62)
            insp(dd,cx,GY-6,t,4.2); tagc(dd,cx,364,'N’IMPORTE LEQUEL',CYAN)
        elif key=='s3':
            for i,v in enumerate('482'): card(dd,cx-76+i*76,172,v,GOLD,36,62)
            tagc(dd,cx,364,'UN EXEMPLE',GOLD)
        elif key=='s4':
            card(dd,cx,128,'482',GOLD,30)
            if lt>0.5: arrow_d(dd,cx,190,30,CREAM); double(dd,232,36)
            tagc(dd,cx,364,'6 CHIFFRES',CYAN)
        elif key in ('s5','s6','s7'):
            n=int(key[1])-4; steps(dd,n); tagc(dd,cx,364,'DIVISION %d SUR 3'%n,CORAL)
        elif key=='s8':
            steps(dd,3); T(dd,'?',34,200,44,'press',34,CORAL,align='c',shadow=(3,3,BLACK)); T(dd,'?',278,230,44,'press',34,GOLD,align='c',shadow=(3,3,BLACK))
            tagc(dd,cx,364,'DES VIRGULES ? DES RESTES ?',CORAL)
        elif key=='s9':
            card(dd,cx,112,'482482',CREAM,24); card(dd,cx,170,'÷7 ÷11 ÷13',CORAL,17,230); arrow_d(dd,cx,220,26,CREAM)
            card(dd,cx,260,'482',GOLD,46)
            if blink(t): star(dd,50,292,t,5); star(dd,262,292,t+1,5)
            tagc(dd,cx,364,'PILE, SANS AUCUN RESTE',GOLD)
        elif key=='q':
            double(dd,108,34); insp(dd,cx,318,t,5.0); qm(dd,52,200,t,CORAL,34); qm(dd,260,200,t+0.4,GOLD,34)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            card(dd,cx,160,'1001',GOLD,50); insp(dd,cx,342,t,3.4)
            if blink(t): star(dd,18,132,t,5); star(dd,294,132,t+1,5)
            tagc(dd,cx,364,'LE NOMBRE CACHÉ',GOLD)
        elif key=='r1':
            card(dd,cx,120,'482',GOLD,30); card(dd,cx,184,'× 1001',CORAL,24); arrow_d(dd,cx,238,28,CREAM); double(dd,276,34)
            tagc(dd,cx,364,'LA MÊME CHOSE',CYAN)
        elif key=='r2':
            card(dd,cx,116,'482000',GOLD,28,230); card(dd,cx,176,'+    482',CYAN,28,230); vline(dd,40,SW-40,240); card(dd,cx,258,'482482',CREAM,28,230)
            tagc(dd,cx,364,'MILLE FOIS, PLUS UNE FOIS',CYAN)
        elif key=='r3':
            card(dd,cx,124,'1001',GOLD,40); arrow_d(dd,cx,196,32,CREAM)
            for i,v in enumerate(('7','11','13')):
                card(dd,cx-96+i*96,242,v,CORAL,28,70)
            for x in (cx-48,cx+48): T(dd,'×',x,256,24,'press',20,CREAM,align='c')
            tagc(dd,cx,364,'EXACTEMENT 1001',GOLD)
        elif key=='r4':
            card(dd,cx,112,'482',GOLD,28); card(dd,cx,176,'× 1001',CYAN,24,190); card(dd,cx,234,'÷ 1001',CORAL,24,190)
            card(dd,cx,296,'÷7 ÷11 ÷13',CREAM,13,190); tagc(dd,cx,364,'ON FAIT, PUIS ON DÉFAIT',CYAN)
        elif key=='r5':
            card(dd,cx,116,'× 1001',CYAN,24,190); card(dd,cx,174,'÷ 1001',CORAL,24,190)
            if lt>0.25:
                for y in (138,196): ln(dd,50,y+12,262,y-12,RED,5)
            card(dd,cx,262,'482',GOLD,42); tagc(dd,cx,364,'IL RESTE TON NOMBRE',GOLD)
        elif key=='r6':
            box(dd,cx-34,140,68,96,fill=GOLD,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.polygon([((cx-22)*S,237*S),(cx*S,212*S),((cx+22)*S,237*S)],fill=CARD)
            card(dd,cx,270,'482482',CREAM,18); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#079'
    def fn(lay,dd):
        double(dd,116,38); card(dd,SW/2,204,'÷7  ÷11  ÷13',CORAL,17,280)
        T(dd,'= ?',SW/2,268,60,'press',50,GOLD,align='c',shadow=(4,4,BLACK))
        T(dd,'JE DEVINE TON',SW/2,14,36,'anton',26,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'RÉSULTAT !',SW/2,48,36,'anton',28,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="SANS CALCULER, VRAIMENT"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#080','ENREGISTRE CETTE ÉNIGME')
