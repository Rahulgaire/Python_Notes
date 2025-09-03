def new1(func,name):
    def wrapnew():
        func()
        func()
    return wrapnew
@new1
def greet(name):
    print(f"hello {name}")
greet("rahul")
