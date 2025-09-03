def new1(func):
    def wrapnew(a):
        func(a)
    return wrapnew
@new1
def greet(name):
    print(f"Hello {name}")
greet("rahul")
