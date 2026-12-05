from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re
B.NUM='#082'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB=' '
def hand(dd,cx,cy,a,L,col,w):
    dd.line([(cx*S,cy*S),((cx+L*math.sin(a))*S,(cy-L*math.cos(a))*S)],fill=col,width=int(w*S))
def clk(dd,cx,cy,r,h,mcol=CORAL,hcol=DARK,nums=True,hl=False):
    disc(dd,cx,cy,r+6,GOLD if hl else EDGE); disc(dd,cx,cy,r,CREAM)
    for i in range(12):
        a=i*math.pi/6; dd.line([((cx+(r-7)*math.sin(a))*S,(cy-(r-7)*math.cos(a))*S),((cx+(r-2)*math.sin(a))*S,(cy-(r-2)*math.cos(a))*S)],fill=DARK,width=int(2*S))
    if nums and r>=60:
        fs=max(10,int(r*0.13))
        for lab,i in (('12',0),('3',3),('6',6),('9',9)):
            a=i*math.pi/6; T(dd,lab,cx+(r-21)*math.sin(a),cy-(r-21)*math.cos(a)-fs/2-2,fs+3,'press',fs,DARK,align='c')
    hand(dd,cx,cy,h*math.pi/6,r*0.50,hcol,max(3,r*0.07))
    hand(dd,cx,cy,(h%1.0)*2*math.pi,r*0.80,mcol,max(2,r*0.038))
    disc(dd,cx,cy,max(3,r*0.05),DARK)
MEET=2*12/11
HEADS_={'s1':[('Une horloge, ',CREAM),('toute une journée',GOLD)],
 's2':[('La grande tourne ',CREAM),('vite',CORAL)],
 's3':[('La petite avance ',CREAM),('lentement',CYAN)],
 's4':[('Parfois, elles se ',CREAM),('superposent',GOLD)],
 's5':[('En ',CREAM),('24 heures',GOLD),(', de minuit à minuit',CREAM)],
 'q':[('Combien de ',CREAM),('superpositions',GOLD),(NB+'?',CREAM)],
 's6':[('Minuit compte ',CREAM),('une seule fois',CORAL)],
 's7':[('Alors, ',CREAM),('combien',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('22 fois',GOLD),(NB+'!',CREAM)],
 'r1':[('En 12'+NB+'h : la grande fait ',CREAM),('12 tours',CORAL)],
 'r2':[('La petite en fait ',CREAM),('1',CYAN),(', même sens',CREAM)],
 'r3':[('La grande la double ',CREAM),('11 fois',GOLD)],
 'r4':[('Une rencontre toutes les ',CREAM),('1'+NB+'h'+NB+'05 environ',GOLD)],
 'r5':[('11 le jour, ',GOLD),('11 la nuit',CYAN)],
 'r6':[('11 + 11 = ',CREAM),('22',GOLD),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q','s6','s7')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            clk(dd,206,196,84,10.17+lt*0.2); insp(dd,64,340,t,5.0); tagc(dd,cx,364,'SOUS SURVEILLANCE',GOLD)
        elif key=='s2':
            clk(dd,cx,214,112,2.0+lt*0.9,hcol=GREY); tagc(dd,cx,364,'LA GRANDE AIGUILLE',CORAL)
        elif key=='s3':
            clk(dd,cx,214,112,4.15+lt*0.04,mcol=rgb('#C9B9A0'),hcol=rgb('#2A6BB0')); tagc(dd,cx,364,'LA PETITE AIGUILLE',CYAN)
        elif key=='s4':
            m=12/11*3; h=min(m,m-1.2+lt*1.1); clk(dd,cx,214,112,h,hl=h>=m-1e-6)
            tagc(dd,cx,364,'PILE L’UNE SUR L’AUTRE',GOLD)
        elif key=='s5':
            clk(dd,cx,196,86,lt*5); numcard(dd,cx,300,'24 H',GOLD,24); tagc(dd,cx,364,'DE MINUIT À MINUIT',GOLD)
        elif key=='q':
            clk(dd,cx,214,112,0.0); qm(dd,32,150,t,GOLD,34); qm(dd,280,280,t+0.4,CORAL,34); tagc(dd,cx,364,'COMBIEN DE FOIS ?',GOLD)
        elif key=='s6':
            clk(dd,cx,204,100,0.0,hl=True); lbl(dd,cx,324,'MINUIT = 1 SEULE FOIS',CORAL,11); tagc(dd,cx,364,'PAS DE DOUBLON',CORAL)
        elif key=='s7':
            clk(dd,cx,214,112,lt*3.0); tagc(dd,cx,364,'ÉCRIS TON NOMBRE',GOLD)
        elif key=='r0':
            if lt>0.7:
                numcard(dd,cx,120,'22',GOLD,72)
                if blink(t): star(dd,36,170,t,5); star(dd,276,170,t+1,5)
            else: qm(dd,cx,140,t,GOLD,64)
            if lt>2.0:
                numcard(dd,cx,254,'24',CORAL,30); xmark_(dd,cx,280,34,7)
            tagc(dd,cx,364,'PAS VINGT-QUATRE',GOLD)
        elif key=='r1':
            h=min(12,lt*4.2); clk(dd,cx,190,86,h,hcol=GREY); numcard(dd,cx,300,str(min(12,int(h))),CORAL,24); tagc(dd,cx,364,'TOURS DE LA GRANDE',CORAL)
        elif key=='r2':
            h=min(12,lt*9.0); clk(dd,cx,190,86,h,mcol=rgb('#C9B9A0'),hcol=rgb('#2A6BB0')); numcard(dd,cx,300,'1' if h>=12 else '0',CYAN,24); tagc(dd,cx,364,'TOUR DE LA PETITE',CYAN)
        elif key=='r3':
            numcard(dd,cx,106,'12 - 1 = 11',GOLD,18)
            h=min(12,lt*6.0); clk(dd,cx,254,88,h); tagc(dd,cx,364,'1 TOUR DE MOINS',GOLD)
        elif key=='r4':
            seq=[(0,'12:00'),(1,'1:05'),(2,'2:11'),(3,'3:16')]
            for i,(k,lab) in enumerate(seq):
                if lt<i*0.6: continue
                x=84 if i%2==0 else 228; y=130 if i<2 else 270
                clk(dd,x,y,48,k*12/11,nums=False); lbl(dd,x,y+58,lab,GOLD,11)
            tagc(dd,cx,364,'APPROXIMATIVEMENT',GOLD)
        elif key=='r5':
            sun(dd,84,140,18,t); moon(dd,228,140,18)
            numcard(dd,84,196,'11',GOLD,36); 
            if lt>0.85: numcard(dd,228,196,'11',CYAN,36)
            lbl(dd,84,288,'LE JOUR',GOLD,11); lbl(dd,228,288,'LA NUIT',CYAN,11)
            tagc(dd,cx,364,'DEUX FOIS 12 HEURES',GOLD)
        elif key=='r6':
            numcard(dd,cx,140,'22',GOLD,76); clk(dd,cx,310,34,0,nums=False); tagc(dd,cx,364,'PAR JOUR',GOLD)
            B.confetti(dd,t,t-lt)
        elif key=='r8':
            bx=cx-46; by=150; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
            dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
            if blink(t): arrow_r(dd,cx-20,262,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#082'
    def fn(lay,dd):
        clk(dd,SW/2,216,108,3*12/11)
        qm(dd,32,98,t,CORAL,36); qm(dd,282,98,t+0.4,GOLD,36)
        T(dd,'CES AIGUILLES SE CROISENT',SW/2,12,32,'anton',23,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'COMBIEN DE FOIS ?',SW/2,46,40,'anton',32,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="EN UNE JOURNÉE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#083','ENVOIE-LA À QUELQU’UN')
