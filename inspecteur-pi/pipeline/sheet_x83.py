import sys,importlib
from PIL import Image
n=sys.argv[1]; R=importlib.import_module('render_e'+n)
keys=sys.argv[2].split(','); out=sys.argv[3]
fr=[]
for k in keys:
    if k=='cover': fr.append(R.cover(1.0)); continue
    if k in ('dec','cd'): fr.append(R.decide(5,1.0)); continue
    if k[0]=='e': fr.append(R.end(int(k[1]),1.0)); continue
    ts=[0.3,2.0,3.4] if k[0]=='r' or k in R.STORY else [1.0]
    for tt in ts[:3]:
        f=R.story(k,tt,(0,4.0)) if k in R.STORY else R.answer(k,tt,(0,4.0))
        fr.append(f)
W,H=fr[0].size; sc=0.3; w,h=int(W*sc),int(H*sc); c=8
rows=(len(fr)+c-1)//c
sh=Image.new('RGB',(c*w,rows*h))
for i,f in enumerate(fr): sh.paste(f.convert('RGB').resize((w,h)),((i%c)*w,(i//c)*h))
sh.save(out); print(len(fr),W,H)
