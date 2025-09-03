import threading
def display(n):
    print("How old are you !",n)
t1=threading.Thread(target=display,args=(20,))
t1.start()
t1.join()
print("Okay Bye")
