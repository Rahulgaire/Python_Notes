def parent():
    print("Inside Parent Function")
    def firstchild():
        print("Inside firstchild Function")
    def secondchild():
        print("Inside secondchild Function")
    secondchild()
    firstchild()
parent()
