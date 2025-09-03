def fac(num):
    if num==1:
        return 1;
    else:
        return(num*fac(num-1));
num=4;
print("factorial of",num,"is",fac(num));
