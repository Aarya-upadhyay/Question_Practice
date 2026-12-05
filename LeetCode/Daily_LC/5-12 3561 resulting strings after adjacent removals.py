s=input()
stack=[]
for ch in s:
    if not stack:
        stack.append(ch)
    else:
        prev=stack[-1]
        if abs(ord(ch)-ord(prev)==1) or abs(ord(ch)-ord(prev)==25):
            stack.pop()
        else:
            stack.append(ch)
print("".join(stack))