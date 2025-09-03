def parent(num):
    def fchild():
        return "hi"
    def schild():
        return "call me"
    if num==1:
        return fchild
    else:
        return schild
print(parent(1))
print(parent(2))
first=parent(1)
print(first)
print(first())
first=parent(2)
print(first)
print(first())
