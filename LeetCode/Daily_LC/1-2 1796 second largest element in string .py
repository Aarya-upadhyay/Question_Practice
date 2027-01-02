s=str(input())
se=set()
for i in s:
    if i.isdigit():
        se.add(int(i))


se = sorted(se, reverse=True)

if len(se) >= 2:
    print(se[1])
else:
    print(-1)


lar=float('-inf')
sec=float('-inf')
for si in se:
    if si>lar:
        sec=lar
        lar=si
    elif si>sec and si!=lar:
        sec=si
print(sec)