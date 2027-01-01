import sys,importlib
from PIL import Image,ImageDraw
n=sys.argv[1]; only=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else None
B=importlib.import_module('build_e'+n)
TL=B.TL; tot=B.TOTAL
ims=[]
for i,(t0,k) in enumerate(TL):
    if only and k not in only: continue
    t1=TL[i+1][0] if i+1<len(TL) else tot
    for f in (0.15,0.6,0.97):
        t=t0+(t1-t0)*f
        if k=='cover': t=1.0
        im=B.frame_raw(t).convert('RGB').resize((270,480))
        d=ImageDraw.Draw(im); d.text((4,4),f'{k} {t:.1f}',fill=(255,255,0))
        ims.append(im)
cols=6; rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(cols*274,rows*484),(30,30,30))
for i,im in enumerate(ims): sheet.paste(im,((i%cols)*274,(i//cols)*484))
out=sys.argv[3] if len(sys.argv)>3 else f'sheet{n}.png'
sheet.save(out); print(out,len(ims),round(tot,1))
