#Multithreading (concurrent example)(for i/o bounded tasks)
import threading
import  time

def task():
    for i in range(10):
     print(i,"printing the values")
     time.sleep(2)

t1=threading.Thread(target=task)
t2=threading.Thread(target=task)

t1.start()
t2.start()


t1.join() #without join the last line will execute join will combine the threads
t2.join()

print("multithreading")


# In this Gil will allow only one thread to run by bytecode to maitain the execution correct.
# Concurrent-the thread will be done in certain wait or execution it checks whether it can run or it will run
# Parallel -same process runs same time


# Multiprocessing (cpu-bouned)
# --Multiprocessing allows a program to run multiple processes in parallel, 
# #--each with its own Python interpreter and memory space, bypassing the GIL.

from multiprocessing import Process
import math
import time

# Function to count primes in a given range
def count_primes(start, end):
    prime_count = 0
    for n in range(start, end):
        if n < 2:
            continue
        is_prime = True
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:
                is_prime = False
                break
        if is_prime:
            prime_count += 1
    print(f"Primes between {start} and {end}: {prime_count}")

if __name__ == "__main__":
    # Split the work into multiple ranges
    ranges = [(1, 50000), (50000, 100000), (100000, 150000), (150000, 200000)]
    
    processes = []
    
    start_time = time.time()
    
    for r in ranges:
        p = Process(target=count_primes, args=(r[0], r[1]))
        processes.append(p)
        p.start()
    
    for p in processes:
        p.join()
    
    end_time = time.time()
    print("Total time:", end_time - start_time)



   






