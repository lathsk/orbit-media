import re
src=open('build_e72.py').read().replace('ep72','epXX').replace('e72','eXX')
def gen(n,Lh,gh,Lr,gr,gfin,st,an,chimes):
    s=src.replace('epXX',f'ep{n}').replace('eXX',f'e{n}')
    s=re.sub(r"L=[\d.]+; a=add\(load\('01_histoire',L\),[\d.]+\)",f"L={Lh}; a=add(load('01_histoire',L),{gh})",s)
    s=re.sub(r"L=[\d.]+; c_=add\(load\('03_reponse',L\),[\d.]+\)",f"L={Lr}; c_=add(load('03_reponse',L),{gr})",s)
    s=re.sub(r"L=0\.0; e=add\(load\('04_fin',L\),[\d.]+\)",f"L=0.0; e=add(load('04_fin',L),{gfin})",s)
    s=re.sub(r"for k,t in \[\('s1'.*?\]: T\[k\]=at\(a,t,L\)",lambda m:"for k,t in %r: T[k]=at(a,t,L)"%st,s)
    s=re.sub(r"for k,t in \[\('r0'.*?\]: T\[k\]=at\(c_,t,L\)",lambda m:"for k,t in %r: T[k]=at(c_,t,L)"%an,s)
    order=['cover']+[k for k,_ in st]+['dec','cd']+[k for k,_ in an]+['e0','e1','e2','e3']
    s=re.sub(r"order=\[.*?\]\n",lambda m:"order=%r\n"%order,s,count=1)
    wh=[k for k,_ in st[1:]]+[k for k,_ in an[1:]]
    s=re.sub(r"for k in \['s2'.*?\]: whoosh",lambda m:"for k in %r: whoosh"%wh,s)
    s=re.sub(r"chime\(T\['r0'\]\);chime\(T\['r5'\]\);chime\(T\['r11'\]\)",";".join("chime(T['%s'])"%c for c in chimes),s)
    assert "chime(T['%s'])"%chimes[0] in s
    open(f'build_e{n}.py','w').write(s)
gen('73',0.24,0.8,0.14,1.0,5.5,
 [('s1',0.26),('s2',3.12),('s3',5.14),('s4',6.94),('s5',9.76),('s6',12.48),('q',15.88)],
 [('r0',0.16),('r1',2.62),('r2',3.84),('r3',6.5),('r4',8.6),('r5',10.12),('r6',11.72),('r7',13.42),('r8',14.84),('r9',16.88),('r10',18.72)],['r0','r5','r10'])
gen('74',0.24,0.8,0.14,1.0,5.5,
 [('s1',0.27),('s2',2.98),('s3',5.34),('s4',8.14),('s5',9.92),('s6',11.26),('q',12.64)],
 [('r0',0.16),('r1',3.18),('r2',5.6),('r3',8.32),('r4',13.02),('r5',15.16),('r6',16.16),('r7',17.62),('r8',20.86),('r9',23.06)],['r0','r4','r9'])
