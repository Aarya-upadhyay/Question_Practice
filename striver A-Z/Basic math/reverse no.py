n=int(input())
sign="+"
if n<0:
    sign="-"
    n=-(n)
rev=0
while n:
    d=n%10
    rev=rev*10+d
    n//=10
if sign=="-":
    print(-rev)
else:
    print(rev)
