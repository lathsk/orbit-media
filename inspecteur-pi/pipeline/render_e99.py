from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#099'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')

NB=' '

WALL=rgb('#1C2440'); SHAFT=rgb('#0B0F1F'); CAB=rgb('#FFD23F'); GREEN=rgb('#4CC36B')
def tri(a,b=9.0):
    a=a%(2*b); return (a,1) if a<b else (2*b-a,-1)
def bld(dd,x0,base,fh,pos,going,t,w=150,hl=None,who=True,want=False,ends=False):
    # immeuble en coupe : étages 0..9, gaine à gauche, inspecteur au 1er
    top=base-10*fh
    box(dd,x0,top-4,w,base-top+8,fill=WALL,border=EDGE,bw=3,shadow=(4,4,BLACK))
    for k in range(10):
        y=base-(k+1)*fh
        if hl is not None and k in hl: box(dd,x0+44,y+1,w-47,fh-2,fill=rgb('#3A2F5A'))
        box(dd,x0+44,y+fh-2,w-47,2,fill=EDGE)
        T(dd,'0' if k==0 else str(k),x0+w-14,y+fh/2-7,12,'press',9,GOLD if (k==1 or (ends and k in (0,9))) else GREY,align='c')
    box(dd,x0+5,top,36,10*fh,fill=SHAFT)
    cy=base-(pos+1)*fh
    box(dd,x0+22,top,2,max(1,cy-top),fill=GREY)
    box(dd,x0+8,cy+2,30,fh-3,fill=CAB,border=DARK,bw=2)
    xx=x0+23; my=cy+fh/2
    if going>0: dd.polygon([((xx-8)*S,(my+5)*S),((xx+8)*S,(my+5)*S),(xx*S,(my-7)*S)],fill=DARK)
    else: dd.polygon([((xx-8)*S,(my-5)*S),((xx+8)*S,(my-5)*S),(xx*S,(my+7)*S)],fill=RED)
    if who:
        k=fh*1.3/24.0; feet=base-fh-2
        sprite(dd,DET,DPAL,x0+56,feet-24*k,k,20)
        if want:
            ax=x0+100; b=3 if int(t*3)%2 else 0
            dd.polygon([((ax-9)*S,(feet-8-b)*S),((ax+9)*S,(feet-8-b)*S),(ax*S,(feet-23-b)*S)],fill=GREEN,outline=DARK)
            box(dd,ax-3,feet-9-b,7,9,fill=GREEN)
def cycle(dd,t,low=None,high=None,show=18):
    # les 18 étages parcourus : 9 en montée, 9 en descente
    k_=0
    for j,(x,name) in enumerate(((96,'MONTÉE'),(196,'DESCENTE'))):
        lbl(dd,x+32,90,name,CYAN if j==0 else CORAL,10)
        for i in range(9):
            y=334-(i+1)*24
            col=WALL
            if k_<show: col=rgb('#4A5480')
            if low and i==0: col=CORAL
            if high and i>0: col=CYAN
            box(dd,x,y+2,64,20,fill=col,border=EDGE,bw=2)
            if low and i==0: T(dd,'1' if j==0 else '2',x+32,y+6,14,'press',11,DARK,align='c')
            if high and i>0: T(dd,str(i+2 if j==0 else i+10),x+32,y+6,14,'press',11,DARK,align='c')
            k_+=1
    box(dd,40,309,232,4,fill=GOLD)
    sprite(dd,DET,DPAL,48,309-24*1.6,1.6,20)
    lbl(dd,52,318,'1ER',GOLD,9)
HEADS_={'s1':[('L’inspecteur habite au ',CREAM),('1er étage',GOLD)],
 's2':[('Un immeuble : ',CREAM),('du 0 au 9e',GOLD)],
 's3':[('Un seul ascenseur, en ',CREAM),('allers-retours',CYAN)],
 's4':[('Il veut ',CREAM),('monter',GOLD),(', à un moment au hasard',CREAM)],
 'q':[('Il passe d’abord ',CREAM),('en descendant',CORAL),(NB+'?',CREAM)],
 'r0':[('Presque ',CREAM),('9 fois sur 10',GOLD),(NB+'!',CREAM)],
 'r1':[('Un tour complet : ',CREAM),('18 étages',GOLD)],
 'r2':[('En montant d’abord : ',CREAM),('2 sur 18',CORAL)],
 'r3':[('Sinon, il est plus haut : ',CREAM),('16 sur 18',CYAN)],
 'r4':[('16 sur 18, soit ',CREAM),('8 sur 9',GOLD),(NB+'!',CREAM)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            bld(dd,62,340,25,6.5-min(lt,2)*0.6,-1,t,w=188,hl=(1,))
            tagc(dd,cx,364,'SON ÉTAGE : LE 1ER',GOLD)
        elif key=='s2':
            k=int(min(9,lt*6))
            bld(dd,62,340,25,6.0,-1,t,w=188,hl=(0,k),ends=True)
            tagc(dd,cx,364,'DU REZ-DE-CHAUSSÉE AU 9E',GOLD)
        elif key=='s3':
            p,g=tri(2+lt*5.5)
            bld(dd,62,340,25,p,g,t,w=188)
            tagc(dd,cx,364,'IL NE S’ARRÊTE JAMAIS',CYAN)
        elif key=='s4':
            p,g=tri(11+lt*4.0)
            bld(dd,62,340,25,p,g,t,w=188,want=True,hl=(1,))
            tagc(dd,cx,364,'IL VA CHEZ UN VOISIN, PLUS HAUT',GOLD)
        elif key=='q':
            p,g=tri(t*3.0)
            bld(dd,14,340,25,p,g,t,w=132,want=True)
            for y,txt,col,at_ in ((130,'A : 1/2',CREAM,2.9),(190,'B : 2/3',CYAN,3.7),(250,'C : 9/10',CORAL,4.5)):
                if lt>at_: numcard(dd,228,y,txt,col,13)
            qm(dd,228,84,t,GOLD,22)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            trophy(dd,cx,92,1.2)
            numcard(dd,cx,176,'C !',GOLD,30)
            numcard(dd,cx,248,'89 %',CORAL,30)
            if blink(t): star(dd,48,150,t,5); star(dd,264,150,t+1,5)
            tagc(dd,cx,364,'ET VOICI POURQUOI',GOLD)
        elif key=='r1':
            cycle(dd,t,show=int(min(18,lt*4.5)))
            tagc(dd,cx,364,'9 À MONTER + 9 À DESCENDRE',GOLD)
        elif key=='r2':
            cycle(dd,t,low=True)
            tagc(dd,cx,364,'SEULEMENT 2 ÉTAGES SUR 18',CORAL)
        elif key=='r3':
            cycle(dd,t,high=True)
            tagc(dd,cx,364,'IL PASSE EN DESCENDANT',CYAN)
        elif key=='r4':
            numcard(dd,cx,96,'16/18',CYAN,22)
            arrow_d(dd,cx,147,24,CREAM)
            numcard(dd,cx,178,'8/9',GOLD,40)
            insp(dd,cx,346,t,3.0)
            if lt>1.3: stamp(dd,cx,260,'PAS DE MALCHANCE',RED,12)
            tagc(dd,cx,364,'JUSTE DES MATHS',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#099'
    def fn(lay,dd):
        T(dd,'TON ASCENSEUR VA',SW/2,6,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'TOUJOURS À L’ENVERS ?',SW/2,48,44,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        bld(dd,64,338,23,5.2-(t%2.8)*0.7,-1,t,w=184,want=True,hl=(1,))
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="LA MALCHANCE ? NON !"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#100','ENREGISTRE L’ÉNIGME')
