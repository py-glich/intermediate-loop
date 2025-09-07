# Day 1 Practice File 7 - loop Intermediate
# Write your code below
"""
7. Decimal to Binary Conversion (Using Loops Only)

Convert a decimal number into binary without using bin() function.
"""
# Decimal to Binary Conversion using Loops

n = int(input("Enter a decimal number: "))
binary = ""   # empty string to store binary digits
temp = n      # keep original number safe

if n == 0:
    binary = "0"
else:
    while n > 0:
        remainder = n % 2           # get remainder (0 or 1)
        binary = str(remainder) + binary   # add remainder at front
        n = n // 2                  # reduce the number

print(f"Binary of {n} is: {binary}")

