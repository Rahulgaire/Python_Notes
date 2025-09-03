class employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id
    def display(self):
        print("ID=%d\nName=%s"%(self.id,self.name))
emp1=employee("Aman",101)
emp2=employee("Suman",102)
emp1.display()
emp2.display()

