a=[1,2,3,4]
b=a[:] #its shallow copy
a.append(10)
print(a)
print(b)


import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)

a[0].append(99)
print(a)


# Stack:
# a ──┐
#      └──> Heap:
#            L1 (outer list)
#             ├──> L2 [1, 2]
#             └──> L3 [3, 4]


# Stack:
# a ──┐
#      └──> L1
# b ──┐
#      └──> L4 (new outer list)
#             ├──> L2 [1, 2]   (shared)
#             └──> L3 [3, 4]   (shared)

#DEEP COPY
# a ──> L1
#        ├──> L2 [1, 2]
#        └──> L3 [3, 4]


# b ──> L4 (new outer list)
#        ├──> L5 [1, 2]   (new)
#        └──> L6 [3, 4]   (new)


#MULTITHREADING
#Threads share the same memory (same heap)

#Faster for I/O-bound tasks (file I/O, network, waiting)

#Easy communication between threads (shared variables)


import threading
import time

def task():
    for i in range(3):
        print("Task running")
        time.sleep(1)

t1 = threading.Thread(target=task)
t2 = threading.Thread(target=task)

t1.start()
t2.start()

t1.join()
t2.join()

print("Done")

#concurrent -there will be more or some thread files that will start running first thread and wiat for the the certain time for os respone or sleep time it will check to run other threads
import threading
import time

def task(name):
    print(f"{name} started")
    time.sleep(2)        # waiting (I/O or sleep)
    print(f"{name} finished")

t1 = threading.Thread(target=task, args=("Thread-1",))
t2 = threading.Thread(target=task, args=("Thread-2",))

t1.start()
t2.start()

#Parallelism → Tasks run at the same exact time (multiple CPUs)

from multiprocessing import Process
import time

def task(name):
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} finished")

p1 = Process(target=task, args=("Process-1",))
p2 = Process(target=task, args=("Process-2",))

p1.start()
p2.start()

p1.join()
p2.join()


#| Type      | Bottleneck             | Best Choice                |
#| --------- | ---------------------- | -------------------------- |
#| I/O-Bound | Waiting (disk/network) | **Multithreading / Async** |
#| CPU-Bound | Computation            | **Multiprocessing**        |


#The GIL is a mutex in CPython that allows only one thread to execute Python bytecode at a time, even on multi-core CPUs.
#It will allow other program to execute


start = time.time()
t1.start()
t2.start()
t1.join()
t2.join()  # Wait for threads to finish
end = time.time()
print("Time taken (CPU-bound threads):", end - start)


#| Concept        | With `join()`                 | Without `join()`                                        |
#| -------------- | ----------------------------- | ------------------------------------------------------- |
#| Main thread    | Waits until workers finish    | Prints immediately, may exit                            |
#| Worker threads | Compete for GIL, finish fully | Still compete for GIL, may run beyond main thread print |
#| Timing         | Accurate                      | Inaccurate                                              |
#| GIL effect     | Same                          | Same                                                    |


#MULTIPROCESSING

#Multiprocessing in Python

#In one sentence:

#Multiprocessing allows a program to run multiple processes in parallel, each with its own Python interpreter and memory space, bypassing the GIL.
from multiprocessing import Process
import time

def cpu_task(name):
    count = 0
    for i in range(10**7):
        count += i
    print(f"{name} finished")

p1 = Process(target=cpu_task, args=("Process-1",))
p2 = Process(target=cpu_task, args=("Process-2",))

start = time.time()
p1.start()
p2.start()
p1.join()
p2.join()
end = time.time()

print("Time taken (CPU-bound processes):", end - start)


#ASYNC


#It as threading with multiple task like multithreading it can shift with task it as less memory.while in multithreading
import time

def download(name):
    print(f"{name} started")
    time.sleep(2)  # blocking
    print(f"{name} finished")

start = time.time()
download("Task-1")
download("Task-2")
end = time.time()

print("Total time:", end - start)

import asyncio

async def download(name):
    print(f"{name} started")
    await asyncio.sleep(2)  # non-blocking
    print(f"{name} finished")

async def main():
    # Run tasks concurrently
    await asyncio.gather(
        download("Task-1"),
        download("Task-2")
    )

start = time.time()
asyncio.run(main())
end = time.time()

print("Total time:", end - start)
