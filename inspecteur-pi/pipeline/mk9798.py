# génère render/build/mux/music des épisodes 097 et 098 (base 088)
import re,wave,numpy as np
src=open('render_e88.py').read()
head=src.split("NB='\\u00a0'")[0]
tail=src[src.index('def _glue'):]

COMMON=r"""
NB=' '
"""

body97=COMMON+r'''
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
'''

body98=COMMON+r'''
JUICE=rgb('#FF9B2F'); JUICEL=rgb('#FFC56B'); GLASS=rgb('#BFEFFF'); BARC=rgb('#6B4A2E'); BARD=rgb('#4A3220')
def glass(dd,cx,ya,H,W,f=0.0,stem=34,outline=GLASS,dash_half=False,small=False):
    """verre conique : pointe en (cx,ya), hauteur H, demi-largeur W en haut, rempli à la fraction f de la hauteur"""
    if stem:
        box(dd,cx-3,ya,6,stem,fill=GLASS); box(dd,cx-W*0.45,ya+stem,W*0.9,7,fill=GLASS,border=DARK,bw=2)
    dd.polygon([(cx*S,ya*S),((cx-W)*S,(ya-H)*S),((cx+W)*S,(ya-H)*S)],fill=rgb('#1C2A4A'))
    if f>0.03:
        dd.polygon([(cx*S,ya*S),((cx-W*f)*S,(ya-H*f)*S),((cx+W*f)*S,(ya-H*f)*S)],fill=JUICE)
        box(dd,cx-W*f,ya-H*f,2*W*f,3,fill=JUICEL)
    for a,b in (((cx,ya),(cx-W,ya-H)),((cx,ya),(cx+W,ya-H)),((cx-W,ya-H),(cx+W,ya-H))):
        dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=outline,width=3*S)
def dashline(dd,x0,x1,y,col=GOLD):
    x=x0
    while x<x1: box(dd,x,y-1,min(7,x1-x),3,fill=col); x+=12
def vdim(dd,x,y0,y1,col=GOLD):
    box(dd,x,y0,3,y1-y0,fill=col)
    for y in (y0,y1-3): box(dd,x-6,y,15,3,fill=col)
def counter(dd,y): box(dd,8,y,296,14,fill=BARC,border=BARD,bw=2)
def cube(dd,x,y,a,col):
    d=a*0.45
    def P(p,c): dd.polygon([(u*S,v*S) for u,v in p],fill=c,outline=DARK,width=2*S)
    dk=tuple(int(c*0.65) for c in col); lt_=tuple(min(255,int(c*1.2)) for c in col)
    P([(x,y),(x+a,y),(x+a,y+a),(x,y+a)],col)
    P([(x,y),(x+d,y-d),(x+a+d,y-d),(x+a,y)],lt_)
    P([(x+a,y),(x+a+d,y-d),(x+a+d,y+a-d),(x+a,y+a)],dk)
def eight(dd,x0,y0,a,t,n=8):
    d=a*0.45; k=0
    for z in (1,0):          # fond puis devant
        for row in (1,0):    # bas puis haut
            for c in (0,1):
                if k<n: cube(dd,x0+c*a+z*d,y0+row*a-z*d,a,JUICE if (z==0 and row==1 and c==0) else STEEL)
                k+=1
HEADS_={'s1':[('Un verre en forme de ',CREAM),('cône',CYAN)],
 's2':[('Rempli jusqu’à ',CREAM),('mi-hauteur',GOLD)],
 's3':[('Le serveur'+NB+': « ',CREAM),('à moitié plein',GOLD),(NB+'! »',CREAM)],
 's4':[('L’inspecteur ',CREAM),('a un doute',CORAL)],
 'q':[('Quelle ',CREAM),('part du verre',GOLD),(' a-t-il reçue'+NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('un huitième',GOLD),(' seulement'+NB+'!',CREAM)],
 'r1':[('Regarde le ',CREAM),('petit cône',GOLD),(' de jus',CREAM)],
 'r2':[('Deux fois ',CREAM),('moins haut',GOLD)],
 'r3':[('Moins ',CREAM),('large',CYAN),(' et moins ',CREAM),('profond',CORAL)],
 'r4':[('2 × 2 × 2 = ',GOLD),('8 fois moins',CREAM)],
 'r5':[('La vraie moitié : aux ',CREAM),('4/5 de la hauteur',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
GY_=296; H=170; W=88
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            insp(dd,62,328,t,5.4); glass(dd,206,GY_,H,W,0.0); counter(dd,330)
            box(dd,226,GY_-2,26,5,fill=GOLD); dd.polygon([(228*S,(GY_-8)*S),(214*S,(GY_+0.5)*S),(228*S,(GY_+9)*S)],fill=GOLD); lbl(dd,270,GY_-9,'POINTE',GOLD,10)
            tagc(dd,cx,364,'UN JUS, S’IL VOUS PLAÎT',GOLD)
        elif key=='s2':
            f=0.5*ease(min(1,lt/1.8))
            if lt<1.8:
                box(dd,152,96,8,GY_-96-H*f,fill=JUICE)
            glass(dd,156,GY_,H,W,f)
            if lt>1.6:
                dashline(dd,40,272,GY_-H*0.5); vdim(dd,268,int(GY_-H*0.5),GY_); vdim(dd,268,GY_-H,int(GY_-H*0.5),CYAN)
                lbl(dd,54,GY_-H*0.5-22,'MILIEU',GOLD,10)
            tagc(dd,cx,364,'PILE À LA MOITIÉ DE LA HAUTEUR',GOLD)
        elif key=='s3':
            glass(dd,206,GY_,H,W,0.5); insp(dd,62,328,t,5.4); counter(dd,330)
            box(dd,12,84,128,34,fill=CARD,border=GOLD,bw=3,shadow=(3,3,BLACK))
            T(dd,'ET VOILÀ !',76,94,16,'press',11,GOLD,align='c')
            tagc(dd,cx,364,'VRAIMENT ?',CORAL)
        elif key=='s4':
            glass(dd,206,GY_,H,W,0.5); insp(dd,76,328,t,6.6); counter(dd,330)
            qm(dd,76,110,t,CORAL,36)
            tagc(dd,cx,364,'IL SORT SA LOUPE',CORAL)
        elif key=='q':
            glass(dd,86,286,150,66,0.5,stem=30)
            for y,txt,col,at_ in ((128,'A : 1/2',CREAM,2.7),(188,'B : 1/4',CYAN,3.5),(248,'C : 1/8',CORAL,4.2)):
                if lt>at_: numcard(dd,230,y,txt,col,13)
            qm(dd,230,88,t,GOLD,22)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,96,1.3)
            numcard(dd,cx,178,'1/8',GOLD,40)
            if lt>0.8: glass(dd,cx,326,70,40,0.5,stem=0)
            if blink(t): star(dd,48,150,t,5); star(dd,264,150,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            glass(dd,156,GY_,H,W,0.5)
            if blink(t):
                for a,b in (((156,GY_),(112,GY_-85)),((156,GY_),(200,GY_-85)),((112,GY_-85),(200,GY_-85))):
                    dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=GOLD,width=5*S)
            lbl(dd,64,268,'PETIT CÔNE',GOLD,10); lbl(dd,250,96,'GRAND CÔNE',CYAN,10)
            tagc(dd,cx,364,'MÊME FORME, EN PLUS PETIT',GOLD)
        elif key=='r2':
            glass(dd,156,GY_,H,W,0.5)
            vdim(dd,44,GY_-H,GY_,CYAN); vdim(dd,268,GY_-85,GY_,GOLD)
            dashline(dd,200,262,GY_-85)
            lbl(dd,58,330,'HAUTEUR 2',CYAN,10); lbl(dd,254,330,'HAUTEUR 1',GOLD,10)
            tagc(dd,cx,364,'PREMIÈRE DIVISION PAR 2',GOLD)
        elif key=='r3':
            lbl(dd,cx,96,'LA SURFACE, VUE DE DESSUS',CREAM,10)
            disc(dd,cx,216,88,rgb('#1C2A4A'),GLASS,3); disc(dd,cx,216,44,JUICE,JUICEL,3)
            box(dd,cx-88,215,176,3,fill=CYAN); box(dd,cx-44,214,88,6,fill=GOLD)
            if lt>1.0:
                box(dd,cx-2,128,3,176,fill=CORAL); box(dd,cx-3,172,6,88,fill=GOLD)
            lbl(dd,cx,314,'LARGEUR ÷ 2',CYAN,10)
            if lt>1.0: lbl(dd,cx,336,'PROFONDEUR ÷ 2',CORAL,10)
            tagc(dd,cx,364,'DEUX AUTRES DIVISIONS PAR 2',CYAN)
        elif key=='r4':
            numcard(dd,cx,96,'2 x 2 x 2 = 8',GOLD,15)
            n=min(8,1+int(lt*6))
            eight(dd,84,208,60,t,n)
            tagc(dd,cx,364,'1 PETIT SUR 8',GOLD)
        elif key=='r5':
            f=0.5+0.294*ease(min(1,max(0,(lt-1.2)/1.8)))
            glass(dd,156,GY_,H,W,f)
            dashline(dd,40,272,GY_-85,CREAM); lbl(dd,48,GY_-85+6,'1/8',CREAM,10)
            if lt>2.8:
                dashline(dd,40,272,GY_-H*0.794); lbl(dd,48,GY_-H*0.794-22,'MOITIÉ',GOLD,10)
                vdim(dd,268,int(GY_-H*0.794),GY_)
            tagc(dd,cx,364,'PRESQUE AUX 4/5 DE HAUT',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#098'
    def fn(lay,dd):
        T(dd,'À MOITIÉ PLEIN ?',SW/2,6,48,'anton',38,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'VRAIMENT ?',SW/2,52,54,'anton',48,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        glass(dd,196,296,166,86,0.5); insp(dd,62,336,t,6.0); counter(dd,336)
        dashline(dd,108,290,296-83,GOLD if int(t*4)%2==0 else CREAM)
        T(dd,'?',196,146+math.sin((t-1.0)*9)*5,40,'press',34,CORAL,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TON ŒIL TE TROMPE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
b88=open('build_e88.py').read()
def onset(f):
    w=wave.open(f); x=np.abs(np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float))/32768
    return round(float(np.argmax(x>0.02))/w.getframerate(),2)
def mk(n,sk,ak,chimes):
    on1=onset(f'ep{n}/voix/01_histoire.wav'); on3=onset(f'ep{n}/voix/03_reponse.wav')
    s=b88.replace('e88',f'e{n}').replace('ep88',f'ep{n}')
    s=re.sub(r"L=0\.23; a=add",f"L={on1}; a=add",s)
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)",lambda m:f"for k,t in {sk}: T[k]=at(a,t-0.06,L)",s)
    s=re.sub(r"L=0\.3; c_=add",f"L={on3}; c_=add",s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)",lambda m:f"for k,t in {ak}: T[k]=at(c_,max(t-0.06,L),L)",s)
    keys=[k for k,_ in sk]; akeys=[k for k,_ in ak]
    s=re.sub(r"for k in \['s2'.*?\]: whoosh",lambda m:f"for k in {keys[1:]+akeys[1:]}: whoosh",s)
    s=s.replace("chime(T['r0']);chime(T['r3']);",''.join(f"chime(T['{c}']);" for c in chimes))
    s=s.replace("for k,t in [('e0', 0.0), ('e1', 2.0), ('e2', 2.75), ('e3', 3.8)]","for k,t in [('e0', 0.0), ('e1', 2.0), ('e2', 2.75), ('e3', 3.86)]")
    order=['cover']+keys+['dec','cd']+akeys+['e0','e1','e2','e3']
    s=re.sub(r"order=\[.*?\]\n",lambda m:f"order={order}\n",s)
    open(f'build_e{n}.py','w').write(s)
    open(f'mux_e{n}.sh','w').write(open('mux_e88.sh').read().replace('e88',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e88.py').read().replace('music_e88',f'music_e{n}'))
    print(n,'onsets',on1,on3)

for n,body,nx,pill in ((97,body97,'#098','ENREGISTRE L’ÉNIGME'),(98,body98,'#099','ENVOIE-LA À QUELQU’UN')):
    h=head.replace("B.NUM='#088'","B.NUM='#0%d'"%n)
    t_=re.sub(r"end=make_end2\('#0\d\d','[^']*'\)",f"end=make_end2('{nx}','{pill}')",tail)
    open(f'render_e{n}.py','w').write(h+body+t_)
if __name__=='__main__':
    mk(97,[('s1',2.9),('s2',5.56),('s3',9.54),('s4',12.56),('q',16.58)],
       [('r0',0.0),('r1',2.32),('r2',5.42),('r3',9.36),('r4',12.06),('r5',17.38),('r8',19.94)],['r0','r4'])
    mk(98,[('s1',3.02),('s2',7.46),('s3',10.58),('s4',12.46),('q',15.42)],
       [('r0',0.0),('r1',2.54),('r2',4.02),('r3',5.72),('r4',8.76),('r5',11.88),('r8',16.12)],['r0','r5'])
