import math
class circle:
    def __init__(self,r):
        self.r=r
    def area(self):
        print("Area of circle when radius is {} =".format(self.r),math.pi*self.r*self.r)
    def perimeter(self):
        print("Perimeter of circle when radius is {} =".format(self.r),2*math.pi*self.r)
c1=circle(7)
c2=circle(8)
print("Object 1")
c1.area()
c1.perimeter()
print("Object 2")
c2.area()
c2.perimeter()
