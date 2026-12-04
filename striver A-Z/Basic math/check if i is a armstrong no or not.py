n=int(input())
temp=n
count=0
while temp:
    count+=1
    temp//=10

temp=n
total=0
while temp:
    d=temp%10
    total+=d**count
    temp=temp//10

if total==n:
    print("True")
else:
    print("False")
    