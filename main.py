import bisect,os
f,=os.listdir('/input')
a=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w').write
for _ in[0]*next(a):
 e=[]
 for _ in[0]*next(a):
  x=next(a);i=bisect.bisect_left(e,x);e[i:i+1]=x,
 w('%d\n'%len(e))