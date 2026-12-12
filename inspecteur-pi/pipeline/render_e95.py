from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#095'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')

NB=' '

MIR=rgb('#1C3550'); MIRL=rgb('#8FE3FF'); FRAMEC=rgb('#B58A4A')
def mirror(dd,x,y,w,h):
    box(dd,x-5,y-5,w+10,h+10,fill=FRAMEC,border=DARK,bw=3,shadow=(3,3,BLACK))
    box(dd,x,y,w,h,fill=MIR)
    for i in range(3): dd.line([((x+8+i*9)*S,(y+6)*S),((x+4)*S,(y+10+i*9)*S)],fill=MIRL,width=2*S)
def refl(dd,cx,top,k,rows=18):
    sprite(dd,DET[:rows],DPAL,cx-10*k,top,k,20)
def line(dd,a,b,col,w=3,p=1.0):
    if p<=0: return
    x=a[0]+(b[0]-a[0])*p; y=a[1]+(b[1]-a[1])*p
    dd.line([(a[0]*S,a[1]*S),(x*S,y*S)],fill=col,width=w*S)
    disc(dd,x,y,4,col)
def ray(dd,src_,hit,eye,col,p):
    line(dd,src_,hit,col,3,min(1,p*2)); 
    if p>0.5: line(dd,hit,eye,col,3,min(1,p*2-1))
def ruler(dd,x,y0,y1,col=GOLD):
    box(dd,x,y0,3,y1-y0,fill=col)
    for y in (y0,y1-3): box(dd,x-6,y,15,3,fill=col)
def floor(dd,y): box(dd,8,y,296,5,fill=GREY)
FEET=330; K=8.0; TOP=FEET-24*K; EYE=FEET-19.5*K; MX=252
HIT_F=(MX,(EYE+FEET)/2); HIT_H=(MX,(TOP+EYE)/2)
def diagram(dd,t,xc=70,pf=1.0,ph=0.0,seg=False,faint=False):
    floor(dd,FEET)
    box(dd,MX,104,12,226,fill=CARD,border=DARK,bw=2)
    y0,y1=(HIT_H[1],HIT_F[1])
    box(dd,MX,y0,12,y1-y0,fill=GOLD if seg else MIRL,border=DARK,bw=2)
    insp(dd,xc,FEET,0.0,K)
    eye=(xc+14,EYE)
    if pf>0: ray(dd,(xc+16,FEET-3),HIT_F,eye,CORAL,pf)
    if ph>0: ray(dd,(xc+14,TOP+4),HIT_H,eye,CYAN,ph)
HEADS_={'s1':[('L’inspecteur mesure ',CREAM),('1,80'+NB+'m',GOLD)],
 's2':[('Devant lui : un ',CREAM),('petit miroir',CYAN)],
 's3':[('Il ne voit ',CREAM),('pas ses chaussures',CORAL),(NB+'!',CREAM)],
 's4':[('Alors il ',CREAM),('recule',GOLD),(', encore et encore',CREAM)],
 'q':[('Quelle ',CREAM),('taille minimale',GOLD),(' pour le miroir'+NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('reculer ne change rien',GOLD),(NB+'!',CREAM)],
 'r1':[('La lumière ',CREAM),('rebondit',CORAL),(' sur le miroir',CREAM)],
 'r2':[('Il suffit d’un point à ',CREAM),('mi-hauteur',GOLD)],
 'r3':[('À 1'+NB+'m ou à 10'+NB+'m : ',CREAM),('même endroit',GOLD)],
 'r4':[('Le chapeau : ',CREAM),('à mi-chemin',CYAN),(' aussi',CREAM)],
 'r5':[('Il faut ',CREAM),('la moitié de ta taille',GOLD)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            floor(dd,330); insp(dd,cx,330,t,8.0)
            ruler(dd,cx+100,138,330)
            numcard(dd,52,190,'1,80 m',GOLD,12)
            tagc(dd,cx,364,'CHAPEAU COMPRIS',GOLD)
        elif key=='s2':
            floor(dd,330); insp(dd,82,330,t,7.0)
            mirror(dd,216,150,64,84)
            arrow_r(dd,150,192,54,GOLD)
            tagc(dd,cx,364,'ACCROCHÉ AU MUR',CYAN)
        elif key=='s3':
            mirror(dd,80,110,166,190)
            refl(dd,cx,300-18*8.6,8.6,18)
            if lt>2.6:
                stamp(dd,cx,322,'ET LES PIEDS ?',CORAL,13)
            if lt>0.5 and lt<=2.6: lbl(dd,cx,312,'CHAPEAU, VISAGE, MANTEAU',CREAM,10)
            tagc(dd,cx,364,'LE MIROIR COUPE L’IMAGE',CORAL)
        elif key=='s4':
            floor(dd,330); mirror(dd,268,160,20,90)
            if lt<0.9: x,n=188,'1 PAS'
            elif lt<2.0: x,n=130,'3 PAS'
            else: x,n=52,'10 PAS'
            insp(dd,x,330,t,6.0)
            numcard(dd,cx,108,n,GOLD,24)
            for i in range(int((250-x)/24)): box(dd,x+34+i*24,340,10,5,fill=GOLD)
            tagc(dd,cx,364,'EST-CE QUE ÇA AIDE ?',GOLD)
        elif key=='q':
            qm(dd,48,96,t,GOLD,30); qm(dd,264,96,t+0.5,GOLD,30)
            floor(dd,330); insp(dd,82,330,t,7.0)
            mirror(dd,214,150,56,120)
            T(dd,'?',242,194,36,'press',28,GOLD,align='c')
            ruler(dd,288,150,270)
            lbl(dd,cx+66,296,'COMBIEN DE CM ?',GOLD,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,98,1.2)
            numcard(dd,cx,192,'RECULER : INUTILE',CORAL,13)
            if lt>1.6: numcard(dd,cx,248,'MIROIR : 90 cm',GOLD,15)
            if blink(t): star(dd,38,130,t,5); star(dd,274,130,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            diagram(dd,t,pf=ease(min(1,max(0.02,lt/3.4))))
            lbl(dd,162,108,'MÊME ANGLE',CREAM,10)
            tagc(dd,cx,364,'DE TES PIEDS À TES YEUX',CORAL)
        elif key=='r2':
            diagram(dd,t)
            ruler(dd,278,int(HIT_F[1]),330)
            y=HIT_F[1]
            for i in range(14): box(dd,88+i*12,y,6,2,fill=GOLD)
            lbl(dd,236,338,'MI-HAUTEUR',GOLD,10)
            if blink(t): disc(dd,HIT_F[0],y,8,GOLD,DARK,2)
            tagc(dd,cx,364,'ENTRE LE SOL ET TES YEUX',GOLD)
        elif key=='r3':
            x=70 if lt<0.9 else 150
            diagram(dd,t,xc=x)
            numcard(dd,162,100,'1 m' if x==150 else '10 m',CYAN,14)
            if blink(t): disc(dd,HIT_F[0],HIT_F[1],8,GOLD,DARK,2)
            tagc(dd,cx,364,'LE POINT NE BOUGE PAS',GOLD)
        elif key=='r4':
            diagram(dd,t,pf=1.0,ph=ease(min(1,max(0.02,lt/2.2))))
            tagc(dd,cx,364,'ENTRE TES YEUX ET TA TÊTE',CYAN)
        elif key=='r5':
            diagram(dd,t,pf=1.0,ph=1.0,seg=True)
            ruler(dd,278,int(HIT_H[1]),int(HIT_F[1]))
            if lt>1.0: numcard(dd,192,100,'90 cm',GOLD,18)
            tagc(dd,cx,364,'UN MIROIR DE 90 cm SUFFIT',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#095'
    def fn(lay,dd):
        T(dd,'RECULE : VERRAS-TU',SW/2,6,46,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TES PIEDS ?',SW/2,52,54,'anton',48,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        mirror(dd,166,126,124,130)
        refl(dd,228,256-18*6.0,6.0,18)
        T(dd,'?',228,276,46,'press',38,CORAL,align='c',shadow=(3,3,BLACK))
        floor(dd,336); insp(dd,74,336,t,6.4)
        arrow_r(dd,120,226,36,GOLD)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LA PLUPART SE TROMPENT"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#096','ENREGISTRE L’ÉNIGME')
