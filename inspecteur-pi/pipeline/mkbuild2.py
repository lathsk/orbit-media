import re,sys
def mk(n,story,ans,order,whoosh,chimes):
    s=open('build_e116.py').read().replace('e116',f'e{n}').replace('ep116',f'ep{n}')
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t-0\.06,L\)","for k,t in %r: T[k]=at(a,t-0.06,L)"%story,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,max\(t-0\.06,L\),L\)","for k,t in %r: T[k]=at(c_,max(t-0.06,L),L)"%ans,s)
    s=re.sub(r"order=\[.*?\]\n","order=%r\n"%order,s)
    s=re.sub(r"for k in \['s2'.*?\]: whoosh","for k in %r: whoosh"%whoosh,s)
    s=s.replace("chime(T['r0']);chime(T['r5']);","".join("chime(T['%s']);"%c for c in chimes))
    open(f'build_e{n}.py','w').write(s)
import ast
mk(117,[('s1',3.08),('s2',6.64),('s3',10.4),('q',14.94)],[('r0',0.0),('r1',3.0),('r2',5.8),('r3',8.96),('r4',11.72),('r5',13.38),('r6',15.84),('r8',17.7)],
   ['cover','s1','s2','s3','q','dec','cd','r0','r1','r2','r3','r4','r5','r6','r8','e0','e1','e2','e3'],
   ['s2','s3','q','r1','r2','r3','r4','r5','r6','r8'],['r0','r5'])
