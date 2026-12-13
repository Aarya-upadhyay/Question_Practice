s=str(input())
for i in range(len(s)-1,-1,-1):
    if int(s[i])%2!=0:
        print(s[:i+1])
        exit()
print("")
