import sys,importlib
from PIL import Image,ImageDraw
n=sys.argv[1]; frac=float(sys.argv[2]); out=sys.argv[3]
b=importlib.import_module('build_e'+n)
TL=b.TL; ims=[]
for i,(t0,k) in enumerate(TL):
    t1=TL[i+1][0] if i+1<len(TL) else b.TOTAL
    t=t0+(t1-t0)*frac
    ims.append((k,b.frame_raw(t).convert('RGB').resize((360,640)).crop((0,60,360,540))))
cols=6; rows=(len(ims)+cols-1)//cols
sh=Image.new('RGB',(cols*364,rows*500),(80,0,80))
for i,(k,im) in enumerate(ims):
    x,y=(i%cols)*364,(i//cols)*500
    sh.paste(im,(x,y)); ImageDraw.Draw(sh).text((x+4,y+484),k,fill=(255,255,255))
sh.save(out)
