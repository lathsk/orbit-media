from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re
B.NUM='#083'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB=' '
SENT=['UNE SEULE EST FAUSSE','DEUX SONT FAUSSES','TROIS SONT FAUSSES','QUATRE SONT FAUSSES','CINQ SONT FAUSSES']
def row(dd,i,y,col=CREAM,state='n',h=36,x=20,w=272,chk=False):
    # state n normal, h highlight(or), d dim, f faux (barré)
    if state=='d': bc=DIM; tc=DIM
    elif state=='h': bc=GOLD; tc=GOLD
    elif state=='f': bc=RED; tc=GREY
    else: bc=col; tc=col
    box(dd,x,y,w,h,fill=CARD,border=bc,bw=3,shadow=(3,3,BLACK))
    box(dd,x+5,y+5,h-10,h-10,fill=bc)
    T(dd,str(i+1),x+5+(h-10)/2,y+h/2-8,16,'press',13,DARK,align='c')
    T(dd,SENT[i],x+h+6,y+h/2-6,14,'press',10,tc)
    if state=='f': box(dd,x+h+4,y+h/2-1,w-h-12,3,fill=RED)
    if state=='h' and chk: check(dd,x+w-18,y+h/2,9,4,GRN)
def rows(dd,y0=108,st=None,upto=5,gap=8,h=36,chk=False):
    for i in range(upto):
        row(dd,i,y0+i*(h+gap),state=(st or {}).get(i,'n'),h=h,chk=chk)
HEADS_={'s1':[('L’inspecteur ',CREAM),('lit',GOLD),(' un mur',CREAM)],
 's2':[('Phrase ',CREAM),('1',GOLD),(' : une fausse',CREAM)],
 's3':[('Phrase ',CREAM),('2',GOLD),(' : deux fausses',CREAM)],
 's4':[('Phrase ',CREAM),('3',GOLD),(' : trois fausses',CREAM)],
 's5':[('Phrase ',CREAM),('4',GOLD),(' : quatre fausses',CREAM)],
 's6':[('Phrase ',CREAM),('5',GOLD),(' : cinq fausses',CREAM)],
 'q':[('Laquelle dit ',CREAM),('vrai',GOLD),(NB+'?',CREAM)],
 'r0':[('C’est la ',CREAM),('quatrième',GOLD),(NB+'!',CREAM)],
 'r1':[('Deux ',CREAM),('vraies',GOLD),(' ? ',CREAM),('Impossible',CORAL)],
 'r2':[('Au maximum ',CREAM),('une',GOLD),(' vraie',CREAM)],
 'r3':[('Aucune vraie ? ',CREAM),('Impossible',CORAL)],
 'r4':[('1 vraie',GOLD),(', ',CREAM),('4 fausses',CORAL)],
 'r5':[('La ',CREAM),('quatrième',GOLD),(' dit ',CREAM),('vrai',GOLD),(NB+'!',CREAM)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            box(dd,40,110,232,200,fill=rgb('#3A2A3E'),border=DARK,bw=3,shadow=(4,4,BLACK))
            for j in range(5):
                for k in range(4): box(dd,46+k*56+(j%2)*10,118+j*38,46,3,fill=rgb('#4E3A50'))
                if lt>0.3+j*0.3: box(dd,64,128+j*38,184,10,fill=CREAM)
            insp(dd,64,346,t,3.2); tagc(dd,cx,364,'CINQ PHRASES SUR UN MUR',GOLD)
        elif key in ('s2','s3','s4','s5','s6'):
            n=int(key[1])-1
            rows(dd,108,{n-1:'h'} if False else {},upto=n)
            row(dd,n-1,108+(n-1)*44,state='h')
            tagc(dd,cx,364,'PHRASE '+str(n)+' SUR 5',GOLD)
        elif key=='q':
            rows(dd,108)
            qm(dd,296,60,t,GOLD,30)
            tagc(dd,cx,364,'LAQUELLE DIT VRAI ?',GOLD)
        elif key=='r0':
            rows(dd,108,{0:'d',1:'d',2:'d',3:'h',4:'d'},chk=True)
            if blink(t): star(dd,20,340,t,5); star(dd,292,340,t+1,5)
            tagc(dd,cx,364,'LA QUATRIÈME',GOLD)
        elif key=='r1':
            row(dd,1,120,state='n'); row(dd,2,176,state='n')
            T(dd,'VRAIES TOUTES LES DEUX ?',cx,238,16,'press',10,CREAM,align='c')
            if lt>1.4:
                xmark_(dd,cx,292,20,8); lbl(dd,cx,326,'ELLES SE CONTREDISENT',CORAL,9)
            tagc(dd,cx,364,'ÇA NE PEUT PAS MARCHER',CORAL)
        elif key=='r2':
            numcard(dd,cx,118,'MAX : 1',GOLD,40)
            for i in range(5):
                x=cx-96+i*48; box(dd,x-14,218,28,28,fill=GOLD if i==0 else DIM,border=DARK,bw=2)
                if i==0: check(dd,x,232,9,4,DARK)
            tagc(dd,cx,364,'UNE VRAIE, AU PLUS',GOLD)
        elif key=='r3':
            rows(dd,108,{0:'f',1:'f',2:'f',3:'f',4:('h' if lt>1.9 else 'f')})
            if lt>2.6: stamp(dd,cx,341,'IMPOSSIBLE',RED,14)
            tagc(dd,cx,364,'ET SI TOUTES FAUSSES ?',CORAL)
        elif key=='r4':
            numcard(dd,cx,112,'1 VRAIE',GOLD,16)
            if lt>1.0:
                numcard(dd,cx,158,'4 FAUSSES',CORAL,16)
            for i in range(5):
                x=cx-96+i*48; ok=(i==3)
                col=GOLD if ok else (RED if lt>1.0 else DIM)
                box(dd,x-14,250,28,28,fill=col,border=DARK,bw=2)
                if ok: check(dd,x,264,9,4,DARK)
                elif lt>1.0: xmark_(dd,x,264,7,3,DARK)
            tagc(dd,cx,364,'1 + 4 = 5 PHRASES',GOLD)
        elif key=='r5':
            row(dd,3,150,state='h',h=44,chk=True); T(dd,'QUATRE FAUSSES, VRAI !',cx,224,16,'press',10,CREAM,align='c')
            B.confetti(dd,t,t-lt)
            tagc(dd,cx,364,'ELLE DIT VRAI',GOLD)
        elif key=='r8':
            bx=cx-32; by=130
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+96)*S),((bx+32)*S,(by+72)*S),(bx*S,(by+96)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.2); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#083'
    def fn(lay,dd):
        T(dd,'CINQ PHRASES SUR UN MUR',SW/2,12,32,'anton',23,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LAQUELLE DIT VRAI ?',SW/2,46,40,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        rows(dd,98,{},h=38,gap=8)
        qm(dd,296,60,t,CORAL,30)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="5 PHRASES, 1 QUESTION"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#084','ENREGISTRE L’ÉNIGME')
