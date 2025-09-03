import math
class circle:
    r=7
    def perimeter(self):
        print("Perimeter is ",2*math.pi*self.r)
    def area(self):
        print("Area is ",math.pi*self.r*self.r)
ob1=circle()
ob2=circle()
ob1.perimeter()
ob2.area()
