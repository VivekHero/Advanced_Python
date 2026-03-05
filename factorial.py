# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.

import time


def factorial(n):
    start = time.time()
    # print(f"Start time : {start}")
    fact = 1
    if n == 0 or n == 1:
        return 1
    for i in range(2, n + 1):
        fact *= i

    print(f"Elapsed time for Factorial is {(time.time() - start) * 1000}")
    return fact


n = int(input("Enter number: "))
print(factorial(n))