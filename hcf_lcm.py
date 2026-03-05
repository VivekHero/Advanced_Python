import math

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
hcf = 0

print("----------------")
print(math.gcd(a, b))
print(math.lcm(a, b))
print("----------------")

mini = min(a, b)
for i in range(2, mini + 1):
    if a % i == 0 and b % i == 0:
        hcf = i
lcm = (a*b)//hcf
print(f"The LCM of {a} and {b} is: {lcm} ")
print(f"The HCF of {a} and {b} is: {hcf}")