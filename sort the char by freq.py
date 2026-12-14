import heapq
s=str(input())
s_map={}
for i in range(len(s)):
    s_map[s[i]]=s_map.get(s[i],0)+1
heap=[]
for v,f in s_map.items():
    heapq.heappush(heap,v)
s=""
while heap:
    ch=heapq.heappop(heap)
    s+=ch*s_map[ch]
    
print(s)