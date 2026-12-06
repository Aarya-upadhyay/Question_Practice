from collections import defaultdict
pairs=[]
n=int(input())
for _ in range(n):
    pairs.append(list(map(int,input().split())))

adj=defaultdict(list)
indeg=defaultdict(int)
outdeg=defaultdict(int)
for u,v in pairs:
    adj[u].append(v)
    indeg[v]+=1
    outdeg[u]+=1

start=pairs[0][0]
for node in outdeg:
    if outdeg[node]-indeg[node]==1:
        start=node
        break
stack=[start]
path=[]
while stack:
    node=stack[-1]
    if adj[node]:
        nei=adj[node].pop()
        stack.append(nei)
    else:
        path.append(stack.pop())
path.reverse()
print ([[path[i],path[i+1]] for i in range(len(path)-1)])