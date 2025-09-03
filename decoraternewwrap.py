def new1(func):
    def wrapnew():
        func()
        func()
    return wrapnew

