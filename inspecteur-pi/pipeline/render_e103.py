from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#103'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def nlbl(dd,x,y,txt,col=CREAM,size=9):
    f=F('press',size); w=tw(txt,f,0)+12; box(dd,x-w/2,y,w,18,fill=CARD,border=col,bw=2); T(dd,txt,x-w/2+6,y+4,size+3,'press',size,col)
STEELC=rgb('#8A93C0'); STEELD=rgb('#525C8A'); RAILC=rgb('#C9CFE4')
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def arrow(dd,a,b,col,w=5,head=11):
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); c=(b[0]-head*0.8*math.cos(ang),b[1]-head*0.8*math.sin(ang))
    line(dd,a,c,col,w)
    p=[(b[0]*S,b[1]*S)]+[((b[0]-head*math.cos(ang+s*0.5))*S,(b[1]-head*math.sin(ang+s*0.5))*S) for s in (1,-1)]
    dd.polygon(p,fill=col)
def rail(dd,y,scroll=0.0,x0=6,x1=306):
    off=scroll%26
    for i in range(-1,14):
        x=x0+i*26-off
        if x0-2<=x<=x1-12: box(dd,x,y+9,12,8,fill=rgb('#6B4A2E'))
    box(dd,x0,y,x1-x0,4,fill=RAILC); box(dd,x0,y+4,x1-x0,5,fill=STEELD)
def small_wheel(dd,cx,cy,r,a,col=STEELC):
    disc(dd,cx,cy,r,DARK); disc(dd,cx,cy,r-3,col)
    for k in range(4):
        an=a+k*math.pi/2; line(dd,(cx,cy),(cx+(r-4)*math.cos(an),cy+(r-4)*math.sin(an)),DARK,2)
    disc(dd,cx,cy,3,DARK)
def train(dd,x,base,t,speed=6.0,k=1.0):
    # locomotive vue de côté, roues sur le rail (base = haut du rail), roule vers la droite
    a=t*speed
    # wagon
    box(dd,x,base-66*k,76*k,46*k,fill=rgb('#2E6FC0'),border=DARK,bw=3)
    for i in range(3): box(dd,x+(9+i*22)*k,base-57*k,14*k,15*k,fill=rgb('#FFF3B0'),border=DARK,bw=2)
    box(dd,x+76*k,base-32*k,8*k,5*k,fill=STEELC)
    lx=x+84*k
    box(dd,lx,base-78*k,44*k,58*k,fill=CORAL,border=DARK,bw=3)
    box(dd,lx+10*k,base-68*k,22*k,18*k,fill=rgb('#FFF3B0'),border=DARK,bw=2)
    box(dd,lx-4*k,base-84*k,52*k,8*k,fill=DARK)
    box(dd,lx+44*k,base-54*k,50*k,34*k,fill=CORAL,border=DARK,bw=3)
    box(dd,lx+74*k,base-72*k,12*k,20*k,fill=DARK); box(dd,lx+71*k,base-76*k,18*k,6*k,fill=GOLD)
    dd.polygon([((lx+94*k)*S,(base-24*k)*S),((lx+108*k)*S,(base-6*k)*S),((lx+94*k)*S,(base-6*k)*S)],fill=GOLD)
    for i in range(3):
        p=((t*1.6+i/3)%1.0); disc(dd,lx+80*k-70*p,base-(84+22*p)*k,(5+8*p)*k,lerpc(rgb('#C9CFE4'),rgb('#141931'),p))
    for wx in (x+15*k,x+60*k,lx+16*k,lx+48*k,lx+78*k):
        small_wheel(dd,wx,base-11*k,11*k,a)
def wheel(dd,cx,ry,R,D,a,flcol=rgb('#B58A4A'),ghost=False):
    # roue : bande de roulement (rayon R) posée sur le rail (ry), rebord (rayon D) qui descend plus bas
    cy=ry-R
    disc(dd,cx,cy,D+3,DARK); disc(dd,cx,cy,D,flcol)
    disc(dd,cx,cy,R+2,DARK); disc(dd,cx,cy,R,STEELC)
    disc(dd,cx,cy,R-8,STEELD)
    for k in range(6):
        an=a+k*math.pi/3; line(dd,(cx,cy),(cx+(R-9)*math.cos(an),cy+(R-9)*math.sin(an)),STEELC,5)
    disc(dd,cx,cy,8,DARK); disc(dd,cx,cy,4,CREAM)
def thinrail(dd,y,x0=10,x1=302):
    box(dd,x0,y,x1-x0,3,fill=RAILC)
def platform(dd,y,t):
    box(dd,6,y,300,8,fill=rgb('#6A7096')); box(dd,6,y+8,300,30,fill=rgb('#2A3050'))
    for i in range(8): box(dd,10+i*40,y,20,3,fill=GOLD)
def big_axes(dd,t,R=58,D=84,ry=262,cx=SW/2):
    wheel(dd,cx,ry,R,D,0.6)
    thinrail(dd,ry)
HEADS_={'s1':[('L’inspecteur est ',CREAM),('sur le quai',GOLD)],
 's2':[('Le train file ',CREAM),('vers la droite',CYAN)],
 's3':[('Pourtant, un morceau ',CREAM),('recule',CORAL),(NB+'!',CREAM)],
 's4':[('Ni un passager, ',CREAM),('ni une porte',GOLD)],
 's5':[('Un morceau de ',CREAM),('métal bien fixé',GOLD)],
 'q':[('C’est ',CREAM),('quoi',GOLD),(NB+'?',CREAM)],
 'r0':[('Un bout de ',CREAM),('la roue',GOLD),(NB+'!',CREAM)],
 'r1':[('Un rebord ',CREAM),('plus bas que le rail',CORAL)],
 'r5':[('Il empêche le train de ',CREAM),('dérailler',GOLD)],
 'r2':[('Au contact du rail : ',CREAM),('immobile',CYAN)],
 'r3':[('La roue ',CREAM),('pivote',CYAN),(' autour de ce point',CREAM)],
 'r4':[('Sous le point : le rebord ',CREAM),('recule',CORAL),(NB+'!',CREAM)],
 'r6':[('Son trajet fait des ',CREAM),('boucles en arrière',CORAL)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
RY=262; RW=58; DW=84
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            train(dd,52,240,t,speed=8,k=1.05); rail(dd,240,scroll=t*90)
            platform(dd,318,t); insp(dd,62,318,t,2.6)
            tagc(dd,cx,364,'SUR LE QUAI',GOLD)
        elif key=='s2':
            train(dd,50,304,t,speed=10,k=1.15); rail(dd,304,scroll=t*130)
            x=(lt*60)%30
            arrow(dd,(76+x,122),(216+x,122),CYAN,10,20)
            lbl(dd,cx,144,'IL NE FREINE JAMAIS',CREAM,10)
            tagc(dd,cx,364,'TOUJOURS VERS L’AVANT',CYAN)
        elif key=='s3':
            train(dd,50,322,t,speed=10,k=1.15); rail(dd,322,scroll=t*130)
            arrow(dd,(92,120),(250,120),CYAN,7,16); lbl(dd,cx,94,'LE TRAIN',CYAN,9)
            if lt>0.7:
                arrow(dd,(206,156),(98,156),CORAL,7,16); qm(dd,234,136,t,CORAL,26)
                lbl(dd,cx,170,'UN MORCEAU',CORAL,9)
            tagc(dd,cx,364,'À CHAQUE INSTANT',CORAL)
        elif key=='s4':
            y=120
            for x0,name,col in ((26,'PASSAGER',CYAN),(166,'PORTE',GOLD)):
                box(dd,x0,y,120,150,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
                lbl(dd,x0+60,y+164,name,col,10)
            sorted_man(dd,86,y+128,t,CANDP[0],4.6)
            box(dd,196,y+26,60,112,fill=rgb('#4A3524'),border=rgb('#7A5A3A'),bw=3); disc(dd,246,y+84,4,GOLD)
            if lt>0.5: cross(dd,86,y+72,40,8,RED)
            if lt>1.4: cross(dd,226,y+72,40,8,RED)
            tagc(dd,cx,364,'CE N’EST PAS ÇA',GREY)
        elif key=='s5':
            train(dd,50,268,t,speed=10,k=1.15); rail(dd,268,scroll=t*130)
            if lt>0.4: stamp(dd,cx,318,'BIEN FIXÉ',GOLD,14)
            qm(dd,62,100,t,GOLD,34)
            tagc(dd,cx,364,'UNE PIÈCE DU TRAIN',GOLD)
        elif key=='q':
            rail(dd,152,scroll=t*90); train(dd,62,152,t,speed=8,k=0.62)
            qm(dd,258,98,t,GOLD,28)
            for at_,y,txt,col in ((1.0,178,'A : LE TOIT',CREAM),(1.7,226,'B : LA ROUE',CYAN),(2.5,274,'C : RIEN DU TOUT',CORAL)):
                if lt>at_: numcard(dd,cx,y,txt,col,13)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            wheel(dd,cx,296,66,94,t*3); thinrail(dd,296)
            if lt>0.3: stamp(dd,cx,108,'LA ROUE',GOLD,18)
            tagc(dd,cx,364,'UN BOUT SEULEMENT',GOLD)
        elif key=='r1':
            big_axes(dd,t)
            if lt>1.0:
                oc=GOLD if blink(t) else CORAL; h_=DW-RW-3
                for a_,b_,c_,d_ in ((cx-22,RY+6,44,3),(cx-22,RY+3+h_,44,3),(cx-22,RY+6,3,h_),(cx+19,RY+6,3,h_)): box(dd,a_,b_,c_,d_,fill=oc)
                arrow(dd,(258,318),(188,286),GOLD,4,12); lbl(dd,262,322,'REBORD',GOLD,10)
            lbl(dd,48,RY-20,'RAIL',CREAM,9)
            tagc(dd,cx,364,'SCHÉMA AGRANDI',GREY)
        elif key=='r5':
            # vue de face : roue, rebord à l'intérieur, rail
            box(dd,96,120,70,160,fill=STEELC,border=DARK,bw=3)
            box(dd,166,104,26,196,fill=rgb('#B58A4A'),border=DARK,bw=3)
            box(dd,104,280,54,14,fill=RAILC,border=DARK,bw=2); box(dd,120,294,22,30,fill=STEELD); box(dd,96,324,70,10,fill=STEELD)
            d=(8 if int(t*3)%2 else 0)
            arrow(dd,(250+d,292),(198,292),GOLD,6,14)
            lbl(dd,58,184,'ROUE',CREAM,10); lbl(dd,240,140,'REBORD',GOLD,10); lbl(dd,240,314,'IL BLOQUE',GOLD,9)
            tagc(dd,cx,364,'VU DE FACE',GREY)
        elif key=='r2':
            big_axes(dd,t)
            disc(dd,cx,RY,9 if blink(t) else 7,CYAN,DARK,2)
            arrow(dd,(246,316),(cx+14,RY+6),CYAN,4,12)
            lbl(dd,240,320,'VITESSE 0',CYAN,10)
            if lt>0.3: lbl(dd,cx,94,'ELLE ROULE SANS GLISSER',CREAM,9)
            tagc(dd,cx,364,'PENDANT UN INSTANT',CYAN)
        elif key=='r3':
            big_axes(dd,t)
            disc(dd,cx,RY,8,CYAN,DARK,2)
            p=min(1,lt/0.9)
            for h,L in ((RW,52),(2*RW,104)):
                y=RY-h
                if lt>0.3+(h>RW)*0.5:
                    arrow(dd,(cx,y),(cx+L*max(.15,p),y),GOLD,6,14); disc(dd,cx,y,5,GOLD,DARK,1)
            line(dd,(cx,RY),(cx,RY-2*RW),CYAN,2)
            if lt>1.6: lbl(dd,cx,94,'AU-DESSUS : EN AVANT',GOLD,10)
            tagc(dd,cx,364,'PLUS HAUT = PLUS VITE',GOLD)
        elif key=='r4':
            big_axes(dd,t)
            disc(dd,cx,RY,8,CYAN,DARK,2)
            arrow(dd,(cx,RY-2*RW),(cx+104,RY-2*RW),GOLD,6,14); arrow(dd,(cx,RY-RW),(cx+52,RY-RW),GOLD,6,14)
            disc(dd,cx,RY+(DW-RW),6,CORAL,CREAM,2)
            arrow(dd,(cx,RY+(DW-RW)),(cx-70-(6 if blink(t) else 0),RY+(DW-RW)),CORAL,8,18)
            if lt>0.8: stamp(dd,74,328,'EN ARRIÈRE',CORAL,11)
            tagc(dd,cx,364,'SOUS LE RAIL',CORAL)
        elif key=='r6':
            R=24.0; D=46.0; ry=250; th0=-1.0; thmax=7.2; x0=54.0
            def P(u): return (x0+R*(u-th0)-D*math.sin(u), ry-R+D*math.cos(u))
            th=th0+min(1,lt/1.2)*(thmax-th0)
            thinrail(dd,ry)
            wheel(dd,x0+R*(th-th0),ry,R,D,th)
            prev=None
            for i in range(301):
                u=th0+(thmax-th0)*i/300
                if u>th: break
                q=P(u)
                if prev: line(dd,prev,q,CORAL if q[0]<prev[0] else CREAM,4)
                prev=q
            if prev: disc(dd,prev[0],prev[1],6,CORAL,CREAM,2)
            lbl(dd,cx,110,'UN POINT DU REBORD',CREAM,9)
            if lt>1.3: lbl(dd,cx,324,'EN ROUGE : IL RECULE',CORAL,10)
            tagc(dd,cx,364,'MÊME À PLEINE VITESSE',CORAL)
        elif key=='r8':
            bx=cx-30; by=118
            dd.polygon([(a*S,b*S) for a,b in ((bx,by),(bx+60,by),(bx+60,by+86),(bx+30,by+64),(bx,by+86))],fill=GOLD,outline=DARK)
            insp(dd,cx,346,t,4.8)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#103'
    def fn(lay,dd):
        T(dd,'CE TRAIN FONCE…',SW/2,8,42,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUI RECULE ?',SW/2,50,52,'anton',40,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        train(dd,44,256,t,speed=10,k=1.2); rail(dd,256,scroll=t*130)
        arrow(dd,(96,152),(236,152),CYAN,8,18)
        arrow(dd,(214,302),(92,302),CORAL,11,24); qm(dd,246,276,t,CORAL,34)
        B.band(lay,SH-60,56); d2_=ImageDraw.Draw(lay); txt="UN MORCEAU DU TRAIN RECULE"; f=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-40,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#104','ENREGISTRE CETTE ÉNIGME')
