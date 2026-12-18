nums=list(map(int,input().split()))
cost=list(map(int,input().split()))
n=len(nums)
k=int(input())
prefix_num=[0]*(n+1)
prefix_cost=[0]*(n+1)
for i in range(n):
    prefix_num[i+1]=prefix_num[i]+nums[i]
    prefix_cost[i+1]=prefix_cost[i]+cost[i]
def solve(start,i):
    if start==n:
        return 0
    ans=float('inf')
    for r in range(start,n):
        cost_num=prefix_num[r+1]
        cos=prefix_cost[r+1]-prefix_cost[start]
        curr=(cost_num+i*k)*cos
        rem=solve(r+1,i+1)
        ans=min(ans,curr+rem)
    return ans
print(solve(0,1))
