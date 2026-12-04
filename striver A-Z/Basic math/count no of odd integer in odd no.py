"""You are given an integer n. You need to return the number of odd digits present in the number.

The number will have no leading zeroes, except when the number is 0 itself.

Example 1:
Input: n = 5

Output: 1

Explanation: 5 is an odd digit.
"""

n=int(input())
count=0
n1=abs(n)
while n1:
    d=n1%10
    if d%2!=0:
        count+=1
    n1=n1//10
print(count)