class animal:
    def speak(self):
        print("Animal Speak Called")
class dog(animal):
    def bark(self):
        print("Dog bark Called")
class dogchild(dog):
    def eat(self):
        print("Dog Eat Called")
d1=dogchild()
d1.speak()
d1.bark()
d1.eat()
