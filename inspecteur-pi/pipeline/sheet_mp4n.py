import sys, subprocess, json
from PIL import Image
f=sys.argv[1]; times=[float(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]; cols=int(sys.argv[4])
W,H=270,480; ims=[]
for i,t in enumerate(times):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',f,'-frames:v','1','-vf',f'scale={W}:{H}','/tmp/_f.png'],check=True)
    ims.append(Image.open('/tmp/_f.png').convert('RGB'))
rows=(len(ims)+cols-1)//cols; sh=Image.new('RGB',(cols*W,rows*H))
for i,im in enumerate(ims): sh.paste(im,((i%cols)*W,(i//cols)*H))
sh.save(out)
