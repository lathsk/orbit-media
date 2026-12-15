import sys, importlib
from PIL import Image
mod=importlib.import_module(sys.argv[1]); keys=sys.argv[2].split(','); out=sys.argv[3]
tiles=[]
for k in keys:
    t=3.5
    if k=='cover': im=mod.cover(1.0)
    elif k in mod.STORY: im=mod.story(k,t,(t-1.5,t+3),None)
    elif k=='dec': im=mod.decide(5,t)
    elif k.startswith('r'): im=mod.answer(k,t,(t-1.5,t+3),None)
    elif k.startswith('e'): im=mod.end(int(k[1]),t)
    elif k=='cd': im=mod.decide(3,t,ft=0.5)
    tiles.append(im.convert('RGB').resize((324,576)))
cols=min(len(tiles),6); rows=(len(tiles)+cols-1)//cols
sh=Image.new('RGB',(cols*324,rows*576))
for i,im in enumerate(tiles): sh.paste(im,((i%cols)*324,(i//cols)*576))
sh.save(out)
