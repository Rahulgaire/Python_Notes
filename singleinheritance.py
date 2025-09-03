class animal:
    def speak(self):
        print("Animal Speak Called")
class dog(animal):
    def bark(self):
        print("Dog is barking")
d1=dog()
d1.speak()
d1.bark()
