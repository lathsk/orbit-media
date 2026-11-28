import importlib, sys
from PIL import Image, ImageDraw
b=importlib.import_module(sys.argv[1])
order=[k for _,k in b.TL]
names=sys.argv[2].split(',') if sys.argv[2]!='all' else order
cols=int(sys.argv[4]) if len(sys.argv)>4 else 4
W,H=(1080//4,1920//4)
ims=[]
for k in names:
    i=order.index(k); t0=b.TL[i][0]; t1=b.TL[i+1][0] if i+1<len(b.TL) else b.TOTAL
    frac=float(sys.argv[5]) if len(sys.argv)>5 else 0.8
    t=t0+(t1-t0)*frac; im=b.frame(t).convert('RGB').resize((W,H)); ims.append((k,im))
rows=(len(ims)+cols-1)//cols
sh=Image.new('RGB',(cols*W,rows*H),(0,0,0))
for n,(k,im) in enumerate(ims):
    sh.paste(im,((n%cols)*W,(n//cols)*H)); ImageDraw.Draw(sh).text(((n%cols)*W+4,(n//cols)*H+4),k,fill=(255,255,0))
sh.save(sys.argv[3]); print(sh.size,len(ims))
