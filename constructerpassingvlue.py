class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
blu=parrot("Blue",10)
woo=parrot("Woow",15)
print("Blu is a {} ".format(blu.__class__.species))
print("WooW is also a {} ".format(woo.__class__.species))
print("{} is {} years old".format(blu.name,blu.age))
print("{} is {} years old".format(woo.name,woo.age))
