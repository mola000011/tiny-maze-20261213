from glob import*
n,=glob('/input/*')
t=open(n).read().split()[::-1];p=t.pop;p()
o=open('/output/'+n[7:-2]+'out','w')
while t:
 r=int(p());u=int(p())+1
 g='#'*u+'#'.join(p()for _ in range(r))+'#'*u
 i=g.index;e=i('E');d={i('S'):0};q=[*d]
 for x in q:
  for v in(1,-1,u,-u):
   y=x+v
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(e,-1),file=o)
