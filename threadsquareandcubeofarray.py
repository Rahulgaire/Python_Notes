import threading
def cal_sq(num):
    print("Square root of Given Number")
    for n in num:
        print("Square root of ",n," is ",n*n)
def cal_cube(num):
    print("\nCube of Given Number ")
    for n in num:
        print("Cube of ",n," is ",n*n*n)
arr=[4,5,6,7,2]
t1=threading.Thread(target=cal_sq,args=(arr,))
t2=threading.Thread(target=cal_cube,args=(arr,))
t1.start()
t1.join()
t2.start()
t2.join()
print("Exiting Threads")
