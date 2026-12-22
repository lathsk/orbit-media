# génère render/build/mux/music des épisodes 115 (carré qui tourne, aire commune) et 116 (six invités, théorème de Ramsey), base 114
import re
src=open('render_e114.py').read()
tail=src[src.index('def _glue'):]
hd=src[:src.index('\nimport math\nGRN')]
def head(n): return hd.replace("B.NUM='#114'","B.NUM='#%d'"%n)

COMMON=r'''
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
'''

body115=COMMON+r'''
SQS=88; CY0_=210
DCY=rgb('#1E5870'); DCO=rgb('#7A3326')
def sqA(cx,cy,s): return [(cx-s/2,cy-s/2),(cx+s/2,cy-s/2),(cx+s/2,cy+s/2),(cx-s/2,cy+s/2)]
def sqB(ox,oy,s,a):
    a=math.radians(a); u=(math.cos(a),math.sin(a)); v=(-math.sin(a),math.cos(a))
    return [(ox,oy),(ox+s*u[0],oy+s*u[1]),(ox+s*(u[0]+v[0]),oy+s*(u[1]+v[1])),(ox+s*v[0],oy+s*v[1])]
def edges(dd,P,col,w=3):
    for i in range(len(P)): line(dd,P[i],P[(i+1)%len(P)],col,w)
def wedge(o,a0,a1,L=400):
    a0=math.radians(a0); a1=math.radians(a1)
    return [o,(o[0]+L*math.cos(a0),o[1]+L*math.sin(a0)),(o[0]+L*math.cos(a1),o[1]+L*math.sin(a1))]
def two(dd,cx,cy,s,a,showB=True,ovcol=GOLD,bfill=True):
    A=sqA(cx,cy,s); fillp(dd,A,DCY)
    if showB:
        Bp=sqB(cx,cy,s,a)
        if bfill: fillp(dd,Bp,DCO)
        fillp(dd,clip(A,Bp),ovcol)
        edges(dd,Bp,CORAL,3)
    edges(dd,A,CYAN,3)
    disc(dd,cx,cy,4,CREAM,DARK,2)
def osc(t,k=1.5): return 45+38*math.sin(t*k)
def arc(dd,cx,cy,r,a0,a1,col,w=3):
    n=14; pts=[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    for i in range(n): line(dd,pts[i],pts[i+1],col,w)
    e=pts[-1]; p=pts[-2]; ang=math.atan2(e[1]-p[1],e[0]-p[0]); L=9
    poly(dd,[e,(e[0]-L*math.cos(ang-0.5),e[1]-L*math.sin(ang-0.5)),(e[0]-L*math.cos(ang+0.5),e[1]-L*math.sin(ang+0.5))],col)
HEADS_={'s1':[('Deux carrés ',CREAM),('identiques',GOLD)],
 's2':[('Le carré ',CREAM),('cyan',CYAN),(' est fixe',CREAM)],
 's3':[('Un coin ',CREAM),('au centre',CORAL)],
 's4':[('Il ',CREAM),('tourne',GOLD),(' autour',CREAM)],
 'q':[('L’aire commune ',CREAM),('change',GOLD),(NB+'?',CREAM)],
 'r0':[('Elle ne ',CREAM),('bouge jamais',GOLD),(NB+'!',CREAM)],
 'r1':[('Toujours ',CREAM),('un quart',GOLD)],
 'r2':[('Quatre parts ',CREAM),('identiques',CYAN)],
 'r3':[('Un ',CREAM),('angle droit',CORAL)],
 'r4':[('Ce qu’il ',CREAM),('perd',CORAL),(', il le ',CREAM),('gagne',GRN)],
 'r8':[('Enregistre-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','s4','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2; cy=CY0_
        if key=='s1':
            two(dd,cx,cy,SQS,20)
            tagc(dd,cx,364,'DEUX CARRÉS IDENTIQUES',GOLD)
        elif key=='s2':
            A=sqA(cx,cy,SQS); fillp(dd,A,DCY); edges(dd,A,CYAN,5)
            disc(dd,cx,cy,4,CREAM,DARK,2)
            if lt>0.4: lbl(dd,cx,cy+SQS/2+26,'IL NE BOUGE PAS',CYAN,10)
            tagc(dd,cx,364,'LE CARRÉ CYAN RESTE FIXE',CYAN)
        elif key=='s3':
            two(dd,cx,cy,SQS,30)
            r=7+3*math.sin(t*8); disc(dd,cx,cy,r,GOLD,DARK,2)
            if lt>0.4: lbl(dd,cx,128,'CENTRE DU CYAN = COIN DU CORAIL',CORAL,8)
            tagc(dd,cx,364,'UN COIN AU CENTRE',CORAL)
        elif key=='s4':
            two(dd,cx,cy,SQS,osc(lt,1.7))
            arc(dd,cx,cy,SQS*1.18,8,78,GOLD,3)
            tagc(dd,cx,364,'IL TOURNE AUTOUR DU CENTRE',GOLD)
        elif key=='q':
            two(dd,cx,150,56,osc(lt,1.7))
            if lt>0.1: opt(dd,232,'A','VARIE BEAUCOUP',CORAL,11)
            if lt>1.7: opt(dd,280,'B','NE BOUGE JAMAIS',CYAN,11)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'B',CYAN,48)
            if lt>1.0: stamp(dd,cx,254,'ELLE NE BOUGE JAMAIS',CYAN,10)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key=='r1':
            two(dd,cx,cy,SQS,osc(lt,1.6))
            if lt>1.3: tile(dd,12,134,84,46,'1/4',GOLD,22)
            if lt>1.3: lbl(dd,cx,128,'AIRE COMMUNE',GOLD,9)
            tagc(dd,cx,364,'TOUJOURS UN QUART DU CARRÉ',GOLD)
        elif key=='r2':
            A=sqA(cx,cy,SQS+8); O=(cx,cy); th=20
            cols=[GOLD,CYAN,CORAL,GRN]
            for k in range(4):
                if lt>0.3+k*0.45:
                    fillp(dd,clip(A,wedge(O,th+90*k,th+90*(k+1))),cols[k])
            edges(dd,A,DARK,3)
            for k in range(4):
                if lt>0.3+k*0.45: edges(dd,clip(A,wedge(O,th+90*k,th+90*(k+1))),DARK,2)
            disc(dd,cx,cy,4,CREAM,DARK,2)
            if lt>3.6: arc(dd,cx,cy,SQS*0.95,200,285,CREAM,3)
            tagc(dd,cx,364,'QUATRE PARTS IDENTIQUES',CYAN)
        elif key=='r3':
            a=osc(lt,1.4) if lt>2.0 else 30
            two(dd,cx,cy,SQS,a)
            ar=math.radians(a); u=(math.cos(ar),math.sin(ar)); v=(-math.sin(ar),math.cos(ar)); m=14
            if lt>1.5:
                p1=(cx+m*u[0],cy+m*u[1]); p2=(cx+m*(u[0]+v[0]),cy+m*(u[1]+v[1])); p3=(cx+m*v[0],cy+m*v[1])
                line(dd,p1,p2,CREAM,2); line(dd,p2,p3,CREAM,2)
                lbl(dd,cx,128,'ANGLE DE 90°',CREAM,10)
            tagc(dd,cx,364,'UN ANGLE DROIT = UNE PART',CORAL)
        elif key=='r4':
            a=30; d=24; O=(cx,cy); A=sqA(cx,cy,124)
            fillp(dd,A,DCY)
            fillp(dd,clip(A,wedge(O,a+d,a+90)),GOLD)
            lost=clip(A,wedge(O,a,a+d)); gain=clip(A,wedge(O,a+90,a+90+d))
            if lt>0.3: fillp(dd,lost,CORAL)
            if lt>1.3: fillp(dd,gain,GRN)
            edges(dd,A,CYAN,3)
            for p,txt,c,th in ((lost,'-',CORAL,0.3),(gain,'+',GRN,1.3)):
                if lt>th and p:
                    mx=sum(q[0] for q in p)/len(p); my=sum(q[1] for q in p)/len(p)
                    T(dd,txt,mx,cy+62+8,26,'press',20,c,align='c',shadow=(3,3,BLACK))
            disc(dd,cx,cy,4,CREAM,DARK,2)
            if lt>1.9: stamp(dd,cx,324,'PERDU = GAGNÉ',GOLD,10)
            tagc(dd,cx,364,'CE QU’IL PERD, IL LE GAGNE',GOLD)
        elif key=='r8':
            savicon(dd,cx)
            insp(dd,cx,344,t,4.0)
            if blink(t): arrow_r(dd,cx-104,166,48,CORAL)
            tagc(dd,cx,364,'POUR LA REFAIRE PLUS TARD',GOLD)
    return fn
def cover(t):
    B.NUM='#115'
    def fn(lay,dd):
        T(dd,'CE CARRÉ TOURNE :',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'L’AIRE CHANGE ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        two(dd,SW/2,185,92,osc(t,1.2))
        arc(dd,SW/2,185,92*1.2,8,78,GOLD,3)
        qm(dd,SW/2+112,150,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="L’AIRE COMMUNE VARIE-T-ELLE ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

body116=COMMON+r'''
DCY=rgb('#1E5870'); DCO=rgb('#7A3326')
PC=[GOLD,CYAN,CORAL,GRN,CREAM,rgb('#B38CFF')]
def hexp(cx,cy,r,n=6,off=-90): return [(cx+r*math.cos(math.radians(off+360*i/n)),cy+r*math.sin(math.radians(off+360*i/n))) for i in range(n)]
def node(dd,p,col,r=9): disc(dd,p[0],p[1],r,col,DARK,2)
def ed(dd,a,b,kind,w=3):
    if kind=='f': line(dd,a,b,CORAL,w)
    else: dline(dd,a,b,CYAN,2)
_rg=random.Random(11)
COL={(i,j):_rg.choice('fsfs') for i in range(6) for j in range(i+1,6)}
def mesh(dd,P,w=2,skip=()):
    for (i,j),k in COL.items():
        if (i,j) not in skip: ed(dd,P[i],P[j],k,w)
def tri(dd,P,idx,kind,fill):
    fillp(dd,[P[i] for i in idx],fill)
    for a,b in ((0,1),(1,2),(2,0)): ed(dd,P[idx[a]],P[idx[b]],kind,4 if kind=='f' else 3)
LEA=(160,222)
def lea_layout(R=78):
    return LEA,hexp(160,222,R,5,-90)
FR=(0,1,3); ST=(2,4)
HEADS_={'s1':[('Amis ',CORAL),('ou inconnus',CYAN)],
 's2':[('Trois qui se ',CREAM),('connaissent',CORAL)],
 's3':[('Ou trois ',CREAM),('inconnus',CYAN)],
 'q':[('Un trio ',CREAM),('à coup sûr',GOLD),(NB+'?',CREAM)],
 'r0':[('À coup sûr',GOLD),(NB+'!',CREAM)],
 'r1':[('Prends ',CREAM),('Léa',GOLD)],
 'r2':[('Trois du ',CREAM),('même côté',CYAN)],
 'r3':[('Deux amis',CORAL),(', un ',CREAM),('trio',GOLD)],
 'r4':[('Sinon\u00a0: ',CREAM),('trois inconnus',CYAN)],
 'r5':[('Le trio ',CREAM),('existe',GOLD),(NB+'!',CREAM)],
 'r6':[('À cinq',CORAL),(', ça échoue',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key in ('s1','s2','s3'):
            P=hexp(cx,214,66)
            if key=='s1':
                if lt>0.8: ed(dd,P[0],P[1],'f',4)
                if lt>1.5: ed(dd,P[3],P[4],'s')
                for i,p in enumerate(P): node(dd,p,PC[i])
                if lt>0.8:
                    line(dd,(24,312),(64,312),CORAL,4); T(dd,'SE CONNAISSENT',190,306,14,'press',9,CORAL,align='c')
                if lt>1.5:
                    dline(dd,(24,334),(64,334),CYAN,3); T(dd,'NE SE CONNAISSENT PAS',190,328,14,'press',9,CYAN,align='c')
                tagc(dd,cx,364,'CHAQUE PAIRE : AMIS OU INCONNUS',GOLD)
            elif key=='s2':
                if lt>1.8: tri(dd,P,(0,2,4),'f',DCO)
                for i,p in enumerate(P): node(dd,p,PC[i])
                if lt>1.8: lbl(dd,cx,128,'TOUS AMIS ENTRE EUX',CORAL,9)
                tagc(dd,cx,364,'TROIS QUI SE CONNAISSENT',CORAL)
            else:
                if lt>1.6: tri(dd,P,(1,3,5),'s',rgb('#1E5870'))
                for i,p in enumerate(P): node(dd,p,PC[i])
                if lt>1.6: lbl(dd,cx,128,'TOUS INCONNUS ENTRE EUX',CYAN,9)
                tagc(dd,cx,364,'OU TROIS INCONNUS ENTRE EUX',CYAN)
        elif key=='q':
            P=hexp(cx,160,40)
            mesh(dd,P,2)
            for i,p in enumerate(P): node(dd,p,PC[i],6)
            if lt>0.1: opt(dd,222,'A','PAS FORCÉMENT',CORAL,11)
            if lt>1.3: opt(dd,272,'B','À COUP SÛR',CYAN,12)
            tagc(dd,cx,364,'ÉCRIS TA RÉPONSE',GOLD)
        elif key=='r0':
            tile(dd,cx-40,130,80,80,'B',CYAN,48)
            if lt>0.8: stamp(dd,cx,254,'TOUJOURS UN TRIO',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE B',CYAN)
        elif key in ('r1','r2','r3','r4'):
            L,P=lea_layout()
            th={'r1':(1.0,2.0,2.95),'r2':(0.0,0.0,0.0),'r3':(0,0,0),'r4':(0,0,0)}[key]
            nshow=5 if (key!='r1' or lt>th[0]) else 0
            fr_on = key!='r1' or lt>th[1]
            st_on = key!='r1' or lt>th[2]
            fade = key in ('r3','r4')
            if nshow:
                for i in FR:
                    if fr_on: ed(dd,L,P[i],'f',2 if fade else 3)
                for i in ST:
                    if st_on: ed(dd,L,P[i],'s')
            if key=='r2' and lt>0.7:
                for i in FR: disc(dd,P[i][0],P[i][1],15,GOLD) if blink(t) else None
            if key=='r3':
                if lt>0.9: ed(dd,P[0],P[1],'f',5)
                if lt>1.7: fillp(dd,[L,P[0],P[1]],DCO); ed(dd,L,P[0],'f',5); ed(dd,L,P[1],'f',5); ed(dd,P[0],P[1],'f',5)
            if key=='r4' and lt>0.5:
                fillp(dd,[P[0],P[1],P[3]],rgb('#1E5870'))
                for a,b in ((0,1),(1,3),(3,0)): ed(dd,P[a],P[b],'s')
            if nshow:
                for i in range(5):
                    c=PC[i+1]
                    node(dd,P[i],c)
            node(dd,L,GOLD,17); T(dd,'LÉA',L[0],L[1]-6,12,'press',9,DARK,align='c')
            if key=='r1': tg,tc_='5 AUTRES : AMIS OU INCONNUS',CREAM
            elif key=='r2': tg,tc_='AU MOINS TROIS DU MÊME CÔTÉ',GOLD
            elif key=='r3': tg,tc_='DEUX AMIS : TRIO AVEC LÉA',CORAL
            else: tg,tc_='SINON : TROIS INCONNUS',CYAN
            tagc(dd,cx,364,tg,tc_)
        elif key=='r5':
            tile(dd,cx-90,140,180,56,'TRIO !',GOLD,26)
            P1=hexp(80,262,34,3); P2=hexp(240,262,34,3)
            tri(dd,P1,(0,1,2),'f',DCO); tri(dd,P2,(0,1,2),'s',rgb('#1E5870'))
            for p in P1+P2: node(dd,p,CREAM,6)
            T(dd,'OU',cx,252,14,'press',12,CREAM,align='c')
            if lt>1.0: check(dd,cx,318,12,5,GRN)
            tagc(dd,cx,364,'DANS LES DEUX CAS, UN TRIO',GOLD)
        elif key=='r6':
            P=hexp(cx,222,72,5)
            for i in range(5): ed(dd,P[i],P[(i+1)%5],'f',3)
            for i in range(5): ed(dd,P[i],P[(i+2)%5],'s')
            for i,p in enumerate(P): node(dd,p,PC[i])
            if lt>1.3: stamp(dd,cx,326,'AUCUN TRIO',CORAL,12)
            tagc(dd,cx,364,'AVEC CINQ INVITÉS : PAS FORCÉMENT',CORAL)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#116'
    def fn(lay,dd):
        T(dd,'SIX INVITÉS',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'UN TRIO FORCÉMENT ?',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        P=hexp(SW/2,190,70)
        mesh(dd,P,2)
        for i,p in enumerate(P): node(dd,p,PC[i])
        qm(dd,SW/2,266,t,CORAL,26)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="ILS SE CONNAISSENT, OU PAS ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
'''

def mk(n,body,pill,nxt,hist,ans,sfx):
    t=re.sub(r"end=make_end2\(.*\)","end=make_end2('#%d',%r)"%(nxt,pill),tail)
    open(f'render_e{n}.py','w').write(head(n)+body+t)
    b=open('build_e114.py').read().replace('e114',f'e{n}').replace('ep114',f'ep{n}')
    old_h="[('s1', 3.48), ('s2', 4.6), ('s3', 6.64), ('s4', 10.3), ('q', 12.66)]"; old_a="[('r0', 0.0), ('r1', 2.42), ('r2', 5.16), ('r3', 7.32), ('r4', 8.94), ('r5', 11.76), ('r6', 16.86), ('r8', 19.34)]"
    assert old_h in b and old_a in b
    b=b.replace(old_h,repr(hist)).replace(old_a,repr(ans))
    order=['cover']+[k for k,_ in hist]+['dec','cd']+[k for k,_ in ans]+['e0','e1','e2','e3']
    b=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,b)
    keys=[k for k,_ in hist]+[k for k,_ in ans]
    b=re.sub(r"for k in \[.*?\]: whoosh\(T\[k\]-0.03\)\n.*?\n","for k in %r: whoosh(T[k]-0.03)\n%s\n"%([k for k in keys if k not in ('s1','r0')],sfx),b,flags=re.S,count=1)
    open(f'build_e{n}.py','w').write(b)
    open(f'mux_e{n}.sh','w').write(open('mux_e114.sh').read().replace('e114',f'e{n}'))
    open(f'music_e{n}.py','w').write(open('music_e114.py').read().replace('e114',f'e{n}').replace('DUR=62.0','DUR=68.0'))
mk(115,body115,'ENREGISTRE CETTE ÉNIGME',116,[('s1',3.18),('s2',5.0),('s3',6.8),('s4',9.56),('q',10.92)],
   [('r0',0.0),('r1',3.12),('r2',5.92),('r3',11.56),('r4',17.32),('r8',20.08)],"chime(T['r0']);chime(T['r3']);thump(T['r0']+0.25);")
mk(116,body116,'ENVOIE-LA À QUELQU’UN',117,[('s1',3.4),('s2',6.34),('s3',9.06),('q',11.8)],
   [('r0',0.0),('r1',2.38),('r2',7.08),('r3',10.88),('r4',13.74),('r5',16.46),('r6',18.68),('r8',21.42)],"chime(T['r0']);chime(T['r5']);thump(T['r0']+0.25);")
