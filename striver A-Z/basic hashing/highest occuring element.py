nums=list(map(int,input().split()))
n=len(nums)
hash={}
for i in nums:
    hash[i]=hash.get(i,0)+1
max_freq=0
ans=float('inf')
for h, v in hash.items():
    if v > max_freq:
        max_freq = v
        ans = h
    elif v == max_freq:
        ans = min(ans, h)
print(ans)