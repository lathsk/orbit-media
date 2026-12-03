from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re
B.NUM='#077'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def lerpc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def cardn(dd,cx,y,txt,col=GOLD,size=22,dim=False): return numcard(dd,cx,y,txt,col,size,dim=dim)
def ln(dd,x1,y1,x2,y2,col,w=3): dd.line([(x1*S,y1*S),(x2*S,y2*S)],fill=col,width=int(w*S))

PALP=dict(MPAL); PALP.update({'T':'#4DA3FF','K':'#3A2A1F'})
PALM=dict(MPAL); PALM.update({'T':'#3FBF7F','P':'#2A6B55','K':'#0B0D14'})
PALJ=dict(MPAL); PALJ.update({'T':'#FF7AB8','P':'#7A3A66','K':'#B0552A'})
XS=(52,156,260); FEET=262; K=6.0
def person(dd,i,t,hl=None):
    x=XS[i]
    if hl: box(dd,x-36,FEET-K*14-8,72,K*14+14,fill=None,border=hl,bw=3)
    if i==1:
        box(dd,x-4*K,FEET-14*K+K*1,8*K,K*6.2,fill=rgb('#B0552A'),border=DARK,bw=2)
    sorted_man(dd,x,FEET,t,[PALP,PALJ,PALM][i],K)
    lbl(dd,x,FEET+8,['PAUL','JULIE','MARC'][i],[CYAN,rgb('#FF7AB8'),GRN][i],11)
def ring(dd,x,y):
    disc(dd,x,y,11,GOLD,DARK,2); disc(dd,x,y,6,rgb('#10142A'))
    dd.polygon([((x-5)*S,(y-12)*S),((x+5)*S,(y-12)*S),(x*S,(y-6)*S)],fill=CYAN)
def status(dd,i,s,t):
    x=XS[i]
    if s=='M': ring(dd,x,134); lbl(dd,x,150,'MARIÉ' if i!=1 else 'MARIÉE',GOLD,9)
    elif s=='C': disc(dd,x,134,11,CARD,CREAM,2); lbl(dd,x,150,'CÉLIBATAIRE',CREAM,8)
    elif s=='?': qm(dd,x,126,t,CORAL,28)
def look(dd,i,col=CREAM): arrow_r(dd,XS[i]+34,216,38,col)
def trio(dd,t,st=('M','?','C'),looks=(True,True),hl=(None,None,None),lc=(CREAM,CREAM)):
    for i in range(3):
        person(dd,i,t,hl[i])
        if st[i]: status(dd,i,st[i],t)
    for i in range(2):
        if looks[i]: look(dd,i,lc[i])
HEADS_={'s1':[('Presque ',CREAM),('tout le monde',GOLD),(' répond ',CREAM),('faux',CORAL),(' ici !',CREAM)],
 's2':[('Paul',CYAN),(' regarde ',CREAM),('Julie',GOLD)],
 's3':[('Julie',GOLD),(' regarde ',CREAM),('Marc',GRN)],
 's4':[('Paul',CYAN),(' est ',CREAM),('marié',GOLD)],
 's5':[('Marc',GRN),(' est ',CREAM),('célibataire',CYAN)],
 's6':[('Et ',CREAM),('Julie',GOLD),(' ? On ne sait pas',CREAM)],
 'q':[('Une personne ',CREAM),('mariée',GOLD),(' regarde-t-elle un ',CREAM),('célibataire',CYAN),('\u00a0?',CREAM)],
 'q2':[('Oui, non, ou ',CREAM),('impossible',CORAL),(' à savoir\u00a0?',CREAM)],
 'r0':[('La réponse : ',CREAM),('OUI',GOLD),('\u00a0!',CREAM)],
 'r1':[('Julie : ',CREAM),('2 possibilités',CYAN)],
 'r2':[('Cas 1 : Julie ',CREAM),('mariée',GOLD)],
 'r3':[('Elle regarde ',CREAM),('Marc,',GRN),(' célibataire',CYAN)],
 'r4':[('Cas 1 : c’est ',CREAM),('OUI',GOLD)],
 'r5':[('Cas 2 : Julie ',CREAM),('célibataire',CYAN)],
 'r6':[('Paul,',CYAN),(' marié, la ',CREAM),('regarde',GOLD)],
 'r7':[('Cas 2 : encore ',CREAM),('OUI',GOLD)],
 'r8':[('Dans les ',CREAM),('2 cas',CYAN),(' : la même réponse',CREAM)],
 'r9':[('Pas besoin de son ',CREAM),('secret',CORAL)],
 'r10':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
def _glue(runs):
    out=[]
    for tx,c in runs:
        m=re.match(r'^(\u00a0[?!]|,)',tx)
        if m and out:
            out[-1]=(out[-1][0]+m.group(1),out[-1][1]); tx=tx[m.end():]
        if tx: out.append((tx,c))
    return out
HEADS={k:_glue(v) for k,v in HEADS_.items()}
STORY=('s1','s2','s3','s4','s5','s6','q','q2')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            trio(dd,t); cardn(dd,cx,304,'ET TOI ?',CORAL,16)
            tagc(dd,cx,364,'LE PIÈGE EN TROIS PRÉNOMS',CORAL)
        elif key=='s2':
            trio(dd,t,(None,None,None),(True,False),(CYAN,GOLD,None),(GOLD,CREAM)); tagc(dd,cx,364,'PAUL REGARDE JULIE',CYAN)
        elif key=='s3':
            trio(dd,t,(None,None,None),(True,True),(None,GOLD,GRN),(CREAM,GOLD)); tagc(dd,cx,364,'JULIE REGARDE MARC',GOLD)
        elif key=='s4':
            trio(dd,t,('M',None,None),hl=(GOLD,None,None)); tagc(dd,cx,364,'PAUL EST MARIÉ',GOLD)
        elif key=='s5':
            trio(dd,t,('M',None,'C'),hl=(None,None,CYAN)); tagc(dd,cx,364,'MARC EST CÉLIBATAIRE',CYAN)
        elif key=='s6':
            trio(dd,t,hl=(None,CORAL,None)); cardn(dd,cx,304,'MYSTÈRE',CORAL,16); tagc(dd,cx,364,'PERSONNE NE LE SAIT',CORAL)
        elif key=='q':
            trio(dd,t); cardn(dd,cx,304,'MARIÉ > CÉLIB. ?',GOLD,11); tagc(dd,cx,364,'UN MARIÉ REGARDE UN CÉLIBATAIRE ?',GOLD)
        elif key=='q2':
            trio(dd,t); cardn(dd,cx-108,304,'OUI',GRN,13); cardn(dd,cx-40,304,'NON',RED,13); cardn(dd,cx+66,304,'IMPOSSIBLE',CORAL,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            trio(dd,t); cardn(dd,cx,300,'OUI !',GOLD,24)
            if blink(t): star(dd,28,330,t,4); star(dd,284,330,t+1,4)
            tagc(dd,cx,364,'LA RÉPONSE EST OUI',GOLD)
        elif key=='r1':
            trio(dd,t,hl=(None,GOLD,None)); cardn(dd,cx-72,304,'MARIÉE',GOLD,12); T(dd,'OU',cx+2,314,16,'press',11,CREAM,align='c'); cardn(dd,cx+78,304,'CÉLIB.',CYAN,12)
            tagc(dd,cx,364,'SEULEMENT DEUX POSSIBILITÉS',CYAN)
        elif key=='r2':
            trio(dd,t,('M','M','C'),hl=(None,GOLD,None)); cardn(dd,cx,304,'CAS 1',GOLD,16); tagc(dd,cx,364,'SUPPOSONS JULIE MARIÉE',GOLD)
        elif key=='r3':
            trio(dd,t,('M','M','C'),(True,True),(None,GOLD,CYAN),(CREAM,GOLD)); cardn(dd,cx,304,'CAS 1',GOLD,16); tagc(dd,cx,364,'ELLE REGARDE MARC',GOLD)
        elif key=='r4':
            trio(dd,t,('M','M','C'),(True,True),(None,GOLD,CYAN),(CREAM,GOLD)); cardn(dd,cx,304,'OUI !',GRN,20); tagc(dd,cx,364,'PREMIER CAS : OUI',GRN)
        elif key=='r5':
            trio(dd,t,('M','C','C'),hl=(None,CYAN,None)); cardn(dd,cx,304,'CAS 2',CYAN,16); tagc(dd,cx,364,'SUPPOSONS JULIE CÉLIBATAIRE',CYAN)
        elif key=='r6':
            trio(dd,t,('M','C','C'),(True,True),(GOLD,CYAN,None),(GOLD,CREAM)); cardn(dd,cx,304,'CAS 2',CYAN,16); tagc(dd,cx,364,'PAUL REGARDE JULIE',GOLD)
        elif key=='r7':
            trio(dd,t,('M','C','C'),(True,True),(GOLD,CYAN,None),(GOLD,CREAM)); cardn(dd,cx,304,'OUI !',GRN,20); tagc(dd,cx,364,'DEUXIÈME CAS : ENCORE OUI',GRN)
        elif key=='r8':
            for y,n,c,a in ((140,'CAS 1',GOLD,'JULIE VOIT MARC'),(236,'CAS 2',CYAN,'PAUL VOIT JULIE')):
                box(dd,24,y,264,76,fill=CARD,border=c,bw=3,shadow=(4,4,BLACK)); lbl(dd,100,y+12,n,c,11); lbl(dd,100,y+44,a,CREAM,10)
                T(dd,'OUI',230,y+28,28,'press',22,GRN,align='c')
            tagc(dd,cx,364,'TOUJOURS OUI',GRN)
        elif key=='r9':
            trio(dd,t,('M','?','C'),hl=(None,GOLD,None)); cardn(dd,cx,304,'TOUJOURS OUI',GRN,14); tagc(dd,cx,364,'PEU IMPORTE QUI EST JULIE',GOLD)
        elif key=='r10':
            trio(dd,t); box(dd,cx-14,294,28,40,fill=GOLD,border=DARK,bw=3); dd.polygon([((cx-11)*S,334*S),(cx*S,321*S),((cx+11)*S,334*S)],fill=rgb('#10142A'))
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#077'
    def fn(lay,dd):
        trio(dd,t); cardn(dd,SW/2,304,'OUI OU NON ?',CORAL,16)
        T(dd,'PAUL, JULIE ET MARC',SW/2,14,36,'anton',23,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LE PIÈGE !',SW/2,48,36,'anton',26,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="UN MARIÉ REGARDE UN CÉLIB. ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#078','ENREGISTRE L’ÉNIGME')
