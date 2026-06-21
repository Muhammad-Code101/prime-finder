from multiprocessing import Pool
import time

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def find_primes(range_tuple):
    start, end = range_tuple
    return [n for n in range(start, end) if is_prime(n)]

if __name__ == "__main__":
    chunks = [(0, 250000), (250000, 500000), (500000, 750000), (750000, 1000000)]

    start = time.time()
    normal = [n for n in range(1000000) if is_prime(n)]
    print(f"Normal: {time.time() - start:.2f} seconds")

    start = time.time()
    with Pool(processes=3) as pool:
        results = pool.map(find_primes, chunks)

        all_primes = [p for chunk in results for p in chunk]
        print(f"Multiprocessing: {time.time() - start:.2f} seconds")
        print(f"Total primes: {len(all_primes)}")
        print(f"First ten: {all_primes[:10]}")
        print(f"Last ten: {all_primes[-10:]}")