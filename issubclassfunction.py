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
print(issubclass(cal3,cal2))
print(issubclass(cal1,cal2))
