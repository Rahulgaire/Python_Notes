def mydec1(func):
    def wrapper():
        print("Before the function Called")
        func()
        print("After the function Called")
    return wrapper
def demo1():
    print("hi")
print("Before Decorater")
demo1()
print("After Decorater")
demo1=mydec1(demo1)
demo1()
