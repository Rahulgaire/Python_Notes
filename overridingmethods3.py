class a:
    def __init__(self):
        con1=1
    def method1(self):
        print("Method of class A")
class b(a):    
    def __init__(self):
        con2=2
        self.calling1()
        a.__init__(self)
    def method1(self):
        print("Method of class B")
    def calling1(self):
        self.method1()
        """Method of class b(child class) to call we write self.function_name()"""
        a.method1(self)
        """Method of class a(parent class) to call we write class_name.function_name(self)"""
b1=b()
