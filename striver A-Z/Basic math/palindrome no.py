n=int(input())
n1=n
rev=0
while n:
    d=n%10
    rev=rev*10+d
    n//=10
if rev==n1:
    print("True")
else:
    print("False")