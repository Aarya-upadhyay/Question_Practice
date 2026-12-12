nums=list(map(int,input().split()))
nums.sort()
n=len(nums)
k=10**5
m=max(k*nums[-1]*nums[-2],k*nums[0]*nums[1],-k*nums[-1]*nums[0])
print(m)