s=str(input())
t=str(input())
i=j=0
change=False
while i<len(s) and j<len(t):
    if s[i]==t[j]:
        i+=1
        j+=1
    else:
        if not change:
            change=True
            i+=1
            j+=1
        else:
            j+=1
if len(s)==i:
    print("True")
    exit()
print("False")