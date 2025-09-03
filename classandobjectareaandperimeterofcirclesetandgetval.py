import math
class circle:
    def setval(self):
        self.r=7
    def getval(self,a):
        self.r=a
    def get(self):
        self.r=int(input("Enter Radius of Circle ="))
    def perimeter(self):
        print("Perimeter is ",2*math.pi*self.r)
    def area(self):
        print("Area is ",math.pi*self.r*self.r)
ob1=circle()
ob2=circle()
ob3=circle()
print("Object 1")
ob1.setval()
ob1.perimeter()
ob1.area()
print("Object 2")
ob2.getval(8)
ob2.perimeter()
ob2.area()
print("Object 3")
ob3.get()
ob3.perimeter()
ob3.area()
