def myfun(arg1,*arg2):
    print("First argument :",arg1)
    for val in arg2:
        print(val,end=" ")
myfun("Hello","Welcome","to","World")
