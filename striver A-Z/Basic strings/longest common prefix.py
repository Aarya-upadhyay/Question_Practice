n=int(input())
strs=[]
for _ in range(n):
    strs.append(input())
prefix=""
for i in range(len(strs[0])):
    for j in range(1,len(strs)):
        if i>=len(strs[j]) or strs[0][i]!=strs[j][i]:
            print(prefix)
            exit()
    prefix+=strs[0][i]
print(prefix)