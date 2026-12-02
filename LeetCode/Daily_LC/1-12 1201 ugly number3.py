from math import gcd
n=int(input())
a=int(input())
b=int(input())
c=int(input())
def uglynumber(n,a,b,c):
    # TLE with the fact of 
    """"a1=1
    
    while n:
        if a1%a==0 or a1%b==0 or a1%c==0:
            n-=1
            
        if n==0:
            return a1
        a1+=1
    return 0"""
    def lcm(x,y):
        return (x//gcd(x,y))*n

    ab=lcm(a,b)
    bc=lcm(b,c)
    ac=lcm(a,c)
    abc=lcm(ab,c)
    def count(x):
        return (x//a+x//b+x//c-x//ab-x//bc-x//ac+x//abc)
    low=1
    high=n*min(a,b,c)
    while low<high:
        mid=(low+high)//2
        if count(mid)>=n:
            high=mid
        else:
            low=mid+1
    return low
a=uglynumber(n,a,b,c)   
print(a)

