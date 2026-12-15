#sum of first n natural nos
def sum_n(n):
    if n==0:
        return 0
    return n+sum_n(n-1)
print(sum_n(4))

#factorial of given no
def fac(n):
    if n==0 or n==1:
        return 1
    return n*fac(n-1)
print(fac(4))

#sum of array 
def sarr(arr,i):
    if len(arr)==i:
        return 0
    return arr[i]+sarr(arr,i+1)
print(sarr([1,2,3],0))

#reverse a string
def rev(s):
    if len(s)<=0:
        return s
    return s[-1]+rev(s[:-1])
print(rev('abcde'))

#palindrome of a string
def pal(s):
    if len(s)==1:
        return True
    if s[0]!=s[-1]:
        return False
    return pal(s[1:-1])
print("abcba")