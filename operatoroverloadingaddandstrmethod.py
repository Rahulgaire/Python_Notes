class complex:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self,obj):
        return self.a+obj.a,self.b+obj.b
ob1=complex("hello","World")
ob2=complex("Welcome","MyPage")
ob3=ob1+ob2
print(ob3)
