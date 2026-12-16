nums = list(map(int, input().split()))
n = len(nums)

l = 0
change = 0
ans = 0

for i in range(n):
    if i > 0 and nums[i - 1] > nums[i]:
        change += 1

    while change > 1:
        if nums[l] > nums[l + 1]:
            change -= 1
        l += 1

    ans = max(ans, i - l + 1)

print(ans)