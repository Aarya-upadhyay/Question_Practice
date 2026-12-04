import math
def is_perfect(n):
    # Perfect numbers are strictly greater than 1
    if n <= 1:
        return False
        
    # 1 is always a proper divisor for n > 1
    sum_d = 1
    
    i=2
    while i*i<=n:
        if n%i==0:
            if i*i==n:
                sum_d+=i
            else:
                sum_d+=i+(n//i)
        i+=1
    
                
    return sum_d== n
n=int(input())
print(is_perfect(n))