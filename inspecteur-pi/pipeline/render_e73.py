from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
B.NUM='#073'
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
def cardn(dd,cx,y,txt,col=GOLD,size=22): return numcard(dd,cx,y,txt,col,size)
def pile(dd,cx,cy,faces,r=10,cols=5,gap=26,dim=False,hl=None,t=0.0):
    n=len(faces)
    for i,f in enumerate(faces):
        x=cx+(i%cols-(cols-1)/2)*gap; y=cy+(i//cols)*gap
        coin(dd,x,y,r,f,hl,dim)
def zone(dd,cx,y,w,h,col,txt):
    box(dd,cx-w/2,y,w,h,fill=rgb('#10142A'),border=col,bw=2); lbl(dd,cx,y-9,txt,col,9)
def bigfield(dd,y0,n_p=0,dim=False,lt=9.0,r=6,pcol=True):
    k=0
    for j in range(9):
        for i in range(10):
            x=66+i*20; y=y0+j*19
            if lt<0.012*k: k+=1; continue
            coin(dd,x,y,r,'F' if not dim else '?',None,dim); k+=1
HEADS={'s1':[('Cent pièces,',GOLD),(' les yeux ',CREAM),('bandés',CORAL),(' !',CREAM)],
 's2':[('Dix',GOLD),(' pièces côté ',CREAM),('pile',GOLD)],
 's3':[('Les ',CREAM),('90',CYAN),(' autres côté ',CREAM),('face',CYAN)],
 's4':[('Tu ',CREAM),('ne vois rien,',CORAL),(' aucune différence',CREAM)],
 's5':[('Tu peux ',CREAM),('déplacer',CYAN),(' et ',CREAM),('retourner',GOLD)],
 's6':[('Deux tas, ',CREAM),('même nombre',GOLD),(' de piles',CREAM)],
 'q':[('Comment ',CREAM),('faire ?',CORAL)],
 'r0':[('Un tas de ',CREAM),('10 pièces',GOLD)],
 'r1':[('Retourne-les ',CREAM),('toutes',CORAL)],
 'r2':[('Exemple : ',CREAM),('3 piles',GOLD),(' dedans',CREAM)],
 'r3':[('Il en reste ',CREAM),('7',CYAN),(' dans le gros tas',CREAM)],
 'r4':[('Tu ',CREAM),('retournes',CORAL),(' le petit tas',CREAM)],
 'r5':[('Les ',CREAM),('3 piles',GOLD),(' deviennent ',CREAM),('faces',CYAN)],
 'r6':[('Les ',CREAM),('7 faces',CYAN),(' deviennent ',CREAM),('piles',GOLD)],
 'r7':[('7 piles',GOLD),(' de chaque côté\u00a0!',CREAM)],
 'r8':[('Ça marche ',CREAM),('toujours',GRN)],
 'r9':[('Sans savoir où sont les ',CREAM),('piles',GOLD)],
 'r10':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def flipc(f,lt,t0=0.0,dur=0.5):
    # coin que l'on retourne : change de face en milieu de mouvement
    if lt<t0: return f
    return 'F' if f=='P' else 'P'
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            for j in range(4):
                for i in range(8):
                    coin(dd,48+i*30,150+j*30,11,'?',None,True)
            qm(dd,cx,112,t)
            tagc(dd,cx,364,'CENT PIÈCES, YEUX BANDÉS',GOLD)
        elif key=='s2':
            pile(dd,cx,168,['P']*10,18,5,50)
            lbl(dd,cx,262,'10 CÔTÉ PILE',GOLD,10)
            tagc(dd,cx,364,'DIX PIÈCES CÔTÉ PILE',GOLD)
        elif key=='s3':
            bigfield(dd,128,0,False,lt,6)
            lbl(dd,cx,320,'90 CÔTÉ FACE',CYAN,10)
            tagc(dd,cx,364,'QUATRE-VINGT-DIX CÔTÉ FACE',CYAN)
        elif key=='s4':
            for j in range(4):
                for i in range(8):
                    coin(dd,48+i*30,150+j*30,11,'?',None,True)
            qm(dd,cx,112,t,CORAL,48)
            lbl(dd,cx,290,'AUCUNE DIFFÉRENCE',CORAL,10)
            tagc(dd,cx,364,'TU NE VOIS RIEN',CORAL)
        elif key=='s5':
            coin(dd,70,210,24,'P' if int(lt*3)%2==0 else 'F'); arrow_r(dd,104,210,40,CREAM)
            coin(dd,190,210,24,'F' if int(lt*3)%2==0 else 'P')
            lbl(dd,cx,262,'DÉPLACER · RETOURNER',CYAN,10)
            tagc(dd,cx,364,'TU PEUX DÉPLACER ET RETOURNER',CYAN)
        elif key=='s6':
            zone(dd,76,150,112,120,GOLD,'TAS A'); zone(dd,236,150,112,120,CYAN,'TAS B')
            T(dd,'=',cx,196,40,'press',36,CREAM,align='c',shadow=(4,4,BLACK))
            cardn(dd,cx,300,'MÊME NOMBRE DE PILES',GOLD,9)
            tagc(dd,cx,364,'DEUX TAS, AUTANT DE PILES',GOLD)
        elif key=='q':
            qm(dd,cx,128,t,CORAL,48)
            zone(dd,80,200,110,90,GOLD,'TAS A'); zone(dd,232,200,110,90,CYAN,'TAS B')
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            pile(dd,cx,168,['F']*10 if lt<0.01 else ['?']*10,18,5,50,dim=True)
            cardn(dd,cx,296,'TAS DE 10',GOLD,22)
            tagc(dd,cx,364,'UN TAS DE DIX PIÈCES',GOLD)
        elif key=='r1':
            fl=lt>0.9
            pile(dd,cx,160,['P' if fl else '?']*10 if False else ['?']*10,18,5,50,dim=True) if not fl else pile(dd,cx,160,['?']*10,18,5,50,dim=True)
            arrow_d(dd,cx,262,30,CORAL) if int(lt*3)%2==0 else None
            cardn(dd,cx,300,'RETOURNE-LES TOUTES',CORAL,12)
            tagc(dd,cx,364,'ON LES RETOURNE TOUTES',CORAL)
        elif key=='r2':
            pile(dd,cx,150,['P']*3+['F']*7,18,5,50,t=t)
            lbl(dd,cx,240,'3 PILES + 7 FACES',GOLD,10)
            cardn(dd,cx,290,'EXEMPLE',CYAN,14)
            tagc(dd,cx,364,'EXEMPLE : TROIS PILES',GOLD)
        elif key=='r3':
            pile(dd,80,150,['P']*3+['F']*7,10,5,24)
            box(dd,176,118,124,150,fill=rgb('#10142A'),border=CYAN,bw=2); lbl(dd,238,109,'GROS TAS',CYAN,9)
            pile(dd,238,160,['P']*7,10,4,26) if lt>0.4 else None
            lbl(dd,238,230,'7 PILES',GOLD,10) if lt>0.4 else None
            lbl(dd,80,230,'PETIT TAS',GOLD,9)
            cardn(dd,cx,290,'10 - 3 = 7',CREAM,14)
            tagc(dd,cx,364,'IL EN RESTE SEPT',CYAN)
        elif key=='r4':
            f=lt>0.6
            pile(dd,64,150,[('F' if k<3 else 'P') if f else ('P' if k<3 else 'F') for k in range(10)],9,5,26)
            arrow_r(dd,136,170,26,CORAL)
            box(dd,176,118,124,150,fill=rgb('#10142A'),border=CYAN,bw=2); pile(dd,238,160,['P']*7,10,4,26)
            lbl(dd,80,230,'PETIT TAS',CORAL,9)
            tagc(dd,cx,364,'ON RETOURNE LE PETIT TAS',CORAL)
        elif key=='r5':
            pile(dd,64,150,['P']*3+['F']*7,9,5,26); arrow_r(dd,140,160,30,CREAM)
            pile(dd,246,150,['F']*3+['P']*7,9,5,26)
            lbl(dd,64,236,'AVANT',CREAM,9); lbl(dd,246,236,'APRÈS',CORAL,9)
            cardn(dd,cx,290,'3 PILES >> 3 FACES',GOLD,12)
            tagc(dd,cx,364,'LES TROIS PILES DEVIENNENT FACES',GOLD)
        elif key=='r6':
            pile(dd,64,150,['P']*3+['F']*7,9,5,26); arrow_r(dd,140,160,30,CREAM)
            pile(dd,246,150,['F']*3+['P']*7,9,5,26)
            cardn(dd,cx,290,'7 FACES >> 7 PILES',CYAN,12)
            tagc(dd,cx,364,'LES SEPT FACES DEVIENNENT PILES',CYAN)
        elif key=='r7':
            box(dd,28,130,120,150,fill=rgb('#10142A'),border=GOLD,bw=2); lbl(dd,88,121,'PETIT TAS',GOLD,9)
            box(dd,164,130,120,150,fill=rgb('#10142A'),border=CYAN,bw=2); lbl(dd,224,121,'GROS TAS',CYAN,9)
            pile(dd,88,170,['P']*7+['F']*3,10,4,26); pile(dd,224,170,['P']*7,10,4,26)
            cardn(dd,cx,300,'7 = 7',GRN,26)
            tagc(dd,cx,364,'SEPT PILES DE CHAQUE CÔTÉ',GRN)
        elif key=='r8':
            check(dd,cx,200,40,14,GRN)
            if blink(t): star(dd,50,150,t,5); star(dd,262,150,t+1,5)
            lbl(dd,cx,290,'QUEL QUE SOIT LE TAS',GOLD,10)
            tagc(dd,cx,364,'ÇA MARCHE TOUJOURS',GRN)
        elif key=='r9':
            pile(dd,cx,170,['?']*10,18,5,50,dim=True)
            qm(dd,cx,112,t,CORAL,40)
            lbl(dd,cx,280,'PAS BESOIN DE LES VOIR',CORAL,10)
            tagc(dd,cx,364,'SANS SAVOIR OÙ SONT LES PILES',CORAL)
        elif key=='r10':
            box(dd,cx-24,118,48,110,fill=GOLD,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.polygon([((cx-24)*S,(228)*S),((cx)*S,(206)*S),((cx+24)*S,228*S)],fill=rgb('#10142A'))
            if blink(t): star(dd,cx-70,170,t,5); star(dd,cx+70,170,t+1,5)
            lbl(dd,cx,262,'POUR LA REFAIRE PLUS TARD',CREAM,9)
            tagc(dd,cx,364,'ENREGISTRE-LA !',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#073'
    def fn(lay,dd):
        pile(dd,SW/2,200,['P']*10,18,5,50)
        qm(dd,SW/2,128,t,CORAL,40)
        T(dd,'100 PIÈCES, YEUX BANDÉS',SW/2,14,36,'anton',22,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DEUX TAS ÉGAUX ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="IMPOSSIBLE ? PAS DU TOUT"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#074','ENREGISTRE-LA POUR PLUS TARD')
