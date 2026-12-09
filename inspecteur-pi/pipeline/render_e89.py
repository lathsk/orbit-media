from render_e4x import *
import render14 as R14
from render14 import icon, ORG
import inspect, math, re, random
B.NUM='#089'
def blink(t): return int(t*2.5)%2==0
def qm(dd,cx,y,t,col=CORAL,size=40):
    T(dd,'?',cx,y+(5 if int(t*2)%2 else 0),size+8,'press',size,col,align='c',shadow=(4,4,BLACK))
TABLEC=rgb('#6B4A2E'); TABLED=rgb('#4A3220')
NB=' '
PAPER=rgb('#F3E6CF'); LINE_=rgb('#9FB4D8'); T1=rgb('#FF9C82'); T2=rgb('#8FE3FF'); POP=rgb('#FFF3B0'); POPD=rgb('#E0A83A')
def sheet(dd,cx,y,w,h,col=None):
    box(dd,cx-w/2,y,w,h,fill=PAPER,border=col or DARK,bw=3,shadow=(3,3,BLACK))
    for i in range(1,int((h-10)//11)):
        box(dd,cx-w/2+7,y+4+i*11,w-14,2,fill=LINE_)
def ell(dd,cx,cy,rx,ry,fill,outline=DARK,w=2):
    dd.ellipse([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],fill=fill,outline=outline,width=int(w*S))
def kernel(dd,x,y,k=1.0):
    for dx,dy,r in ((-2.4,0.6,3.2),(2.4,0.2,3.0),(0,-2.2,3.1)):
        ell(dd,x+dx*k,y+dy*k,r*k,r*k,POP,POPD,1)
def popfill(dd,cx,base,w,h,level):
    ht=h*level
    rnd=random.Random(int(w*7))
    y=base-5
    row=0
    while y>base-ht+4:
        x=cx-w/2+6+(4 if row%2 else 0)
        while x<=cx+w/2-6:
            kernel(dd,x+rnd.uniform(-1,1),y+rnd.uniform(-1,1))
            x+=9
        y-=8; row+=1
def tube(dd,cx,base,w,h,col,level=0.0,t=0.0,heap=False):
    ry=max(5,w*0.14)
    ell(dd,cx,base,w/2,ry,col)
    box(dd,cx-w/2,base-h,w,h,fill=CARD if level>0 else col)
    if level>0:
        popfill(dd,cx,base,w,h,level)
    else:
        box(dd,cx-w/2+w*0.14,base-h,w*0.12,h,fill=PAPER)
        for i in range(1,int(h//13)): box(dd,cx-w/2+4,base-h+i*13,w-8,2,fill=PAPER)
    box(dd,cx-w/2-1,base-h,4,h,fill=col); box(dd,cx+w/2-3,base-h,4,h,fill=col)
    ell(dd,cx,base-h,w/2,ry,None if level>0.9 else DARK,col,3)
    if heap and level>0.9:
        for dx,dy in ((-0.32,0),(-0.12,-5),(0.1,-6),(0.3,0),(0,0),(-0.2,1),(0.2,1),(0,-10)):
            kernel(dd,cx+dx*w,base-h+dy,1.1)
# proportions réelles A4 : tube haut (diamètre 6,7 cm, hauteur 29,7) / tube large (diamètre 9,5 cm, hauteur 21)
def tall(dd,cx,base,k,level=0.0,t=0.0,heap=False): tube(dd,cx,base,6.68*k,29.7*k,T1,level,t,heap)
def wide(dd,cx,base,k,level=0.0,t=0.0,heap=False): tube(dd,cx,base,9.45*k,21*k,T2,level,t,heap)
def floor_(dd,y):
    box(dd,24,y,264,10,fill=TABLEC,border=TABLED,bw=2)
HEADS_={'s1':[('Deux feuilles ',CREAM),('identiques',GOLD)],
 's2':[('La 1re : un tube ',CREAM),('haut et étroit',CORAL)],
 's3':[('La 2e : un tube ',CREAM),('bas et large',CYAN)],
 's4':[('Les deux tubes sont posés ',CREAM),('debout',GOLD)],
 's5':[('Remplis de pop-corn ',CREAM),('jusqu’en haut',GOLD)],
 'q':[('Lequel contient ',CREAM),('le plus de pop-corn',GOLD),(NB+'?',CREAM)],
 'r0':[('La réponse : ',CREAM),('le tube large',CYAN),(NB+'!',CREAM)],
 'r1':[('Le tube haut : environ ',CREAM),('1'+NB+'litre',CORAL)],
 'r2':[('Le tube large : presque ',CREAM),('1,5'+NB+'litre',CYAN)],
 'r3':[('Son fond est ',CREAM),('2 fois plus grand',GOLD)],
 'r4':[('Mais il n’est ',CREAM),('pas 2 fois moins haut',GOLD)],
 'r5':[('La largeur compte ',CREAM),('2 fois',GOLD)],
 'r8':[('Enregistre',GOLD),(' cette énigme',CREAM)]}
STORY=('s1','s2','s3','s4','s5','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            sheet(dd,88,104,84,119); sheet(dd,224,104,84,119)
            T(dd,'=',cx,148,32,'press',28,GOLD,align='c')
            insp(dd,cx,346,t,4.8)
            tagc(dd,cx,364,'DEUX FEUILLES A4',GOLD)
        elif key=='s2':
            sheet(dd,76,150,84,119,CORAL)
            arrow_r(dd,132,208,54,GOLD)
            tall(dd,236,318,6.6,0,t)
            lbl(dd,76,282,'DANS CE SENS',GREY,8)
            floor_(dd,326)
            tagc(dd,cx,364,'TUBE HAUT ET ÉTROIT',CORAL)
        elif key=='s3':
            sheet(dd,82,168,119,84,CYAN)
            arrow_r(dd,152,208,48,GOLD)
            wide(dd,244,318,6.6,0,t)
            lbl(dd,82,268,'DANS L’AUTRE SENS',GREY,8)
            floor_(dd,326)
            tagc(dd,cx,364,'TUBE BAS ET LARGE',CYAN)
        elif key=='s4':
            tall(dd,90,314,6.8,0,t); wide(dd,218,314,6.8,0,t)
            floor_(dd,324)
            insp(dd,cx,348,t,0.1) if False else None
            tagc(dd,cx,364,'MÊME PAPIER, DEUX FORMES',GOLD)
        elif key=='s5':
            p=min(1,lt/1.9)
            tall(dd,90,314,6.8,max(0.04,p),t,True); wide(dd,218,314,6.8,max(0.04,p),t,True)
            if p<1:
                for i in range(5):
                    for x in (90,218): kernel(dd,x+(i%3-1)*9,92+((lt*150+i*37)%100),1.2)
            floor_(dd,324)
            tagc(dd,cx,364,'À RAS BORD',GOLD)
        elif key=='q':
            tall(dd,90,284,5.8,1.0,t,True); wide(dd,218,284,5.8,1.0,t,True)
            floor_(dd,293)
            qm(dd,cx,150,t,GOLD,34)
            for x,w_,c,s_ in ((62,'HAUT',CORAL,13),(150,'LARGE',CYAN,13),(246,'PAREIL',GOLD,13)):
                numcard(dd,x,314,w_,c,s_ if w_!='PAREIL' else 11)
            tagc(dd,cx,364,'ÉCRIS TON CHOIX',GOLD)
        elif key=='r0':
            trophy(dd,cx,94,1.5)
            wide(dd,cx,320,10.0,1.0,t,True)
            if lt>0.8: stamp(dd,cx,262,'LE LARGE',GOLD,20)
            if blink(t): star(dd,48,150,t,5); star(dd,266,150,t+1,5)
            tagc(dd,cx,364,'ET DE BEAUCOUP',GOLD)
        elif key=='r1':
            tall(dd,96,318,7.4,1.0,t,True)
            numcard(dd,226,180,'1 L',CORAL,30)
            lbl(dd,226,240,'ENVIRON',GREY,10)
            floor_(dd,327)
            tagc(dd,cx,364,'LE TUBE HAUT',CORAL)
        elif key=='r2':
            wide(dd,102,318,8.6,1.0,t,True)
            numcard(dd,230,180,'1,5 L',CYAN,22)
            lbl(dd,230,234,'PRESQUE',GREY,10)
            if lt>1.0: stamp(dd,230,282,'+41 %',GOLD,16)
            floor_(dd,327)
            tagc(dd,cx,364,'LE TUBE LARGE',CYAN)
        elif key=='r3':
            lbl(dd,cx,96,'VUS DU DESSUS',GREY,10)
            disc(dd,82,210,36,T1,DARK,3)
            disc(dd,214,210,36*1.414,T2,DARK,3)
            if blink(t): pass
            T(dd,'x1',82,200,24,'press',20,DARK,align='c')
            T(dd,'x2',214,200,24,'press',20,DARK,align='c')
            lbl(dd,82,276,'35 cm²',CORAL,11); lbl(dd,214,276,'70 cm²',CYAN,11)
            tagc(dd,cx,364,'LE FOND DU TUBE LARGE : DOUBLE',GOLD)
        elif key=='r4':
            base=318
            p=ease(min(1,lt/0.8))
            for x,v,c,col,name in ((86,29.7,T1,CORAL,'HAUT'),(190,21,T2,CYAN,'LARGE')):
                h=max(8,v*6.6*p)
                box(dd,x-30,base-h,60,h,fill=c,border=DARK,bw=2)
                T(dd,str(round(v))+' cm',x,base-h-24,18,'press',14,col,align='c')
                lbl(dd,x,base+10,name,col,10)
            y_=base-29.7*6.6/2
            for i in range(9): box(dd,38+i*27,y_,15,3,fill=GOLD)
            lbl(dd,266,y_-7,'LA MOITIÉ',GOLD,8)
            tagc(dd,cx,364,'21 : BIEN PLUS QUE LA MOITIÉ',GOLD)
        elif key=='r5':
            wide(dd,cx,206,6.0,1.0,t,True)
            for i,(w_,c) in enumerate((('LARGEUR',CYAN),('PROFONDEUR',CYAN),('HAUTEUR',GOLD))):
                y=228+i*36
                box(dd,56,y,200,30,fill=CARD,border=c,bw=3,shadow=(3,3,BLACK))
                T(dd,w_,cx,y+7,18,'press',13,c,align='c')
            tagc(dd,cx,364,'ÉLARGIR RAPPORTE DOUBLE',CYAN)
        elif key=='r8':
            bx=cx-32; by=104
            dd.polygon([(bx*S,by*S),((bx+64)*S,by*S),((bx+64)*S,(by+92)*S),((bx+32)*S,(by+68)*S),(bx*S,(by+92)*S)],fill=GOLD,outline=DARK,width=3*S)
            insp(dd,cx,346,t,4.8); tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#089'
    def fn(lay,dd):
        T(dd,'MÊME FEUILLE',SW/2,8,46,'anton',40,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'LEQUEL GAGNE ?',SW/2,54,46,'anton',38,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        tall(dd,84,298,6.0,1.0,t,True); wide(dd,220,298,6.0,1.0,t,True)
        floor_(dd,307)
        T(dd,'OU',152,214,24,'press',20,GOLD,align='c')
        T(dd,'DEUX TUBES, DU POP-CORN',SW/2,326,16,'silk7',11,GREY,align='c',sp=1)
        B.band(lay,SH-44,40); d2_=ImageDraw.Draw(lay); txt="ATTENTION, C’EST UN PIÈGE"; f=F('silk4',11); T(d2_,txt,SW/2-tw(txt,f,1)/2,SH-30,14,'silk4',11,CREAM,sp=1)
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
end=make_end2('#090','ENREGISTRE L’ÉNIGME')
