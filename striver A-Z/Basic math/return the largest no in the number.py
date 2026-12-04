n=int(input())
n=abs(n)
max_digit=float('-inf')
while n:
    d=n%10
    if d>max_digit:
        max_digit=d
    n=n//10
print(max_digit)
