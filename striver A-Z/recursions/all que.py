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

#6 check if prime or not
def isprime(n,i):
    if n<=1:
        return False
    #if i==n:
     #   return True
    #OR 
    if i*i>n:
        return True
    if n%i==0:
        return False
    return isprime(n,i+1)
print(isprime(1,2))

#7 reverse an array 
nums=list(map(int,input().split()))
def rev(nums,left,right):
    if left>=right:
        return False
    nums[left],nums[right]=nums[right],nums[left]
    return rev(nums,left+1,right-1)
print(rev(nums,0,len(nums)-1))

#8 check if given array is sorted or not
nums=list(map(int,input().split()))
n=len(nums)
def sor(i,count):
    if count>1:
        return False
    if n==i:
        return True
    if nums[i]>nums[(i+1)%n]:
        return False
    return sor(i+1,count)
print(sor(0,0))

#9 cal the sum of given nos digit
def sumd(n):
    if n==0:
        return 0
    return n%10+sumd(n//10)
print(sumd(578))

#10 fibonacci
def fib(n):
    if n==0 or n==1:
        return n
    return fib(n-1)+fib(n-2)
print(fib(4))
