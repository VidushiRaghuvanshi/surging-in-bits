def powerof2(x):
    if x==0:
        print("this is not a power of 2")
    elif x & (x-1)==0:
        print("this is the power of 2")
    else:
        print("this is not a power of 2")    
         
powerof2(8)         
