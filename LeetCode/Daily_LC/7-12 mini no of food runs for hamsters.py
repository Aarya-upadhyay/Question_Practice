s=str(input())
arr=list(s)
count=0
for i in range(len(arr)):
    if arr[i]=='H':
        if i>0 and arr[i-1]=='B':
            continue
        elif i<len(arr)-1 and arr[i+1]=='.':
            arr[i+1]='B'
            count+=1
        elif i>0 and arr[i-1]=='.':
            arr[i-1]='B'
            count+=1
        else:
            print('-1')
            exit()
print(count)
        