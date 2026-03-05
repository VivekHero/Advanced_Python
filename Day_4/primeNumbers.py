def checkPrime(n):
    if n == 0 or n == 1:
       return False
    for i in range(2, n//2+1):
        if n % i == 0:
            return False
    return True

def generate_series(n):
    i = 0
    count=10
    while i < n:
        if checkPrime(i):
            yield i
        i += 1

if __name__ == "__main__":
    n = int(input("Enter number: "))
    series = generate_series(100)
    # for i in range(n):
    for i in range(n):
        print(next(series))
    # print(next(series))
    # print(next(series))
    # print(next(series))
    # print(next(series))
    # print(next(series))
    # print(next(series))
    # print(next(series))
    # print(next(series))
    # print(next(series))