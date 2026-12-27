timer=int(input())
if timer==0:
    print("GREEEN")
elif timer==30:
    print("ORANGE")
elif timer>30 and timer<=90:
    print("RED")
else:
    print("INVALID")