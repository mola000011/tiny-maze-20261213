from glob import*
n,=glob('/input/*')
t=open(n).read().split()[::-1];p=t.pop;p()
o=open('/output/'+n[7:-2]+'out','w')
while t:
 r=int(p());u=int(p())+1
 g='#'*u+'#'.join(p()for _ in range(r))+'#'*u
 i=g.index;f={i('S')};e=i('E');s={*f};d=0
 while f and e not in f:
  d+=1;f={p+v for p in f for v in(1,-1,u,-u)if g[p+v]!='#'}-s;s|=f
 print(d if e in f else-1,file=o)
