from collections import defaultdict
s=input()
n=len(s)
list1=[]
p=int(input())
for _ in range(p):
    list1.append(list(map(int,input().split())))
parent=list(range(n))
def find(x):
    if parent[x]!=x:
        parent[x]=find(parent[x])
    return parent[x]

def union(a,b):
    pa=find(a)
    pb=find(b)
    if pa!=pb:
        parent[pa]=pb
for a,b in list1:
    union(a,b)
groups=defaultdict(list)
for i in range(n):
    root=find(i)
    groups[root].append(i)
result=list(s)
for ind in groups.values():
    cha=sorted(s[i] for i in ind)
    for i,ch in zip(sorted(ind),cha):
        result[i]=ch
print(result)