from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#135'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
NB='\u00a0'
def line(dd,a,b,col,w): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def poly(dd,pts,fill,outline=None): dd.polygon([(a*S,b*S) for a,b in pts],fill=fill,outline=outline)

import math, random
GRN=rgb('#8FE3A0')
def tile(dd,x,y,w,h,txt,col,fs=14,fill=CARD,tc=None):
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK)); T(dd,txt,x+w/2,y+h/2-fs*0.62,int(fs*1.3),'press',fs,tc or col,align='c')
def opt(dd,y,l,txt,col,fs=11):
    box(dd,28,y,256,38,fill=CARD,border=col,bw=3,shadow=(3,3,BLACK))
    box(dd,28,y,38,38,fill=col); T(dd,l,47,y+11,18,'press',14,DARK,align='c')
    T(dd,txt,180,y+13,16,'press',fs,CREAM,align='c')
def sendicon(dd,cx):
    bx=cx-46; by=130; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
def savicon(dd,cx):
    x=cx-38; y=120
    poly(dd,[(x,y),(x+76,y),(x+76,y+104),(x+38,y+78),(x,y+104)],GOLD,DARK)
def clip(subj,clp):
    ar=sum(clp[i][0]*clp[(i+1)%len(clp)][1]-clp[(i+1)%len(clp)][0]*clp[i][1] for i in range(len(clp)))
    sg=1 if ar>0 else -1
    out=list(subj)
    for i in range(len(clp)):
        a=clp[i]; b=clp[(i+1)%len(clp)]
        inp=out; out=[]
        if not inp: break
        def side(p): return sg*((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))
        for j in range(len(inp)):
            p=inp[j]; q=inp[(j+1)%len(inp)]
            sp,sq=side(p),side(q)
            if sp>=0 or sq>=0:
                if sp>=0: out.append(p)
                if (sp>=0)!=(sq>=0):
                    f=sp/(sp-sq); out.append((p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f))
    return out
def fillp(dd,pts,col):
    if len(pts)>=3: poly(dd,pts,col)
def dline(dd,a,b,col,w,dash=6,gap=5):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); 
    if L<1: return
    ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L; d=0
    while d<L:
        e=min(d+dash,L); line(dd,(a[0]+ux*d,a[1]+uy*d),(a[0]+ux*e,a[1]+uy*e),col,w); d+=dash+gap

DCY=rgb('#1E5870'); DCO=rgb('#7A3326'); DGD=rgb('#6B5A1C')
def atile(dd,cx,y,txt,col,fs,h=None):
    w=len(txt)*fs+34; tile(dd,cx-w/2,y,w,h or int(fs*1.9),txt,col,fs)
def row(dd,cx,y,nums,cols,w=52,h=52,fs=24,gap=20,show=None):
    n=len(nums); tot=n*w+(n-1)*gap; x0=cx-tot/2
    for i,v in enumerate(nums):
        if show is not None and show[i] is False: continue
        tile(dd,x0+i*(w+gap),y,w,h,str(v),cols[i] if isinstance(cols,list) else cols,fs)
        if i<n-1 and (show is None or show[i+1]!=False): T(dd,'×',x0+i*(w+gap)+w+gap/2,y+h/2-9,18,'press',16,CREAM,align='c')
    return x0,tot
def grid(dd,cx,y,n,cell,col):
    x0=cx-n*cell/2
    for i in range(n):
        for j in range(n):
            box(dd,x0+j*cell+1,y+i*cell+1,cell-2,cell-2,fill=col,border=DARK,bw=1)

from PIL import Image as _IM
def ctext(dd,txt,x,yc,fs,col,shadow=None):
    T(dd,txt,x,yc-fs*0.55,int(fs*1.3),'press',fs,col,align='c',shadow=shadow)
def dashv(dd,x,y1,y2,col,w=2,dash=6,gap=5):
    y=y1
    while y<y2:
        line(dd,(x,y),(x,min(y+dash,y2)),col,w); y+=dash+gap

C1=CYAN; C2=CORAL
FCOL={C1:(rgb('#B9F0FF'),rgb('#5DB6D6'),rgb('#3A86A6')),C2:(rgb('#FFB39C'),rgb('#FF7A59'),rgb('#C9553A'))}
def cube(dd,cx,cy,e,digs,col):
    tp,lf,rt=FCOL[col]
    k=0.866
    TOP=(cx,cy-e); UR=(cx+k*e,cy-e/2); LR=(cx+k*e,cy+e/2); BOT=(cx,cy+e); LL=(cx-k*e,cy+e/2); UL=(cx-k*e,cy-e/2); C=(cx,cy)
    poly(dd,[TOP,UR,C,UL],tp); poly(dd,[UL,C,BOT,LL],lf); poly(dd,[C,UR,LR,BOT],rt)
    for a,b in ((TOP,UR),(UR,LR),(LR,BOT),(BOT,LL),(LL,UL),(UL,TOP),(UL,C),(C,UR),(C,BOT)): line(dd,a,b,DARK,2)
    fs=max(10,int(e*0.42))
    ctext(dd,digs[0],cx,cy-e/2,fs,DARK); ctext(dd,digs[1],cx-k*e/2,cy+e/4,fs,DARK); ctext(dd,digs[2],cx+k*e/2,cy+e/4,fs,DARK)
def datecard(dd,cx,y,txt,col=GOLD,w=52,h=64,fs=26,gap=10):
    a,b=txt[0],txt[1]
    tile(dd,cx-w-gap/2,y,w,h,a,col,fs); tile(dd,cx+gap/2,y,w,h,b,col,fs)
FW=36; FG=6
def facerow(dd,y,vals,col,label,hl=(),shown=None,cx=156):
    tot=6*FW+5*FG; x0=cx-tot/2
    T(dd,label,x0,y-16,14,'silk7',10,col,sp=1)
    for i in range(6):
        x=x0+i*(FW+FG); v=vals[i] if i<len(vals) else None
        if v is not None and (shown is None or shown[i]):
            c=GOLD if i in hl else col
            tile(dd,x,y,FW,FW,v,c,16)
        else:
            box(dd,x,y,FW,FW,fill=CARD,border=rgb('#3A4366'),bw=2)
def flipnum(lay,cx,cy,txt,fs,col,ang):
    W=int(48*S); Hh=int(48*S)
    im=_IM.new('RGBA',(W,Hh),(0,0,0,0)); d2=ImageDraw.Draw(im)
    T(d2,txt,24,24-fs*0.55,int(fs*1.3),'press',fs,col,align='c')
    rot=im.rotate(ang,resample=_IM.BICUBIC)
    lay.paste(rot,(int((cx-24)*S),int((cy-24)*S)),rot)
HEADS_={'s1':[('Un calendrier',CREAM),(' à ',CREAM),('2 cubes',GOLD)],
 's2':[('Chaque ',CREAM),('face',CYAN),(' : un ',CREAM),('chiffre',GOLD)],
 's3':[('La date, de ',CREAM),('01',GOLD),(' à ',CREAM),('31',GOLD)],
 's4':[('Quels ',CREAM),('chiffres',CORAL),(NB+'?',CREAM)],
 'q':[('Sur les ',CREAM),('2 cubes',GOLD),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('C',GOLD)],
 'r1':[('11',GOLD),(' et ',CREAM),('22',GOLD)],
 'r2':[('01',GOLD),(' jusqu’à ',CREAM),('09',GOLD)],
 'r3':[('Un seul ',CREAM),('zéro',GOLD),(NB+'?',CREAM)],
 'r4':[('Le ',CREAM),('zéro',GOLD),(' sur les ',CREAM),('2 cubes',CYAN)],
 'r5':[('Déjà ',CREAM),('6 faces',GOLD),(' prises',CREAM)],
 'r6':[('Il reste ',CREAM),('6 faces',GOLD)],
 'r7':[('Et le ',CREAM),('9',GOLD),(NB+'?',CREAM)],
 'r8':[('Le ',CREAM),('6',GOLD),(' retourné',CREAM)],
 'r9':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            cube(dd,cx-64,236,46,('?','?','?'),C1); cube(dd,cx+64,236,46,('?','?','?'),C2)
            if lt>0.5: datecard(dd,cx,128,'31',GOLD,w=40,h=48,fs=20)
            tagc(dd,cx,364,'UN CALENDRIER, DEUX CUBES',GOLD)
        elif key=='s2':
            a=int(lt*2)
            d1=[str((a+i*3)%10) for i in range(3)]; d2=[str((a*2+i*3+5)%10) for i in range(3)]
            cube(dd,cx-64,230,46,d1,C1); cube(dd,cx+64,230,46,d2,C2)
            tagc(dd,cx,364,'CHAQUE FACE : UN CHIFFRE',CYAN)
        elif key=='s3':
            day=1 if lt<0.8 else max(1,min(31,int(1+(lt-0.8)*12)))
            s='%02d'%day
            datecard(dd,cx,150,s,GOLD,w=64,h=84,fs=34,gap=12)
            cube(dd,cx-64,300,30,('?','?','?'),C1); cube(dd,cx+64,300,30,('?','?','?'),C2)
            tagc(dd,cx,364,'CHAQUE MATIN : LA DATE',GOLD)
        elif key=='s4':
            cube(dd,cx-64,246,42,('?','?','?'),C1); cube(dd,cx+64,246,42,('?','?','?'),C2)
            qm(dd,cx,130,t,CORAL,40)
            tagc(dd,cx,364,'QUELS CHIFFRES SUR LES 2 CUBES ?',CORAL)
        elif key=='q':
            tile(dd,cx-120,122,240,40,'SUR LES 2 CUBES ?',CORAL,12)
            if lt>0.08: opt(dd,180,'A','0 ET 1',CYAN,11)
            if lt>1.4: opt(dd,228,'B','1 ET 2',CREAM,11)
            if lt>2.8: opt(dd,276,'C','0, 1 ET 2',GOLD,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-140,150,280,78,'C : 0, 1, 2',GOLD,22)
            if lt>0.6: stamp(dd,cx,284,'SUR LES DEUX CUBES',CREAM,11)
            tagc(dd,cx,364,'RÉPONSE : C, 0, 1 ET 2',GOLD)
        elif key=='r1':
            tile(dd,cx-110,124,92,46,'11',GOLD,22); tile(dd,cx+18,124,92,46,'22',GOLD,22)
            facerow(dd,214,['1','2'],C1,'CUBE 1',shown=[lt>0.2,lt>0.7,0,0,0,0]); facerow(dd,290,['1','2'],C2,'CUBE 2',shown=[lt>0.2,lt>0.7,0,0,0,0])
            tagc(dd,cx,364,'11 ET 22 : 1 ET 2 SUR LES 2 CUBES',GOLD)
        elif key=='r2':
            day=1+int(lt*2.2)%9
            tile(dd,cx-60,124,120,46,'0'+str(day),GOLD,22)
            facerow(dd,214,['1','2'],C1,'CUBE 1',shown=[1,1,0,0,0,0]); facerow(dd,290,['1','2'],C2,'CUBE 2',shown=[1,1,0,0,0,0])
            tagc(dd,cx,364,'DE 01 À 09 : UN ZÉRO ET UN CHIFFRE',GOLD)
        elif key=='r3':
            T(dd,'CUBE 1',24,140,14,'silk7',10,C1,sp=1)
            tile(dd,24,158,36,36,'0',C1,16)
            T(dd,'CUBE 2 : LES CHIFFRES DE 1 À 9',24,214,14,'silk7',10,C2,sp=1)
            for i in range(9):
                if lt>1.7+i*0.2: tile(dd,24+i*31,232,28,28,str(i+1),C2,13)
            if lt>4.0: stamp(dd,cx,306,'IMPOSSIBLE',RED,14)
            tagc(dd,cx,364,'SANS 0 SUR LE CUBE 2 : IMPOSSIBLE',RED)
        elif key=='r4':
            facerow(dd,170,['0','1','2'],C1,'CUBE 1',hl=(0,),shown=[lt>0.3,1,1,0,0,0]); facerow(dd,250,['0','1','2'],C2,'CUBE 2',hl=(0,),shown=[lt>0.3,1,1,0,0,0])
            tagc(dd,cx,364,'LE ZÉRO EST SUR LES 2 CUBES',GOLD)
        elif key=='r5':
            facerow(dd,170,['0','1','2'],C1,'CUBE 1',shown=[1,1,1,0,0,0]); facerow(dd,250,['0','1','2'],C2,'CUBE 2',shown=[1,1,1,0,0,0])
            if lt>0.3: stamp(dd,cx,316,'6 FACES PRISES',GOLD,12)
            tagc(dd,cx,364,'0, 1, 2 SUR CHAQUE CUBE : 6 FACES',GOLD)
        elif key=='r6':
            tm=[1.05,1.53,2.0,2.4,2.75,3.2]
            v1=['0','1','2','3','4','5']; v2=['0','1','2','6','7','8']
            sh1=[1,1,1]+[lt>tm[i] for i in range(3)]; sh2=[1,1,1]+[lt>tm[3+i] for i in range(3)]
            facerow(dd,170,v1,C1,'CUBE 1',shown=sh1); facerow(dd,250,v2,C2,'CUBE 2',shown=sh2)
            tagc(dd,cx,364,'RESTE 6 FACES : 3 4 5 6 7 8',CYAN)
        elif key=='r7':
            tile(dd,cx-50,140,100,100,'9',GOLD,56)
            qm(dd,cx,262,t,CORAL,40)
            tagc(dd,cx,364,'ET LE 9 ? IL N’Y A PLUS DE PLACE',CORAL)
        elif key=='r8':
            v1=['0','1','2','3','4','5']; v2=['0','1','2','6','7','8']
            facerow(dd,170,v1,C1,'CUBE 1'); facerow(dd,250,v2,C2,'CUBE 2',hl=(3,))
            x0=cx-(6*FW+5*FG)/2; fx=x0+3*(FW+FG)+FW/2
            # la face "6" se retourne en "9"
            ang=min(180,max(0,(lt-0.5)*200))
            box(dd,fx-FW/2,250,FW,FW,fill=CARD,border=GOLD,bw=3)
            flipnum(lay,fx,250+FW/2,'6',16,GOLD,ang)
            if lt>1.6: stamp(dd,cx,324,'6 RETOURNÉ = 9',GOLD,12)
            tagc(dd,cx,364,'LE 6 RETOURNÉ FAIT UN 9',GOLD)
        elif key=='r9':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#135'
    def fn(lay,dd):
        T(dd,'DEUX CUBES POUR',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TOUS LES JOURS ?',SW/2,52,46,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        cube(dd,SW/2-64,236,46,('3','0','1'),C1); cube(dd,SW/2+64,236,46,('?','?','?'),C2)
        datecard(dd,SW/2,128,'31',GOLD,w=40,h=48,fs=20)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="CALENDRIER À DEUX CUBES"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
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
end=make_end2('#136','ENREGISTRE CETTE ÉNIGME')
