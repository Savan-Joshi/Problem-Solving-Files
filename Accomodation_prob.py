n=int(input())
r=0
for i in range(n):
    p,q=map(int,input().split())
    if(q-p >= 2):
        r=r+1
print(r)