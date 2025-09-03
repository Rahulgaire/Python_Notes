class c:
    def __init__(self):
        self.x=21
        self.__d=42
class d(c):
    def __init__(self):
        self.e=84
        c.__init__(self)
ob1=d()
print(ob1.x)
