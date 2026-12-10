import sys,importlib,os
from PIL import Image,ImageDraw
n=sys.argv[1]; out=sys.argv[2]
R=importlib.import_module('render_e'+n)
b=importlib.import_module('build_e'+n)
TL=b.TL; items=[]
for i,(t0,k) in enumerate(TL):
    t1=TL[i+1][0] if i+1<len(TL) else b.TOTAL
    t=t0+(t1-t0)*float(sys.argv[3]) if k!='cover' else 0.0
    items.append((k,t,b.frame(t)))
cols=6; W,H=360,640
rows=(len(items)+cols-1)//cols
sh=Image.new('RGB',(cols*W,rows*H),(0,0,0))
for j,(k,t,im) in enumerate(items):
    im=im.convert('RGB').resize((W,H)); d=ImageDraw.Draw(im); d.text((6,H-14),f'{k} {t:.1f}s',fill=(255,255,0))
    sh.paste(im,((j%cols)*W,(j//cols)*H))
for p in range((rows+1)//2):
    sh.crop((0,p*2*H,cols*W,min(rows,p*2+2)*H)).save(f'{out}/sh{n}_{p}.png')
print((rows+1)//2,len(items))
