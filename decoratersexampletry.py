def dec1(func):
    def star():
        myfun()
        func()
        myfun()
    return star
def myfun():
    for val in range(5):
        print("*",end="")
def demo1():
    print("ABC")
demo1=dec1(demo1)
demo1()
        
