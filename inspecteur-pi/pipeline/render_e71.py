from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
B.NUM='#071'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def inf(dd,cx,cy,r,col=CYAN,w=3):
    for sg in (-1,1):
        dd.ellipse([(cx+sg*r*0.9-r*0.9)*S,(cy-r*0.9)*S,(cx+sg*r*0.9+r*0.9)*S,(cy+r*0.9)*S],outline=col,width=w*S)
def person(dd,cx,y,i,t=0.0,k=1.0):
    pal=CANDP[i%6]['T']
    disc(dd,cx,y+6*k,5*k,rgb('#F1C39B'),DARK,1)
    box(dd,cx-7*k,y+12*k,14*k,13*k,fill=rgb(pal),border=DARK,bw=1)
def room(dd,cx,y,n,occ=True,col=CYAN,w=34,h=54,i=0,glow=False,t=0.0):
    box(dd,cx-w/2,y,w,h,fill=CARD if occ else rgb('#0B1020'),border=(GRN if glow else col),bw=3 if glow else 2)
    T(dd,str(n),cx,y+4,12,'press',9 if w>=34 else 8,GRN if glow else col,align='c')
    if occ: person(dd,cx,y+22,i,t,w/34)
XS=[36+i*40 for i in range(6)]
def row(dd,y=190,occ=True,hl=(),n=6,dots=True,start=1):
    for i in range(n):
        room(dd,XS[i],y,start+i,occ,GOLD if (start+i) in hl else CYAN,i=i)
    if dots:
        for j in range(3): box(dd,262+j*12,y+26,6,6,fill=CREAM)
def case(dd,x,y):
    box(dd,x-9,y,18,14,fill=rgb('#8A5A2E'),border=DARK,bw=1); box(dd,x-4,y-3,8,3,fill=DARK)
def client(dd,cx,feet,t,i=3,k=2.6,bag=True):
    sorted_man(dd,cx,feet,t,CANDP[i],k)
    if bag: case(dd,cx+16,feet-14)
def hotel(dd,t,cx=SW/2,y=130):
    box(dd,cx-100,y,200,170,fill=rgb('#2A3158'),border=DARK,bw=3,shadow=(4,4,BLACK))
    for r in range(3):
        for c in range(5):
            on=((r*5+c)*7+int(t*1.5))%5!=0
            box(dd,cx-84+c*34,y+34+r*34,22,22,fill=GOLD if on else rgb('#4A5280'),border=DARK,bw=1)
    box(dd,cx-14,y+130,28,40,fill=rgb('#6B4A2E'),border=DARK,bw=2)
    box(dd,cx-60,y-18,120,22,fill=CORAL,border=DARK,bw=2)
    T(dd,'HÔTEL',cx-42,y-13,12,'press',10,CREAM)
    inf(dd,cx+34,y-7,6,CREAM,2)
HEADS={'s1':[('Hôtel ',CREAM),('infini,',CYAN),(' complet : un ',CREAM),('client',GOLD),(' arrive !',CREAM)],
 's2':[('Une ',CREAM),('infinité',CYAN),(' de chambres',CREAM)],
 's3':[('Chambre ',CREAM),('1, 2, 3',GOLD),(' et ainsi de suite',CREAM)],
 's4':[('Chaque chambre est ',CREAM),('occupée',CORAL)],
 's5':[('Un ',CREAM),('nouveau client',GOLD),(' arrive',CREAM)],
 'q':[('Peut-il dormir ici sans ',CREAM),('mettre personne dehors\u00a0?',CORAL)],
 'r0':[('Oui,',GRN),(' il y a de la ',CREAM),('place',GOLD),(' !',CREAM)],
 'r1':[('Chaque client passe dans la chambre ',CREAM),('suivante',CYAN)],
 'r2':[('Le ',CREAM),('1',GOLD),(' va dans la ',CREAM),('2,',CYAN),(' le ',CREAM),('2',CYAN),(' dans la ',CREAM),('3',CORAL)],
 'r3':[('Et ainsi de ',CREAM),('suite,',CYAN),(' pour ',CREAM),('toujours',GOLD)],
 'r4':[('Personne dehors,',GRN),(' la chambre ',CREAM),('1',GOLD),(' est libre',CREAM)],
 'r5':[('Bus infini : chacun ',CREAM),('double',GOLD),(' son numéro',CREAM)],
 'r6':[('Les chambres ',CREAM),('impaires',GRN),(' se libèrent',CREAM)],
 'r7':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def cardn(dd,cx,y,txt,col=GOLD,size=22): return numcard(dd,cx,y,txt,col,size)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            hotel(dd,t); client(dd,262,356,t,3)
            qm(dd,262,262,t,CORAL,30)
            tagc(dd,cx,364,'HÔTEL INFINI : COMPLET',CYAN)
        elif key=='s2':
            inf(dd,cx,140,26,CYAN,5)
            row(dd,190,True)
            arrow_r(dd,270,262,28,CYAN)
            tagc(dd,cx,364,'UNE INFINITÉ DE CHAMBRES',CYAN)
        elif key=='s3':
            n=1 if lt<1.0 else (2 if lt<1.9 else 3)
            T(dd,str(n),cx,118,48,'press',40,GOLD,align='c',shadow=(4,4,BLACK))
            row(dd,190,True,hl=(n,))
            if lt>2.8: arrow_r(dd,270,262,28,CYAN)
            tagc(dd,cx,364,'ET AINSI DE SUITE, SANS FIN',GOLD)
        elif key=='s4':
            row(dd,190,True)
            stamp(dd,cx,140,'COMPLET',RED,20)
            tagc(dd,cx,364,'TOUT EST OCCUPÉ',CORAL)
        elif key=='s5':
            row(dd,150,True)
            x=min(120,-20+lt*60)
            client(dd,x,330,t,3)
            qm(dd,x,230,t,CORAL,30)
            tagc(dd,cx,364,'UN NOUVEAU CLIENT ARRIVE',GOLD)
        elif key=='q':
            row(dd,150,True)
            client(dd,100,330,t,3,3.2)
            qm(dd,230,230,t,CORAL,44)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            for i in range(6): room(dd,XS[i],190,i+1,i>0,CYAN,i=i,glow=(i==0))
            check(dd,cx,128,26,9,GRN)
            if blink(t): star(dd,40,140,t,4); star(dd,272,140,t+1,4)
            tagc(dd,cx,364,'OUI, IL Y A DE LA PLACE',GRN)
        elif key=='r1':
            for i in range(5): room(dd,36+i*58,170,i+1,True,CYAN,w=40,h=54,i=i)
            for i in range(4):
                if int(lt*2.5)%4==i or lt>2.5: arrow_r(dd,36+i*58+22,264,32,GOLD)
            lbl(dd,cx,310,'CHACUN : N VA EN N+1',GOLD,10)
            tagc(dd,cx,364,'CHAMBRE SUIVANTE POUR TOUS',CYAN)
        elif key=='r2':
            cardn(dd,cx-60,122,'1',GOLD,26); arrow_r(dd,cx-30,148,60,CREAM) if lt>0.2 else None; cardn(dd,cx+80,122,'2',CYAN,26) if lt>0.2 else None
            if lt>2.0:
                cardn(dd,cx-60,222,'2',CYAN,26); arrow_r(dd,cx-30,248,60,CREAM); cardn(dd,cx+80,222,'3',CORAL,26)
            tagc(dd,cx,364,'UN CRAN PLUS LOIN',GOLD)
        elif key=='r3':
            for i in range(5):
                cardn(dd,30+i*56,170,str(i+1),CYAN if i%2 else GOLD,16)
                if i<4: arrow_r(dd,30+i*56+26,200,26,CREAM)
            inf(dd,cx,270,20,GOLD,4)
            tagc(dd,cx,364,'POUR TOUJOURS',GOLD)
        elif key=='r4':
            for i in range(6): room(dd,XS[i],190,i+1,i>0,CYAN,i=i,glow=(i==0))
            if lt>0.8: client(dd,XS[0],186,t,3,1.5,False)
            if lt>1.6: check(dd,cx,124,22,8,GRN)
            tagc(dd,cx,364,'LA CHAMBRE 1 EST LIBRE',GRN)
        elif key=='r5':
            bx=cx-70
            box(dd,bx,120,140,50,fill=CORAL,border=DARK,bw=3,shadow=(3,3,BLACK))
            for j in range(4): box(dd,bx+10+j*32,128,22,16,fill=CYAN,border=DARK,bw=1)
            disc(dd,bx+28,174,9,DARK); disc(dd,bx+112,174,9,DARK)
            inf(dd,cx,148,5,CREAM,2) if False else None
            lbl(dd,cx,196,'BUS INFINI',CORAL,10)
            for j,(a,b) in enumerate((('1','2'),('2','4'),('3','6'))):
                if lt>0.5+j*1.3: cardn(dd,cx,232+j*40,f'{a} VA EN {b}',GOLD if j==0 else CYAN,11)
            tagc(dd,cx,364,'CHACUN DOUBLE SON NUMÉRO',GOLD)
        elif key=='r6':
            for i in range(8):
                x=26+i*37
                odd=(i+1)%2==1
                room(dd,x,190,i+1,not (odd and lt>0.4),CYAN,w=30,h=50,i=i,glow=(odd and lt>0.4))
            lbl(dd,cx,262,'1, 3, 5, 7... LIBRES',GRN,10)
            tagc(dd,cx,364,'LES IMPAIRES SONT LIBRES',GRN)
        elif key=='r7':
            box(dd,cx-24,118,48,110,fill=GOLD,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.polygon([((cx-24)*S,(228)*S),((cx)*S,(206)*S),((cx+24)*S,228*S)],fill=rgb('#10142A'))
            if blink(t): star(dd,cx-70,170,t,5); star(dd,cx+70,170,t+1,5)
            lbl(dd,cx,262,'POUR LA REFAIRE PLUS TARD',CREAM,9)
            tagc(dd,cx,364,'ENREGISTRE-LA !',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#071'
    def fn(lay,dd):
        hotel(dd,t,y=120)
        client(dd,258,350,t,3,2.4)
        T(dd,'HÔTEL INFINI,',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TOUT EST PLEIN',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="UN CLIENT ARRIVE : PLACE ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#072','ENREGISTRE-LA POUR PLUS TARD')
