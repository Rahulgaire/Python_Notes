def myfun(arg1,**kwargs):
    print("First Argument =",arg1)
    for key,value in kwargs.items():
        print("%s==%s"%(key,value))
myfun("Check",first="Hi",Mid="Hello",Last="World")
