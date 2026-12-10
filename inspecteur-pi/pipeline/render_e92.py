from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#092'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
WALLC=rgb('#1D2550'); WALL2=rgb('#27316A'); LINEC=rgb('#9FB4D8'); SPD=rgb('#B05CFF'); CARTON=rgb('#C9A06A'); CARTOND=rgb('#8A6A3E'); CARTONL=rgb('#E0BC86')
def seg(dd,a,b,col,w=3):
    dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def dash(dd,a,b,col,w=4,step=11,off=0.0,upto=1.0):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,int(L/step))
    for i in range(n):
        f0=i/n; f1=min((i+0.6)/n,upto)
        if f0>=upto: break
        seg(dd,(a[0]+(b[0]-a[0])*f0,a[1]+(b[1]-a[1])*f0),(a[0]+(b[0]-a[0])*f1,a[1]+(b[1]-a[1])*f1),col,w)
def spider(dd,x,y,k=1.0,t=0):
    for i,(dx,dy) in enumerate(((-11,-8),(-13,-2),(-12,5),(-8,10))):
        wig=math.sin(t*8+i)*1.2
        for s in (1,-1):
            seg(dd,(x,y),(x+s*dx*0.6*k,y+(dy-4)*0.6*k),SPD,2.2*k)
            seg(dd,(x+s*dx*0.6*k,y+(dy-4)*0.6*k),(x+s*dx*k,y+(dy+wig)*k),SPD,2.2*k)
    disc(dd,x,y+1*k,6.5*k,SPD,DARK,1); disc(dd,x,y-6*k,4*k,SPD,DARK,1)
    for s in (-1,1): box(dd,x+s*2*k-1,y-7*k,2,2,fill=CREAM)
def fly(dd,x,y,k=1.0,t=0):
    f=(2 if int(t*9)%2 else -1)*k
    for s in (-1,1):
        dd.ellipse([(x+s*3*k-6*k)*S,(y-9*k+f)*S,(x+s*3*k+6*k)*S,(y-1*k+f)*S],fill=rgb('#D9F4FF'),outline=DARK,width=S)
    disc(dd,x,y,4.5*k,rgb('#4A4F63'),CREAM,1)
    for s in (-1,1): box(dd,x+s*2*k-1,y-2*k,2,2,fill=CORAL)
def P3(x,y,z,ox=30,oy=268,sx=6.6,sz=8.4,dx=4.6,dy=3.4):
    return (ox+x*sx+y*dx, oy-z*sz-y*dy)
SP3=(0,6,11); FL3=(30,6,1)
def room3(dd,t,sp=True,fl=True,dims=True,oy=268):
    p=lambda x,y,z: P3(x,y,z,oy=oy)
    poly=lambda pts,col: dd.polygon([(a*S,b*S) for a,b in pts],fill=col)
    poly([p(0,12,0),p(30,12,0),p(30,12,12),p(0,12,12)],WALLC)
    poly([p(0,0,0),p(30,0,0),p(30,12,0),p(0,12,0)],rgb('#2A2347'))
    poly([p(0,0,0),p(0,12,0),p(0,12,12),p(0,0,12)],WALL2)
    poly([p(30,0,0),p(30,12,0),p(30,12,12),p(30,0,12)],WALL2)
    for a,b in (((0,12,0),(30,12,0)),((0,12,12),(30,12,12)),((0,12,0),(0,12,12)),((30,12,0),(30,12,12)),((0,0,0),(0,12,0)),((30,0,0),(30,12,0)),((0,0,12),(0,12,12)),((30,0,12),(30,12,12))):
        seg(dd,p(*a),p(*b),rgb('#6A7096'),2)
    for a,b in (((0,0,0),(30,0,0)),((0,0,12),(30,0,12)),((0,0,0),(0,0,12)),((30,0,0),(30,0,12))):
        seg(dd,p(*a),p(*b),CREAM,2)
    if dims:
        a=p(15,0,0); lbl(dd,a[0],a[1]+9,'30 M',GOLD,10)
        a=p(0,0,5); lbl(dd,max(26,a[0]),a[1]-9,'12 M',GOLD,10)
        a=p(30,6,0); lbl(dd,min(286,a[0]+8),a[1]+6,'12 M',GOLD,10)
    if sp: x,y=p(*SP3); spider(dd,x,y,1.0,t)
    if fl: x,y=p(*FL3); fly(dd,x,y,1.0,t)
# patron : u de -12 à 42, v de -12 à 24
def N(u,v,top=104,s=5.2): return (15+(u+12)*s, top+(24-v)*s)
FACES=(((0,12,30,24),'PLAFOND'),((0,0,30,12),'MUR LONG'),((0,-12,30,0),'SOL'),((-12,12,0,24),'MUR'),((30,-12,42,0),'MUR'))
def net(dd,t,names=True,top=104,count=5):
    for i,((u0,v0,u1,v1),nm) in enumerate(FACES[:count]):
        a=N(u0,v1,top); b=N(u1,v0,top)
        box(dd,a[0],a[1],b[0]-a[0],b[1]-a[1],fill=CARTON if i%2==0 else CARTONL,border=CARTOND,bw=2)
        if names:
            T(dd,nm,(a[0]+b[0])/2+(36 if nm=='MUR LONG' else 40 if nm=='SOL' else -36 if nm=='PLAFOND' else 0),a[1]+7 if nm!='MUR' else (a[1]+7 if u0<0 else b[1]-16),12,'silk7',9,DARK,align='c')
SPN=(-1,18); FLN=(31,-6)
def bugs(dd,t,top=104):
    x,y=N(*SPN,top=top); spider(dd,x,y,0.85,t)
    x,y=N(*FLN,top=top); fly(dd,x,y,0.95,t)
HEADS_={'s1':[('Un entrepôt de ',CREAM),('30×12×12 mètres',GOLD)],
 's2':[('L’araignée : à ',CREAM),('un mètre du plafond',CORAL)],
 's3':[('La mouche, en face : à ',CREAM),('un mètre du sol',CYAN)],
 's4':[('Elle ne vole pas : ',CREAM),('elle marche sur les murs',GOLD)],
 'q':[('Quel est son ',CREAM),('plus court chemin',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('40'+NB+'mètres',GOLD),(NB+'!',CREAM)],
 'r1':[('Par le plafond : ',CREAM),('1+30+11=42m',CORAL)],
 'r3':[('On ',CREAM),('déplie',GOLD),(' l’entrepôt comme un carton',CREAM)],
 'r4':[('À plat, le plus court : ',CREAM),('une ligne droite',GOLD)],
 'r5':[('Le triangle : ',CREAM),('32 sur 24',CYAN)],
 'r6':[('La diagonale : ',CREAM),('40'+NB+'mètres pile',GOLD),(NB+'!',CREAM)],
 'r7':[('Elle traverse ',CREAM),('5 faces',GOLD),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            room3(dd,t,sp=False,fl=False)
            insp(dd,252,350,t,2.6)
            tagc(dd,cx,364,'30 M DE LONG, 12 DE LARGE',GOLD)
        elif key=='s2':
            room3(dd,t,fl=False,dims=False)
            x,y=P3(*SP3); e=P3(0,6,12)
            seg(dd,e,(x,y),CORAL,3); lbl(dd,x+42,y-44,'1 M',CORAL,11)
            spider(dd,x,y,1.5,t)
            lbl(dd,cx,300,'AU MILIEU D’UN PETIT MUR',CREAM,10)
            tagc(dd,cx,364,'L’ARAIGNÉE, TOUT EN HAUT',CORAL)
        elif key=='s3':
            room3(dd,t,dims=False)
            x,y=P3(*FL3); e=P3(30,6,0)
            seg(dd,e,(x,y),CYAN,3); lbl(dd,x-34,y+22,'1 M',CYAN,11)
            fly(dd,x,y,1.6,t)
            tagc(dd,cx,364,'LA MOUCHE, TOUT EN BAS',CYAN)
        elif key=='s4':
            room3(dd,t,dims=False)
            a=P3(*SP3); b=P3(*FL3)
            dash(dd,a,b,RED,3,12)
            if lt>0.5: xmark_(dd,(a[0]+b[0])/2,(a[1]+b[1])/2,22,7)
            x,y=a; spider(dd,x,y,1.3,t)
            lbl(dd,cx,300,'PAS DE FIL, PAS DE SAUT',CREAM,10)
            tagc(dd,cx,364,'SEULEMENT SUR LES SURFACES',GOLD)
        elif key=='q':
            qm(dd,cx,90,t,GOLD,30)
            room3(dd,t,dims=False,oy=288)
            for i,(txt,c) in enumerate((('43 M',CORAL),('42 M',CYAN),('40 M',GOLD))):
                numcard(dd,58+i*98,304,txt,c,15)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            trophy(dd,cx,94,1.4)
            numcard(dd,cx,190,'40 M',GOLD,36)
            spider(dd,cx-46,272,2.2,t); fly(dd,cx+58,272,2.0,t)
            if lt>1.9: stamp(dd,cx,320,'PAS 42 !',CORAL,18)
            if blink(t): star(dd,48,200,t,5); star(dd,266,200,t+1,5)
        elif key=='r1':
            room3(dd,t,dims=False)
            a=P3(*SP3); b=P3(0,6,12); c=P3(30,6,12); d=P3(*FL3)
            total=min(1,lt/2.4)
            dash(dd,a,b,CORAL,4,5,upto=min(1,total*10))
            dash(dd,b,c,CORAL,4,12,upto=max(0,min(1,(total-0.1)/0.6)))
            dash(dd,c,d,CORAL,4,12,upto=max(0,min(1,(total-0.7)/0.3)))
            spider(dd,a[0],a[1],1.1,t)
            lbl(dd,a[0]+14,a[1]-36,'1',CORAL,11)
            if lt>0.9: lbl(dd,(b[0]+c[0])/2,b[1]-24,'30',CORAL,11)
            if lt>1.9: lbl(dd,d[0]+24,(c[1]+d[1])/2-9,'11',CORAL,11)
            if lt>2.6: numcard(dd,cx,300,'= 42 M',CORAL,20)
            tagc(dd,cx,364,'LE CHEMIN QUI SEMBLE ÉVIDENT',CORAL)
        elif key=='r3':
            c=1+min(4,int(lt/0.45))
            net(dd,t,top=108,count=c)
            if c>=5: bugs(dd,t,top=108)
            lbl(dd,cx,326,'TOUTES LES SURFACES À PLAT',CREAM,10)
            tagc(dd,cx,364,'COMME UNE BOÎTE EN CARTON',GOLD)
        elif key=='r4':
            net(dd,t,top=108)
            a=N(*SPN,top=108); b=N(*FLN,top=108)
            dash(dd,a,b,RED,4,10,upto=ease(min(1,lt/1.6)))
            bugs(dd,t,top=108)
            lbl(dd,cx,326,'DE L’ARAIGNÉE À LA MOUCHE',CREAM,10)
            tagc(dd,cx,364,'TOUT DROIT SUR LE CARTON',GOLD)
        elif key in ('r5','r6'):
            net(dd,t,names=False,top=108)
            a=N(*SPN,top=108); b=N(*FLN,top=108); k=N(31,18,top=108)
            seg(dd,a,k,rgb('#1F6FA8'),4); seg(dd,k,b,rgb('#1F6FA8'),4)
            box(dd,k[0]-12,k[1],12,12,fill=None,border=rgb('#1F6FA8'),bw=2)
            seg(dd,a,b,RED,4)
            bugs(dd,t,top=108)
            lbl(dd,(a[0]+k[0])/2,a[1]-24,'32 M',CYAN,11)
            lbl(dd,k[0]-28,(k[1]+b[1])/2-9,'24 M',CYAN,11)
            if key=='r5':
                lbl(dd,cx,326,'32 = 1 + 30 + 1',CREAM,10)
                tagc(dd,cx,364,'24 = 6 + 12 + 6',CYAN)
            else:
                lbl(dd,(a[0]+b[0])/2-46,(a[1]+b[1])/2+14,'40 M',GOLD,12)
                numcard(dd,cx,316,'32² + 24² = 40²',GOLD,11)
                tagc(dd,cx,364,'PYTHAGORE CONFIRME',GOLD)
        elif key=='r7':
            net(dd,t,names=False,top=108)
            a=N(*SPN,top=108); b=N(*FLN,top=108)
            seg(dd,a,b,RED,4)
            pts=[(-1,18),(0,17.25),(7,12),(23,0),(30,-5.25),(31,-6)]
            mids=[((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2) for i in range(5)]
            mids[0]=(-6,21); mids[4]=(36,-9)
            for i in range(min(5,int(lt/0.28)+1)):
                x,y=N(*mids[i],top=108); disc(dd,x,y,10,GOLD,DARK,2); T(dd,str(i+1),x+1,y-6,14,'press',11,DARK,align='c')
            bugs(dd,t,top=108)
            lbl(dd,cx,326,'MUR, PLAFOND, MUR, SOL, MUR',CREAM,10)
            tagc(dd,cx,364,'UN DÉTOUR QUI RACCOURCIT',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#092'
    def fn(lay,dd):
        T(dd,'42 MÈTRES ?',SW/2,6,46,'anton',40,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ELLE FAIT MIEUX !',SW/2,52,46,'anton',36,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        room3(dd,t,dims=True,oy=272)
        a=P3(*SP3,oy=272); spider(dd,a[0]+2,a[1],1.7,t)
        b=P3(*FL3,oy=272); fly(dd,b[0],b[1],1.7,t)
        T(dd,'L’ARAIGNÉE ET LA MOUCHE',SW/2,322,16,'silk7',11,GREY,align='c',sp=1)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TROUVE SON RACCOURCI"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#093','ENVOIE-LA À QUELQU’UN')
