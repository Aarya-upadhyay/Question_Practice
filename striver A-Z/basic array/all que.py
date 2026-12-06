# sum of array

n=int(input())
lis=[]
for _ in range(n):
    lis.append(int(input()))
print(sum(lis))
# and another iterative method
sum=0
for i in lis:
    sum+=i
print(sum)

#count of odd no in an array
arr=list(map(int,input().split()))
co=0
for i in range(len(arr)):
    if arr[i]%2==0:
        co+=1
print(co)

#check if array is sorted or not
for i in range(1,len(arr)):
    if arr[i-1]>arr[i]:
        print("False")
        exit()
print("True")

#reverse an array
# fist approach that is not efficient
print(arr[::-1])

#two pointers
left=0
right=len(arr)-1
while left<=right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
print(arr)