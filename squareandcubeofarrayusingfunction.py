import threading
import time
def cal_sq(num):
    print("Square root of Given Number")
    for n in num:
        print("Square root of ",n," is ",n*n)
def cal_cube(num):
    print("Cube of Given Number")
    for n in num:
        print("Cube of ",n," is ",n*n*n)
arr=[4,5,6,7,2]
cal_sq(arr)
cal_cube(arr)
