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

Row i = 0 (1st row)

Formula says there’s only 1 number (C(0,0)):

Start: num = 1

j = 0: print 1
Update: num = 1 * (0-0)//(0+1) = 0

✅ Row: 1

Row i = 1 (2nd row)

Numbers are C(1,0), C(1,1) → 1, 1

Start: num = 1

j = 0: print 1
Update: num = 1 * (1-0)//(0+1) = 1

j = 1: print 1
Update: num = 1 * (1-1)//(1+1) = 0

✅ Row: 1 1

Row i = 2 (3rd row)

Numbers are C(2,0), C(2,1), C(2,2) → 1, 2, 1

Start: num = 1

j = 0: print 1
Update: num = 1 * (2-0)//(0+1) = 2

j = 1: print 2
Update: num = 2 * (2-1)//(1+1) = 2//2 = 1

j = 2: print 1
Update: num = 1 * (2-2)//(2+1) = 0

✅ Row: 1 2 1

Row i = 3 (4th row)

Numbers are C(3,0), C(3,1), C(3,2), C(3,3) → 1, 3, 3, 1

Start: num = 1

j = 0: print 1
Update: num = 1 * (3-0)//(0+1) = 3

j = 1: print 3
Update: num = 3 * (3-1)//(1+1) = 6//2 = 3

j = 2: print 3
Update: num = 3 * (3-2)//(2+1) = 3//3 = 1

j = 3: print 1
Update: num = 1 * (3-3)//(3+1) = 0

✅ Row: 1 3 3 1

Row i = 4 (5th row) ✅ (you already traced this)

Numbers are C(4,0), C(4,1), C(4,2), C(4,3), C(4,4) → 1, 4, 6, 4, 1

Start: num = 1

j = 0: print 1 → update: 4

j = 1: print 4 → update: 6

j = 2: print 6 → update: 4

j = 3: print 4 → update: 1

j = 4: print 1

✅ Row: 1 4 6 4 1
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

