def dec1(func):
    def star():
        print("*****")
        func()
        print("*****")
    return star
def demo1():
    print("ABC")
demo1=dec1(demo1)
demo1()
        
