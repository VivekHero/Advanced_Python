
def hcf(a, b):
    while a != b:
        if a > b:
            a = a - b
        else:
            b = b - a
    return a

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print(hcf(x, y))