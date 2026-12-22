from collections import Counter

s = input()
k = int(input())

h = Counter(s)

freq = sorted(h.values(), reverse=True)

print(sum(freq[k:]))



#another approach
if len(h)<=k:
    print("0")
    exit()
import heapq

heap=[]
for f in h.values():
    heapq.heappush(heap,f)
co=0
while len(heap)>k:
    co+=heapq.heappop(heap)

print(co)