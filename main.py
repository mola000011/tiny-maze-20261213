from glob import*
f=glob('/input/*')[0]
t=open(f).read().split()[:0:-1]
o=''
while t:
 R=int(t.pop());w=int(t.pop())+1
 m='#'.join(t.pop()for _ in[0]*R)+'#'*w
 s=m.find('S');d={s:0};q=[s]
 for x in q:
  for y in x+1,x-1,x+w,x-w:
   if m[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=f"{d.get(m.find('E'),-1)}\n"
open('/output/'+f[7:-2]+'out','w').write(o)
