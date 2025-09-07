# Day 1 Practice File 9 - loop Intermediate
# Write your code below
"""
9. Check Perfect Number

A number is perfect if the sum of its divisors (excluding itself) equals the number.

Example: 28 → 1 + 2 + 4 + 7 + 14 = 28 ✅
"""
n = int(input("Enter a number: "))

if n <= 1:
    print(f"{n} is NOT a perfect number.")
else:
    s = 0                       # sum of proper divisors
    for d in range(1, n):       # proper divisors are < n
        if n % d == 0:
            s += d
    if s == n:
        print(f"{n} is a PERFECT number ✅")
    else:
        print(f"{n} is NOT a perfect number ❌")

