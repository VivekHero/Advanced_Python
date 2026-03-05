def compute_hcf(x, y):
    while y:
        x, y = y, x % y

    return x

def compute_lcm(x, y):
    hcf = compute_hcf(x, y)
    lcm = abs(x * y) // hcf
    return lcm


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"HCF of {a} and {b} is {compute_hcf(a, b)}")
print(f"LCM of {a} and {b} is {compute_lcm(a, b)}")