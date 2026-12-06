import sys,wave,numpy as np,re,ast
from faster_whisper import WhisperModel
n=sys.argv[1]
w=wave.open(f'voice_e{n}.wav');x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
x=np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype(np.float32)
m=WhisperModel('small',device='cpu',compute_type='int8')
segs,_=m.transcribe(x,language='fr',word_timestamps=True,beam_size=5)
ws=[(wd.word.strip(),round(wd.start,2)) for s in segs for wd in s.words]
log=open(f'build{n}.log').read(); d=ast.literal_eval(re.search(r"(\{'cover'.*\})",log).group(1))
print(' '.join(f'{a}@{b}' for a,b in ws))
print(sorted(d.items(),key=lambda kv:kv[1]))
