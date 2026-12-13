s=str(input())
l=list(s)
for i in range(1,len(l),2):
    
    l[i]=chr(ord(l[i-1])+int(l[i]))
print("".join(l))