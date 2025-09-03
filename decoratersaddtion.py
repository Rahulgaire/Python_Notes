def dec1(func,a,b):
    def wrap():
        sum=a+b
        func()
        print(sum)
    return wrap
def demo():
    print("Addition")
demo=dec1(demo,2,3)
demo()
