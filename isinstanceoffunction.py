class cal1:
    def add(self):
        print("Add")
class cal2():
    def mul(self):
        print("Mul")
class cal3(cal1,cal2):
    def div(self):
        print("Mul")
d=cal3()
d1=cal2()
print(isinstance(d,cal3))
print(isinstance(d1,cal3))
