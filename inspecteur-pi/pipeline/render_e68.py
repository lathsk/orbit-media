from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
from PIL import Image
B.NUM='#068'
def sp(lt,a,b): return max(0.0,min(1.0,(lt-a)/(b-a)))
def blink(t): return int(t*2.5)%2==0
PURP=rgb('#B05CFF')
BEN=[30.1,17.6,12.5,9.7,7.9,6.7,5.8,5.1,4.6]
def tile(dd,cx,y,txt,col=GOLD,w=56,h=56,size=28,dim=False):
    c=DIM if dim else col
    box(dd,cx-w/2,y,w,h,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
    T(dd,txt,cx,y+(h-size)/2+2,size+4,'press',size,c,align='c')
GX=[94,156,218]; GY=[116,178,240]
def grid9(dd,lt=99.0,th=None,qm=False,hl=None,t=0.0):
    for i in range(9):
        r,c=divmod(i,3)
        if th is not None and lt<th(i): continue
        d=i+1; col=GOLD if hl==d else CYAN
        tile(dd,GX[c],GY[r],str(d),col)
def bignum(dd,cx,y,txt,size=16,hi=True,dimrest=False,fill=True,col=CREAM):
    w=len(txt)*size; x0=cx-w/2
    if fill: box(dd,x0-12,y-9,w+24,size+20,fill=CARD,border=EDGE,bw=2,shadow=(3,3,BLACK))
    for i,ch in enumerate(txt):
        if ch==' ': continue
        c=GOLD if (hi and i==0) else (rgb('#6A7096') if (dimrest and hi) else col)
        T(dd,ch,x0+i*size,y,size+4,'press',size,c)
def logaxis(dd,y=200,hl=None,hlcol=GOLD):
    x0=24; W=264; cum=0.0; segs=[]
    for d in range(1,10):
        w_=W*math.log10(1+1/d); segs.append((x0+cum,w_)); cum+=w_
    for i,(sx,w_) in enumerate(segs):
        d=i+1
        c=(hlcol if d==hl else DIM) if hl else [GOLD,CORAL,CYAN,GRN,PURP,RED,CREAM,GOLD,CORAL][i]
        box(dd,sx,y,w_-2,28,fill=c,border=DARK,bw=1)
        if d<=6 or d==hl: T(dd,str(d),sx+w_/2-1,y+34,12,'press',8,(hlcol if d==hl else GREY),align='c')
    return segs
def bars_chart(dd,grow=1.0,hl=None,hlcol=CORAL,base=292,vals=True):
    x0=24; bw=24; gap=6; sc=4.5
    for i,v in enumerate(BEN):
        h=max(3,int(v*sc*grow)); x=x0+i*(bw+gap); d=i+1
        col=hlcol if d==hl else (CYAN if hl else GOLD if d==1 else CYAN)
        box(dd,x,base-h,bw,h,fill=col,border=DARK,bw=1)
        T(dd,str(d),x+bw/2,base+6,14,'press',10,hlcol if d==hl else CREAM,align='c')
def envelope(dd,cx,by,t):
    bx=cx-46; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
HEADS={'s1':[('Quel ',CREAM),('chiffre',GOLD),(' commence le plus ',CREAM),('de nombres',CORAL),(' ?',CREAM)],
 's2':[('Les ',CREAM),('habitants',GOLD),(' de chaque pays',CREAM)],
 's3':[('Les ',CREAM),('prix,',GOLD),(' les ',CREAM),('longueurs',CYAN),(' des fleuves',CREAM)],
 's4':[('Regarde le ',CREAM),('premier chiffre',GOLD)],
 's5':[('Neuf ',GOLD),('possibles,',CREAM),(' de 1 à 9',CYAN)],
 'q':[('Lequel revient ',CREAM),('le plus',GOLD),(' souvent ?',CREAM)],
 'r0':[('La réponse : le ',CREAM),('1',GOLD)],
 'r1':[('Presque ',CREAM),('1 nombre',GOLD),(' sur ',CREAM),('3',GOLD)],
 'r2':[('30 %,',GRN),(' pas ',CREAM),('11',RED)],
 'r3':[('Le ',CREAM),('9',CORAL),(' : moins de ',CREAM),('5 %',CORAL)],
 'r4':[('Pourquoi ?',GOLD)],
 'r5':[('Une ',CREAM),('somme',GOLD),(' qui ',CREAM),('grandit',CORAL)],
 'r6':[('De ',CREAM),('1 000',GOLD),(' à ',CREAM),('2 000',GOLD),(' : elle doit ',CREAM),('doubler',CORAL)],
 'r7':[('Le ',CREAM),('1',GOLD),(' reste ',CREAM),('très longtemps',GOLD)],
 'r8':[('De 9 000 à 10 000 : il suffit de ',CREAM),('11 %',CORAL)],
 'r9':[('Le ',CREAM),('9',CORAL),(' passe ',CREAM),('vite',CORAL)],
 'r10':[('Repérer les ',CREAM),('faux chiffres',RED)],
 'r11':[('Envoie-la !',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            grid9(dd)
            if blink(t): star(dd,30,130,t,4); star(dd,284,130,t+1,4)
            numcard(dd,cx,306,'LEQUEL GAGNE ?',GOLD,13)
            tagc(dd,cx,364,'QUEL CHIFFRE COMMENCE LE PLUS ?',GOLD)
        elif key=='s2':
            lbl(dd,cx,120,'HABITANTS D’UN PAYS',CYAN,10)
            for i in range(8): icon(dd,38+i*30,152,col=ORG if i%2 else rgb('#4DA3FF'))
            bignum(dd,cx,214,'4 215 380',20,hi=False)
            tagc(dd,cx,364,'LES HABITANTS DE CHAQUE PAYS',CYAN)
        elif key=='s3':
            lbl(dd,cx,118,'UN PRIX EN EUROS',CORAL,10); bignum(dd,cx,158,'1 899',22,hi=False)
            if lt>0.8:
                lbl(dd,cx,226,'UN FLEUVE EN KM',CYAN,10); bignum(dd,cx,266,'6 650',22,hi=False)
            tagc(dd,cx,364,'LES PRIX, LES FLEUVES',CORAL)
        elif key=='s4':
            nums=['4 215 380','1 899','6 650']
            for i,nm in enumerate(nums):
                y=124+i*62
                bignum(dd,cx,y,nm,20,hi=lt>0.9,dimrest=lt>1.8,fill=True)
            if lt>0.9 and blink(t): arrow_r(dd,14,142,24,GOLD) 
            tagc(dd,cx,364,'SEULEMENT LE PREMIER CHIFFRE',GOLD)
        elif key=='s5':
            grid9(dd,lt,th=lambda i:0.15+0.2*i)
            numcard(dd,cx,306,'9 POSSIBLES',CYAN,14)
            tagc(dd,cx,364,'DE 1 À 9',CYAN)
        elif key=='q':
            grid9(dd)
            T(dd,'?',cx,150+int(math.sin(t*5)*3),50,'press',40,CORAL,align='c',shadow=(4,4,BLACK)) if False else None
            numcard(dd,cx,306,'LEQUEL REVIENT LE PLUS ?',GOLD,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            tile(dd,cx,128,'1',GOLD,w=120,h=120,size=80)
            if blink(t): star(dd,50,160,t,5); star(dd,262,170,t+1,5)
            numcard(dd,cx,276,'LE 1 GAGNE',GRN,16)
            tagc(dd,cx,364,'LE CHIFFRE 1',GOLD)
        elif key=='r1':
            for i,nm in enumerate(['1 740','5 281','2 906']):
                cxi=[60,156,252][i]; bignum(dd,cxi,150,nm,12,hi=(i==0),dimrest=(i>0) and False)
                if i>0: pass
            if lt>0.7: numcard(dd,cx,226,'1 SUR 3',GOLD,22)
            tagc(dd,cx,364,'PRESQUE UN NOMBRE SUR TROIS',GOLD)
        elif key=='r2':
            numcard(dd,cx,128,'30 %',GRN,34)
            if lt>1.3:
                numcard(dd,cx,236,'PAS 11 %',RED,18)
            tagc(dd,cx,364,'30 % ET PAS 11 %',GRN)
        elif key=='r3':
            bars_chart(dd,grow=sp(lt,0.0,0.9),hl=9)
            if lt>0.9:
                T(dd,'30 %',40,108,14,'press',9,CREAM,align='c') if False else None
                numcard(dd,cx,118,'< 5 %',CORAL,18)
            tagc(dd,cx,364,'LE 9 : MOINS DE 5 %',CORAL)
        elif key=='r4':
            R14.insp(dd,112,310,t,k=3.6)
            T(dd,'?',226,128+(6 if int(t*2)%2 else 0),64,'press',54,GOLD,align='c',shadow=(4,4,BLACK))
            tagc(dd,cx,364,'POURQUOI ?',GOLD)
        elif key=='r5':
            for i in range(6):
                if lt<0.1+0.35*i: continue
                h=int(16*1.55**i); x=32+i*46
                box(dd,x,296-h,34,h,fill=CORAL if i<5 else GOLD,border=DARK,bw=2)
            arrow_d(dd,cx,120,22,GOLD) if False else None
            lbl(dd,cx,116,'UNE SOMME',GOLD,10)
            tagc(dd,cx,364,'UNE SOMME QUI GRANDIT',CORAL)
        elif key in ('r6','r7','r8','r9'):
            hlg=1 if key in ('r6','r7') else 9; hc=GOLD if hlg==1 else CORAL
            segs=logaxis(dd,206,hl=hlg,hlcol=hc)
            sx,w_=segs[hlg-1]
            if key=='r6':
                numcard(dd,cx,118,'+ 100 %',GOLD,20)
                T(dd,'1 000',sx,176,12,'press',8,GOLD,align='l'); T(dd,'2 000',sx+w_,176,12,'press',8,GOLD,align='c')
                lbl(dd,cx,262,'DE 1 000 À 10 000',CREAM,9)
            if key=='r7':
                numcard(dd,cx,118,'LE 1 : 30 %',GOLD,16)
                mx=sx+w_*sp(lt,0.0,1.5); disc(dd,mx,194,6,GOLD,outline=DARK,w=2)
                lbl(dd,cx,262,'IL RESTE TRÈS LONGTEMPS',GOLD,9)
            if key=='r8':
                numcard(dd,cx,118,'+ 11 %',CORAL,20)
                arrow_d(dd,sx+w_/2-1,164,32,CORAL)
                lbl(dd,cx,262,'DE 9 000 À 10 000',CREAM,9)
            if key=='r9':
                numcard(dd,cx,118,'LE 9 : VITE !',CORAL,16); arrow_d(dd,sx+w_/2-1,164,32,CORAL)
                mx=sx+w_*sp(lt,0.0,0.4); disc(dd,mx,194,6,CORAL,outline=DARK,w=2)
                lbl(dd,cx,262,'IL PASSE VITE',CORAL,9)
            tagc(dd,cx,364,{'r6':'DE 1 000 À 2 000 : ÇA DOUBLE','r7':'LE 1 RESTE TRÈS LONGTEMPS','r8':'DE 9 000 À 10 000 : + 11 %','r9':'LE 9 PASSE VITE'}[key],hc)
        elif key=='r10':
            R14.insp(dd,70,318,t,k=3.2)
            bignum(dd,236,128,'1 740',12,hi=True); bignum(dd,236,176,'5 281',12,hi=True)
            if lt>0.6: stamp(dd,236,244,'FAUX ?',RED,13)
            tagc(dd,cx,364,'POUR REPÉRER LES FAUX CHIFFRES',RED)
        elif key=='r11':
            envelope(dd,cx,150,t)
            if blink(t): arrow_r(dd,cx-20,260,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#068'
    def fn(lay,dd):
        cx=SW/2
        grid9(dd)
        numcard(dd,cx,306,'LEQUEL GAGNE ?',GOLD,13)
        T(dd,'QUEL CHIFFRE',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMMENCE LE PLUS ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LE PREMIER CHIFFRE DES NOMBRES"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#069','ENVOIE-LA À QUELQU’UN')
