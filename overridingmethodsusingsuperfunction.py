class a:
    def func1(self):
        print("Class A")
class b(a):
    def func1(self):
        print("Class B")
        super(b,self).func1()
    def add(self):
        print(5+6)
class c(b):
    def func1(self):
        print("Class C")
        super(c,self).func1()
    def add(self):
        print("Super class sum")
        super(c,self).add()
j3=c()
j3.func1()
j3.add()
"""c
   b
   a"""
