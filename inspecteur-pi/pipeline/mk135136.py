# génère render/build/mux/music des épisodes 135 (deux cubes calendrier) et 136 (pile de livres), base 134
import re
src=open('render_e134.py').read()
hd=src[:src.index("\nLCOL=CORAL")]
tail=src[src.index('def _glue'):]
def head(n):
    h=hd.replace("B.NUM='#134'","B.NUM='#%d'"%n); assert "B.NUM='#%d'"%n in h; return h
def tl(n,nxt,pill):
    t=tail.replace("end=make_end2('#135','ENVOIE-LA À QUELQU’UN')","end=make_end2('%s','%s')"%(nxt,pill))
    assert "make_end2('%s','%s')"%(nxt,pill) in t
    return t

COMMON=r'''
from PIL import Image as _IM
def ctext(dd,txt,x,yc,fs,col,shadow=None):
    T(dd,txt,x,yc-fs*0.55,int(fs*1.3),'press',fs,col,align='c',shadow=shadow)
def dashv(dd,x,y1,y2,col,w=2,dash=6,gap=5):
    y=y1
    while y<y2:
        line(dd,(x,y),(x,min(y+dash,y2)),col,w); y+=dash+gap
'''

body135=COMMON+r'''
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
'''

body136=COMMON+r'''
BK=[CORAL,CYAN,GOLD,GRN]
L_=100
TCOL=rgb('#7A4A2B'); TCOLD=rgb('#4E2F1A')
def book(dd,xr,y,col,th=22,L=L_,dim=False):
    c=rgb('#3A4366') if dim else col
    box(dd,xr-L,y,L,th,fill=c,border=DARK,bw=2)
    if not dim:
        box(dd,xr-L+6,y+4,6,th-8,fill=DARK); box(dd,xr-L+16,y+th/2-1,L*0.4,2,fill=DARK)
def table(dd,edge,top,col=TCOL):
    box(dd,8,top,edge-8,14,fill=col,border=DARK,bw=2); box(dd,24,top+14,14,34,fill=TCOLD,border=DARK,bw=2)
def edgeline(dd,edge,y1,y2,col=CREAM): dashv(dd,edge,y1,y2,col,2)
def stackpos(n,edge,L=L_):
    R=[0]*(n+1); R[n]=edge+L/(2*n)
    for k in range(n-1,0,-1): R[k]=R[k+1]+L/(2*k)
    return R
def stack(dd,n,edge,top,th=22,cnt=None,dim_from=None,L=L_):
    R=stackpos(n,edge,L); cnt=n if cnt is None else cnt
    for k in range(n,0,-1):
        if n-k+1>cnt: continue
        book(dd,R[k],top-(n-k+1)*th,BK[(k-1)%4],th,L)
    return R
def brk(dd,x1,x2,y,col,label,fs=12):
    line(dd,(x1,y),(x2,y),col,3); line(dd,(x1,y-5),(x1,y+5),col,3); line(dd,(x2,y-5),(x2,y+5),col,3)
    ctext(dd,label,(x1+x2)/2,y-16,fs,col,shadow=(2,2,BLACK))
def partial(dd,k,lt,label,col=GOLD):
    # k livres du haut posés sur un support dont le bord droit est à x=EDGE
    EDGE=96; TOP=300; th=22
    sup_R=EDGE
    book(dd,EDGE,TOP-th*0,rgb('#3A4366'),th,dim=True) if False else None
    box(dd,EDGE-L_,TOP,L_,th,fill=rgb('#3A4366'),border=DARK,bw=2)
    T(dd,'SUPPORT',EDGE-L_/2,TOP+th+3,12,'silk7',9,GREY,sp=1,align='c')
    off=[0]*(k+2)
    for j in range(k,0,-1): off[j]=off[j+1]+L_/(2*j)
    for j in range(k,0,-1):
        book(dd,EDGE+off[j],TOP-(k-j+1)*th,BK[(j-1)%4],th)
    edgeline(dd,EDGE,150,TOP+th+26)
    o=L_/(2*k)
    xa=EDGE+off[k]; xb=EDGE+off[k]-o
    ytop=TOP-k*th-18
    brk(dd,xb,xa,ytop,col,label)
    return
HEADS_={'s1':[('Des ',CREAM),('livres',GOLD),(' au bord d’une ',CREAM),('table',CYAN)],
 's2':[('Chaque livre ',CREAM),('dépasse',GOLD),(' un peu',CREAM)],
 's3':[('Le livre du haut : ',CREAM),('dans le vide',RED)],
 's4':[('Combien de ',CREAM),('livres',GOLD),(NB+'?',CREAM)],
 'q':[('Combien de ',CREAM),('livres',GOLD),(NB+'?',CREAM)],
 'r0':[('Réponse : ',CREAM),('B',GOLD)],
 'r1':[('On construit ',CREAM),('du haut',GOLD)],
 'r2':[('Le 1er dépasse de ',CREAM),('1/2',GOLD)],
 'r3':[('Les 2 premiers : ',CREAM),('1/4',GOLD)],
 'r4':[('Les 3 premiers : ',CREAM),('1/6',GOLD)],
 'r5':[('Les 4 premiers : ',CREAM),('1/8',GOLD)],
 'r6':[('Total : plus que ',CREAM),('1',GOLD)],
 'r7':[('Avec 3 livres : ',CREAM),('trop court',RED)],
 'r8':[('Avec plus de livres : ',CREAM),('sans limite',GOLD)],
 'r9':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            table(dd,110,296)
            n=min(4,int(lt/0.55)+1)
            for k in range(n): book(dd,110,296-22*(k+1),BK[k%4])
            tagc(dd,cx,364,'DES LIVRES IDENTIQUES',GOLD)
        elif key=='s2':
            table(dd,110,296)
            m=min(1.0,lt/1.6)
            R=stackpos(4,110)
            for k in range(4,0,-1):
                book(dd,110+(R[k]-110)*m,296-22*(4-k+1),BK[(k-1)%4])
            tagc(dd,cx,364,'CHAQUE LIVRE DÉPASSE UN PEU',GOLD)
        elif key=='s3':
            table(dd,110,296); stack(dd,4,110,296); edgeline(dd,110,150,340)
            T(dd,'BORD',110,134,14,'silk7',10,CREAM,sp=1,align='c')
            if lt>0.4: stamp(dd,cx+62,170,'DANS LE VIDE',RED,11)
            tagc(dd,cx,364,'LE HAUT : ENTIÈREMENT DANS LE VIDE',RED)
        elif key=='s4':
            table(dd,110,296); stack(dd,4,110,296); edgeline(dd,110,150,340)
            qm(dd,cx+56,150,t,CORAL,38)
            tagc(dd,cx,364,'COMBIEN DE LIVRES AU MINIMUM ?',CORAL)
        elif key=='q':
            tile(dd,cx-120,122,240,40,'COMBIEN DE LIVRES ?',CORAL,12)
            if lt>0.08: opt(dd,180,'A','2 LIVRES',CREAM,11)
            if lt>1.16: opt(dd,228,'B','4 LIVRES',GOLD,11)
            if lt>2.33: opt(dd,276,'C','100 LIVRES',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-140,150,280,78,'B : 4 LIVRES',GOLD,20)
            if lt>0.5: stamp(dd,cx,284,'QUATRE LIVRES',CREAM,12)
            tagc(dd,cx,364,'RÉPONSE : B, 4 LIVRES',GOLD)
        elif key=='r1':
            table(dd,110,296); R=stack(dd,4,110,296); edgeline(dd,110,150,340)
            arrow_d(dd,164,150,44,GOLD) if lt>0.3 else None
            T(dd,'HAUT',cx+70,180,14,'silk7',10,GOLD,sp=1,align='c') if False else None
            tagc(dd,cx,364,'ON COMMENCE PAR LE HAUT',GOLD)
        elif key=='r2': partial(dd,1,lt,'1/2'); tagc(dd,cx,364,'LE 1ER : UNE DEMI-LONGUEUR',GOLD)
        elif key=='r3': partial(dd,2,lt,'1/4'); tagc(dd,cx,364,'LES 2 PREMIERS : UN QUART',GOLD)
        elif key=='r4': partial(dd,3,lt,'1/6'); tagc(dd,cx,364,'LES 3 PREMIERS : UN SIXIÈME',GOLD)
        elif key=='r5':
            table(dd,110,296); R=stack(dd,4,110,296); edgeline(dd,110,150,340)
            brk(dd,110,R[4],296-4*22-18,GOLD,'1/8')
            tagc(dd,cx,364,'LES 4 PREMIERS : UN HUITIÈME',GOLD)
        elif key=='r6':
            table(dd,110,296); R=stack(dd,4,110,296); edgeline(dd,110,150,340)
            brk(dd,110,R[1],296-4*22-18,GOLD,'TOTAL')
            y=324
            line(dd,(110,y),(210,y),CYAN,3); line(dd,(110,y-5),(110,y+5),CYAN,3); line(dd,(210,y-5),(210,y+5),CYAN,3)
            T(dd,'1 LIVRE',160,y+8,12,'silk7',9,CYAN,sp=1,align='c')
            if lt>1.0: tile(dd,cx-134,122,268,34,'1/2+1/4+1/6+1/8',CREAM,11)
            if lt>2.9: stamp(dd,236,270,'PLUS QUE 1',GOLD,10)
            tagc(dd,cx,364,'PLUS QU’UN LIVRE ENTIER',GOLD)
        elif key=='r7':
            table(dd,110,296); R=stack(dd,3,110,296); edgeline(dd,110,150,340)
            brk(dd,110,R[1],296-3*22-18,RED,'TROP COURT')
            if lt>0.6: stamp(dd,cx+62,160,'PAS ASSEZ',RED,12)
            tagc(dd,cx,364,'AVEC 3 LIVRES : PAS ASSEZ',RED)
        elif key=='r8':
            n=10; th=16
            table(dd,110,310); R=stack(dd,n,110,310,th=th); edgeline(dd,110,134,350)
            if lt>0.5: stamp(dd,240,238,'SANS LIMITE',GOLD,12)
            tagc(dd,cx,364,'ASSEZ DE LIVRES : AUTANT QU’ON VEUT',GOLD)
        elif key=='r9':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#136'
    def fn(lay,dd):
        T(dd,'COMBIEN DE LIVRES',SW/2,8,44,'anton',30,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'DANS LE VIDE ?',SW/2,52,46,'anton',30,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        table(dd,110,296); stack(dd,4,110,296); edgeline(dd,110,150,340)
        qm(dd,SW/2+56,140,t,CORAL,38)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="LA PILE QUI DÉPASSE"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''
open('render_e135.py','w').write(head(135)+body135+tl(135,'#136','ENREGISTRE CETTE ÉNIGME'))
open('render_e136.py','w').write(head(136)+body136+tl(136,'#137','ENVOIE-LA À QUELQU’UN'))

b=open('build_e134.py').read()
def mkbuild(n,story,ans,order,whs,chime):
    s=b.replace('134',str(n))
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh\(T\[k\]-0\.03\)","for k in %r: whoosh(T[k]-0.03)"%whs,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    s=s.replace("chime(T['r0']);chime(T['r6']);","chime(T['r0']);chime(T['%s']);"%chime)
    assert chime in s and 'render_e%d'%n in s
    return s
st135=[('s1',2.24),('s2',5.24),('s3',6.82),('s4',11.44),('q',14.28)]
an135=[('r0',0.0),('r1',3.8),('r2',7.26),('r3',9.36),('r4',15.02),('r5',16.82),('r6',18.1),('r7',21.94),('r8',23.02),('r9',24.78)]
st136=[('s1',2.98),('s2',7.2),('s3',11.22),('s4',15.32),('q',17.38)]
an136=[('r0',0.0),('r1',3.18),('r2',5.06),('r3',7.32),('r4',9.02),('r5',10.04),('r6',11.08),('r7',15.24),('r8',17.16),('r9',20.36)]
def order(st,an): return ['cover']+[k for k,_ in st]+['dec','cd']+[k for k,_ in an]+['e0','e1','e2','e3']
def wh(st,an): return [k for k,_ in st[1:]]+[k for k,_ in an[1:]]
open('build_e135.py','w').write(mkbuild(135,st135,an135,order(st135,an135),wh(st135,an135),'r8'))
open('build_e136.py','w').write(mkbuild(136,st136,an136,order(st136,an136),wh(st136,an136),'r6'))
for n in (135,136):
    open(f'mux_e{n}.sh','w').write(open('mux_e134.sh').read().replace('134',str(n)))
    open(f'music_e{n}.py','w').write(open('music_e134.py').read().replace('134',str(n)))
print('ok')
