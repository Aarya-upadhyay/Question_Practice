nums=list(map(int,input().split()))
n=len(nums)
"""change=0
ans=0
diff=nums[1]-nums[0]
for i in range(2,n):
    curr=nums[i]-nums[i-1]
    if diff!=curr:
        if not change:
            nums[i]=nums[i-1]+diff
            if diff == nums[i]-nums[i-1]:
                change=1
    ans=max(ans,i+1)
print(ans)
wrong approach but whatever you were thinking as at right direction 

"""

# using prefix and suffix sum so far
pre=[(1,0)]*n
for i in range(1,n):
    diff=nums[i]-nums[i-1]
    if i>1 and pre[i-1][1]==diff:
        pre[i]=(pre[i-1][0]+1,diff)
    else:
        pre[i]=(2,diff)

suf=[(1,0)]*n
for i in range(n-2,-1,-1):
    diff=nums[i+1]-nums[i]
    if i>2 and suf[i+1][1]==diff:
        suf[i]=(suf[i+1][0]+1,diff)
    else:
        suf[i]=(2,diff)

ans=max(length for length,diff in pre)
if ans==n:
    print(n)
    exit()
ans+=1
for i in range(1,n-1):
    gap=nums[i+1]-nums[i-1]
    if gap%2!=0:
        continue
    diff=gap//2
    left_len,left_diff=pre[i-1]
    right_len,right_diff=suf[i+1]
    if left_diff==diff:
        ans=max(ans,left_len+2)
    if right_diff==diff:
        ans=max(ans,right_len+2)
    if left_diff==diff and right_diff==diff:
        ans=max(ans,left_len-right_len+1)
print(ans)
