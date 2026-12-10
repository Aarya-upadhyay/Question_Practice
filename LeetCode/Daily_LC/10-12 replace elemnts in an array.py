nums=list(map(int,input().split()))
m=int(input())
op=[]
# built in function approach where i i am performing O(n) for each operations so far thats why TLE it gave O(m.n)
for _ in range(m):
    op.append(list(map(int,input().split())))

for old,new in op: #O(M)
    if old in nums: # O(n)
        idx=nums.index(old) #O(n)
        nums[idx]=new # O(1)
print(nums)

# but if i will use hashmap for the same in that case there will be difference for the since every lookup will O(m+N) still better than m.n
hash={}
for i,v in enumerate(nums):
    hash[v]=i

for old,new in op:
    idx=hash[old]
    nums[idx]=new
    hash[new]=idx
    del hash[old]
print(nums)