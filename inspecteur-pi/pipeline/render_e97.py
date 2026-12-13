from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#097'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')

NB=' '

BODYC=rgb('#3E6FB0'); BODYD=rgb('#27487A'); INT=rgb('#1A2038'); SEAT=rgb('#6B4A2E')
BAL=rgb('#FF4D5E'); ROAD=rgb('#2A2F45'); AIR=rgb('#8FE3FF')
NOHAT=[''.join('.' if c in 'gG' else c for c in r) for r in DET]
def road(dd,y,t,move=True):
    box(dd,6,y,300,16,fill=ROAD)
    off=(t*90)%34 if move else 0
    for i in range(10):
        x=6+i*34-off
        if 6<=x and x+16<=306: box(dd,x,y+7,16,3,fill=CREAM)
def car(dd,cx,base,k=1.0,t=0.0,move=True,ang=0.0,balloon=True,lean=0.0,driver=True,air=None,hat=True):
    """voiture vue en coupe, l'avant est à droite ; base = sol ; ang>0 = ballon vers l'avant"""
    def X(x): return cx+x*k
    def Y(y): return base+y*k+(math.sin(t*13)*0.8 if move else 0)
    def poly(p,fill,outline=DARK,w=3): dd.polygon([(X(x)*S,Y(y)*S) for x,y in p],fill=fill,outline=outline,width=max(1,int(w*k))*S)
    poly([(-142,-22),(-142,-92),(-118,-176),(52,-176),(98,-106),(142,-92),(142,-22)],BODYC)
    poly([(-128,-40),(-128,-92),(-108,-164),(46,-164),(96,-90),(96,-40)],INT,BODYD,3)
    if air is not None:
        rg=random.Random(7)
        for i in range(84):
            u=(i%12+rg.random()*0.9)/12.0; v=(i//12+rg.random()*0.8)/7.0
            y=-156+v*108
            xl=-122+max(0,(-92-y))/72.0*20
            xr=90 if y>=-90 else 40+(y+164)*50/74.0
            disc(dd,X(xl+(u**(1.0/(1.0+1.6*air)))*(xr-xl)),Y(y),2.4*k,AIR)
    # siège
    poly([(-6,-42),(-18,-108),(-4,-110),(10,-58),(52,-56),(52,-42)],SEAT,DARK,2)
    if driver:
        ix=22+lean*18
        kk=4.2*k; top=Y(-44)-24*kk+2
        sprite(dd,NOHAT[3:19],DPAL,X(ix)-10*kk,top+3*kk,kk,20)
        if hat: sprite(dd,DET[:3],DPAL,X(ix)-10*kk,top,kk,20)
        disc(dd,X(74),Y(-70),18*k,None,CREAM,max(1,int(4*k)))
    if balloon:
        ax,ay=-46,-44
        L=78; bx=ax+math.sin(ang)*L; by=ay-math.cos(ang)*L
        dd.line([(X(ax)*S,Y(ay)*S),(X((ax+bx)/2-math.sin(ang)*3)*S,Y((ay+by)/2)*S),(X(bx)*S,Y(by)*S)],fill=CREAM,width=2*S)
        ex=bx+math.sin(ang)*18; ey=by-math.cos(ang)*18
        dd.ellipse([X(ex-21)*S,Y(ey-24)*S,X(ex+21)*S,Y(ey+22)*S],fill=BAL,outline=DARK,width=2*S)
        disc(dd,X(ex-8),Y(ey-10),5*k,rgb('#FFC2C8'))
        dd.polygon([(X(bx-5)*S,Y(by+3)*S),(X(bx+5)*S,Y(by+3)*S),(X(bx)*S,Y(by-6)*S)],fill=BAL)
    for x in (-90,90):
        disc(dd,X(x),base-20*k,24*k,DARK,CREAM,max(1,int(3*k))); disc(dd,X(x),base-20*k,7*k,CREAM)
    box(dd,X(136),Y(-70),8*k,12*k,fill=GOLD)
    if not move and lean>0: box(dd,X(-144),Y(-70),8*k,14*k,fill=RED)
def cat(dd,x,y,t,k=1.0):
    O=rgb('#F29A3A')
    box(dd,x-18*k,y-18*k,34*k,16*k,fill=O,border=DARK,bw=2)
    box(dd,x-30*k,y-30*k,18*k,18*k,fill=O,border=DARK,bw=2)
    for ex in (x-30*k,x-18*k): dd.polygon([(ex*S,(y-30*k)*S),((ex+6*k)*S,(y-39*k)*S),((ex+8*k)*S,(y-30*k)*S)],fill=O,outline=DARK)
    box(dd,x-27*k,y-24*k,3*k,4*k,fill=DARK); box(dd,x-19*k,y-24*k,3*k,4*k,fill=DARK)
    box(dd,x+14*k,y-32*k,5*k,18*k,fill=O,border=DARK,bw=1)
    p=math.sin(t*14)*3
    for i,lx in enumerate((-16,-8,4,12)): box(dd,x+lx*k,y-3*k,5*k,(9+(p if i%2 else -p))*k,fill=O,border=DARK,bw=1)
def loupe(dd,x,y):
    disc(dd,x,y,9,AIR,GOLD,4); dd.line([((x-7)*S,(y+7)*S),((x-17)*S,(y+17)*S)],fill=GOLD,width=4*S)
def streaks(dd,x,y,n=3):
    for i in range(n): box(dd,x,y+i*10,22-i*4,3,fill=CREAM)
def bottle(dd,cx,cy,bx):
    box(dd,cx-108,cy-34,196,68,fill=rgb('#2F6FB5'),border=CREAM,bw=3,shadow=(4,4,BLACK))
    box(dd,cx+88,cy-18,18,36,fill=rgb('#2F6FB5'),border=CREAM,bw=3)
    box(dd,cx+106,cy-13,12,26,fill=CORAL,border=DARK,bw=2)
    dd.ellipse([(bx-26)*S,(cy-30)*S,(bx+26)*S,(cy-4)*S],fill=rgb('#D9F6FF'),outline=DARK,width=2*S)
HEADS_={'s1':[('L’inspecteur roule, ',CREAM),('fenêtres fermées',GOLD)],
 's2':[('Derrière lui : un ',CREAM),('ballon d’hélium',CORAL)],
 's3':[('Un chat traverse'+NB+': ',CREAM),('il freine'+NB+'!',GOLD)],
 's4':[('Tout part ',CREAM),('vers l’avant',CYAN)],
 'q':[('Et le ',CREAM),('ballon',CORAL),(NB+'? Où va-t-il'+NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('vers l’arrière',GOLD),(NB+'!',CREAM)],
 'r1':[('Dans la voiture, ',CREAM),('l’air a un poids',CYAN)],
 'r2':[('Au freinage, l’air ',CREAM),('se tasse devant',CYAN)],
 'r3':[('Devant, l’air ',CREAM),('pousse plus fort',GOLD)],
 'r4':[('Le ballon est ',CREAM),('chassé vers l’arrière',CORAL)],
 'r5':[('Une ',CREAM),('bulle',CYAN),(' dans l’eau fait pareil',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            car(dd,156,330,1.0,t,balloon=False); road(dd,330,t)
            tagc(dd,cx,364,'VITRES ET PORTES FERMÉES',GOLD)
        elif key=='s2':
            car(dd,156,330,1.0,t,ang=math.sin(t*2)*0.05); road(dd,330,t)
            lbl(dd,112,112,'PLUS LÉGER QUE L’AIR',CORAL,10); arrow_d(dd,110,134,16,CORAL)
            tagc(dd,cx,364,'ATTACHÉ PAR UNE FICELLE',CORAL)
        elif key=='s3':
            stop=lt>1.3
            car(dd,104,330,0.62,t,move=not stop,ang=0.0); road(dd,330,t,not stop)
            x=330-ease(min(1,lt/1.2))*70
            cat(dd,x,324,t if lt<1.3 else 0.3,1.2)
            if stop: stamp(dd,cx,150,'FREIN !',RED,22)
            tagc(dd,cx,364,'COUP DE FREIN BRUTAL',CORAL)
        elif key=='s4':
            k=ease(min(1,lt/1.0))
            car(dd,156,330,1.0,t,move=False,balloon=False,lean=k,hat=lt<0.2); road(dd,330,t,False)
            if lt>=0.2:
                hx=170+ease(min(1,(lt-0.2)/1.4))*36
                sprite(dd,DET[:3],DPAL,hx-26,171+math.sin(t*8)*2,2.6,20)
                streaks(dd,hx-48,170)
            if lt>1.5:
                loupe(dd,238,228)
            tagc(dd,cx,364,'CHAPEAU, LOUPE, CONDUCTEUR…',CYAN)
        elif key=='q':
            car(dd,156,304,0.86,t,move=False,ang=math.sin(t*3)*0.06); road(dd,304,t,False)
            for i,(x,txt,col,at_) in enumerate(((58,'A : AVANT',CYAN,0.9),(156,'B : DROIT',CREAM,1.9),(254,'C : ARRIÈRE',CORAL,2.8))):
                if lt>at_: lbl(dd,x,328,txt,col,10)
            T(dd,'AVANT >>',262,100,14,'press',9,GOLD,align='c')
            qm(dd,156,88,t,GOLD,30)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            a=-0.62*ease(min(1,max(0,(lt-0.5)/1.0)))
            car(dd,156,330,1.0,t,move=False,ang=a,lean=1.0); road(dd,330,t,False)
            if lt>0.9: stamp(dd,cx,112,'VERS L’ARRIÈRE',GOLD,15)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            car(dd,156,330,1.0,t,air=0.0,ang=0.0,balloon=False,driver=False); road(dd,330,t)
            numcard(dd,cx,96,'1 M³ ≈ 1,2 kg',CYAN,13)
            tagc(dd,cx,364,'L’AIR PÈSE, LUI AUSSI',CYAN)
        elif key=='r2':
            a=ease(min(1,max(0,(lt-0.3)/2.2)))
            car(dd,156,330,1.0,t,move=False,air=a,balloon=False,driver=False); road(dd,330,t,False)
            box(dd,70,108,150,26,fill=CARD,border=CYAN,bw=2); T(dd,'IL CONTINUE',145,116,12,'silk7',11,CYAN,align='c')
            arrow_r(dd,228,121,46,CYAN)
            tagc(dd,cx,364,'COMME TOI SUR TON SIÈGE',CYAN)
        elif key=='r3':
            car(dd,156,330,1.0,t,move=False,air=1.0,balloon=False,driver=False); road(dd,330,t,False)
            lbl(dd,82,108,'MOINS SERRÉ',CREAM,10); lbl(dd,232,108,'PLUS SERRÉ',GOLD,10)
            x=252-ease(min(1,lt/1.6))*120
            box(dd,x,232,68,14,fill=GOLD,border=DARK,bw=2)
            dd.polygon([((x+2)*S,222*S),((x-24)*S,239*S),((x+2)*S,256*S)],fill=GOLD,outline=DARK,width=2*S)
            tagc(dd,cx,364,'LA POUSSÉE VA VERS L’ARRIÈRE',GOLD)
        elif key=='r4':
            a=-0.62*ease(min(1,max(0,(lt-1.4)/1.6)))
            car(dd,156,330,1.0,t,move=False,air=1.0,ang=a,driver=False); road(dd,330,t,False)
            if lt>2.0:
                box(dd,150,196,62,14,fill=GOLD,border=DARK,bw=2)
                dd.polygon([(152*S,186*S),(126*S,203*S),(152*S,220*S)],fill=GOLD,outline=DARK,width=2*S)
            lbl(dd,cx,108,'PLUS LÉGER QUE L’AIR',CORAL,10)
            tagc(dd,cx,364,'IL FILE DU CÔTÉ OÙ ÇA POUSSE MOINS',CORAL) if False else tagc(dd,cx,364,'DU CÔTÉ LE MOINS SERRÉ',CORAL)
        elif key=='r5':
            k=ease(min(1,max(0,(lt-0.6)/1.2)))
            bottle(dd,150,224,166-k*84)
            lbl(dd,cx,128,'BOUTEILLE COUCHÉE',CYAN,10)
            box(dd,120,156,56,8,fill=GOLD); dd.polygon([(122*S,149*S),(104*S,160*S),(122*S,171*S)],fill=GOLD)
            T(dd,'BULLE',210,154,14,'press',11,CREAM,align='c')
            if k>0.2: stamp(dd,cx,302,'FREIN : ELLE RECULE',GOLD,11)
            tagc(dd,cx,364,'ESSAIE (EN PASSAGER) !',CYAN)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#097'
    def fn(lay,dd):
        T(dd,'LA VOITURE FREINE :',SW/2,6,46,'anton',34,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'OÙ VA LE BALLON ?',SW/2,50,52,'anton',40,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        car(dd,156,330,1.0,t,move=False,ang=math.sin((t-1.0)*5)*0.32,lean=0.7); road(dd,330,0,False)
        arrow_r(dd,100,130,44,CORAL)
        box(dd,20,128,34,5,fill=CORAL); dd.polygon([(22*S,122*S),(8*S,130.5*S),(22*S,139*S)],fill=CORAL)
        T(dd,'?',76,112+(int(t*4)%2)*5-(int(1.0*4)%2)*5,34,'press',26,CREAM,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TON INSTINCT TE MENT"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#098','ENREGISTRE L’ÉNIGME')
