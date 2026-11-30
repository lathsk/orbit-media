from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
B.NUM='#072'
def blink(t): return int(t*2.5)%2==0
SILV=rgb('#8FB8E8')
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def coin(dd,cx,cy,r,f,hl=None,dim=False,flip=0.0):
    col=GOLD if f=='P' else SILV
    if dim: col=DIM
    ring={'g':GRN,'c':CORAL,None:None}[hl]
    if ring: disc(dd,cx,cy,r+4,ring)
    disc(dd,cx,cy,r+2,DARK); disc(dd,cx,cy,r,col)
    disc(dd,cx,cy,r-4,col,lerpc(col,(0,0,0),0.25) if not dim else None,1)
    sz=max(7,int(r*0.9))
    T(dd,f if f in 'PF' else '?',cx,cy-sz*0.55,sz+4,'press',sz,DARK,align='c')
def lerpc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def trio(dd,cx,cy,combo,r=18,gap=62,hl='g',pair=True,dim=False,yb=0.0,t=0.0):
    xs=[cx-gap,cx,cx+gap]
    ident=None
    for i,j in ((0,1),(0,2),(1,2)):
        if combo[i]==combo[j]: ident=(i,j); break
    for k in range(3):
        h=hl if (pair and ident and k in ident) else None
        coin(dd,xs[k],cy+math.sin(t*3+k)*yb,r,combo[k],h,dim)
def cardn(dd,cx,y,txt,col=GOLD,size=22): return numcard(dd,cx,y,txt,col,size)
COMBOS=['PPP','PPF','PFP','FPP','PFF','FPF','FFP','FFF']
def grid(dd,y0=140,r=10,mode='all',lt=9.0):
    cs=[80,232]
    for i,c in enumerate(COMBOS):
        cx=cs[i%2]; cy=y0+(i//2)*54
        if lt<0.15*i+0.1: continue
        same=(c in('PPP','FFF'))
        dim=(mode=='same' and not same) or (mode=='mixed' and same)
        xs=[cx-26,cx,cx+26]
        col=GRN if (mode=='same' and same) else (CORAL if (mode=='mixed' and not same) else None)
        if col: box(dd,cx-46,cy-r-7,92,2*r+14,fill=None,border=col,bw=2)
        for k in range(3): coin(dd,xs[k],cy,r,c[k],None,dim)
HEADS={'s1':[('Trois pièces ',CREAM),('lancées :',GOLD),(' tu vas te ',CREAM),('tromper !',CORAL)],
 's2':[('Deux sont ',CREAM),('toujours identiques',CYAN)],
 's3':[('Deux ',CREAM),('piles',GOLD),(' ou deux ',CREAM),('faces',CYAN)],
 's4':[('La ',CREAM),('troisième',CORAL),(' : pile ou face, ',CREAM),('1 sur 2',GOLD)],
 's5':[('Donc ',CREAM),('1 chance sur 2',GOLD),(' que les trois soient identiques ?',CREAM)],
 'q':[('Quelle est la ',CREAM),('vraie probabilité ?',CORAL)],
 'r0':[('Seulement ',CREAM),('1 sur 4\u00a0!',GOLD)],
 'r1':[('La ',CREAM),('2e',CYAN),(' doit copier la ',CREAM),('1re',GOLD)],
 'r2':[('1 chance sur ',CREAM),('2',GOLD)],
 'r3':[('La ',CREAM),('3e',CORAL),(' doit copier aussi',CREAM)],
 'r4':[('Encore ',CREAM),('1 chance sur 2',GOLD)],
 'r5':[('1/2',CYAN),(' × ',CREAM),('1/2',CYAN),(' = ',CREAM),('1/4',GOLD)],
 'r6':[('Le piège : on choisit la ',CREAM),('paire',CORAL),(' après coup',CREAM)],
 'r7':[('Vérifions : ',CREAM),('8 résultats',GOLD),(' possibles',CREAM)],
 'r8':[('Seulement ',CREAM),('2',GOLD),(' sont identiques',CREAM)],
 'r9':[('Les ',CREAM),('6',CORAL),(' autres ',CREAM),('mélangent',CORAL),(' pile et face',CREAM)],
 'r10':[('2',GOLD),(' sur ',CREAM),('8',CYAN),(' = ',CREAM),('1 sur 4',GOLD)],
 'r11':[('Envoie-la !',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
CYC=['PPF','FPF','PFP','FFF','PPP']
def cyc(t,period=0.8): return CYC[int(t/period)%len(CYC)]
def envelope(dd,cx,by,t):
    bx=cx-46; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            c=cyc(t,0.7); trio(dd,cx,236,c,20,76,pair=False,yb=6,t=t)
            qm(dd,cx,128,t)
            tagc(dd,cx,364,'TROIS PIÈCES LANCÉES',GOLD)
        elif key=='s2':
            c=cyc(lt,0.9); trio(dd,cx,226,c,20,76)
            lbl(dd,cx,290,'AU MOINS DEUX PAREILLES',GRN,10)
            tagc(dd,cx,364,'TOUJOURS UNE PAIRE',CYAN)
        elif key=='s3':
            coin(dd,64,200,22,'P'); coin(dd,112,200,22,'P')
            coin(dd,200,200,22,'F'); coin(dd,248,200,22,'F')
            lbl(dd,88,250,'DEUX PILES',GOLD,10); lbl(dd,224,250,'DEUX FACES',CYAN,10)
            tagc(dd,cx,364,'PILES OU FACES',GOLD)
        elif key=='s4':
            coin(dd,70,200,22,'P',hl='g'); coin(dd,128,200,22,'P',hl='g')
            fl='P' if int(lt*5)%2==0 else 'F'
            coin(dd,236,200,24,fl)
            lbl(dd,99,256,'LA PAIRE',GRN,10); lbl(dd,236,256,'LA 3E : 1 SUR 2',GOLD,9)
            tagc(dd,cx,364,'PILE OU FACE : 1 SUR 2',GOLD)
        elif key=='s5':
            cardn(dd,cx,124,'1 SUR 2 ?',GOLD,20)
            trio(dd,cx,260,'PPP' if int(lt*1.2)%2==0 else 'FFF',18,70,'g',True)
            tagc(dd,cx,364,'LES TROIS IDENTIQUES ?',CYAN)
        elif key=='q':
            qm(dd,cx,128,t,CORAL,48)
            trio(dd,cx,252,cyc(t,0.6),18,70,pair=False,yb=5,t=t)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            cardn(dd,cx,150,'1 SUR 4',GOLD,30)
            if blink(t): star(dd,26,124,t,4); star(dd,286,124,t+1,4)
            trio(dd,cx,290,'PPP',16,62,'g',True)
            tagc(dd,cx,364,'PAS 1 SUR 2 : 1 SUR 4',GOLD)
        elif key=='r1':
            coin(dd,70,210,24,'P')
            f2='P' if lt>1.3 else ('P' if int(lt*6)%2==0 else 'F')
            coin(dd,170,210,24,f2,hl='g' if lt>1.3 else None)
            arrow_r(dd,100,210,40,CREAM)
            coin(dd,262,210,24,'?',dim=True)
            if lt>1.3: check(dd,170,270,14,5,GRN)
            lbl(dd,cx,320,'LA 2E COPIE LA 1RE',CYAN,10)
            tagc(dd,cx,364,'LA DEUXIÈME COPIE LA PREMIÈRE',CYAN)
        elif key=='r2':
            cardn(dd,cx,150,'1 SUR 2',GOLD,28)
            coin(dd,cx-34,270,22,'P',hl='g'); coin(dd,cx+34,270,22,'P',hl='g')
            tagc(dd,cx,364,'UNE CHANCE SUR DEUX',GOLD)
        elif key=='r3':
            coin(dd,70,210,22,'P',hl='g'); coin(dd,126,210,22,'P',hl='g')
            f3='P' if lt>1.4 else ('P' if int(lt*6)%2==0 else 'F')
            coin(dd,236,210,24,f3,hl='g' if lt>1.4 else None)
            if lt>1.4: check(dd,236,268,14,5,GRN)
            lbl(dd,cx,320,'LA 3E COPIE AUSSI',CORAL,10)
            tagc(dd,cx,364,'LA TROISIÈME COPIE AUSSI',CORAL)
        elif key=='r4':
            cardn(dd,cx,150,'1 SUR 2',GOLD,28)
            trio(dd,cx,280,'PPP',16,62,'g',True)
            tagc(dd,cx,364,'ENCORE UNE CHANCE SUR DEUX',GOLD)
        elif key=='r5':
            cardn(dd,cx,130,'1/2 × 1/2',CYAN,16)
            if lt>0.8: arrow_d(dd,cx,190,26,CREAM)
            if lt>1.0: cardn(dd,cx,226,'1/4',GOLD,34)
            if blink(t) and lt>1.0: star(dd,40,262,t,5); star(dd,272,262,t+1,5)
            tagc(dd,cx,364,'UN DEMI FOIS UN DEMI',GOLD)
        elif key=='r6':
            c=['PPF','PFP','FPP','PFF','FPF','FFP'][int(lt*1.4)%6]
            trio(dd,cx,226,c,20,76,'c')
            lbl(dd,cx,290,'LA PAIRE : APRÈS COUP',CORAL,10)
            tagc(dd,cx,364,'ON CHOISIT LA PAIRE APRÈS',CORAL)
        elif key=='r7':
            grid(dd,140,10,'all',lt)
            tagc(dd,cx,364,'HUIT RÉSULTATS POSSIBLES',CYAN)
        elif key=='r8':
            grid(dd,140,10,'same')
            tagc(dd,cx,364,'DEUX SONT IDENTIQUES',GRN)
        elif key=='r9':
            grid(dd,140,10,'mixed')
            tagc(dd,cx,364,'SIX MÉLANGENT PILE ET FACE',CORAL)
        elif key=='r10':
            cardn(dd,cx,128,'2 SUR 8',CYAN,26)
            arrow_d(dd,cx,196,24,CREAM)
            cardn(dd,cx,226,'1 SUR 4',GOLD,28)
            if lt>1.6: xmark_(dd,cx-62,304,16,6,RED); lbl(dd,cx+30,295,'PAS 1 SUR 2',RED,9)
            tagc(dd,cx,364,'UN QUART, PAS UN DEMI',GOLD)
        elif key=='r11':
            envelope(dd,cx,150,t)
            if blink(t): arrow_r(dd,cx-20,260,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#072'
    def fn(lay,dd):
        trio(dd,SW/2,236,'PPP',24,84,'g',False,yb=0,t=t)
        qm(dd,SW/2,140,t,CORAL,40)
        T(dd,'TROIS PIÈCES,',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TOUTES PAREILLES ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="1 CHANCE SUR 2 ? VRAIMENT ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#073','ENVOIE-LA À QUELQU’UN')
