from glob import*
n,=glob('/input/*')
t=open(n).read().split()[::-1];p=t.pop;p()
o=open('/output/'+n[7:-2]+'out','w')
while t:
 r=int(p());u=int(p())+1
 g='#'*u+'#'.join(p()for _ in range(r))+'#'*u
 i=g.index;e=i('E');m={i('S'):0};a=[*m]
 for x in a:
  for v in(1,-1,u,-u):
   y=x+v
   if g[y]!='#'and y not in m:m[y]=m[x]+1;a+=y,
 print(m.get(e,-1),file=o)
