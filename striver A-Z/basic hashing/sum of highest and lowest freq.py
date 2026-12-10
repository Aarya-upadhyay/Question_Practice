nums=list(map(int,input().split()))
s=0
h={}
for i in nums:
    h[i]=h.get(i,0)+1

maxi=float('-inf')
mini=float("inf")
ma=0
mi=0
for v,f in h.items():
    if f<mini:
        mini=f
        mi=v
    elif f>maxi:
        maxi=f
        ma=v
print(ma+mi)