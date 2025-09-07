# Day 1 Practice File 2 - loop Intermediate
# Write your code below
"""
2. Print All Factors of a Number

Take a number n and print all factors of n using a loop.

Example: 12 → 1, 2, 3, 4, 6, 12
"""
n=int(input("enter any number:"))
idx=1
while idx<=n:
    if n % idx == 0:   # if divisible by any number other than 1 and itself
        print(idx, end=" ")
    idx+=1


n = int(input("Enter any number: "))
i = 1   # Start from 1

print("Factors of", n, "are:")

while i <= n:
    if n % i == 0:   # if i divides n completely
        print(i, end=" ")
    i += 1
