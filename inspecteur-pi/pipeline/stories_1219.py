exec(open('stories_1216.py').read().split('def hexa')[0].replace('2026-12-16','2026-12-19'))
def wordrow(dd,y,word,hl,col=CYAN):
    n=len(word); w=22; x0=SW/2-n*w/2
    for i,ch in enumerate(word):
        c=GOLD if ch==hl else CREAM
        box(dd,x0+i*w,y,w-3,30,fill=CARD,border=(GOLD if ch==hl else DIM),bw=2)
        T(dd,ch,x0+i*w+(w-3)/2,y+7,18,'press',13,c,align='c')
def q1(lay,dd):
    for i,wd in enumerate(('MINUTE','MOMENT','HEURE')):
        wordrow(dd,128+i*62,wd,'#')
    T(dd,'?',SW/2,312,48,'press',36,CORAL,align='c',shadow=(3,3,BLACK))
def a1(lay,dd):
    for i,(wd,k) in enumerate((('MINUTE','1 FOIS'),('MOMENT','2 FOIS'),('HEURE','0 FOIS'))):
        wordrow(dd,118+i*52,wd,'M'); lbl(dd,258,127+i*52,k,GOLD if i<2 else DIM,9)
    nb(dd,SW/2,284,'M',GOLD,w=52,h=44,size=26)
def q2(lay,dd):
    nb(dd,SW/2,124,'? x ? = 56',GOLD,w=280,h=60,size=20)
    lbl(dd,SW/2,214,'DEUX NOMBRES QUI SE SUIVENT',CREAM,10)
    T(dd,'?',SW/2,250,48,'press',36,CORAL,align='c',shadow=(3,3,BLACK))
def a2(lay,dd):
    nb(dd,SW/2-62,124,'7',GOLD,w=72,h=72,size=40); nb(dd,SW/2+62,124,'8',CYAN,w=72,h=72,size=40)
    T(dd,'x',SW/2,142,30,'press',24,CREAM,align='c')
    nb(dd,SW/2,236,'7 x 8 = 56',GOLD,w=250,h=56,size=22)
mk(q1,[('Une lettre : ',CREAM),('1 fois dans minute,',GOLD),(' 2 fois dans moment, ',CREAM),('0 dans heure\u00a0?',GOLD)],'LE DÉFI',D+'q1.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a1,[('Réponse : la lettre ',CREAM),('M\u00a0!',GOLD)],'LA RÉPONSE',D+'a1.png',foot='COMPTE LES M')
mk(q2,[('Quel nombre fois le ',CREAM),('suivant',GOLD),(' fait ',CREAM),('56\u00a0?',GOLD)],'LE DÉFI',D+'q2.png',foot='RÉPONDS-MOI EN MESSAGE')
mk(a2,[('Réponse : ',CREAM),('7\u00a0!',GOLD),(' (7 x 8)',CREAM)],'LA RÉPONSE',D+'a2.png',foot='7 ET 8 SE SUIVENT')
