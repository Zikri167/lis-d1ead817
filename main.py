import os,bisect
n,=os.listdir("/input")
a=map(int,open("/input/"+n).read().split())
o=open("/output/"+n[:-2]+"out","w")
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):i=bisect.bisect_left(d,x:=next(a));d[i:i+1]=x,
 print(len(d),file=o)