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
