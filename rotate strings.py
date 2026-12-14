s=str(input())
goal=str(input())
if len(s)!=len(goal):
    print("False")
    exit()
s_l=list(s)
g_l=list(goal)
if s==goal:
    print("true")
    exit()
for _ in range(len(s)):
    temp=s_l[0]
    for j in range(1,len(s_l)):
        s_l[j-1]=s_l[j]
    s_l[len(s_l)-1]=temp
    if s_l==g_l:
        print("True")
        exit()
print("False")


