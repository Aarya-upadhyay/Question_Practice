nums=list(map(int,input().split()))
n=len(nums)
total=sum(nums)
left_sum=0
ans=float('inf')
mini=0
for i in range(n):
    left_sum+=nums[i]
    left_avg=left_sum/(i+1)
    right_sum=total-left_sum
    if i==n-1:
        right_avg=0
    else:
        right_avg=right_sum/(n-i-1)
    dif=abs(right_avg-left_avg)
    if dif<ans:
        ans=dif
        mini=i
print(mini)
