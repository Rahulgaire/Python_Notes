class a:
    def __init__(self,a):
        self.a=a
    def __lt__(self,obj):
        """less than"""
        if(self.a<obj.a):
            return "Object 1 is less tha Object 2"
        else:
            return "Object 2 is less tha Object 1"
    def __eq__(self,obj):
        if(self.a==obj.a):
            return "both are equal"
        else:
            return "Not Equal"
ob1=a(2)
ob2=a(1)
ob3=a(4)
ob4=a(4)
print("\tLess Than")
print(ob1>ob2)
print(ob3>ob4)
print("\tEqual or Not")
print(ob1==ob2)
print(ob3==ob4)
