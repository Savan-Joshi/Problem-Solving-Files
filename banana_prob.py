k,n,w=map(int,input().split())
tc=0
for i in range(1,w+1):
    tc=tc+(i*k)
if((tc-n)>0):
    print(tc-n)
elif((tc-n)<=0):
    print(0)