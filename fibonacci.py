import time

def fib_rekursif(n):
    if n < 0:
        raise ValueError("Input harus bilangan bulat non-negatif.")
    
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    return fib_rekursif(n - 1) + fib_rekursif(n - 2)

def fib_iteratif(n):
    if n < 0:
        raise ValueError("Input harus bilangan bulat non-negatif.")
    
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print("8 suku pertama fibonacci:" , [fib_rekursif(i) for i in range(8)])

n_uji = 33
t0 = time.perf_counter()
hasil_rekursif = fib_rekursif(n_uji)
t1 = time.perf_counter()
t2 = time.perf_counter()
hasil_itr = fib_iteratif(n_uji)
t3 = time.perf_counter()

print(f"rekursif ke-({n_uji}): {hasil_rekursif}, waktu eksekusi: {(t1 - t0) * 1000:.2f} ms")

print(f"iteratif ke-({n_uji}): {hasil_itr}, waktu eksekusi: {(t3 - t2)* 1000:.5f} ms")