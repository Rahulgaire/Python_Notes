va=1;
for val in range(4):
    for i in range(3,val,-1):
        print(" ",end="");
    for l in range(0,va):
        print("*",end="");
    print("");
    va=va+2;