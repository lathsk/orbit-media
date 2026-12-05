from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re
B.NUM='#081'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB=' '
K=24.0
GOLDF=rgb('#FFD23F'); CYANF=CYAN
def poly(dd,pts,fill=None,col=CREAM,w=3):
    p=[(x*S,y*S) for x,y in pts]
    if fill: dd.polygon(p,fill=fill)
    dd.line(p+[p[0],p[1]],fill=col,width=int(w*S),joint='curve')
def num(dd,x,y,txt,col=CREAM,size=18):
    box(dd,x-size*len(txt)/2-5,y-4,size*len(txt)+10,size+9,fill=CARD)
    T(dd,txt,x,y,size+3,'press',size,col,align='c')
def triA(dd,cx,top,k=K,col=GOLD,fill=None,dims=True,split=False,hlbase=False):
    L=(cx-3*k,top+4*k); R_=(cx+3*k,top+4*k); A=(cx,top); M=(cx,top+4*k)
    if split:
        poly(dd,[A,L,M],fill=rgb('#7A5C12'),col=GOLD); poly(dd,[A,M,R_],fill=rgb('#1D5566'),col=CYAN)
    else: poly(dd,[A,L,R_],fill=fill or rgb('#2A3466'),col=col,w=4)
    if hlbase: ln_(dd,L,R_,CORAL,7)
    if dims:
        num(dd,cx-1.5*k-26,top+2*k-18,'5'); num(dd,cx+1.5*k+26,top+2*k-18,'5')
        num(dd,cx,top+4*k+8,'6',CORAL if hlbase else CREAM)
def triB(dd,cx,top,k=K,col=CYAN,fill=None,dims=True,split=False,hlbase=False):
    L=(cx-4*k,top+3*k); R_=(cx+4*k,top+3*k); A=(cx,top); M=(cx,top+3*k)
    if split:
        poly(dd,[A,L,M],fill=rgb('#7A5C12'),col=GOLD); poly(dd,[A,M,R_],fill=rgb('#1D5566'),col=CYAN)
    else: poly(dd,[A,L,R_],fill=fill or rgb('#2A3466'),col=col,w=4)
    if hlbase: ln_(dd,L,R_,CORAL,7)
    if dims:
        num(dd,cx-2*k-18,top+1.5*k-22,'5'); num(dd,cx+2*k+18,top+1.5*k-22,'5')
        num(dd,cx,top+3*k+8,'8',CORAL if hlbase else CREAM)
def ln_(dd,a,b,col,w=3): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def pair(dd,t,split=False,hl=False,y=0):
    triA(dd,SW/2,98+y,split=split,hlbase=hl); triB(dd,SW/2,240+y,split=split,hlbase=hl)
HEADS_={'s1':[('2 triangles en ',CREAM),('carton',GOLD)],
 's2':[('Le premier : ',CREAM),('5, 5 et 6 cm',GOLD)],
 's3':[('Le second : ',CREAM),('5, 5 et 8 cm',CYAN)],
 's4':[('2 côtés ',CREAM),('identiques',GOLD)],
 's5':[('Le 3e est bien ',CREAM),('plus long',CORAL)],
 'q':[('La plus grande ',CREAM),('surface',GOLD),(NB+'?',CREAM)],
 's6':[('Le 1, le 2 ou ',CREAM),('aucun',CORAL),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('aucun',GOLD),(NB+'!',CREAM)],
 'r1':[('Exactement la ',CREAM),('même surface',GOLD)],
 'r2':[('Coupe chaque triangle ',CREAM),('en deux',CORAL)],
 'r3':[('Le premier : ',CREAM),('3, 4 et 5',GOLD)],
 'r4':[('Le second : ',CREAM),('3, 4 et 5',CYAN),(' aussi',CREAM),(NB+'!',CREAM)],
 'r5':[('Mêmes morceaux, ',CREAM),('autrement',GOLD)],
 'r6':[('Chaque morceau : ',CREAM),('6 cm²',GOLD)],
 'r7':[('Donc ',CREAM),('12 partout',GOLD),(NB+'!',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q','s6')
def piece(dd,cx,cy,ang,col,edge,k):
    # morceau 3-4-5 centré, tourné de ang
    pts=[(-1.0,-8/3),(-1.0,4/3),(2.0,4/3)]
    c,s=math.cos(ang),math.sin(ang)
    poly(dd,[(cx+(x*c-y*s)*k,cy+(x*s+y*c)*k) for x,y in pts],fill=col,col=edge)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            insp(dd,cx,252,t,6.0); triA(dd,70,262,k=18,dims=False); triB(dd,230,280,k=17,dims=False); tagc(dd,cx,364,'DÉCOUPÉS PAR L’INSPECTEUR',GOLD)
        elif key=='s2':
            triA(dd,cx,128,k=44); tagc(dd,cx,364,'TRIANGLE 1',GOLD)
        elif key=='s3':
            triB(dd,cx,146,k=34); tagc(dd,cx,364,'TRIANGLE 2',CYAN)
        elif key=='s4':
            pair(dd,t); tagc(dd,cx,364,'5 ET 5 DANS LES DEUX',GOLD)
        elif key=='s5':
            pair(dd,t,hl=True); tagc(dd,cx,364,'6 CM CONTRE 8 CM',CORAL)
        elif key=='q':
            pair(dd,t); qm(dd,36,170,t,GOLD,30); qm(dd,276,170,t+0.4,CORAL,30); tagc(dd,cx,364,'QUELLE SURFACE GAGNE ?',GOLD)
        elif key=='s6':
            pair(dd,t); num(dd,34,140,'1',GOLD,24); num(dd,34,266,'2',CYAN,24)
            tagc(dd,cx,364,'OU AUCUN DES DEUX ?',CORAL)
        elif key=='r0':
            T(dd,'=',cx,176,64,'press',54,GOLD,align='c',shadow=(4,4,BLACK))
            triA(dd,cx,84,k=20,dims=False); triB(dd,cx,260,k=22,dims=False)
            if blink(t): star(dd,50,200,t,5); star(dd,262,200,t+1,5)
            tagc(dd,cx,364,'NI LE 1, NI LE 2',GOLD)
        elif key=='r1':
            pair(dd,t); T(dd,'=',44,192,40,'press',34,GOLD,align='c'); T(dd,'=',268,192,40,'press',34,GOLD,align='c'); tagc(dd,cx,364,'ÉGALITÉ PARFAITE',GOLD)
        elif key=='r2':
            pair(dd,t,split=True)
            for y0,y1 in ((92,194),(232,308)):
                for y in range(y0,y1,12): box(dd,cx-2,y,4,7,fill=CORAL)
            tagc(dd,cx,364,'PAR LE MILIEU',CORAL)
        elif key=='r3':
            k=44; top=122; triA(dd,cx,top,k=k,split=True,dims=False)
            num(dd,cx-1.5*k,top+4*k+10,'3',GOLD); num(dd,cx+1.5*k,top+4*k+10,'3',CYAN)
            num(dd,cx,top+2*k+20,'4'); num(dd,cx-1.5*k-26,top+2*k-18,'5'); num(dd,cx+1.5*k+26,top+2*k-18,'5')
            tagc(dd,cx,364,'DEUX MORCEAUX IDENTIQUES',GOLD)
        elif key=='r4':
            k=34; top=146; triB(dd,cx,top,k=k,split=True,dims=False)
            num(dd,cx-2*k,top+3*k+10,'4',GOLD); num(dd,cx+2*k,top+3*k+10,'4',CYAN)
            num(dd,cx,top+1.5*k+10,'3'); num(dd,cx-2*k-18,top+1.5*k-24,'5'); num(dd,cx+2*k+18,top+1.5*k-24,'5')
            tagc(dd,cx,364,'ENCORE LES MÊMES MORCEAUX',CYAN)
        elif key=='r5':
            p=ease(min(1,max(0,(lt-0.4)/1.1)))
            lbl(dd,cx,92,'UN MORCEAU DU 1',GOLD,11)
            piece(dd,cx,170,0,rgb('#7A5C12'),GOLD,20)
            lbl(dd,cx,212,'TOURNÉ = MORCEAU DU 2',CYAN,11)
            piece(dd,cx,291,p*math.pi/2,rgb('#1D5566'),CYAN,20)
            tagc(dd,cx,364,'ON LE TOURNE, C’EST TOUT',GOLD)
        elif key=='r6':
            k=40; x=cx-1.5*k; y=130
            poly(dd,[(x,y),(x,y+4*k),(x+3*k,y+4*k)],fill=rgb('#7A5C12'),col=GOLD)
            num(dd,x-20,y+2*k,'4'); num(dd,x+1.5*k,y+4*k+10,'3'); num(dd,cx+96,174,'6',GOLD,40); T(dd,'cm²',cx+96,226,24,'grot7',22,GOLD,align='c')
            tagc(dd,cx,364,'LA MOITIÉ D’UN RECTANGLE',GOLD)
        elif key=='r7':
            triA(dd,84,122,k=17,split=True,dims=False); triB(dd,226,139,k=17,split=True,dims=False)
            numcard(dd,84,222,'12',GOLD,34); numcard(dd,226,222,'12',CYAN,34)
            T(dd,'cm²',84,294,24,'grot7',20,GOLD,align='c'); T(dd,'cm²',226,294,24,'grot7',20,CYAN,align='c')
            tagc(dd,cx,364,'6 + 6 DANS CHACUN',GOLD)
        elif key=='r8':
            bx=cx-32; by=130
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+96)*S),((bx+32)*S,(by+72)*S),(bx*S,(by+96)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.2); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#081'
    def fn(lay,dd):
        triA(dd,SW/2,100,k=26); triB(dd,SW/2,246,k=23)
        qm(dd,40,180,t,CORAL,36); qm(dd,272,180,t+0.4,GOLD,36)
        T(dd,'QUEL TRIANGLE EST',SW/2,12,36,'anton',28,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE PLUS GRAND ?',SW/2,48,40,'anton',32,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="L’ŒIL SE FAIT PIÉGER"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#082','ENREGISTRE L’ÉNIGME')
