import re
src=open('build_e66.py').read().replace('ep66','epXX').replace('e66','eXX')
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
    s=re.sub(r"chime\(T\['r0'\]\);chime\(T\['r6'\]\);chime\(T\['r9'\]\)",";".join("chime(T['%s'])"%c for c in chimes),s)
    assert s.count("T[k]=at(")>=3 and 'chime(T[' in s
    open(f'build_e{n}.py','w').write(s)
gen('67',0.24,0.55,0.14,1.0,2.5,
 [('s1',0.26),('s2',2.44),('s3',4.12),('s4',5.58),('s5',6.90),('s6',8.30),('s7',9.72),('s8',11.70),('q',14.28)],
 [('r0',0.16),('r1',4.36),('r2',6.40),('r3',8.06),('r4',9.60),('r5',11.12),('r6',14.58),('r7',19.40),('r8',23.36),('r9',26.24)],['r0','r6','r9'])
gen('68',0.24,0.9,0.14,1.0,5.8,
 [('s1',0.27),('s2',2.54),('s3',4.24),('s4',6.20),('s5',9.14),('q',11.76)],
 [('r0',0.16),('r1',2.14),('r2',4.08),('r3',5.98),('r4',8.14),('r5',9.14),('r6',10.86),('r7',13.24),('r8',14.88),('r9',17.68),('r10',19.36),('r11',22.0)],['r0','r3','r11'])
