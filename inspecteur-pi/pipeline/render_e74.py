from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
B.NUM='#074'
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
def envelope(dd,cx,by,t):
    bx=cx-46; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
def cardn(dd,cx,y,txt,col=GOLD,size=22): return numcard(dd,cx,y,txt,col,size)
PIPS={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,-1),(-1,1),(1,1)],5:[(-1,-1),(1,-1),(0,0),(-1,1),(1,1)],6:[(-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1)]}
def die(dd,cx,cy,v,s=44,col=CREAM,pc=DARK,ring=None):
    if ring: box(dd,cx-s/2-4,cy-s/2-4,s+8,s+8,fill=ring)
    box(dd,cx-s/2,cy-s/2,s,s,fill=col,border=DARK,bw=3,shadow=(3,3,BLACK))
    u=s*0.26
    for dx,dy in PIPS[v]:
        px,py=cx+dx*u,cy+dy*u
        if v==6 and dx!=0: pass
        disc(dd,px,py,s*0.085,pc)
def dice3(dd,cx,cy,vals,s=44,gap=64,cols=(CREAM,CREAM,CREAM),ring=None):
    for i,v in enumerate(vals): die(dd,cx+(i-1)*gap,cy,v,s,cols[i],DARK,ring)
def chip(dd,cx,y,txt,col=GOLD,size=11,w=None):
    f=F('press',size); w=w or (len(txt)*size+14); box(dd,cx-w/2,y,w,size+14,fill=CARD,border=col,bw=2); T(dd,txt,cx,y+6,size+4,'press',size,col,align='c')
C9=['126','135','144','225','234','333']; C10=['136','145','226','235','244','334']
def combos(dd,lst,col,lt,hi=None):
    for i,c in enumerate(lst):
        if lt<0.22*i: continue
        x=cx0=SW/2+((i%3)-1)*92; y=140+(i//3)*58
        txt='-'.join(c)
        chip(dd,x,y,txt,CREAM if hi is None or i!=hi else GOLD,14,84)
HEADS={'s1':[('Trois dés :',GOLD),(' 9',CYAN),(' ou ',CREAM),('10,',CORAL),(' lequel gagne ?',CREAM)],
 's2':[('Tu lances ',CREAM),('3 dés',GOLD),(' et tu ',CREAM),('additionnes',CYAN)],
 's3':[('Pour faire ',CREAM),('9',CYAN),(' : ',CREAM),('6',GOLD),(' combinaisons',CREAM)],
 's4':[('Pour faire ',CREAM),('10',CORAL),(' : aussi ',CREAM),('6',GOLD)],
 's5':[('Donc ',CREAM),('c’est pareil',GOLD),(' ?',CREAM)],
 's6':[('Attention au ',CREAM),('piège',CORAL),(' !',CREAM)],
 'q':[('Quel ',CREAM),('total',GOLD),(' sort le plus ',CREAM),('souvent',CORAL),(' ?',CREAM)],
 'r0':[('La réponse : le ',CREAM),('10',GOLD)],
 'r1':[('Les dés sont ',CREAM),('différents',CORAL)],
 'r2':[('3, 3, 3',CYAN),(' : une ',CREAM),('seule',GOLD),(' façon',CREAM)],
 'r3':[('3, 3, 4',CORAL),(' : ',CREAM),('3 façons',GOLD)],
 'r4':[('25',CYAN),(' façons pour ',CREAM),('9',CYAN)],
 'r5':[('27',CORAL),(' façons pour ',CREAM),('10',CORAL)],
 'r6':[('Sur ',CREAM),('216',GOLD),(' possibilités',CREAM)],
 'r7':[('12,5 %',CORAL),(' contre ',CREAM),('11,6 %',CYAN)],
 'r8':[('Le problème de ',CREAM),('Galilée',GOLD)],
 'r9':[('Envoie-la !',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        rnd=lambda k:((int(t*5)+k*3)%6)+1
        if key=='s1':
            dice3(dd,cx,190,[rnd(0),rnd(1),rnd(2)],46,70)
            cardn(dd,cx-62,264,'9',CYAN,28); T(dd,'OU',cx,276,22,'press',16,CREAM,align='c'); cardn(dd,cx+62,264,'10',CORAL,28)
            tagc(dd,cx,364,'NEUF OU DIX : LEQUEL GAGNE ?',GOLD)
        elif key=='s2':
            vs=[2,3,4]
            dice3(dd,cx,180,vs,46,76)
            T(dd,'+',cx-38,170,28,'press',22,CREAM,align='c'); T(dd,'+',cx+38,170,28,'press',22,CREAM,align='c')
            if lt>1.0:
                arrow_d(dd,cx,222,26,CREAM); cardn(dd,cx,262,'= 9',CYAN,26)
            tagc(dd,cx,364,'ON ADDITIONNE LES TROIS DÉS',CYAN)
        elif key=='s3':
            combos(dd,C9,CYAN,lt)
            cardn(dd,cx,276,'9 = 6 COMBINAISONS',CYAN,13)
            tagc(dd,cx,364,'NEUF : SIX COMBINAISONS',CYAN)
        elif key=='s4':
            combos(dd,C10,CORAL,lt)
            cardn(dd,cx,276,'10 = 6 COMBINAISONS',CORAL,13)
            tagc(dd,cx,364,'DIX : AUSSI SIX',CORAL)
        elif key=='s5':
            cardn(dd,cx-66,170,'9',CYAN,36); cardn(dd,cx+66,170,'10',CORAL,36)
            T(dd,'=',cx,176,40,'press',36,GOLD,align='c',shadow=(4,4,BLACK)) if blink(t) else T(dd,'?',cx,176,40,'press',36,GOLD,align='c',shadow=(4,4,BLACK))
            cardn(dd,cx,270,'6 = 6',GOLD,24)
            tagc(dd,cx,364,'DONC C’EST PAREIL ?',GOLD)
        elif key=='s6':
            dd.polygon([((cx)*S,128*S),((cx+56)*S,226*S),((cx-56)*S,226*S)],fill=GOLD)
            dd.polygon([((cx)*S,142*S),((cx+44)*S,218*S),((cx-44)*S,218*S)],fill=rgb('#10142A'))
            T(dd,'!',cx,166,44,'press',34,GOLD,align='c')
            if blink(t): star(dd,50,170,t,5); star(dd,262,170,t+1,5)
            lbl(dd,cx,262,'UN PIÈGE SE CACHE',CORAL,10)
            tagc(dd,cx,364,'ATTENTION AU PIÈGE',CORAL)
        elif key=='q':
            qm(dd,cx,112,t,CORAL,44)
            dice3(dd,cx,214,[rnd(0),rnd(1),rnd(2)],42,66)
            cardn(dd,cx-62,284,'9 ?',CYAN,18); cardn(dd,cx+62,284,'10 ?',CORAL,18)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            cardn(dd,cx,150,'LE 10',CORAL,34)
            if blink(t): star(dd,34,124,t,4); star(dd,278,124,t+1,4)
            dice3(dd,cx,270,[3,3,4],40,60,ring=None)
            tagc(dd,cx,364,'LE DIX SORT PLUS SOUVENT',CORAL)
        elif key=='r1':
            dice3(dd,cx,190,[2,3,4],46,70,cols=(CORAL,CYAN,GOLD))
            lbl(dd,cx-70,230,'DÉ 1',CORAL,9); lbl(dd,cx,230,'DÉ 2',CYAN,9); lbl(dd,cx+70,230,'DÉ 3',GOLD,9)
            lbl(dd,cx,280,'IL FAUT LES DISTINGUER',CREAM,10)
            tagc(dd,cx,364,'LES DÉS SONT DIFFÉRENTS',CORAL)
        elif key=='r2':
            dice3(dd,cx,190,[3,3,3],46,70,cols=(CORAL,CYAN,GOLD))
            cardn(dd,cx,262,'1 FAÇON',CYAN,20)
            lbl(dd,cx,306,'POUR FAIRE 9',CYAN,10)
            tagc(dd,cx,364,'TROIS TROIS TROIS : UNE FAÇON',CYAN)
        elif key=='r3':
            arr=[(4,3,3),(3,4,3),(3,3,4)]
            cl=(CORAL,CYAN,GOLD)
            for i,a in enumerate(arr):
                if lt<0.5+i*1.1 and i>0: continue
                y=140+i*58
                for j in range(3): die(dd,cx+(j-1)*50,y,a[j],30,cl[j],DARK,GOLD if a[j]==4 else None)
            lbl(dd,cx,272,'3 FAÇONS EN TOUT',GOLD,9) if lt>2.5 else None
            cardn(dd,cx,306,'POUR FAIRE 10',CORAL,12)
            tagc(dd,cx,364,'TROIS TROIS QUATRE : TROIS FAÇONS',CORAL)
        elif key=='r4':
            cardn(dd,cx,150,'9',CYAN,34)
            if lt>0.9: arrow_d(dd,cx,214,26,CREAM); cardn(dd,cx,252,'25 FAÇONS',CYAN,20)
            tagc(dd,cx,364,'VINGT-CINQ FAÇONS POUR NEUF',CYAN)
        elif key=='r5':
            cardn(dd,cx,150,'10',CORAL,34)
            arrow_d(dd,cx,214,26,CREAM); cardn(dd,cx,252,'27 FAÇONS',CORAL,20)
            if blink(t): star(dd,36,170,t,5); star(dd,276,170,t+1,5)
            tagc(dd,cx,364,'VINGT-SEPT FAÇONS POUR DIX',CORAL)
        elif key=='r6':
            cardn(dd,cx,130,'216',GOLD,36)
            lbl(dd,cx,200,'6 X 6 X 6 LANCERS POSSIBLES',CREAM,9)
            cardn(dd,cx-62,250,'25',CYAN,22); cardn(dd,cx+62,250,'27',CORAL,22)
            tagc(dd,cx,364,'SUR DEUX CENT SEIZE',GOLD)
        elif key=='r7':
            cardn(dd,cx-62,150,'11,6 %',CYAN,14); cardn(dd,cx+62,150,'12,5 %',CORAL,14)
            lbl(dd,cx-62,200,'9',CYAN,10); lbl(dd,cx+62,200,'10',CORAL,10)
            box(dd,cx-100,250,70,24,fill=CYAN); box(dd,cx+30,250-int(8*min(1,lt)),70,24+int(8*min(1,lt)),fill=CORAL)
            tagc(dd,cx,364,'12,5 % CONTRE 11,6 %',CORAL)
        elif key=='r8':
            dice3(dd,cx,180,[3,3,4],40,60,cols=(CREAM,CREAM,CREAM))
            lbl(dd,cx,232,'GALILÉE, SAVANT ITALIEN',GOLD,10)
            if blink(t): star(dd,40,150,t,5); star(dd,272,150,t+1,5)
            tagc(dd,cx,364,'LE PROBLÈME DE GALILÉE',GOLD)
        elif key=='r9':
            envelope(dd,cx,150,t)
            if blink(t): arrow_r(dd,cx-20,260,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#074'
    def fn(lay,dd):
        dice3(dd,SW/2,210,[3,3,4],50,76)
        qm(dd,SW/2,128,t,CORAL,40)
        T(dd,'TROIS DÉS : 9 OU 10 ?',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LEQUEL GAGNE ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="6 COMBINAISONS CHACUN. PAREIL ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#075','ENVOIE-LA À QUELQU’UN')
