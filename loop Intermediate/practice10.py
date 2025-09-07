# Day 1 Practice File 10 - loop Intermediate
# Write your code below
"""
10. Print Pascals Triangle (First n Rows)

For n = 5, print:

    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
"""
n = 5  # number of rows

for i in range(n):
    # print spaces
    print(" " * (n - i), end="")

    num = 1   # first number in every row is 1
    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)   # calculate next number

    print()  # move to next line

import math

n = 5  # number of rows

for i in range(n):
    print(" " * (n - i), end="")  # spaces
    for j in range(i + 1):
        print(math.comb(j,i), end=" ")
    print()
