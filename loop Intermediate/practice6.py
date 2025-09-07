# Day 1 Practice File 6 - loop Intermediate
# Write your code below
"""
6. Find GCD (Greatest Common Divisor) Using Loops

Take two numbers and find their GCD using a loop.
"""
# GCD using loops

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

gcd=1
for i in range (1,min(a,b)+1):
    if a%i==0 and b%i==0:
        gcd=i

print(f"{a} , {b} = gcd {gcd}")

