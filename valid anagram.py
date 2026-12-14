s=input()
t=input()
if len(s)!=len(t):
    print("flase")
    exit()

s_map={}
for i in range(len(s)):
    s_map[s[i]]=s_map.get(s[i],0)+1

for i in range(len(t)):
    s_map[t[i]]=s_map.get(t[i],0)-1
if all(v==0 for v in s_map.values()):
    print("True")
    exit()
print("False")