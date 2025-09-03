def dec1(func,a,b):
    def wrap():
        print("Num 1 and 2 is",a,"and",b)
        if b==0:
            print("Can not Divide when denominater is 0")
        else:
            print("Can be Divide ")
            func(a,b)
    return wrap
def div(a,b):
    print(a/b)
result=dec1(div,4,2)
result()
result1=dec1(div,4,0)
result1()
