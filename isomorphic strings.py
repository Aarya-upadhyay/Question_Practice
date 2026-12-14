s=str(input())
t=str(input())
s_map={}
t_map={}
if len(s)!=len(t):
    print("False")
    exit()
for i in range(len(s)):
    if (s[i] in s_map and s_map[s[i]]!=t[i]) or (t[i] in t_map and t_map[t[i]]!=s[i]):
        print("FAlse")
        exit()
    s_map[s[i]]=t[i]
    t_map[t[i]]=s[i]
print("True")