num=list(map(int,input().split()))
h={}
for i in num:
    h[i]=h.get(i,0)+1

ma=float('-inf')
sec=float('-inf')
for v,f in h.items():
    if f>ma:
        sec=ma
        ma=f
    elif f>sec and f!=ma:
        sec=f

ans=float('inf')
for v,f in h.items():
    if f==sec:
        ans=min(ans,v)
if sec>0:
    print(ans)
    exit()
print('-1')