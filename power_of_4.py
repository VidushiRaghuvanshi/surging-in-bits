def powerof4(x):
    if x==0 or x & (x-1)!=0:
        return False
    count=0
    while x>1:
        x=x>>1
        count+=1
    return count%2==0

print(powerof4(64))
