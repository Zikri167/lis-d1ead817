import glob,bisect as b
i,=glob.glob('/input/*')
e=open(f'/output/{i[7:-2]}out','w');n=next
for t in' '*n(r:=map(int,open(i).read().split())):
	s=[]
	for t in' '*n(r):a=n(r);t=b.bisect(s,a-1);s[t:t+1]=a,
	print(len(s),file=e)