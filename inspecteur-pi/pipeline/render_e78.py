from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re
B.NUM='#078'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def lerpc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def cardn(dd,cx,y,txt,col=GOLD,size=22,dim=False): return numcard(dd,cx,y,txt,col,size,dim=dim)
def ln(dd,x1,y1,x2,y2,col,w=3): dd.line([(x1*S,y1*S),(x2*S,y2*S)],fill=col,width=int(w*S))

CRUST=rgb('#C98B3C'); CHEESE=rgb('#FFD66B'); PEP=rgb('#C93A2E')
def pizza(dd,x,y,r,sq=False):
    disc(dd,x+3,y+3,r+2,BLACK); disc(dd,x,y,r+2,DARK); disc(dd,x,y,r,CRUST); disc(dd,x,y,r*0.84,CHEESE)
    for a,d in ((0.3,.52),(1.7,.55),(2.9,.45),(4.1,.58),(5.3,.48),(0,0)):
        disc(dd,x+math.cos(a)*r*d,y+math.sin(a)*r*d,r*0.12,PEP)
def duo(dd,t,l1=True,right=True,hl=None):
    pizza(dd,72,216,57)
    if right: pizza(dd,236,172,41); pizza(dd,236,264,41)
    if l1: lbl(dd,72,294,'1 DE 30 CM',GOLD,10)
    if right: lbl(dd,236,314,'2 DE 20 CM',CYAN,10)
def hdim(dd,x1,x2,y,txt,col):
    ln(dd,x1,y,x2,y,col,2.5); ln(dd,x1,y-6,x1,y+6,col,2.5); ln(dd,x2,y-6,x2,y+6,col,2.5); lbl(dd,(x1+x2)/2,y+8,txt,col,10)
def sqr(dd,cx,cy,side,col,txt):
    box(dd,cx-side/2,cy-side/2,side,side,fill=CARD,border=col,bw=3,shadow=(4,4,BLACK)); T(dd,txt,cx,cy-9,20,'press',15,col,align='c')
def bars2(dd,p=1.0):
    for y,n,v,c,l in ((148,900,'900',GOLD,'LA GRANDE'),(244,800,'800',CYAN,'LES 2 PETITES')):
        w=220*n/900*p; box(dd,24,y,w,36,fill=c,border=DARK,bw=3,shadow=(4,4,BLACK)); lbl(dd,86,y+42,l,c,10)
        T(dd,v,28+w+30,y+10,18,'press',14,c,align='c')
HEADS_={'s1':[('Une ',CREAM),('pizza',GOLD),(' ou ',CREAM),('deux',CYAN),('\u00a0? Tu vas ',CREAM),('perdre',CORAL),('\u00a0!',CREAM)],
 's2':[('L’inspecteur a très ',CREAM),('faim',CORAL)],
 's3':[('Même ',CREAM),('prix',GOLD),(' : il choisit',CREAM)],
 's4':[('Une grande de ',CREAM),('30\u00a0cm',GOLD)],
 's5':[('Ou deux petites de ',CREAM),('20\u00a0cm',CYAN)],
 's6':[('Même pâte, même ',CREAM),('épaisseur',GOLD)],
 's7':[('20 + 20 = 40,',CYAN),(' plus que ',CREAM),('30\u00a0?',GOLD)],
 'q':[('Quel choix donne le ',CREAM),('plus à manger',GOLD),('\u00a0?',CREAM)],
 'r0':[('La réponse : ',CREAM),('la grande',GOLD),('\u00a0!',CREAM)],
 'r1':[('Pas une ',CREAM),('largeur',CORAL)],
 'r2':[('Une pizza, c’est une ',CREAM),('surface',GOLD)],
 'r3':[('Elle suit le ',CREAM),('carré',CYAN),(' de la largeur',CREAM)],
 'r4':[('30 × 30 = ',CREAM),('900',GOLD)],
 'r5':[('20 × 20 = ',CREAM),('400',CYAN)],
 'r6':[('Les deux petites : ',CREAM),('800',CYAN)],
 'r7':[('900',GOLD),(' contre ',CREAM),('800',CYAN)],
 'r8':[('La grande : ',CREAM),('+12,5\u00a0%',GOLD),(' de pizza',CREAM)],
 'r9':[('Envoie-la !',CREAM)]}
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^(\u00a0[?!]|,)',tx)
        if m and out:
            out[-1]=(out[-1][0]+m.group(1),out[-1][1]); tx=tx[m.end():]
        if tx: out.append((tx,c))
    return out
HEADS={k:_glue(v) for k,v in HEADS_.items()}
STORY=('s1','s2','s3','s4','s5','s6','s7','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            duo(dd,t); T(dd,'OU',162,208,20,'press',14,CREAM,align='c',shadow=(3,3,BLACK)); tagc(dd,cx,364,'LAQUELLE CHOISIS-TU ?',CORAL)
        elif key=='s2':
            insp(dd,86,300,t,6.0); pizza(dd,228,214,54); qm(dd,160,120,t,CORAL,30); tagc(dd,cx,364,'AU RESTAURANT',CYAN)
        elif key=='s3':
            duo(dd,t,False,True); cardn(dd,78,296,'MÊME PRIX',GOLD,11); tagc(dd,cx,364,'DEUX CHOIX, UN SEUL PRIX',GOLD)
        elif key=='s4':
            pizza(dd,cx,208,80); hdim(dd,cx-80,cx+80,306,'30 CM',GOLD); tagc(dd,cx,364,'LA GRANDE',GOLD)
        elif key=='s5':
            for x in (92,220): pizza(dd,x,208,53)
            hdim(dd,39,145,292,'20 CM',CYAN); hdim(dd,167,273,292,'20 CM',CYAN); tagc(dd,cx,364,'LES DEUX PETITES',CYAN)
        elif key=='s6':
            duo(dd,t); cardn(dd,cx+4,108,'=',GOLD,16) if False else None; tagc(dd,cx,364,'MÊME PÂTE, MÊME ÉPAISSEUR',GOLD)
        elif key=='s7':
            for x in (92,220): pizza(dd,x,176,53)
            cardn(dd,cx,248,'40 CM',CYAN,20); cardn(dd,cx,308,'> 30 CM ?',CORAL,12); tagc(dd,cx,364,'ÇA SEMBLE ÉVIDENT...',CORAL)
        elif key=='q':
            duo(dd,t); qm(dd,160,194,t,CORAL,30); tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            pizza(dd,cx,204,80); cardn(dd,cx,300,'LA GRANDE !',GOLD,16)
            if blink(t): star(dd,36,180,t,5); star(dd,276,180,t+1,5)
            tagc(dd,cx,364,'TOUTE SEULE ELLE GAGNE',GOLD)
        elif key=='r1':
            pizza(dd,cx,196,70); hdim(dd,cx-70,cx+70,284,'LARGEUR',CORAL); tagc(dd,cx,364,'LA LARGEUR TROMPE',CORAL)
        elif key=='r2':
            pizza(dd,cx,212,80); ln(dd,cx-92,212,cx-92,212,GOLD); cardn(dd,cx,306,'SURFACE',GOLD,16); tagc(dd,cx,364,'ON MANGE UNE SURFACE',GOLD)
        elif key=='r3':
            box(dd,cx-82,126,164,164,fill=None,border=CYAN,bw=4); pizza(dd,cx,208,76); cardn(dd,cx,306,'LARGEUR × LARGEUR',CYAN,9); tagc(dd,cx,364,'LE CARRÉ DE LA LARGEUR',CYAN)
        elif key=='r4':
            sqr(dd,cx,210,150,GOLD,'900'); lbl(dd,cx,298,'30 × 30',GOLD,12); tagc(dd,cx,364,'LA GRANDE : 900',GOLD)
        elif key=='r5':
            sqr(dd,cx,210,100,CYAN,'400'); lbl(dd,cx,298,'20 × 20',CYAN,12); tagc(dd,cx,364,'UNE PETITE : 400',CYAN)
        elif key=='r6':
            sqr(dd,92,200,100,CYAN,'400'); sqr(dd,220,200,100,CYAN,'400'); cardn(dd,cx,288,'= 800',CYAN,18); tagc(dd,cx,364,'SEULEMENT 800',CYAN)
        elif key=='r7':
            bars2(dd,min(1,0.2+lt*1.2)); tagc(dd,cx,364,'LA GRANDE GAGNE',GOLD)
        elif key=='r8':
            pizza(dd,cx,184,60); cardn(dd,cx,264,'+12,5 %',GOLD,22); lbl(dd,cx,326,'900 / 800 = 1,125',CREAM,10); tagc(dd,cx,364,'DE PIZZA EN PLUS',GOLD)
        elif key=='r9':
            bx=cx-46; by=150; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            if blink(t): arrow_r(dd,cx-20,262,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#078'
    def fn(lay,dd):
        duo(dd,t); T(dd,'OU',162,208,20,'press',14,CREAM,align='c',shadow=(3,3,BLACK))
        T(dd,'UNE PIZZA OU DEUX ?',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TU VAS PERDRE !',SW/2,48,36,'anton',26,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="30 CM OU 2 × 20 CM ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#079','ENVOIE-LA À QUELQU’UN')
