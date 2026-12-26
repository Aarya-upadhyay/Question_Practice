bulb=list(map(int,input().split()))
n=len(bulb)
ans=[]
for i in range(n):
    if bulb[i] not in ans:
        ans.append(bulb[i])
    else:
        ans.remove(bulb[i])
print(sorted(ans))

on = [False]*101
for b in bulb:
    on[b] = not on[b]
    
print([i for i, x in enumerate(on) if x])