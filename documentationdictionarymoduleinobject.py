class student:
    """Created a class with name student
with constructer and display function
__doc__ = Documentation
__dict__= Dictionary
__module__= __main__"""
    def __init__(self,name,id,age):
        self.name=name
        self.id=id
        self.age=age
    def display(self):
        print("Name=%s\nID=%d\nAge=%d",self.name,self.id,self.age)
s=student("Aman",101,22)
print(s.__name__)
print("\tDocumentation is ->")
print(s.__doc__)
print("\tDictionary is ->")
print(s.__dict__)
print("\tModule is ->")
print(s.__module__)
