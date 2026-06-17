import threading
import time
counter = 0
def task1():
    global counter
    for i in range(5):
        counter += 1
        print("Task 1:", counter)
        time.sleep(1)
def task2():
    global counter
    for i in range(5):
        counter += 1
        print("Task 2:", counter)
        time.sleep(1)
t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)
t1.start()
t2.start()
t1.join()
t2.join()
print("Final Counter Value:", counter)

import multiprocessing
import time

def task(name):
    print(f"Process {name} starting")
    time.sleep(2)
    print(f"Process {name} finished")
if __name__ == "__main__":
    start = time.time()
# Creating processes
    p1 = multiprocessing.Process(target=task, args=("A",))
    p2 = multiprocessing.Process(target=task, args=("B",))
    p3 = multiprocessing.Process(target=task, args=("C",))
# Starting processes
    p1.start()
    p2.start()
    p3.start()
# Waiting for completion
    p1.join()
    p2.join()
    p3.join()
    end = time.time()
    print("All processes completed")
    print("Total time:", end - start)
