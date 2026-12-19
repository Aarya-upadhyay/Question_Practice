s=str(input())
words=list(map(str,input().split()))
n=len(words)
gen=""
for i in words:
    gen+=i
    if gen==s:
        print("True")
        exit()
print("False")

