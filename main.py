import glob,bisect
i,=glob.glob("/input/*")
e=open("/output/"+i[7:-3]+".out","w")
for t in" "*next(r:=map(int,open(i).read().split())):
 s=[]
 for t in" "*next(r):a=next(r);t=bisect.bisect(s,a-1);s[t:t+1]=[a]
 print(len(s),file=e)