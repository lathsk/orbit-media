from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#104'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def nlbl(dd,x,y,txt,col=CREAM,size=9):
    f=F('press',size); w=tw(txt,f,0)+12; box(dd,x-w/2,y,w,18,fill=CARD,border=col,bw=2); T(dd,txt,x-w/2+6,y+4,size+3,'press',size,col)

def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
VALS=(5,10,2,1); XS=(48,120,192,264)
YOU=CYAN; HIM=CORAL
def sack(dd,cx,y,v,col=None,border=None,k=1.0,ghost=False,hide=False):
    w=58*k; h=66*k
    fill=rgb('#2A3050') if ghost else (col or rgb('#B58A4A'))
    edge=border or DARK
    pts=[(cx-10*k,y+14*k),(cx+10*k,y+14*k),(cx+w/2-4,y+32*k),(cx+w/2,y+h-8*k),(cx+w/2-8*k,y+h),(cx-w/2+8*k,y+h),(cx-w/2,y+h-8*k),(cx-w/2+4,y+32*k)]
    dd.polygon([(a*S,b*S) for a,b in pts],fill=fill)
    q=pts+[pts[0]]
    for i in range(len(q)-1): line(dd,q[i],q[i+1],edge,3)
    dd.polygon([(a*S,b*S) for a,b in ((cx-14*k,y),(cx-4*k,y+5*k),(cx+4*k,y),(cx+14*k,y+3*k),(cx+9*k,y+13*k),(cx-9*k,y+13*k))],fill=fill,outline=edge)
    box(dd,cx-12*k,y+12*k,24*k,5*k,fill=GOLD if not ghost else EDGE)
    s=int(18*k) if v<10 else int(16*k)
    if not ghost and not hide: T(dd,str(v),cx,y+36*k,s+4,'press',s,CREAM,align='c',shadow=(2,2,BLACK))
def row(dd,y,vals=VALS,shown=4,gone=(),hl=(),cols=None,hlcol=GOLD,t=0.0,who=None):
    for i,v in enumerate(vals):
        if i>=shown: continue
        if i in gone: sack(dd,XS[i],y,v,ghost=True)
        else:
            c=cols[i] if cols else None
            sack(dd,XS[i],y,v,col=c,border=(hlcol if i in hl else None))
        if who and i in who:
            txt,col=who[i]; lbl(dd,XS[i],y+74,txt,col,9)
def score(dd,y,me,him):
    for x,name,v,col in ((86,'TOI',me,YOU),(226,'LUI',him,HIM)):
        box(dd,x-58,y,116,62,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
        T(dd,name,x,y+7,14,'press',9,col,align='c')
        T(dd,str(v),x,y+27,30,'press',24,CREAM,align='c')
HEADS_={'s1':[('Quatre ',CREAM),('sacs d’or',GOLD),(' en ligne',CREAM)],
 's2':[('Vous jouez ',CREAM),('chacun votre tour',CYAN)],
 's3':[('Un seul sac, ',CREAM),('à un bout',GOLD),(' de la ligne',CREAM)],
 's4':[('Tu commences : finis avec ',CREAM),('plus d’or',GOLD),(' que lui',CREAM)],
 'q':[('Le sac de ',CREAM),('5',GOLD),(', ou bien ',CREAM),('celui\u00a0de\u00a01',CYAN),(NB+'?',CREAM)],
 'r0':[('Le sac avec ',CREAM),('une seule pièce',GOLD),(NB+'!',CREAM)],
 'r1':[('Si tu prends le 5, il ',CREAM),('prend le 10',CORAL)],
 'r2':[('Toi 7, lui 11 : ',CREAM),('perdu',CORAL),(NB+'!',CREAM)],
 'r3':[('Tu prends le 1 : ',CREAM),('il\u00a0a\u00a05\u00a0ou\u00a02',CYAN)],
 'r4':[('Dans les deux cas, le ',CREAM),('10 est pour toi',GOLD)],
 'r5':[('Le secret : colorie les places ',CREAM),('une sur deux',GOLD)],
 'r6':[('Il ne peut ',CREAM),('jamais toucher',CYAN),(' ta couleur',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
TEAL=rgb('#2E7FA8'); RUST=rgb('#B8503A')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            n=0
            for i,at_ in enumerate((1.9,2.7,3.4,4.1)):
                if lt>at_: n=i+1
            for i in range(4):
                sack(dd,XS[i],184,VALS[i],hide=i>=n)
            box(dd,14,252,284,6,fill=rgb('#6B4A2E'))
            insp(dd,cx,340,t,3.0)
            tagc(dd,cx,364,'5, 10, 2 ET 1 PIÈCES',GOLD)
        elif key=='s2':
            row(dd,116,t=t)
            turn=int(lt*1.6)%2
            insp(dd,226,330,t,3.4); sorted_man(dd,86,330,t,CANDP[0],5.6)
            lbl(dd,86,338,'TOI',YOU,10); lbl(dd,226,338,'LUI',HIM,10)
            x=(86,226)[turn]
            dd.polygon([(a*S,b*S) for a,b in ((x-12,212),(x+12,212),(x,230))],fill=GOLD)
            tagc(dd,cx,364,'CHACUN SON TOUR',CYAN)
        elif key=='s3':
            row(dd,160,hl=(0,3) if blink(t) else ())
            for x,d in ((48,-1),(264,1)):
                dd.polygon([(a*S,b*S) for a,b in ((x-14,268),(x+14,268),(x,246))],fill=GOLD)
            lbl(dd,48,278,'BOUT',GOLD,10); lbl(dd,264,278,'BOUT',GOLD,10)
            if lt>1.2: lbl(dd,cx,116,'JAMAIS AU MILIEU',CORAL,10)
            tagc(dd,cx,364,'SEULEMENT AUX EXTRÉMITÉS',GOLD)
        elif key=='s4':
            row(dd,120)
            score(dd,226,'?','?')
            if lt>1.2: stamp(dd,cx,318,'PLUS QUE LUI',GOLD,13)
            tagc(dd,cx,364,'TU JOUES EN PREMIER',CYAN)
        elif key=='q':
            row(dd,128,hl=((0,) if int(t*2)%2 else (3,)))
            if lt>1.4: numcard(dd,cx,228,'A : LE 5',GOLD,15)
            if lt>2.9: numcard(dd,cx,280,'B : LE 1',CYAN,15)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            disc(dd,cx,212,78,rgb('#3A3318'))
            sack(dd,cx,146,1,col=rgb('#C9962A'),border=CREAM,k=1.9)
            if lt>0.4: stamp(dd,cx,316,'PRENDS LE 1',GOLD,15)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            a=lt>0.4; b=lt>1.3
            row(dd,156,gone=((0,) if a else ())+((1,) if b else ()),who={**({0:('TOI',YOU)} if a else {}),**({1:('LUI',HIM)} if b else {})})
            lbl(dd,cx,116,'ESSAI 1 : TU PRENDS LE 5',CREAM,9)
            score(dd,262,5 if a else 0,10 if b else 0)
            tagc(dd,cx,364,'IL RÉCUPÈRE LE GROS SAC',CORAL)
        elif key=='r2':
            row(dd,128,gone=(0,1,2,3),who={0:('TOI',YOU),1:('LUI',HIM),2:('TOI',YOU),3:('LUI',HIM)})
            score(dd,236,7,11)
            if lt>0.9: stamp(dd,cx,330,'PERDU',RED,18)
            tagc(dd,cx,364,'7 CONTRE 11',CORAL)
        elif key=='r3':
            a=lt>0.4
            row(dd,160,gone=(3,) if a else (),hl=(0,2) if (lt>1.3 and blink(t)) else (),hlcol=CORAL,who={3:('TOI',YOU)} if a else None)
            lbl(dd,cx,116,'ESSAI 2 : TU PRENDS LE 1',CREAM,9)
            if lt>1.3:
                lbl(dd,48,246,'LUI ?',HIM,10); lbl(dd,192,246,'LUI ?',HIM,10)
                lbl(dd,cx,296,'LE 10 EST ENCORE CACHÉ',GOLD,9)
            tagc(dd,cx,364,'IL N’A QUE 5 OU 2',CYAN)
        elif key=='r4':
            for j,(y,first,at_) in enumerate(((104,0,0.0),(204,2,0.7))):
                if lt<at_: continue
                lbl(dd,cx,y,'IL PREND LE %d'%VALS[first],HIM,9)
                for i,v in enumerate(VALS):
                    if i in (first,3): sack(dd,XS[i],y+20,v,ghost=True,k=0.9)
                    else: sack(dd,XS[i],y+20,v,k=0.9,border=GOLD if i==1 else None,col=rgb('#C9962A') if i==1 else None)
            if lt>2.0: numcard(dd,cx,310,'TOI 11 - LUI 7',GOLD,13)
            tagc(dd,cx,364,'GAGNÉ À TOUS LES COUPS',GOLD)
        elif key=='r5':
            n=int(min(4,lt/0.45+1))
            cols=[(RUST if i%2==0 else TEAL) if i<n else rgb('#B58A4A') for i in range(4)]
            row(dd,140,cols=cols)
            if lt>1.5:
                numcard(dd,cx,240,'ROUGE : 5 + 2 = 7',CORAL,11)
                numcard(dd,cx,286,'BLEU : 10 + 1 = 11',CYAN,11)
            tagc(dd,cx,364,'DEUX ÉQUIPES DE SACS',GOLD)
        elif key=='r6':
            cols=[RUST,TEAL,RUST,TEAL]
            row(dd,160,cols=cols,gone=(3,),who={3:('TOI',CYAN)})
            for x in (48,192):
                dd.polygon([(a*S,b*S) for a,b in ((x-12,136),(x+12,136),(x,154))],fill=CORAL)
            lbl(dd,120,116,'SES DEUX BOUTS : ROUGES',CORAL,9)
            if lt>1.0: stamp(dd,cx,296,'BLEU = À TOI',CYAN,13)
            tagc(dd,cx,364,'NOMBRE PAIR = JAMAIS BATTU',CYAN)
        elif key=='r8':
            bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#104'
    def fn(lay,dd):
        T(dd,'5 PIÈCES D’OR',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'OU UNE SEULE ?',SW/2,50,48,'anton',35,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        row(dd,154,hl=((0,) if int(t*2)%2 else (3,)))
        for x,col in ((48,GOLD),(264,CYAN)):
            dd.polygon([(a*S,b*S) for a,b in ((x-14,128),(x+14,128),(x,148))],fill=col)
        qm(dd,SW/2,246,t,CORAL,42)
        B.band(lay,SH-60,56); d2_=ImageDraw.Draw(lay); txt="TU COMMENCES : LEQUEL ?"; f=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-40,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#105','ENVOIE-LA À QUELQU’UN')
