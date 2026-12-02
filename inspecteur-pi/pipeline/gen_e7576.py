import re
src=open('build_e74.py').read().replace('ep74','epXX').replace('e74','eXX')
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
    s=re.sub(r"chime\(T\['r0'\]\);chime\(T\['r4'\]\);chime\(T\['r9'\]\)",";".join("chime(T['%s'])"%c for c in chimes),s)
    assert "chime(T['%s'])"%chimes[1] in s and 'order=%r'%order in s.replace('\n','\n') 
    open(f'build_e{n}.py','w').write(s)
gen('75',0.24,0.8,0.14,1.0,6.5,
 [('s1',0.27),('s2',2.62),('s3',4.64),('s4',5.88),('s5',7.78),('s6',9.04),('q',10.66)],
 [('r0',0.16),('r1',1.98),('r2',4.34),('r3',6.58),('r4',8.54),('r5',10.78),('r6',13.82),('r7',16.0),('r8',17.16),('r9',19.22),('r10',22.1)],['r0','r6','r10'])
gen('76',0.24,0.8,0.14,1.0,6.5,
 [('s1',0.27),('s2',3.08),('s3',5.92),('s4',8.62),('s5',10.04),('s6',11.36),('s7',13.36),('q',14.8)],
 [('r0',0.16),('r1',2.06),('r2',3.06),('r3',6.42),('r4',10.04),('r5',12.52),('r6',15.24),('r7',19.06)],['r0','r4','r7'])
