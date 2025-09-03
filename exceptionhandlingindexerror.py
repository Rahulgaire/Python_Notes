a=[1,2,3]
try:
    print("Second Element = %d"%(a[1]))
    print("Forth Element = %d"%(a[3]))
except IndexError:
    print("An Error Occured")
