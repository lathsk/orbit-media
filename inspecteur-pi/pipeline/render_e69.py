from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math
from PIL import Image
B.NUM='#069'
def blink(t): return int(t*2.5)%2==0
PA=CANDP[3]; PL=CANDP[0]   # Ana (corail) / Léo (bleu)
def pers(dd,cx,feet,t,pal,k=4.6,name=None,ph=0.0):
    sorted_man(dd,cx,feet,t+ph,pal,k)
    if name: lbl(dd,cx,feet+8,name,CREAM,10)
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
def island(dd):
    box(dd,0,296,312,60,fill=rgb('#16507A')); box(dd,0,296,312,3,fill=CYAN)
    dd.ellipse([40*S,282*S,272*S,332*S],fill=rgb('#E8C98A'))
    box(dd,244,196,6,96,fill=rgb('#8A5A2E'))
    for dx,dy in ((-34,-6),(34,-6),(-22,-26),(22,-26),(0,-34)):
        dd.line([(247*S,(196)*S),((247+dx)*S,(196+dy+14)*S)],fill=GRN,width=8*S)
def okmark(dd,cx,cy,r=18): check(dd,cx,cy,r,6,GRN)
def bookmark(dd,cx,y,w=70,h=100,col=GOLD):
    dd.polygon([((cx-w/2)*S,y*S),((cx+w/2)*S,y*S),((cx+w/2)*S,(y+h)*S),(cx*S,(y+h-26)*S),((cx-w/2)*S,(y+h)*S)],fill=col,outline=DARK)
def envelope(dd,cx,by,t):
    bx=cx-46; box(dd,bx,by,92,64,fill=CREAM,border=DARK,bw=3,shadow=(4,4,BLACK))
    dd.line([(bx*S,by*S),((bx+46)*S,(by+34)*S),((bx+92)*S,by*S)],fill=DARK,width=3*S)
HEADS={'s1':[('Un des deux ',CREAM),('ment.',RED),(' Ou les ',CREAM),('deux',GOLD),(' ?',CREAM)],
 's2':[('Sur ',CREAM),('l’île',CYAN),(' de l’inspecteur',CREAM)],
 's3':[('Les ',CREAM),('honnêtes',GRN),(' disent ',CREAM),('toujours vrai',GRN)],
 's4':[('Les ',CREAM),('menteurs',RED),(' mentent ',CREAM),('toujours',RED)],
 's5':[('Deux habitants : ',CREAM),('Ana',CORAL),(' et ',CREAM),('Léo',CYAN)],
 's6':[('Ana',CORAL),(' dit : « Nous sommes ',CREAM),('tous les deux menteurs',RED),(' »',CREAM)],
 'q':[('Qui dit ',CREAM),('vrai',GRN),(' ? Qui ',CREAM),('ment',RED),(' ?',CREAM)],
 'r0':[('Ana',CORAL),(' ment, ',RED),('Léo',CYAN),(' dit vrai',GRN)],
 'r1':[('Imagine ',CREAM),('Ana',CORAL),(' honnête',GRN)],
 'r2':[('Phrase ',CREAM),('vraie',GRN),(' ? Donc ',CREAM),('menteuse',RED)],
 'r3':[('Contradiction',RED),(' !',CREAM)],
 'r4':[('Donc ',CREAM),('Ana',CORAL),(' ment',RED)],
 'r5':[('Sa phrase est ',CREAM),('fausse',RED),(' : pas les ',CREAM),('deux',GOLD),(' menteurs',CREAM)],
 'r6':[('Ana',CORAL),(' ment, donc ',CREAM),('Léo',CYAN),(' est ',CREAM),('honnête',GRN)],
 'r7':[('Un ',CREAM),('honnête',GRN),(' ne dit jamais ',CREAM),('« je mens »',RED)],
 'r8':[('Enregistre',GOLD),(' l’énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','s6','q')
def bub(dd,x,y,w,h,lines,col=GOLD,size=11,fg=CREAM,tail=None):
    R14.bubble(dd,x,y,w,h,lines,col,size,fg)
    if tail is not None:
        dd.polygon([((tail-8)*S,(y+h-1)*S),((tail+8)*S,(y+h-1)*S),((tail)*S,(y+h+14)*S)],fill=col)
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            pers(dd,88,300,t,PA,name='ANA'); pers(dd,224,300,t,PL,name='LÉO',ph=1.3)
            qm(dd,88,196,t); qm(dd,224,196,t+0.4)
            if blink(t): star(dd,30,130,t,4); star(dd,284,130,t+1,4)
            tagc(dd,cx,364,'QUI MENT ICI ?',GOLD)
        elif key=='s2':
            island(dd)
            R14.insp(dd,100,290,t,k=3.6)
            if blink(t): star(dd,40,140,t,4); star(dd,280,150,t+1,4)
            tagc(dd,cx,364,'L’ÎLE DE L’INSPECTEUR',CYAN)
        elif key=='s3':
            pers(dd,96,300,t,PL,k=5.4)
            bub(dd,150,126,134,56,['2 + 2 = 4'],GRN,14,tail=190)
            if lt>0.5: okmark(dd,230,236,24); stamp(dd,230,282,'VRAI',GRN,14)
            stamp(dd,96,336,'HONNÊTE',GRN,13) if False else lbl(dd,96,314,'HONNÊTE',GRN,11)
            tagc(dd,cx,364,'LES HONNÊTES DISENT VRAI',GRN)
        elif key=='s4':
            pers(dd,96,300,t,PA,k=5.4)
            bub(dd,150,126,134,56,['2 + 2 = 5'],RED,14,tail=190)
            if lt>0.5: xmark_(dd,230,236,20,7,RED); stamp(dd,230,282,'FAUX',RED,14)
            lbl(dd,96,314,'MENTEUR',RED,11)
            tagc(dd,cx,364,'LES MENTEURS DISENT FAUX',RED)
        elif key=='s5':
            R14.insp(dd,60,300,t,k=3.4)
            pers(dd,170,300,t,PA,name='ANA',ph=0.5); pers(dd,258,300,t,PL,name='LÉO',ph=1.5)
            if lt>0.6 and blink(t): arrow_r(dd,92,230,36,GOLD)
            tagc(dd,cx,364,'L’INSPECTEUR INTERROGE',GOLD)
        elif key=='s6':
            pers(dd,80,300,t,PA,k=5.0,name='ANA'); pers(dd,246,300,t,PL,k=5.0,name='LÉO',ph=1.3)
            bub(dd,18,118,222,92,['NOUS SOMMES','TOUS LES DEUX','MENTEURS'],CORAL,13,tail=80)
            tagc(dd,cx,364,'ANA : « NOUS SOMMES MENTEURS »',CORAL)
        elif key=='q':
            pers(dd,88,300,t,PA,name='ANA'); pers(dd,224,300,t,PL,name='LÉO',ph=1.3)
            qm(dd,88,196,t,GRN); qm(dd,224,196,t+0.4,RED)
            numcard(dd,cx,128,'QUI MENT ?',GOLD,14)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE EN COMMENTAIRE',CORAL)
        elif key=='r0':
            pers(dd,88,300,t,PA,k=5.0,name='ANA'); pers(dd,224,300,t,PL,k=5.0,name='LÉO',ph=1.3)
            stamp(dd,88,150,'MENT',RED,16); stamp(dd,224,150,'DIT VRAI',GRN,15)
            if blink(t): star(dd,30,200,t,4); star(dd,284,200,t+1,4)
            tagc(dd,cx,364,'ANA MENT, LÉO DIT VRAI',GOLD)
        elif key=='r1':
            pers(dd,110,300,t,PA,k=6.0)
            lbl(dd,110,316,'ANA',CREAM,10)
            stamp(dd,224,176,'HONNÊTE ?',GRN,14)
            qm(dd,224,214,t,GRN,34)
            tagc(dd,cx,364,'SI ANA ÉTAIT HONNÊTE…',GRN)
        elif key=='r2':
            pers(dd,62,300,t,PA,k=4.2,name='ANA')
            bub(dd,10,112,148,70,['NOUS SOMMES','TOUS DEUX','MENTEURS'],CORAL,10,tail=62)
            if lt>0.1: stamp(dd,232,136,'PHRASE VRAIE',GRN,10)
            if lt>1.3:
                arrow_d(dd,226,160,34,CREAM); stamp(dd,226,214,'DONC MENTEUSE',RED,10); xmark_(dd,226,262,14,6,RED)
            tagc(dd,cx,364,'VRAIE… DONC MENTEUSE',RED)
        elif key=='r3':
            pers(dd,156,300,t,PA,k=5.0)
            if blink(t): xmark_(dd,156,230,34,9,RED)
            else: xmark_(dd,156,230,34,9,CORAL)
            stamp(dd,156,150,'CONTRADICTION',RED,15)
            tagc(dd,cx,364,'IMPOSSIBLE !',RED)
        elif key=='r4':
            pers(dd,156,300,t,PA,k=6.0)
            lbl(dd,156,316,'ANA',CREAM,10)
            stamp(dd,156,146,'ANA MENT',RED,17)
            tagc(dd,cx,364,'ANA EST MENTEUSE',RED)
        elif key=='r5':
            pers(dd,80,300,t,PA,k=4.2,name='ANA'); pers(dd,248,300,t,PL,k=4.2,name='LÉO',ph=1.3)
            bub(dd,20,112,200,64,['TOUS LES DEUX','MENTEURS'],DIM,12,fg=rgb('#6A7096'),tail=80)
            if lt>0.2: dd.line([(30*S,150*S),(210*S,128*S)],fill=RED,width=5*S)
            if lt>0.6: stamp(dd,156,222,'PHRASE FAUSSE',RED,13)
            if lt>1.6: lbl(dd,156,254,'PAS LES DEUX MENTEURS',GOLD,10)
            tagc(dd,cx,364,'FAUSSE : PAS LES DEUX',GOLD)
        elif key=='r6':
            pers(dd,80,300,t,PA,k=5.0,name='ANA'); pers(dd,236,300,t,PL,k=5.0,name='LÉO',ph=1.3)
            stamp(dd,80,150,'MENT',RED,16)
            if lt>0.9:
                stamp(dd,236,150,'HONNÊTE',GRN,14)
                if blink(t): arrow_r(dd,120,230,60,GOLD)
            tagc(dd,cx,364,'DONC LÉO EST HONNÊTE',GRN)
        elif key=='r7':
            pers(dd,96,300,t,PL,k=5.4)
            bub(dd,150,122,140,64,['JE SUIS','UN MENTEUR'],RED,12,tail=190)
            if lt>0.4: xmark_(dd,230,246,26,8,RED)
            lbl(dd,96,314,'HONNÊTE',GRN,11)
            tagc(dd,cx,364,'UN HONNÊTE NE PEUT PAS',RED)
        elif key=='r8':
            bookmark(dd,cx,118,80,126,GOLD)
            if blink(t): star(dd,60,170,t,5); star(dd,252,180,t+1,5)
            R14.insp(dd,70,330,t,k=3.0)
            tagc(dd,cx,364,'ENREGISTRE-LA POUR PLUS TARD',GOLD)
    return fn
story=frame_fn(__import__('sys').modules[__name__],STORY,HEADS)
answer=story
def cover(t):
    B.NUM='#069'
    def fn(lay,dd):
        cx=SW/2
        pers(dd,88,300,t,PA,name='ANA'); pers(dd,224,300,t,PL,name='LÉO',ph=1.3)
        bub(dd,12,124,288,70,['NOUS SOMMES','TOUS LES DEUX MENTEURS'],CORAL,12,tail=88)
        T(dd,'QUI MENT',SW/2,14,36,'anton',24,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'ICI ?',SW/2,48,36,'anton',24,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="HONNÊTE OU MENTEUR ?"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#070','ENREGISTRE-LA POUR PLUS TARD')
