n=int(input())
n1=n
fac=1
# loop
while n: 
    fac=fac*n
    n-=1
print(fac)

#recursion
def rec(n1):
    if n1<=1:
        return 1
    return n1*rec(n1-1)
print(rec(n1))