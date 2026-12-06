n1=int(input())
n2=int(input())
lcm=0
lar=max(n1,n2)
sma=min(n1,n2)
can=lar
while can%sma!=0:
    can+=lar
print(can)