class employee:
    __count=0
    def __init__(self):
        employee.__count=employee.__count+1
    def display(self):
        print("The number of employees =",employee.__count)
emp1=employee()
emp2=employee()
try:
    print(emp1.__count)
finally:
    emp1.display()
