from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
from PIL import Image
B.NUM='#070'
def blink(t): return int(t*2.5)%2==0
PURP=rgb('#B05CFF')
OR2=rgb('#FF9A2B'); OR3=rgb('#C96A10')
def sphere(dd,cx,cy,R,col=OR2,hl=True):
    disc(dd,cx,cy,R+2,DARK); disc(dd,cx,cy,R,col)
    if hl: disc(dd,cx-R*0.35,cy-R*0.38,max(2,R*0.18),lerpc(col,(255,255,255),0.5))
def ringsec(dd,cx,cy,R,h,col=GOLD,outline=True):
    """coupe d'une bague : sphère de rayon R, hauteur h (axe vertical)"""
    dd.ellipse([(cx-R)*S,(cy-R)*S,(cx+R)*S,(cy+R)*S],fill=rgb('#1A2040') if outline else None,outline=DIM if outline else None,width=2*S)
    r=math.sqrt(max(0,R*R-(h/2)**2))
    for sgn in (-1,1):
        pts=[]
        n=40
        for i in range(n+1):
            y=-h/2+h*i/n; pts.append(((cx+sgn*math.sqrt(R*R-y*y))*S,(cy+y)*S))
        pts.append(((cx+sgn*r)*S,(cy+h/2)*S)); pts.append(((cx+sgn*r)*S,(cy-h/2)*S))
        dd.polygon(pts,fill=col,outline=DARK)
def hdim(dd,x,cy,h,col=CYAN):
    """cote verticale"""
    box(dd,x-1,cy-h/2,3,h,fill=col)
    box(dd,x-7,cy-h/2-1,15,3,fill=col); box(dd,x-7,cy+h/2-1,15,3,fill=col)
def envelope(dd,cx,by,t):
    bx=cx-46; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
HEADS={'s1':[('Deux billes ',CREAM),('percées,',GOLD),(' laquelle garde ',CREAM),('le plus',CORAL),(' ?',CREAM)],
 's2':[('Une bille de la taille ',CREAM),('d’une orange',OR2)],
 's3':[('Une autre, ',CREAM),('géante,',CYAN),(' large de ',CREAM),('10 km',CYAN)],
 's4':[('On les ',CREAM),('perce',CORAL),(' de part en part, au ',CREAM),('centre',GOLD)],
 's5':[('Il reste une ',CREAM),('bague',GOLD),(' de ',CREAM),('6 cm',CYAN),(' de haut',CREAM)],
 'q':[('Laquelle contient le plus de ',CREAM),('matière',GOLD),(' ?',CREAM)],
 'r0':[('Exactement la ',CREAM),('même quantité',GRN),(' !',CREAM)],
 'r1':[('La ',CREAM),('taille',CORAL),(' de la bille ? ',CREAM),('Aucune importance',RED)],
 'r2':[('Seule compte la ',CREAM),('hauteur',CYAN),(' de la bague',CREAM)],
 'r3':[('Volume = ',CREAM),('pi',GOLD),(' × hauteur au ',CREAM),('cube',CORAL),(' ÷ 6',CREAM)],
 'r4':[('6',CYAN),(' au cube ',CREAM),('216,',CORAL),(' divisé par 6 : ',CREAM),('36 pi',GOLD)],
 'r5':[('Environ ',CREAM),('113 cm³',GOLD)],
 'r6':[('La petite bague : ',CREAM),('épaisse',CORAL),(' et ',CREAM),('courte',CORAL)],
 'r7':[('La géante : plus ',CREAM),('fine',CYAN),(' qu’un ',CREAM),('cheveu',CYAN)],
 'r8':[('Tout se ',CREAM),('compense',GRN)],
 'r9':[('Envoie-la !',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
HB=64   # hauteur de bague (px)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            sphere(dd,72,232,40); sphere(dd,232,232,72,OR2)
            for (x,R) in ((72,40),(232,72)):
                ringsec(dd,x,232,R,HB,GOLD,outline=False)
            qm=lambda x,y: T(dd,'?',x,y+(5 if int(t*2)%2 else 0),48,'press',40,CORAL,align='c',shadow=(4,4,BLACK))
            qm(72,134); qm(232,118)
            tagc(dd,cx,364,'LAQUELLE GARDE LE PLUS ?',GOLD)
        elif key=='s2':
            sphere(dd,cx,226,58,OR2)
            box(dd,cx-3,160,6,12,fill=GRN); dd.polygon([((cx+2)*S,164*S),((cx+22)*S,154*S),((cx+16)*S,172*S)],fill=GRN)
            lbl(dd,cx,300,'UNE ORANGE',OR2,11)
            tagc(dd,cx,364,'LA TAILLE D’UNE ORANGE',OR2)
        elif key=='s3':
            sphere(dd,cx,300,150,rgb('#3E8DE0'))
            lbl(dd,cx,200,'10 KM DE LARGE',CYAN,11)
            disc(dd,38,330,6,OR2,outline=DARK,w=1); lbl(dd,58,338,'ORANGE',OR2,8) if lt>0.8 else None
            tagc(dd,cx,364,'UNE BILLE GÉANTE',CYAN)
        elif key=='s4':
            sphere(dd,cx,232,76,OR2)
            r=30; box(dd,cx-r,156,2*r,152,fill=DARK,border=CORAL,bw=2)
            arrow_d(dd,cx,124+int(math.sin(t*6)*3),30,CORAL)
            tagc(dd,cx,364,'PERCÉE DE PART EN PART',CORAL)
        elif key=='s5':
            ringsec(dd,cx,230,80,100,GOLD)
            hdim(dd,cx+104,230,100,CYAN)
            numcard(dd,cx+104,140,'6 CM',CYAN,12) if False else lbl(dd,cx+120,215,'6 CM',CYAN,11)
            lbl(dd,cx,330,'COUPE DE LA BAGUE',CREAM,9)
            tagc(dd,cx,364,'UNE BAGUE DE 6 CM DE HAUT',GOLD)
        elif key=='q':
            ringsec(dd,70,236,40,HB,GOLD); ringsec(dd,232,236,72,HB,GOLD)
            lbl(dd,70,300,'PETITE',CREAM,10); lbl(dd,232,324,'GÉANTE',CREAM,10)
            T(dd,'?',cx,120+(5 if int(t*2)%2 else 0),48,'press',40,CORAL,align='c',shadow=(4,4,BLACK))
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            ringsec(dd,66,236,40,HB,GOLD); ringsec(dd,232,236,72,HB,GOLD)
            T(dd,'=',134,206,48,'press',40,GRN,align='c',shadow=(4,4,BLACK))
            if blink(t): star(dd,30,140,t,4); star(dd,284,140,t+1,4)
            tagc(dd,cx,364,'EXACTEMENT LA MÊME QUANTITÉ',GRN)
        elif key=='r1':
            sphere(dd,62,236,34); sphere(dd,236,236,62)
            if lt>0.5: xmark_(dd,cx,236,40,10,RED)
            lbl(dd,cx,150,'LA TAILLE ?',CREAM,11)
            tagc(dd,cx,364,'LA TAILLE N’A AUCUNE IMPORTANCE',RED)
        elif key=='r2':
            ringsec(dd,cx-20,230,80,100,GOLD)
            hdim(dd,cx+84,230,100,CYAN)
            lbl(dd,cx+120,215,'6 CM',CYAN,11)
            if blink(t): arrow_r(dd,cx+90,300,20,CYAN) if False else None
            lbl(dd,cx,330,'LA HAUTEUR COMPTE',GOLD,10)
            tagc(dd,cx,364,'SEULE LA HAUTEUR COMPTE',CYAN)
        elif key=='r3':
            numcard(dd,cx,150,'V = PI × H³ ÷ 6',GOLD,16)
            if lt>0.8: lbl(dd,cx,226,'H = LA HAUTEUR',CYAN,11)
            if lt>1.4: lbl(dd,cx,262,'PI ≈ 3,14' if False else 'PI = 3,14',CORAL,11)
            tagc(dd,cx,364,'LE VOLUME DE LA BAGUE',GOLD)
        elif key=='r4':
            numcard(dd,cx,118,'6³ = 216',CYAN,22)
            if lt>0.7: arrow_d(dd,cx,176,22,CREAM); numcard(dd,cx,202,'216 ÷ 6 = 36',CORAL,18)
            if lt>2.3: arrow_d(dd,cx,258,22,CREAM); numcard(dd,cx,284,'36 PI',GOLD,24)
            tagc(dd,cx,364,'TRENTE-SIX PI',GOLD)
        elif key=='r5':
            lbl(dd,cx,128,'ENVIRON',CREAM,12)
            numcard(dd,cx,166,'113 CM³',GOLD,30)
            ringsec(dd,cx,300,34,40,GOLD,outline=False) if False else None
            if blink(t): star(dd,40,260,t,5); star(dd,272,260,t+1,5)
            tagc(dd,cx,364,'À PEU PRÈS 113 CM³',GOLD)
        elif key=='r6':
            ringsec(dd,cx,226,70,100,CORAL)
            lbl(dd,cx,320,'ÉPAISSE ET COURTE',CORAL,10)
            tagc(dd,cx,364,'LA PETITE : ÉPAISSE',CORAL)
        elif key=='r7':
            ringsec(dd,cx,236,100,70,CYAN)
            lbl(dd,cx,120,'FINE ET IMMENSE',CYAN,11)
            tagc(dd,cx,364,'LA GÉANTE : FINE ET IMMENSE',CYAN)
        elif key=='r8':
            # balance équilibrée
            box(dd,cx-3,170,6,120,fill=CREAM); box(dd,cx-30,286,60,8,fill=CREAM)
            box(dd,28,168,256,6,fill=CREAM)
            for x in (60,252):
                box(dd,x-1,174,2,36,fill=GREY); box(dd,x-34,208,68,6,fill=CREAM)
            box(dd,50,184,20,24,fill=GOLD,border=DARK,bw=1); box(dd,222,200,60,8,fill=GOLD,border=DARK,bw=1)
            T(dd,'=',cx,120,48,'press',40,GRN,align='c',shadow=(4,4,BLACK))
            tagc(dd,cx,364,'TOUT SE COMPENSE',GRN)
        elif key=='r9':
            envelope(dd,cx,150,t)
            if blink(t): arrow_r(dd,cx-20,260,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#070'
    def fn(lay,dd):
        cx=SW/2
        sphere(dd,76,250,44); sphere(dd,232,250,70)
        ringsec(dd,76,250,44,HB,GOLD,outline=False); ringsec(dd,232,250,70,HB,GOLD,outline=False)
        T(dd,'LAQUELLE GARDE',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE PLUS ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="DEUX BILLES PERCÉES"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#071','ENVOIE-LA À QUELQU’UN')
