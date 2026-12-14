# génère render/build/mux/music des épisodes 099 et 100 (base 088)
import re,wave,numpy as np
src=open('render_e88.py').read()
head=src.split("NB='\\u00a0'")[0]
tail=src[src.index('def _glue'):]

COMMON=r"""
NB=' '
"""

body99=COMMON+r'''
WALL=rgb('#1C2440'); SHAFT=rgb('#0B0F1F'); CAB=rgb('#FFD23F'); GREEN=rgb('#4CC36B')
def tri(a,b=9.0):
    a=a%(2*b); return (a,1) if a<b else (2*b-a,-1)
def bld(dd,x0,base,fh,pos,going,t,w=150,hl=None,who=True,want=False,ends=False):
    # immeuble en coupe : étages 0..9, gaine à gauche, inspecteur au 1er
    top=base-10*fh
    box(dd,x0,top-4,w,base-top+8,fill=WALL,border=EDGE,bw=3,shadow=(4,4,BLACK))
    for k in range(10):
        y=base-(k+1)*fh
        if hl is not None and k in hl: box(dd,x0+44,y+1,w-47,fh-2,fill=rgb('#3A2F5A'))
        box(dd,x0+44,y+fh-2,w-47,2,fill=EDGE)
        T(dd,'0' if k==0 else str(k),x0+w-14,y+fh/2-7,12,'press',9,GOLD if (k==1 or (ends and k in (0,9))) else GREY,align='c')
    box(dd,x0+5,top,36,10*fh,fill=SHAFT)
    cy=base-(pos+1)*fh
    box(dd,x0+22,top,2,max(1,cy-top),fill=GREY)
    box(dd,x0+8,cy+2,30,fh-3,fill=CAB,border=DARK,bw=2)
    xx=x0+23; my=cy+fh/2
    if going>0: dd.polygon([((xx-8)*S,(my+5)*S),((xx+8)*S,(my+5)*S),(xx*S,(my-7)*S)],fill=DARK)
    else: dd.polygon([((xx-8)*S,(my-5)*S),((xx+8)*S,(my-5)*S),(xx*S,(my+7)*S)],fill=RED)
    if who:
        k=fh*1.3/24.0; feet=base-fh-2
        sprite(dd,DET,DPAL,x0+56,feet-24*k,k,20)
        if want:
            ax=x0+100; b=3 if int(t*3)%2 else 0
            dd.polygon([((ax-9)*S,(feet-8-b)*S),((ax+9)*S,(feet-8-b)*S),(ax*S,(feet-23-b)*S)],fill=GREEN,outline=DARK)
            box(dd,ax-3,feet-9-b,7,9,fill=GREEN)
def cycle(dd,t,low=None,high=None,show=18):
    # les 18 étages parcourus : 9 en montée, 9 en descente
    k_=0
    for j,(x,name) in enumerate(((96,'MONTÉE'),(196,'DESCENTE'))):
        lbl(dd,x+32,90,name,CYAN if j==0 else CORAL,10)
        for i in range(9):
            y=334-(i+1)*24
            col=WALL
            if k_<show: col=rgb('#4A5480')
            if low and i==0: col=CORAL
            if high and i>0: col=CYAN
            box(dd,x,y+2,64,20,fill=col,border=EDGE,bw=2)
            if low and i==0: T(dd,'1' if j==0 else '2',x+32,y+6,14,'press',11,DARK,align='c')
            if high and i>0: T(dd,str(i+2 if j==0 else i+10),x+32,y+6,14,'press',11,DARK,align='c')
            k_+=1
    box(dd,40,309,232,4,fill=GOLD)
    sprite(dd,DET,DPAL,48,309-24*1.6,1.6,20)
    lbl(dd,52,318,'1ER',GOLD,9)
HEADS_={'s1':[('L’inspecteur habite au ',CREAM),('1er étage',GOLD)],
 's2':[('Un immeuble : ',CREAM),('du 0 au 9e',GOLD)],
 's3':[('Un seul ascenseur, en ',CREAM),('allers-retours',CYAN)],
 's4':[('Il veut ',CREAM),('monter',GOLD),(', à un moment au hasard',CREAM)],
 'q':[('Il passe d’abord ',CREAM),('en descendant',CORAL),(NB+'?',CREAM)],
 'r0':[('Presque ',CREAM),('9 fois sur 10',GOLD),(NB+'!',CREAM)],
 'r1':[('Un tour complet : ',CREAM),('18 étages',GOLD)],
 'r2':[('En montant d’abord : ',CREAM),('2 sur 18',CORAL)],
 'r3':[('Sinon, il est plus haut : ',CREAM),('16 sur 18',CYAN)],
 'r4':[('16 sur 18, soit ',CREAM),('8 sur 9',GOLD),(NB+'!',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            bld(dd,62,340,25,6.5-min(lt,2)*0.6,-1,t,w=188,hl=(1,))
            tagc(dd,cx,364,'SON ÉTAGE : LE 1ER',GOLD)
        elif key=='s2':
            k=int(min(9,lt*6))
            bld(dd,62,340,25,6.0,-1,t,w=188,hl=(0,k),ends=True)
            tagc(dd,cx,364,'DU REZ-DE-CHAUSSÉE AU 9E',GOLD)
        elif key=='s3':
            p,g=tri(2+lt*5.5)
            bld(dd,62,340,25,p,g,t,w=188)
            tagc(dd,cx,364,'IL NE S’ARRÊTE JAMAIS',CYAN)
        elif key=='s4':
            p,g=tri(11+lt*4.0)
            bld(dd,62,340,25,p,g,t,w=188,want=True,hl=(1,))
            tagc(dd,cx,364,'IL VA CHEZ UN VOISIN, PLUS HAUT',GOLD)
        elif key=='q':
            p,g=tri(t*3.0)
            bld(dd,14,340,25,p,g,t,w=132,want=True)
            for y,txt,col,at_ in ((130,'A : 1/2',CREAM,2.9),(190,'B : 2/3',CYAN,3.7),(250,'C : 9/10',CORAL,4.5)):
                if lt>at_: numcard(dd,228,y,txt,col,13)
            qm(dd,228,84,t,GOLD,22)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,92,1.2)
            numcard(dd,cx,176,'C !',GOLD,30)
            numcard(dd,cx,248,'89 %',CORAL,30)
            if blink(t): star(dd,48,150,t,5); star(dd,264,150,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            cycle(dd,t,show=int(min(18,lt*4.5)))
            tagc(dd,cx,364,'9 À MONTER + 9 À DESCENDRE',GOLD)
        elif key=='r2':
            cycle(dd,t,low=True)
            tagc(dd,cx,364,'SEULEMENT 2 ÉTAGES SUR 18',CORAL)
        elif key=='r3':
            cycle(dd,t,high=True)
            tagc(dd,cx,364,'IL PASSE EN DESCENDANT',CYAN)
        elif key=='r4':
            numcard(dd,cx,96,'16/18',CYAN,22)
            arrow_d(dd,cx,147,24,CREAM)
            numcard(dd,cx,178,'8/9',GOLD,40)
            insp(dd,cx,346,t,3.0)
            if lt>1.3: stamp(dd,cx,260,'PAS DE MALCHANCE',RED,12)
            tagc(dd,cx,364,'JUSTE DES MATHS',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#099'
    def fn(lay,dd):
        T(dd,'TON ASCENSEUR VA',SW/2,6,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TOUJOURS À L’ENVERS ?',SW/2,48,44,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        bld(dd,64,338,23,5.2-(t%2.8)*0.7,-1,t,w=184,want=True,hl=(1,))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LA MALCHANCE ? NON !"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body100=COMMON+r'''
NARROW=rgb('#FF7A59'); WIDE=rgb('#3E6FB0'); SHORT=rgb('#FFD23F'); NODE=rgb('#121830')
GREEN=rgb('#4CC36B')
def line_(dd,a,b,w,col): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=w*S)
def flow(dd,pts,t,n,col=CREAM,speed=0.45):
    L=[math.hypot(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1]) for i in range(len(pts)-1)]; tot=sum(L)
    for j in range(n):
        d=((j/n+t*speed)%1.0)*tot
        for i,l in enumerate(L):
            if d<=l:
                x=pts[i][0]+(pts[i+1][0]-pts[i][0])*d/l; y=pts[i][1]+(pts[i+1][1]-pts[i][1])*d/l
                box(dd,x-4,y-3,9,7,fill=col,border=DARK,bw=1); break
            d-=l
def nlbl(dd,x,y,txt,col=CREAM,size=9):
    f=F('press',size); w=tw(txt,f,0)+12; box(dd,x-w/2,y,w,18,fill=CARD,border=col,bw=2); T(dd,txt,x-w/2+6,y+4,size+3,'press',size,col)
def net(dd,t,cy=206,h=92,short=False,hl=(),lab=('N/100','45','45','N/100'),show=(1,1,1,1),cars=None,carcol=CREAM):
    A=(34,cy); B_=(278,cy); C=(156,cy-h); D=(156,cy+h)
    E=((A,C,NARROW,7),(C,B_,WIDE,18),(A,D,WIDE,18),(D,B_,NARROW,7))
    for i,(a,b,col,w) in enumerate(E):
        if not show[i]: continue
        if i in hl and blink(t): line_(dd,a,b,w+8,CREAM)
        line_(dd,a,b,w,col)
    if short:
        line_(dd,C,D,13 if blink(t) else 11,CREAM); line_(dd,C,D,7,SHORT)
    paths={'top':[A,C,B_],'bot':[A,D,B_],'z':[A,C,D,B_]}
    for p,n in (cars or []): flow(dd,paths[p],t,n,carcol)
    for i,(a,b,col,w) in enumerate(E):
        if show[i] and lab[i]:
            mx=(a[0]+b[0])/2; my=(a[1]+b[1])/2
            (nlbl if any(ch.isdigit() for ch in lab[i]) else lbl)(dd,mx,my-9,lab[i],GOLD if i in hl else (NARROW if col==NARROW else CYAN))
    for p,n in ((A,'A'),(B_,'B')):
        disc(dd,p[0],p[1],17,NODE,GOLD,3); T(dd,n,p[0]+1,p[1]-9,18,'press',14,GOLD,align='c')
    for p,used in ((C,show[0] or show[1]),(D,show[2] or show[3])):
        if used: disc(dd,p[0],p[1],8,NODE,CREAM,3)
HEADS_={'s1':[('4000 voitures, ',CREAM),('de A à B',GOLD)],
 's2':[('Deux chemins, avec une ',CREAM),('petite route',CORAL),(' chacun',CREAM)],
 's3':[('Petite route : ',CREAM),('voitures ÷ 100',CORAL),(' minutes',CREAM)],
 's4':[('Grande route : ',CREAM),('toujours 45 min',CYAN)],
 's5':[('Moitié-moitié : ',CREAM),('65 minutes',GOLD),(' chacun',CREAM)],
 's6':[('Le maire ouvre un ',CREAM),('raccourci instantané',GOLD)],
 'q':[('Combien de temps ',CREAM),('maintenant',GOLD),(NB+'?',CREAM)],
 'r0':[('80 minutes : ',GOLD),('c’est pire',CORAL),(NB+'!',CREAM)],
 'r1':[('Petite route : ',CREAM),('40 au pire',GOLD),(', moins que 45',CREAM)],
 'r2':[('Tout le monde prend ',CREAM),('le même trajet',GOLD)],
 'r3':[('40 + 40 = ',CREAM),('80 minutes',CORAL)],
 'r4':[('L’ancien trajet'+NB+'? ',CREAM),('85 minutes',CORAL),(NB+'!',CREAM)],
 'r5':[('Le ',CREAM),('paradoxe de Braess',GOLD)],
 'r6':[('Notre ',CREAM),('100e énigme',GOLD),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            net(dd,t,cy=206,show=(0,0,0,0))
            box(dd,56,203,196,5,fill=GREY); arrow_r(dd,230,205,24,CREAM)
            for i in range(20):
                x=44+(i%5)*22; y=240+(i//5)*18
                if i<lt*22: box(dd,x,y,15,9,fill=CREAM,border=DARK,bw=1); box(dd,x+3,y-4,9,5,fill=CYAN)
            numcard(dd,cx,100,'4000',GOLD,22)
            tagc(dd,cx,364,'L’HEURE DE POINTE',GOLD)
        elif key=='s2':
            on=lt>0.9
            net(dd,t,lab=('PETITE','','','PETITE') if on else ('','','',''),hl=(0,3) if on else (),cars=[('top',5),('bot',5)])
            tagc(dd,cx,364,'PAR LE HAUT OU PAR LE BAS',CORAL)
        elif key=='s3':
            net(dd,t,lab=('N/100','','','N/100'),hl=(0,3),cars=[('top',5),('bot',5)])
            if lt>0.8: lbl(dd,cx,197,'N = VOITURES',CREAM,10)
            tagc(dd,cx,364,'PLUS DE MONDE = PLUS LENT',CORAL)
        elif key=='s4':
            net(dd,t,hl=(1,2),cars=[('top',5),('bot',5)])
            tagc(dd,cx,364,'LARGE : JAMAIS DE BOUCHON',CYAN)
        elif key=='s5':
            net(dd,t,cars=[('top',7),('bot',7)])
            if lt>0.5: nlbl(dd,cx,144,'2000',CREAM,9); nlbl(dd,cx,250,'2000',CREAM,9)
            if lt>1.3: numcard(dd,cx,183,'20+45=65',GOLD,12)
            tagc(dd,cx,364,'ÉQUILIBRE PARFAIT',GOLD)
        elif key=='s6':
            net(dd,t,short=lt>0.6,cars=[('top',6),('bot',6)])
            if lt>1.3: nlbl(dd,156,197,'0 MIN',GOLD,9)
            tagc(dd,cx,364,'UNE ROUTE EN PLUS, GRATUITE',GOLD)
        elif key=='q':
            net(dd,t,cy=188,h=84,short=True,cars=[('top',4),('bot',4),('z',4)])
            nlbl(dd,156,179,'0 MIN',GOLD,9)
            for x,txt,col,at_ in ((58,'A : 50',CREAM,3.2),(156,'B : 65',CYAN,3.7),(254,'C : 80',CORAL,4.4)):
                if lt>at_: numcard(dd,x,302,txt,col,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            numcard(dd,cx,104,'80 MIN',CORAL,28)
            nlbl(dd,cx,178,'AVANT : 65 MIN',CREAM,9)
            if lt>1.0: stamp(dd,cx,226,'+ 15 MIN',RED,18)
            insp(dd,cx,346,t,3.6)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            net(dd,t,cy=196,h=84,short=True,hl=(0,),lab=('40 MAX','45','45','40 MAX'),cars=[('top',8)])
            if lt>1.2: numcard(dd,cx,306,'40 < 45',GOLD,16)
            tagc(dd,cx,364,'LA PETITE GAGNE TOUJOURS',GOLD)
        elif key=='r2':
            net(dd,t,short=True,lab=('40','','','40'),cars=[('z',16)],carcol=GOLD,hl=(0,3))
            nlbl(dd,156,197,'0 MIN',GOLD,9)
            tagc(dd,cx,364,'PETITE, RACCOURCI, PETITE',GOLD)
        elif key=='r3':
            net(dd,t,cy=196,h=84,short=True,lab=('40','45','45','40'),cars=[('z',16)],carcol=GOLD)
            nlbl(dd,156,187,'0',GOLD,9)
            numcard(dd,cx,306,'40+40=80',CORAL,14)
            tagc(dd,cx,364,'TOUT LE MONDE BOUCHONNE',CORAL)
        elif key=='r4':
            net(dd,t,cy=196,h=84,short=True,lab=('40','45','',''),hl=(0,1),cars=[('top',1)],carcol=GREEN)
            numcard(dd,cx,306,'40+45=85',RED,14)
            if lt>2.0: stamp(dd,cx,196,'ENCORE PIRE',RED,13)
            tagc(dd,cx,364,'PERSONNE NE VEUT CHANGER',CORAL)
        elif key=='r5':
            net(dd,t,cy=206,h=92,short=True,lab=('','','',''),cars=[('z',16)],carcol=GOLD)
            if lt>1.9: stamp(dd,cx,206,'BRAESS, 1968',GOLD,14)
            tagc(dd,cx,364,'CHACUN A RAISON, TOUS PERDENT',GOLD)
        elif key=='r6':
            trophy(dd,cx,96,1.3)
            numcard(dd,cx,184,'100',GOLD,40)
            for i in range(26):
                rg=random.Random(i); x=rg.randint(16,290); y=(rg.randint(0,260)+t*(50+i*3))%260+86
                if x<64 or x>240: box(dd,x,y,5,5,fill=[CORAL,CYAN,CREAM,GOLD][i%4])
            insp(dd,cx,346,t,3.4)
            tagc(dd,cx,364,'MERCI D’ÊTRE LÀ !',GOLD)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#100'
    def fn(lay,dd):
        T(dd,'UNE ROUTE EN PLUS…',SW/2,6,42,'anton',31,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'PLUS DE BOUCHONS ?!',SW/2,48,46,'anton',32,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        net(dd,t,cy=208,h=90,short=True,lab=('PETITE','GRANDE','GRANDE','PETITE'),cars=[('z',14)],carcol=CREAM)
        stamp(dd,SW/2,326,'LA 100E !',CORAL,14)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="ET C’EST PROUVÉ"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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

for n,body,nx,pill in ((99,body99,'#100','ENREGISTRE L’ÉNIGME'),(100,body100,'#101','ENVOIE-LA À QUELQU’UN')):
    h=head.replace("B.NUM='#088'","B.NUM='#%03d'"%n)
    t_=re.sub(r"end=make_end2\('#0\d\d','[^']*'\)",f"end=make_end2('{nx}','{pill}')",tail)
    open(f'render_e{n}.py','w').write(h+body+t_)
if __name__=='__main__':
    mk(99,[('s1',2.82),('s2',5.02),('s3',7.60),('s4',11.76),('q',15.70)],
       [('r0',0.0),('r1',1.84),('r2',7.40),('r3',12.24),('r4',15.62),('r8',18.44)],['r0','r4'])
    mk(100,[('s1',2.36),('s2',5.30),('s3',7.98),('s4',10.96),('s5',13.80),('s6',16.92),('q',20.46)],
       [('r0',0.0),('r1',2.78),('r2',6.64),('r3',10.36),('r4',11.92),('r5',15.72),('r6',19.66),('r8',22.60)],['r0','r5'])
