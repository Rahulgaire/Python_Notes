class animal:
    def speak(self):
        print("Animal Called")
class dog(animal):
    def speak(self):
        print("Dog is barking")
a=animal()
a.speak()
d=dog()
d.speak()
