from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
B.NUM='#075'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def lerpc(a,b,p): return tuple(int(a[i]+(b[i]-a[i])*p) for i in range(3))
def cardn(dd,cx,y,txt,col=GOLD,size=22,dim=False): return numcard(dd,cx,y,txt,col,size,dim=dim)
def ln(dd,x1,y1,x2,y2,col,w=3): dd.line([(x1*S,y1*S),(x2*S,y2*S)],fill=col,width=int(w*S))

WOODP=rgb('#8B6B43'); WOODL=rgb('#B58A4A'); PAPER=rgb('#F3E6CF')
PW=32; PH=171; PY=126
def pole(dd,cx,rope=1.0,turns=4,nums=0,y0=PY,H=PH):
    box(dd,cx-PW/2,y0,PW,H,fill=WOODP,border=DARK,bw=3,shadow=(4,4,BLACK))
    box(dd,cx-PW/2-5,y0-6,PW+10,8,fill=WOODL,border=DARK,bw=2)
    box(dd,cx-PW/2-14,y0+H,PW+28,8,fill=rgb('#3A5A2A'),border=DARK,bw=2)
    spiral(dd,cx,rope,turns,0.0,y0,H)
    for k in range(min(nums,turns)):
        yy=y0+H-(k+0.5)*H/turns
        numcard(dd,cx+PW/2+34,yy-14,str(k+1),GOLD,14)
def spiral(dd,cx,rope,turns,p,y0=PY,H=PH):
    ybot=y0+H; seg=H/turns; wt=PW*turns
    rw=PW+p*(wt-PW); x0=cx-rw/2
    for k in range(turns):
        a=max(0,min(1,rope*turns-k))
        if a<=0: break
        xs=x0+p*k*wt/turns; xe=xs+PW
        ys=ybot-k*seg; ye=ybot-(k+1)*seg
        ln(dd,xs,ys,xs+(xe-xs)*a,ys+(ye-ys)*a,CORAL,3.5)
def unroll(dd,cx,p,y0=PY,H=PH,turns=4,rope=1.0):
    wt=PW*turns; rw=PW+p*(wt-PW); x0=cx-rw/2
    col=lerpc(WOODP,PAPER,min(1,p*1.5))
    box(dd,x0,y0,rw,H,fill=col,border=DARK,bw=3,shadow=(4,4,BLACK))
    spiral(dd,cx,rope,turns,p,y0,H)
    return x0,rw
def hbr(dd,x1,x2,y,txt,col=CYAN):
    ln(dd,x1,y,x2,y,col,2.5); ln(dd,x1,y-5,x1,y+5,col,2.5); ln(dd,x2,y-5,x2,y+5,col,2.5)
    lbl(dd,(x1+x2)/2,y+7,txt,col,10)
def vbr(dd,x,y1,y2,txt,col=GOLD):
    ln(dd,x,y1,x,y2,col,2.5); ln(dd,x-5,y1,x+5,y1,col,2.5); ln(dd,x-5,y2,x+5,y2,col,2.5)
    lbl(dd,x-27 if x>60 else x+27,(y1+y2)/2-9,txt,col,10)
HEADS={'s1':[('Cette ',CREAM),('corde',CORAL),(' est plus ',CREAM),('courte',GOLD),(' que tu penses !',CREAM)],
 's2':[('Poteau : ',GOLD),('16 m',CYAN),(' de haut',CREAM)],
 's3':[('Et ',CREAM),('3 m',CORAL),(' de ',CREAM),('tour',GOLD)],
 's4':[('Une ',CREAM),('corde',CORAL),(' l’enroule en ',CREAM),('spirale',GOLD)],
 's5':[('4 tours',CYAN),(' exactement',CREAM)],
 's6':[('Du ',CREAM),('pied',GOLD),(' jusqu’au ',CREAM),('sommet',CORAL)],
 'q':[('Quelle ',CREAM),('longueur',GOLD),(' pour la ',CREAM),('corde',CORAL),(' ?',CREAM)],
 'r0':[('La réponse : ',CREAM),('20 m',GOLD)],
 'r1':[('On ',CREAM),('déroule',CORAL),(' le poteau',CREAM)],
 'r2':[('4 tours',CYAN),(' = ',CREAM),('12 m',GOLD),(' de large',CREAM)],
 'r3':[('Le poteau : ',CREAM),('16 m',CYAN),(' de haut',CREAM)],
 'r4':[('La corde : la ',CREAM),('diagonale',CORAL)],
 'r5':[('12',GOLD),(' x 12 + ',CREAM),('16',CYAN),(' x 16',CREAM)],
 'r6':[('La racine de ',CREAM),('400',GOLD),(' : ',CREAM),('20',CORAL)],
 'r7':[('C’est ',CREAM),('Pythagore',GOLD),(' !',CREAM)],
 'r8':[('Pas ',CREAM),('28,',CORAL),(' on n’additionne pas',CREAM)],
 'r9':[('Une ',CREAM),('spirale',CORAL),(' = une ',CREAM),('droite',GOLD)],
 'r10':[('Enregistre',GOLD),(' l’énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            pole(dd,cx-30,1.0); qm(dd,cx+80,190,t,CORAL,44)
            tagc(dd,cx,364,'PLUS COURTE QUE TU PENSES',GOLD)
        elif key=='s2':
            pole(dd,cx+10,0); vbr(dd,cx-48,PY,PY+PH,'16 M',CYAN)
            tagc(dd,cx,364,'UN POTEAU DE SEIZE MÈTRES',CYAN)
        elif key=='s3':
            pole(dd,cx,0); hbr(dd,cx-PW/2,cx+PW/2,PY+PH+22,'3 M DE TOUR',CORAL)
            ln(dd,cx-PW/2,PY+90,cx+PW/2,PY+90,CORAL,2)
            tagc(dd,cx,364,'TROIS MÈTRES DE TOUR',CORAL)
        elif key=='s4':
            pole(dd,cx,min(1,lt/2.6)); 
            if blink(t): star(dd,50,170,t,5); star(dd,262,170,t+1,5)
            tagc(dd,cx,364,'UNE CORDE EN SPIRALE',CORAL)
        elif key=='s5':
            pole(dd,cx-30,1.0,nums=int(min(4,lt/0.45)+1) if lt>0.1 else 0)
            tagc(dd,cx,364,'QUATRE TOURS EXACTEMENT',CYAN)
        elif key=='s6':
            pole(dd,cx,1.0)
            lbl(dd,cx+82,PY+PH-10,'PIED',GOLD,10); lbl(dd,cx+82,PY-2,'SOMMET',GOLD,10)
            arrow_r(dd,cx+PW/2+8,PY+PH-1,22,GOLD) if blink(t) else None
            tagc(dd,cx,364,'DU PIED JUSQU’AU SOMMET',GOLD)
        elif key=='q':
            pole(dd,cx-60,1.0); qm(dd,cx+60,150,t,CORAL,44)
            cardn(dd,cx+60,250,'? M',GOLD,22)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            cardn(dd,cx,150,'20 M',GOLD,40)
            if blink(t): star(dd,34,170,t,5); star(dd,278,170,t+1,5)
            lbl(dd,cx,262,'LA LONGUEUR DE LA CORDE',CREAM,10)
            tagc(dd,cx,364,'VINGT MÈTRES',GOLD)
        elif key=='r1':
            p=min(1,lt/2.0); unroll(dd,cx,p)
            tagc(dd,cx,364,'ON DÉROULE LE POTEAU',CORAL)
        elif key=='r2':
            x0,rw=unroll(dd,cx,1.0); hbr(dd,x0,x0+rw,PY+PH+20,'4 X 3 = 12 M',CORAL)
            tagc(dd,cx,364,'QUATRE TOURS : DOUZE MÈTRES',CORAL)
        elif key=='r3':
            x0,rw=unroll(dd,cx+14,1.0); hbr(dd,x0,x0+rw,PY+PH+20,'12 M',CORAL); vbr(dd,x0-12,PY,PY+PH,'16 M',CYAN)
            tagc(dd,cx,364,'SEIZE MÈTRES DE HAUT',CYAN)
        elif key=='r4':
            x0,rw=unroll(dd,cx+14,1.0); hbr(dd,x0,x0+rw,PY+PH+20,'12 M',CORAL); vbr(dd,x0-12,PY,PY+PH,'16 M',CYAN)
            ln(dd,x0,PY+PH,x0+rw,PY,GOLD,5)
            lbl(dd,cx+14,PY+90,'? M',GOLD,12)
            tagc(dd,cx,364,'LA DIAGONALE D’UN RECTANGLE',GOLD)
        elif key=='r5':
            cardn(dd,cx,128,'12 x 12 = 144',CYAN,13)
            cardn(dd,cx,184,'16 x 16 = 256',CORAL,13)
            vline(dd,50,SW-50,246)
            if lt>1.2: cardn(dd,cx,262,'144 + 256 = 400',GOLD,12)
            tagc(dd,cx,364,'144 + 256 = 400',GOLD)
        elif key=='r6':
            cardn(dd,cx,140,'400',GOLD,36)
            arrow_d(dd,cx,206,28,CREAM)
            lbl(dd,cx+78,214,'RACINE',CREAM,10)
            if lt>0.8: cardn(dd,cx,248,'20 M',CORAL,30)
            tagc(dd,cx,364,'LA RACINE DE 400, C’EST 20',CORAL)
        elif key=='r7':
            ax,ay=cx-70,300; bx,by=cx+70,300; cx_,cy_=cx-70,170
            dd.polygon([(ax*S,ay*S),(bx*S,by*S),(cx_*S,cy_*S)],fill=CARD,outline=CREAM,width=3*S)
            ln(dd,bx,by,cx_,cy_,GOLD,4)
            box(dd,ax,ay-12,12,12,fill=None,border=CYAN,bw=2)
            lbl(dd,cx-102,232,'16',CYAN,10); lbl(dd,cx,ay+8,'12',CORAL,10); lbl(dd,cx+34,226,'20',GOLD,12)
            if blink(t): star(dd,50,140,t,4); star(dd,268,140,t+1,4)
            tagc(dd,cx,364,'C’EST PYTHAGORE',GOLD)
        elif key=='r8':
            cardn(dd,cx-62,140,'16+12',CORAL,14); cross(dd,cx-62,236,18,6,RED)
            lbl(dd,cx-62,264,'28 : FAUX',RED,10)
            cardn(dd,cx+62,140,'20 M',GOLD,14); check(dd,cx+62,236,18,6,GRN)
            lbl(dd,cx+62,264,'20 : VRAI',GRN,10)
            tagc(dd,cx,364,'PAS VINGT-HUIT',CORAL)
        elif key=='r9':
            p=1-min(1,lt/1.6); unroll(dd,cx,p)
            if lt>1.6: ln(dd,cx-PW*2,PY+PH,cx+PW*2,PY,GOLD,5)
            tagc(dd,cx,364,'UNE LIGNE DROITE ENROULÉE',GOLD)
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
    B.NUM='#075'
    def fn(lay,dd):
        pole(dd,SW/2-20,1.0,y0=130,H=171); qm(dd,SW/2+74,190,t,CORAL,40)
        T(dd,'UNE CORDE, UN POTEAU',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUELLE LONGUEUR ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="16 M DE HAUT, 4 TOURS"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#076','ENREGISTRE-LA POUR LA REFAIRE')
