# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
# print("Try programiz.pro")

import math


def checkPrime(n):
    if n == 0 or n == 1:
        return -1
    # for i in range(2, n//2 + 1):
    #     if n % i == 0:
    #         return -1

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return -1

    return n


start = int(input("Enter start value: "))
end = int(input("Enter end value: "))

for i in range(start, end + 1):
    if checkPrime(i) != -1:
        print(i)