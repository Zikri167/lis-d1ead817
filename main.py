import bisect,glob
i,=glob.glob('/input/*')
r,e=map(int,open(i).read().split()),open('/out'+i[3:-2]+'out','w')
for t in' '*next(r):
	s=[]
	for t in' '*next(r):t=bisect.bisect(s,a:=next(r));s[t:t+1]=a+1,
	print(len(s),file=e)