from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#085'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
STR=rgb('#FF7A59'); GL=rgb('#8FE3FF'); GLF=rgb('#1D3A5C')
def ln_(dd,a,b,col,w=3): dd.line([(a[0]*S,a[1]*S),(b[0]*S,b[1]*S)],fill=col,width=int(w*S))
def ell(dd,cx,cy,rx,ry,fill=None,col=GL,w=3):
    dd.ellipse([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],fill=fill,outline=col,width=int(w*S))
def arc(dd,cx,cy,rx,ry,a0,a1,col,w=3):
    dd.arc([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],a0,a1,fill=col,width=int(w*S))
def glass(dd,cx,base,k=10.0,rim=False):
    w=7*k; h=15*k; ry=w*0.14; top=base-h
    box(dd,cx-w/2,top,w,h-ry,fill=GLF)
    dd.pieslice([(cx-w/2)*S,(base-2*ry)*S,(cx+w/2)*S,base*S],0,180,fill=GLF)
    ln_(dd,(cx-w/2+1,top),(cx-w/2+1,base-ry),GL); ln_(dd,(cx+w/2-1,top),(cx+w/2-1,base-ry),GL)
    arc(dd,cx,base-ry,w/2,ry,0,180,GL)
    ell(dd,cx,top,w/2,ry,fill=rgb('#10142A'))
    box(dd,cx-w/2+8,top+16,6,h-ry-34,fill=rgb('#3E6A8E'))
    if rim: ell(dd,cx,top,w/2+3,ry+3,col=STR,w=4)
def dim_v(dd,x,y0,y1,txt,col=CREAM,left=True,size=14):
    ln_(dd,(x,y0),(x,y1),col,3); ln_(dd,(x-6,y0),(x+6,y0),col,3); ln_(dd,(x-6,y1),(x+6,y1),col,3)
    w=len(txt)*size
    tx=x-w/2-10 if left else x+w/2+10
    T(dd,txt,tx,(y0+y1)/2-size/2,size+3,'press',size,col,align='c')
def dim_h(dd,x0,x1,y,txt,col=CREAM,size=14,above=True):
    ln_(dd,(x0,y),(x1,y),col,3); ln_(dd,(x0,y-6),(x0,y+6),col,3); ln_(dd,(x1,y-6),(x1,y+6),col,3)
    T(dd,txt,(x0+x1)/2,y-size-10 if above else y+10,size+3,'press',size,col,align='c')
def rope(dd,x,y0,y1,col=STR,w=6):
    ln_(dd,(x,y0),(x,y1),col,w)
    for y in range(int(y0)+3,int(y1)-3,9): ln_(dd,(x-w/2,y+3),(x+w/2,y),rgb('#C0451F'),2)
    disc(dd,x,y0,w/2+1,col); disc(dd,x,y1,w/2+1,col)
def pisym(dd,x,y,k=1.0,col=GOLD):
    box(dd,x-24*k,y,48*k,9*k,fill=col); box(dd,x-15*k,y+9*k,9*k,30*k,fill=col); box(dd,x+7*k,y+9*k,9*k,30*k,fill=col); box(dd,x+16*k,y+31*k,8*k,8*k,fill=col)
HEADS_={'s1':[('Un ',CREAM),('verre',CYAN),(' sur la table',CREAM)],
 's2':[('Hauteur : ',CREAM),('15 cm',GOLD)],
 's3':[('Largeur du bord : ',CREAM),('7 cm',GOLD)],
 's4':[('Une ficelle ',CREAM),('fait le tour',CORAL)],
 's5':[('Puis on la ',CREAM),('tend',CORAL),(' à côté',CREAM)],
 'q':[('La ficelle est-elle',CREAM),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('plus longue',GOLD),(NB+'!',CREAM)],
 'r1':[('Tour = largeur × ',CREAM),('pi',GOLD)],
 'r2':[('7 × 3,14 = ',CREAM),('environ 22 cm',GOLD)],
 'r3':[('Le verre : ',CREAM),('15 cm',CYAN),(' seulement',CREAM)],
 'r4':[('Elle dépasse de ',CREAM),('7 cm',CORAL),(NB+'!',CREAM)],
 'r5':[('Ton œil oublie la ',CREAM),('partie cachée',CORAL)],
 'r6':[('Essaie avec un ',CREAM),('vrai verre',CYAN)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            box(dd,20,300,272,12,fill=TABLEC,border=TABLED,bw=2); box(dd,34,312,14,40,fill=TABLED); box(dd,264,312,14,40,fill=TABLED)
            glass(dd,206,300,10.0); insp(dd,78,350,t,6.0)
            tagc(dd,cx,364,'L’INSPECTEUR ET SON VERRE',GOLD)
        elif key=='s2':
            glass(dd,cx+26,340,13.0); dim_v(dd,cx-44,340-195,340,'15 cm',GOLD)
            tagc(dd,cx,364,'DE HAUT',GOLD)
        elif key=='s3':
            glass(dd,cx,340,13.0); dim_h(dd,cx-45.5,cx+45.5,116,'7 cm',GOLD)
            tagc(dd,cx,364,'D’UN BORD À L’AUTRE',GOLD)
        elif key=='s4':
            glass(dd,cx,340,13.0)
            p=ease(min(1,max(0,(lt-0.3)/1.8)))
            arc(dd,cx,145,49,16,90,90+360*p,STR,6)
            a=math.radians(90+360*p); disc(dd,cx+46*math.cos(a),145+13*math.sin(a),6,GOLD)
            tagc(dd,cx,364,'UN SEUL TOUR DU BORD',CORAL)
        elif key=='s5':
            glass(dd,96,330,10.0)
            rope(dd,220,128,330) if False else None
            for y in range(112,330,18): box(dd,217,y,7,10,fill=STR)
            qm(dd,262,200,t,GOLD,34); ln_(dd,(40,333),(272,333),STEEL,3)
            tagc(dd,cx,364,'QUELLE LONGUEUR ?',CORAL)
        elif key=='q':
            opts=[('PLUS COURTE',CYAN),('AUSSI LONGUE',CREAM),('PLUS LONGUE',CORAL)]
            for i,(tx,c) in enumerate(opts):
                y=102+i*50; box(dd,24,y,264,40,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
                T(dd,tx,cx,y+13,16,'press',13,c,align='c')
            glass(dd,cx-36,352,6.4)
            for y in range(258,352,13): box(dd,cx+36,y,6,7,fill=STR)
            T(dd,'?',cx+70,292,30,'press',24,GOLD,align='c')
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            glass(dd,70,340,10.0); rope(dd,256,120,340)
            for x in range(30,270,14): box(dd,x,190,7,3,fill=CREAM)
            if lt>0.9: stamp(dd,163,262,'PLUS LONGUE',GOLD,12)
            if blink(t): star(dd,286,124,t,4)
            tagc(dd,cx,364,'DE TRÈS LOIN',GOLD)
        elif key=='r1':
            ell(dd,cx,180,72,72,fill=GLF,col=STR,w=6)
            dim_h(dd,cx-69,cx+69,180,'7 cm',CREAM,14)
            if lt>2.2:
                pisym(dd,cx-58,282,1.2)
                T(dd,'= 3,14',cx+44,298,24,'press',18,GOLD,align='c')
            tagc(dd,cx,364,'POUR TOUS LES CERCLES',GOLD)
        elif key=='r2':
            numcard(dd,cx,116,'7 x 3,14',CREAM,22)
            if lt>1.4: arrow_d(dd,cx,172,30,GOLD)
            if lt>1.9: numcard(dd,cx,212,'22 cm',GOLD,36)
            if lt>1.9: rope(dd,cx-110,300,300) if False else None
            if lt>1.9:
                ln_(dd,(46,318),(266,318),STR,8); disc(dd,46,318,5,STR); disc(dd,266,318,5,STR)
                T(dd,'LA FICELLE',cx,330,14,'silk7',10,CORAL,align='c',sp=1)
            tagc(dd,cx,364,'LE TOUR DU BORD',GOLD)
        elif key=='r3':
            glass(dd,cx+30,340,13.0); dim_v(dd,cx-40,340-195,340,'15 cm',CYAN)
            tagc(dd,cx,364,'DE HAUT, PAS PLUS',CYAN)
        elif key=='r4':
            glass(dd,92,340,10.0); rope(dd,200,120,340)
            for x in range(52,214,14): box(dd,x,190,7,3,fill=CREAM)
            T(dd,'15',28,262,19,'press',16,CYAN,align='c'); ln_(dd,(50,192),(50,338),CYAN,3)
            T(dd,'22',236,262,19,'press',16,CORAL,align='c')
            if lt>0.8:
                ln_(dd,(224,120),(224,190),GOLD,4); ln_(dd,(216,120),(232,120),GOLD,4); ln_(dd,(216,190),(232,190),GOLD,4)
                T(dd,'+7 cm',268,146,19,'press',13,GOLD,align='c')
            if blink(t): star(dd,286,300,t,4)
            tagc(dd,cx,364,'22 CONTRE 15',CORAL)
        elif key=='r5':
            glass(dd,cx,340,13.0)
            arc(dd,cx,145,49,16,0,180,CYAN,6)
            for a in range(184,360,22): arc(dd,cx,145,49,16,a,a+12,GOLD if blink(t) else STR,6)
            lbl(dd,cx,106,'DERRIÈRE : CACHÉ',GOLD,11) ; lbl(dd,cx,174,'DEVANT : VISIBLE',CYAN,11)
            tagc(dd,cx,364,'ET IL ÉCRASE LE CERCLE',CORAL)
        elif key=='r6':
            glass(dd,96,334,11.0,rim=True); insp(dd,224,346,t,6.0)
            box(dd,24,336,144,8,fill=TABLEC)
            tagc(dd,cx,364,'AVEC UNE FICELLE',GOLD)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#085'
    def fn(lay,dd):
        T(dd,'TOUR DU VERRE',SW/2,12,38,'anton',31,CORAL,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'OU HAUTEUR ?',SW/2,50,40,'anton',32,CYAN,sp=1,align='c',shadow=(3,3,BLACK))
        glass(dd,SW/2,338,13.5,rim=True)
        T(dd,'LE PLUS',50,196,14,'silk7',11,CREAM,align='c',sp=1); T(dd,'LONG ?',50,214,14,'silk7',11,CREAM,align='c',sp=1)
        qm(dd,50,236,t,GOLD,36); qm(dd,262,196,t+0.4,GOLD,36)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="TES YEUX VONT TE MENTIR"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#086','ENREGISTRE L’ÉNIGME')
