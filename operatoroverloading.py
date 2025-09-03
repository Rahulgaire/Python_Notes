class a:
    def __init__(self,x):
        self.a=x
    def __add__(self,o):
        return self.a+o.a
ob1=a(1)
ob2=a(2)
ob3=a("Hello")
ob4=a("World")
print("object 1 and 2")
print(ob1+ob2)
print("object 3 and 4")
print(ob3+ob4)
