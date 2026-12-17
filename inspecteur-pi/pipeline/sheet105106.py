import sys,importlib
from PIL import Image
n=sys.argv[1]; out=sys.argv[2]; fr=float(sys.argv[3])
B_=importlib.import_module(f'build_e{n}')
tl=B_.TL; ims=[]; keys=[]
for i,(t0,k) in enumerate(tl):
    t1=tl[i+1][0] if i+1<len(tl) else B_.TOTAL
    ims.append(B_.frame_raw(t0+(t1-t0)*fr).convert('RGB').resize((360,640))); keys.append(k)
ims.append(B_.R.cover(1.0).convert('RGB').resize((360,640)))
cols=6; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*366,rows*646),(255,0,255))
for i,im in enumerate(ims): S.paste(im,((i%cols)*366,(i//cols)*646))
S.save(out); print(keys)
