# génère render/build/mux/music des épisodes 123 (pi et nombres premiers entre eux) et 124 (chasseur et ours), base 120/122
import re,math
src=open('render_e120.py').read()
hd=src[:src.index("HEADS_={")]
tail=src[src.index('def _glue'):]
def head(n): return hd.replace("B.NUM='#120'","B.NUM='#%d'"%n)
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#121','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s'"%nxt in t
    return t
body123=r'''
def divs(n): return [d for d in range(1,n+1) if n%d==0]
def divline(dd,cx,y,n,hl=(),col=CREAM,gap=22):
    ds=divs(n); x0=cx-(len(ds)-1)*gap/2
    for i,d_ in enumerate(ds): T(dd,str(d_),x0+i*gap,y,16,'press',12,(GOLD if d_ in hl else col),align='c')
def cell(dd,x,y,w,h,l1,l2,mode):
    # mode: 'dim','hl','bad','ok'
    col={'dim':GREY,'hl':GOLD,'bad':RED,'ok':GRN}[mode]
    fill={'dim':CARD,'hl':DGD,'bad':DCO,'ok':CARD}[mode]
    box(dd,x,y,w,h,fill=fill,border=col,bw=3,shadow=(3,3,BLACK))
    if l1: T(dd,l1,x+w/2,y+h/2-17,14,'silk7',11,CREAM,align='c',sp=1); T(dd,l2,x+w/2,y+h/2+3,14,'silk7',11,CREAM,align='c',sp=1)
def frac(dd,cx,y,num,den,col=GOLD,fs=22,w=None):
    w=w or max(len(num),len(den))*fs*1.0+16
    T(dd,num,cx,y,fs+8,'press',fs,col,align='c',shadow=(3,3,BLACK))
    box(dd,cx-w/2,y+fs+8,w,5,fill=CREAM)
    T(dd,den,cx,y+fs+18,fs+8,'press',fs,col,align='c',shadow=(3,3,BLACK))
def rnd2(t,k): r=random.Random(int(t*7)+k); return r.randint(11,99)
HEADS_={'s1':[('Deux ',CREAM),('entiers',GOLD),(' au hasard',CREAM)],
 's2':[('Aucun diviseur ',CREAM),('commun',GOLD)],
 's3':[('8 et 9 : ',CREAM),('aucun',GOLD)],
 's4':[('6 et 9 : ',CREAM),('le 3',CORAL)],
 'q':[('Quelle ',CREAM),('chance',GOLD),(NB+'?',CREAM)],
 'r0':[('Environ ',CREAM),('61 %',GOLD),(NB+'!',CREAM)],
 'r1':[('Deux ',CREAM),('pairs',CYAN),(' : ',CREAM),('1 sur 4',GOLD)],
 'r2':[('Éviter le ',CREAM),('2',CYAN),(' : ',CREAM),('3 sur 4',GOLD)],
 'r3':[('Éviter le ',CREAM),('3',CORAL),(' : ',CREAM),('8 sur 9',GOLD)],
 'r4':[('Puis ',CREAM),('5, 7, 11',GOLD),('...',CREAM)],
 'r5':[('On ',CREAM),('multiplie',GOLD),(' tout',CREAM)],
 'r6':[('Six sur ',CREAM),('pi',GOLD),(' au carré',CREAM)],
 'r7':[('Pi dans des ',CREAM),('entiers',CYAN),(NB+'!',CREAM)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            tile(dd,cx-112,150,80,80,str(rnd2(t,1)),CYAN,28); tile(dd,cx+32,150,80,80,str(rnd2(t,2)),CORAL,28)
            T(dd,'ET',cx,178,22,'press',16,CREAM,align='c')
            if lt>0.5: T(dd,'AU HASARD',cx,262,16,'silk7',13,GOLD,align='c',sp=1)
            tagc(dd,cx,364,'DEUX ENTIERS AU HASARD',GOLD)
        elif key=='s2':
            tile(dd,cx-108,150,86,80,'?',CYAN,32); tile(dd,cx+22,150,86,80,'?',CORAL,32)
            if lt>0.6: stamp(dd,cx,276,'AUCUN DIVISEUR COMMUN',GOLD,10)
            if lt>1.6: T(dd,'SAUF LE 1',cx,312,16,'silk7',13,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'AUCUN DIVISEUR COMMUN ?',GOLD)
        elif key=='s3':
            tile(dd,cx-108,132,86,70,'8',CYAN,28); tile(dd,cx+22,132,86,70,'9',CORAL,28)
            divline(dd,cx-65,222,8,hl=(1,)); divline(dd,cx+65,222,9,hl=(1,))
            T(dd,'DIVISEURS',cx,250,16,'silk7',11,GREY,align='c',sp=1)
            if lt>1.3: check(dd,cx,300,18,6,GRN)
            if lt>1.3: T(dd,'SEUL LE 1 EN COMMUN',cx,330,16,'silk7',12,GRN,align='c',sp=1)
            tagc(dd,cx,364,'HUIT ET NEUF : AUCUN',GRN)
        elif key=='s4':
            tile(dd,cx-108,132,86,70,'6',CYAN,28); tile(dd,cx+22,132,86,70,'9',CORAL,28)
            divline(dd,cx-65,222,6,hl=(3,)); divline(dd,cx+65,222,9,hl=(3,))
            T(dd,'DIVISEURS',cx,250,16,'silk7',11,GREY,align='c',sp=1)
            if lt>1.0:
                disc(dd,cx-65+22*0.5+11*0,236,0.1,GOLD)
                xmark_(dd,cx,300,16,6,RED); T(dd,'LE 3 EST COMMUN',cx,330,16,'silk7',12,RED,align='c',sp=1)
            tagc(dd,cx,364,'SIX ET NEUF : LE 3',CORAL)
        elif key=='q':
            tile(dd,cx-70,120,66,52,'?',CYAN,24); tile(dd,cx+4,120,66,52,'?',CORAL,24)
            if lt>0.0: opt(dd,196,'A','UNE CHANCE SUR 2',CORAL,10)
            if lt>0.95: opt(dd,244,'B','TROIS SUR QUATRE',GOLD,10)
            if lt>1.9: opt(dd,292,'C','UN TRUC AVEC PI',CYAN,10)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            frac(dd,cx,122,'6','PI x PI',GOLD,20,w=150)
            if lt>0.5: T(dd,'SOIT',cx,204,16,'silk7',12,CREAM,align='c',sp=1)
            if lt>0.9: tile(dd,cx-56,228,112,54,'61 %',CYAN,26)
            if lt>1.5: stamp(dd,cx,316,'PI DANS DES ENTIERS !',GOLD,10)
            tagc(dd,cx,364,'6 SUR PI AU CARRÉ',GOLD)
        elif key=='r1':
            x0=cx-77; y0=130
            cell(dd,x0,y0,76,56,'PAIR','PAIR','hl' if lt>0.5 else 'dim'); cell(dd,x0+80,y0,76,56,'PAIR','IMPAIR','dim')
            cell(dd,x0,y0+60,76,56,'IMPAIR','PAIR','dim'); cell(dd,x0+80,y0+60,76,56,'IMPAIR','IMPAIR','dim')
            if lt>0.5: T(dd,'LES DEUX PAIRS',cx,y0+128,16,'silk7',12,GOLD,align='c',sp=1)
            if lt>1.3: tile(dd,cx-34,296,68,46,'1/4',GOLD,18)
            tagc(dd,cx,364,'DEUX PAIRS : 1 CAS SUR 4',GOLD)
        elif key=='r2':
            x0=cx-77; y0=130
            cell(dd,x0,y0,76,56,'','','bad');
            for (a,b_,l1,l2) in ((1,0,'PAIR','IMPAIR'),(0,1,'IMPAIR','PAIR'),(1,1,'IMPAIR','IMPAIR')):
                if lt>0.3*(a+2*b_): cell(dd,x0+80*a,y0+60*b_,76,56,l1,l2,'ok')
            xmark_(dd,x0+38,y0+28,12,5,RED)
            if lt>1.2: T(dd,'PAS DEUX PAIRS',cx,y0+128,16,'silk7',12,GRN,align='c',sp=1)
            if lt>1.6: tile(dd,cx-34,296,68,46,'3/4',GOLD,18)
            tagc(dd,cx,364,'ÉVITER LE 2 : 3 SUR 4',CYAN)
        elif key=='r3':
            cs=46; x0=cx-cs*1.5-4; y0=126
            for i in range(3):
                for j in range(3):
                    bad=(i==0 and j==0)
                    col=RED if bad else GRN
                    box(dd,x0+j*(cs+4),y0+i*(cs+4),cs,cs,fill=(DCO if bad else CARD),border=col,bw=3,shadow=(2,2,BLACK))
            xmark_(dd,x0+cs/2,y0+cs/2,11,5,RED)
            T(dd,'MULTIPLES DE 3 TOUS LES DEUX',cx,y0+3*(cs+4)+8,16,'silk7',10,CREAM,align='c',sp=1)
            if lt>1.2: tile(dd,cx-34,300,68,44,'8/9',GOLD,18)
            tagc(dd,cx,364,'ÉVITER LE 3 : 8 SUR 9',CORAL)
        elif key=='r4':
            ps=[('5','24/25'),('7','48/49'),('11','120/121'),('13','168/169')]
            for i,(p,fr) in enumerate(ps):
                if lt>0.15+0.55*i:
                    xx=cx-134+i*68
                    tile(dd,xx,150,60,56,p,GOLD if i%2==0 else CYAN,20); T(dd,fr,xx+30,218,16,'silk7',9,CREAM,align='c')
            if lt>2.6: T(dd,'...',cx,268,26,'press',20,CREAM,align='c')
            tagc(dd,cx,364,'TOUS LES NOMBRES PREMIERS',GOLD)
        elif key=='r5':
            tile(dd,cx-136,170,72,56,'3/4',CYAN,16)
            if lt>0.5: T(dd,'x',cx-50,184,22,'press',16,CREAM,align='c'); tile(dd,cx-36,170,72,56,'8/9',CORAL,16)
            if lt>1.0: T(dd,'x',cx+50,184,22,'press',16,CREAM,align='c'); tile(dd,cx+64,170,72,56,'24/25',GOLD,12)
            if lt>1.6: T(dd,'x  48/49  x  120/121  x ...',cx,262,16,'silk7',11,CREAM,align='c',sp=1)
            tagc(dd,cx,364,'ON MULTIPLIE TOUT',GOLD)
        elif key=='r6':
            frac(dd,cx,128,'6','PI x PI',GOLD,36,w=190)
            if lt>1.2: tile(dd,cx-60,270,120,56,'61 %',CYAN,24)
            tagc(dd,cx,364,'SIX SUR PI AU CARRÉ',GOLD)
        elif key=='r7':
            tile(dd,cx-108,140,86,70,str(rnd2(t,3)),CYAN,26); tile(dd,cx+22,140,86,70,str(rnd2(t,4)),CORAL,26)
            if lt>0.6: arrow_d(dd,cx,222,30,CREAM)
            if lt>1.0: tile(dd,cx-52,258,104,66,'PI',GOLD,36)
            if lt>1.0: star(dd,cx-84,290,t,5); star(dd,cx+84,290,t+1,5)
            tagc(dd,cx,364,'PI SE CACHE PARTOUT',GOLD)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#123'
    def fn(lay,dd):
        T(dd,'DEUX NOMBRES',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'AU HASARD : PI !',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        tile(dd,SW/2-120,140,80,70,'27',CYAN,26); tile(dd,SW/2+40,140,80,70,'35',CORAL,26)
        T(dd,'ET',SW/2,166,22,'press',16,CREAM,align='c')
        qm(dd,SW/2,250,t,GOLD,52)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="AUCUN DIVISEUR COMMUN ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
body124=r'''
PC=(156,240); PR=64
ICEW=rgb('#EAF6FF'); ICES=rgb('#B9D4EA')
def bear(dd,cx,feet,k=1.0,col=None,shade=None):
    col=col or ICEW; shade=shade or ICES
    bx=cx-41*k; by=feet-38*k
    box(dd,bx+4*k,by+26*k,10*k,12*k,fill=shade,border=DARK,bw=2); box(dd,bx+40*k,by+26*k,10*k,12*k,fill=shade,border=DARK,bw=2)
    box(dd,bx,by,56*k,30*k,fill=col,border=DARK,bw=3)
    box(dd,bx+50*k,by-8*k,26*k,24*k,fill=col,border=DARK,bw=3)
    box(dd,bx+52*k,by-13*k,8*k,8*k,fill=col,border=DARK,bw=2)
    box(dd,bx+70*k,by+3*k,13*k,11*k,fill=shade,border=DARK,bw=2)
    box(dd,bx+78*k,by+3*k,5*k,4*k,fill=DARK); disc(dd,bx+66*k,by,2.2*k,DARK)
IL1=rgb('#1E88C8'); IL2=rgb('#D49A00'); IL3=rgb('#E0452B'); ITX=rgb('#14425E')
def pole_view(dd,show_rings=True):
    disc(dd,PC[0],PC[1],104,rgb('#16304A'),CYAN,3)
    disc(dd,PC[0],PC[1],98,ICEW)
    for rr in (32,64,96): disc(dd,PC[0],PC[1],rr,None,ICES,1)
def arcpt(a_deg,r=PR): a=math.radians(a_deg); return (PC[0]+r*math.cos(a),PC[1]+r*math.sin(a))
def hunter(dd,p,t,k=2.0): pri(dd,p[0],p[1]+13,t,k)
def pole_flag(dd):
    line(dd,(PC[0],PC[1]),(PC[0],PC[1]-22),DARK,2); poly(dd,[(PC[0],PC[1]-22),(PC[0]+14,PC[1]-17),(PC[0],PC[1]-12)],CORAL,DARK)
def compass(dd,x,y):
    T(dd,'N',x,y-24,14,'press',11,CREAM,align='c'); arrow_d(dd,x,y-8,22,CREAM) if False else None
    line(dd,(x,y+14),(x,y-10),CREAM,2); poly(dd,[(x-5,y-8),(x+5,y-8),(x,y-17)],CREAM)
    T(dd,'S',x,y+16,14,'press',11,CREAM,align='c')
HEADS_={'s1':[('Un kilomètre ',CREAM),('vers le sud',CYAN)],
 's2':[('Un kilomètre ',CREAM),('vers l’est',GOLD)],
 's3':[('Un kilomètre ',CREAM),('vers le nord',CORAL)],
 's4':[('Retour au ',CREAM),('départ',GOLD),(NB+'?',CREAM)],
 'q':[('Ours : quelle ',CREAM),('couleur',GOLD),(NB+'?',CREAM)],
 'r0':[('Un ours ',CREAM),('blanc',GOLD),(NB+'!',CREAM)],
 'r1':[('Il est au ',CREAM),('pôle Nord',CYAN)],
 'r2':[('Du pôle, tout va ',CREAM),('au sud',GOLD)],
 'r3':[('Un kilomètre ',CREAM),('vers le sud',CYAN)],
 'r4':[('Vers l’est : il ',CREAM),('tourne',GOLD)],
 'r5':[('Puis tout droit ',CREAM),('au nord',CORAL)],
 'r6':[('Retour au ',CREAM),('départ',GOLD),(NB+'!',CREAM)],
 'r7':[('Au pôle Nord : ',CREAM),('ours blanc',GOLD)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
A0=(112,150); L_=80
def flat(dd,t,lt,upto,gap=False):
    # plan : départ A0, sud puis est puis nord
    P1=(A0[0],A0[1]+L_); P2=(A0[0]+L_,A0[1]+L_); P3=(A0[0]+L_,A0[1])
    pts=[A0,P1,P2,P3]
    for i in range(upto):
        a,b_=pts[i],pts[i+1]
        p=min(1,max(0,lt/1.3)) if i==upto-1 else 1
        e=(a[0]+(b_[0]-a[0])*p,a[1]+(b_[1]-a[1])*p)
        line(dd,a,e,[CYAN,GOLD,CORAL][i],4)
    disc(dd,A0[0],A0[1],6,GRN,DARK,2); T(dd,'DÉPART',A0[0]-12,A0[1]-4,14,'silk7',10,GRN,align='r',sp=1)
    return pts
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key in ('s1','s2','s3','s4'):
            box(dd,40,118,232,232,fill=rgb('#10203A'),border=EDGE,bw=2)
            for k_ in range(1,6):
                box(dd,40+k_*232//6,118,1,232,fill=rgb('#1A3050')); box(dd,40,118+k_*232//6,232,1,fill=rgb('#1A3050'))
            compass(dd,262,150) if False else None
            up={'s1':1,'s2':2,'s3':3,'s4':3}[key]
            pts=flat(dd,t,lt if key!='s4' else 9,up)
            cur=pts[up]
            if key=='s1':
                e=(A0[0],A0[1]+L_*min(1,lt/1.3)); hunter(dd,e,t)
                if lt>0.6: T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN)
            elif key=='s2':
                hunter(dd,(A0[0]+L_*min(1,lt/1.3),A0[1]+L_),t); T(dd,'1 KM',A0[0]+34,A0[1]+L_+16,14,'press',11,GOLD)
                T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN)
            elif key=='s3':
                hunter(dd,(A0[0]+L_,A0[1]+L_-L_*min(1,lt/1.3)),t); T(dd,'1 KM',A0[0]+L_+10,A0[1]+34,14,'press',11,CORAL)
                T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN); T(dd,'1 KM',A0[0]+34,A0[1]+L_+16,14,'press',11,GOLD)
            else:
                hunter(dd,pts[3],t)
                dline(dd,pts[3],A0,RED,3,dash=5,gap=4)
                if blink(t): T(dd,'?',(A0[0]+pts[3][0])/2,A0[1]-26,30,'press',22,RED,align='c')
                T(dd,'1 KM',A0[0]+12,A0[1]+34,14,'press',11,CYAN); T(dd,'1 KM',A0[0]+34,A0[1]+L_+16,14,'press',11,GOLD); T(dd,'1 KM',A0[0]+L_+10,A0[1]+34,14,'press',11,CORAL)
                if lt>0.8: stamp(dd,cx,318,'RETOUR AU DÉPART ?!',GOLD,10)
            T(dd,'N',256,128,14,'press',11,CREAM,align='c'); line(dd,(256,166),(256,142),CREAM,2); poly(dd,[(250,144),(262,144),(256,134)],CREAM); T(dd,'S',256,170,14,'press',11,CREAM,align='c')
            tagc(dd,cx,364,{'s1':'UN KILOMÈTRE VERS LE SUD','s2':'PUIS VERS L’EST','s3':'PUIS VERS LE NORD','s4':'IL REVIENT AU DÉPART'}[key],{'s1':CYAN,'s2':GOLD,'s3':CORAL,'s4':GOLD}[key])
        elif key=='q':
            cols=[rgb('#8A5A34'),rgb('#2A2A30'),ICEW]; shs=[rgb('#6B4220'),rgb('#14141A'),ICES]
            i=int(t*1.3)%3
            bear(dd,cx,262,1.55,cols[i],shs[i])
            if lt>0.4: qm(dd,cx+10,126,t,CORAL,40)
            tagc(dd,cx,364,'MARRON, NOIR OU BLANC ?',GOLD)
        elif key=='r0':
            bear(dd,cx,250,1.6)
            if lt>0.5: stamp(dd,cx,290,'L’OURS EST BLANC',GOLD,11)
            if lt>1.0: check(dd,cx,330,16,6,GRN)
            tagc(dd,cx,364,'RÉPONSE : BLANC',GOLD)
        elif key=='r1':
            disc(dd,cx,244,92,rgb('#1F5E8C'),CYAN,3)
            disc(dd,cx-22,226,26,rgb('#2E8B57')); disc(dd,cx+30,262,34,rgb('#2E8B57')); disc(dd,cx-30,282,18,rgb('#2E8B57'))
            disc(dd,cx,166,24,ICEW,ICES,2)
            hunter(dd,(cx,170),t,1.2)
            if lt>0.5:
                line(dd,(cx+14,160),(cx+38,130),GOLD,2); T(dd,'PÔLE NORD',cx+40,118,14,'press',10,GOLD)
            tagc(dd,cx,364,'LE CHASSEUR EST AU PÔLE NORD',CYAN)
        elif key=='r2':
            pole_view(dd)
            disc(dd,PC[0],PC[1],5,GOLD,DARK,2)
            for i in range(8):
                if lt>0.15+0.18*i:
                    a=math.radians(i*45+22); e=(PC[0]+80*math.cos(a),PC[1]+80*math.sin(a)); s_=(PC[0]+10*math.cos(a),PC[1]+10*math.sin(a))
                    line(dd,s_,e,CORAL,3)
                    poly(dd,[(e[0]+9*math.cos(a),e[1]+9*math.sin(a)),(e[0]+4*math.cos(a+1.57),e[1]+4*math.sin(a+1.57)),(e[0]+4*math.cos(a-1.57),e[1]+4*math.sin(a-1.57))],CORAL)
            tagc(dd,cx,364,'DU PÔLE : TOUT VA VERS LE SUD',GOLD)
        elif key in ('r3','r4','r5','r6'):
            pole_view(dd); P1=arcpt(90)
            p1=min(1,lt/1.4) if key=='r3' else 1
            e1=(PC[0],PC[1]+PR*p1); line(dd,PC,e1,IL1,4)
            hp=e1
            if key in ('r4','r5','r6'):
                pa=min(1,max(0,(lt-0.2)/2.4)) if key=='r4' else 1
                n=int(40*pa)+1
                pts_=[arcpt(90-57.3*(i/40)) for i in range(n)]
                for i in range(len(pts_)-1): line(dd,pts_[i],pts_[i+1],IL2,4)
                hp=pts_[-1]
            if key in ('r5','r6'):
                P2=arcpt(90-57.3); pn=min(1,lt/2.0) if key=='r5' else 1
                e3=(P2[0]+(PC[0]-P2[0])*pn,P2[1]+(PC[1]-P2[1])*pn); line(dd,P2,e3,IL3,4); hp=e3
            pole_flag(dd)
            disc(dd,PC[0],PC[1],5,GRN,DARK,2)
            hunter(dd,hp,t,1.8) if key!='r6' else None
            if key=='r3' and lt>0.7: T(dd,'1 KM',PC[0]+10,PC[1]+34,14,'press',11,ITX)
            if key=='r4' and lt>1.0: T(dd,'1 KM',PC[0]-26,PC[1]+80,14,'press',11,ITX)
            if key=='r6':
                if lt>0.3: check(dd,PC[0]+4,PC[1]+34,16,6,GRN)
            tg={'r3':('1 KM VERS LE SUD',CYAN),'r4':('1 KM VERS L’EST : UN ARC',GOLD),'r5':('1 KM VERS LE NORD',CORAL),'r6':('DÉPART = ARRIVÉE',GOLD)}[key]
            tagc(dd,cx,364,tg[0],tg[1])
        elif key=='r7':
            box(dd,0,276,SW,60,fill=ICEW); box(dd,0,276,SW,4,fill=ICES)
            bear(dd,cx-30,284,1.4); hunter(dd,(cx+92,284),t,1.4)
            if lt>0.6: stamp(dd,cx,148,'OURS POLAIRE = BLANC',GOLD,10)
            if lt>1.4: check(dd,cx,190,14,6,GRN)
            tagc(dd,cx,364,'AU PÔLE NORD : UN OURS BLANC',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#124'
    def fn(lay,dd):
        T(dd,'UN CHASSEUR, UN OURS',SW/2,8,44,'anton',33,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'QUELLE COULEUR ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        bear(dd,SW/2+26,262,1.4,rgb('#3A4270'),rgb('#2A3050'))
        pri(dd,SW/2-110,262,t,2.6,PRI,0.0,True)
        qm(dd,SW/2+36,130,t,CORAL,46)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="1 KM SUD, EST, NORD : RETOUR ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e123.py','w').write(head(123)+body123+tl(123,'#124','ENREGISTRE CETTE ÉNIGME'))
open('render_e124.py','w').write(head(124)+body124+tl(124,'#125','ENVOIE-LA À QUELQU’UN'))

b=open('build_e122.py').read()
def mkbuild(n,story,ans,order,whs,chimes):
    s=b.replace('122',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    return s
s123=mkbuild(123,[('s1',2.8),('s2',5.28),('s3',8.58),('s4',11.06),('q',13.1)],[('r0',0.0),('r1',5.86),('r2',8.78),('r3',11.12),('r4',13.18),('r5',16.14),('r6',17.8),('r7',20.1),('r8',23.02)],
 ['cover','s1','s2','s3','s4','q','dec','cd','r0','r1','r2','r3','r4','r5','r6','r7','r8','e0','e1','e2','e3'],['s2','s3','s4','q','r1','r2','r3','r4','r5','r6','r7','r8'],None)
s124=mkbuild(124,[('s1',3.2),('s2',5.24),('s3',6.88),('s4',8.46),('q',10.96)],[('r0',0.0),('r1',1.62),('r2',3.26),('r3',5.76),('r4',7.72),('r5',11.0),('r6',14.55),('r7',15.8),('r8',18.62)],
 ['cover','s1','s2','s3','s4','q','dec','cd','r0','r1','r2','r3','r4','r5','r6','r7','r8','e0','e1','e2','e3'],['s2','s3','s4','q','r1','r2','r3','r4','r5','r6','r7','r8'],None)
open('build_e123.py','w').write(s123); open('build_e124.py','w').write(s124)
for n in (123,124):
    open(f'mux_e{n}.sh','w').write(open('mux_e122.sh').read().replace('122',str(n)))
    open(f'music_e{n}.py','w').write(open('music_e122.py').read().replace('122',str(n)).replace('DUR=60.0','DUR=66.0'))
