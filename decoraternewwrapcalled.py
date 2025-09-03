from decoraternewwrap import new1
@new1
def sayhello():
    print("hello1")
@new1
def pro():
    print("World")
sayhello()
pro()
