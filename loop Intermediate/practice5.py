# Day 1 Practice File 5 - loop Intermediate
# Write your code below
"""
5. Print Diamond Star Pattern

For n = 5, print:

    *
   ***
  *****
   ***
    *
"""
n=5
for i in range(0,n+1):
    space=" "*(n-i)
    star="*"*(2*i-1)
    print(space+star)
for j in range(n-1,0,-1):
    space1=" "*(n-j)
    star1="*"*(2*j-1)
    print(space1+star1)