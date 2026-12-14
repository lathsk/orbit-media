import sys,json,importlib
from PIL import Image
n=sys.argv[1]; out=sys.argv[2]
B_=importlib.import_module(f'build_e{n}')
# une image au milieu de chaque scène (+ début de couverture)
tl=B_.TL; ims=[]; keys=[]
for i,(t0,k) in enumerate(tl):
    t1=tl[i+1][0] if i+1<len(tl) else B_.TOTAL
    t=t0+(t1-t0)*0.88
    ims.append(B_.frame_raw(t).convert('RGB').resize((360,640))); keys.append(k)
cols=5; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*366,rows*646),(255,0,255))
for i,im in enumerate(ims): S.paste(im,((i%cols)*366,(i//cols)*646))
S.save(out); print(keys)
