class a:
    def __init__(self,a):
        self.a=a
    def __gt__(self,obj):
        if(self.a>obj.a):
            return True
        else:
            return False
ob1=a(4)
ob2=a(3)
ob3=a(2)
ob4=a(3)
if(ob1>ob2):
    print("Ob1 is greater than ob2")
else:
    print("Ob2 is greater than ob1")
if(ob3>ob4):
    print("Ob3 is greater than ob4")
else:
    print("Ob4 is greater than ob3")
