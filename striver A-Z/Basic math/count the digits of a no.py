n=int(input())
s=str(n)
print(len(s))

co=0
n1=abs(n)
while n1:

    co+=1
    n1=n1//10
print(co)