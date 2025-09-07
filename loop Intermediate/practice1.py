# Day 1 Practice File 1 - loop Intermediate
# Write your code below
"""
1. Sum of Digits Raised to Their Position

Take a number and calculate the sum of its digits raised to the power of their position.

Example: 1234 → 1¹ + 2² + 3³ + 4⁴ = 1 + 4 + 27 + 256 = 288
"""
n=input("enter any num:")
idx=0
li=0
while idx<len(n):
    digit=int(n[idx])
    li+=digit**digit
    idx+=1
print(li)