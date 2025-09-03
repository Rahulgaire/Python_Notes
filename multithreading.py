import threading 
import time

def cal_sq(num):
    print("Calculating square of given numbers:")
    for n in num:
        time.sleep(0.3)  # Simulating delay
        print(f"Square of {n} is {n * n}")

def cal_cube(num):
    print("Calculating cube of given numbers:")
    for n in num:
        time.sleep(0.3)  # Simulating delay
        print(f"Cube of {n} is {n * n * n}")

arr = [4, 5, 7, 2]

t1 = time.time()

# Creating threads
thread1 = threading.Thread(target=cal_sq, args=(arr,))
thread2 = threading.Thread(target=cal_cube, args=(arr,))

# Starting threads
thread1.start()
thread2.start()

# Waiting for both threads to finish
thread1.join()
thread2.join()

t2 = time.time()

print("Total time taken by threads is:", round(t2 - t1, 2), "seconds")
