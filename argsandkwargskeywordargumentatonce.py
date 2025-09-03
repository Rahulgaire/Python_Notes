def myfun(arg1,arg2,arg3):
    print("Arg1 =",arg1)
    print("Arg2 =",arg2)
    print("Arg3 =",arg3)
args=("Hi","Hello","World")
myfun(*args)
kwargs={"arg1":"Welcome","arg2":"Hello","arg3":"World"}
myfun(**kwargs)
