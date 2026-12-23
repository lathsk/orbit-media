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
HEADS_={'s1':[('Multiplie, ',CREAM),('ajoute 1',GOLD)],
 's2':[('Un carré ',CREAM),('parfait',GOLD)],
 's3':[('Encore un ',CREAM),('carré',CYAN)],
 'q':[('Le carré de ',CREAM),('quel nombre',GOLD),(NB+'?',CREAM)],
 'r0':[('71',GOLD),(NB+'!',CREAM)],
 'r1':[('Les deux ',CREAM),('bouts',CORAL)],
 'r2':[('Les deux du ',CREAM),('milieu',CYAN)],
 'r3':[('71 ',GOLD),('pile au milieu',CREAM)],
 'r4':[('Le carré ',CREAM),('moins 1',CORAL)],
 'r5':[('Plus 1 : ',CREAM),('le carré',GOLD)],
 'r6':[('Ça marche ',CREAM),('toujours',GOLD),(NB+'!',CREAM)],
 'r8':[('Envoie-la',GOLD),(NB+'!',CREAM)]}
STORY=('s1','s2','s3','q')
def scene_fn(key,t,lt,dur):
    def fn(lay,dd):
        cx=SW/2
        if key=='s1':
            row(dd,cx,140,[1,2,3,4],[GOLD,CYAN,CORAL,GRN],show=[lt>0.0,lt>0.4,lt>0.85,lt>1.3])
            if lt>2.6: atile(dd,cx,236,'+ 1',CREAM,30,56)
            tagc(dd,cx,364,'MULTIPLIE, PUIS AJOUTE 1',GOLD)
        elif key=='s2':
            atile(dd,cx,128,'1×2×3×4 + 1',CREAM,18,40)
            if lt>0.2: atile(dd,cx,182,'= 25',GOLD,28,52)
            if lt>1.0: grid(dd,cx,250,5,17,CYAN)
            if lt>1.0: T(dd,'5 × 5',cx+62+30,284,16,'press',13,CYAN,align='c')
            tagc(dd,cx,364,'25 = 5², UN CARRÉ PARFAIT',CYAN)
        elif key=='s3':
            row(dd,cx,128,[2,3,4,5],[GOLD,CYAN,CORAL,GRN],w=44,h=44,fs=20,gap=24,show=[lt>0.0,lt>0.44,lt>0.85,lt>1.2])
            if lt>1.8: atile(dd,cx,190,'= 121',GOLD,28,50)
            if lt>2.8: atile(dd,cx,250,'= 11²',CYAN,28,50)
            if lt>4.0: check(dd,cx,328,12,5,GRN)
            tagc(dd,cx,364,'ÇA MARCHE À CHAQUE FOIS',GOLD)
        elif key=='q':
            row(dd,cx,150,[7,8,9,10],[GOLD,CYAN,CORAL,GRN],w=54,h=46,fs=20,gap=20)
            if lt>0.0: atile(dd,cx,214,'+ 1',CREAM,26,48)
            if lt>0.5: atile(dd,cx,276,'= ?²',GOLD,32,54)
            tagc(dd,cx,364,'LE CARRÉ DE QUEL NOMBRE ?',GOLD)
        elif key=='r0':
            atile(dd,cx,130,'71',GOLD,48,84)
            if lt>0.8: stamp(dd,cx,254,'71² = 5041',CYAN,11)
            tagc(dd,cx,364,'RÉPONSE : 71',GOLD)
        elif key in ('r1','r2'):
            hl=[CORAL,GOLD,GOLD,CORAL] if key=='r1' else [DIM,CYAN,CYAN,DIM]
            if key=='r1':
                cols=[CORAL if lt>0.9 else CREAM,CREAM,CREAM,CORAL if lt>0.9 else CREAM]
            else:
                cols=[CORAL,CREAM if lt<0.6 else CYAN,CREAM if lt<0.6 else CYAN,CORAL]
            row(dd,cx,128,[7,8,9,10],cols,w=54,h=46,fs=20,gap=20)
            if key=='r1':
                if lt>1.4: atile(dd,cx,206,'7×10 = 70',CORAL,22,50)
            else:
                atile(dd,cx,206,'7×10 = 70',CORAL,22,50)
                if lt>1.3: atile(dd,cx,268,'8×9 = 72',CYAN,22,50)
            tagc(dd,cx,364,'LES BOUTS : 70' if key=='r1' else 'LE MILIEU : 72',CORAL if key=='r1' else CYAN)
        elif key=='r3':
            tile(dd,28,170,70,60,'70',CORAL,28); 
            if lt>0.3: tile(dd,118,150,80,100,'71',GOLD,40)
            tile(dd,218,170,70,60,'72',CYAN,28)
            if lt>0.9 and blink(t): arrow_d(dd,cx,262,24,GOLD)
            tagc(dd,cx,364,'71 EST PILE ENTRE 70 ET 72',GOLD)
        elif key=='r4':
            atile(dd,cx,130,'70 × 72',CORAL,24,48)
            if lt>0.7: T(dd,'(71-1) × (71+1)',cx,200,18,'press',13,CREAM,align='c')
            if lt>1.7: atile(dd,cx,232,'= 71² - 1',GOLD,24,60)
            tagc(dd,cx,364,'70 × 72 = 71² - 1',GOLD)
        elif key=='r5':
            atile(dd,cx,128,'70 × 72 + 1',CREAM,20,46)
            if lt>1.0: atile(dd,cx,192,'= 71²',GOLD,30,56)
            if lt>2.3: atile(dd,cx,262,'= 5041',CYAN,30,56)
            tagc(dd,cx,364,'5041 = 71 × 71',CYAN)
        elif key=='r6':
            atile(dd,cx,140,'TOUJOURS',GOLD,26,70)
            if lt>0.4: check(dd,cx,262,16,6,GRN)
            tagc(dd,cx,364,'POUR TOUS LES NOMBRES',GOLD)
        elif key=='r8':
            sendicon(dd,cx)
            insp(dd,cx,346,t,4.8)
            if blink(t): arrow_r(dd,cx+60,162,48,GOLD)
            tagc(dd,cx,364,'À QUELQU’UN QUI VA SE TROMPER',GOLD)
    return fn
def cover(t):
    B.NUM='#118'
    def fn(lay,dd):
        T(dd,'QUATRE NOMBRES',SW/2,8,44,'anton',36,CREAM,sp=1,align='c',shadow=(3,3,BLACK)); T(dd,'RÉSULTAT PARFAIT',SW/2,52,46,'anton',33,GOLD,sp=1,align='c',shadow=(3,3,BLACK))
        row(dd,SW/2,150,[1,2,3,4],[GOLD,CYAN,CORAL,GRN],w=52,h=52,fs=24,gap=20)
        atile(dd,SW/2,222,'+ 1',CREAM,24,44)
        atile(dd,SW/2,280,'= 5²',GOLD,32,54)
        B.band(lay,SH-52,48); d2_=ImageDraw.Draw(lay); txt="TOUJOURS UN CARRÉ PARFAIT ?"; f_=F('silk7',11); T(d2_,txt,SW/2-tw(txt,f_,1)/2,SH-34,14,'silk7',11,CREAM,sp=1)
    return B.frame_with(B.make_scene(fn,t),'ÉNIGME DU JOUR')
