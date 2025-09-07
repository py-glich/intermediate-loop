# Day 1 Practice File 3 - loop Intermediate
# Write your code below
"""
3. Check Strong Number

A number is strong if the sum of the factorial of its digits equals the number itself.

Example: 145 → 1! + 4! + 5! = 145 ✅


n=input("enter any number:")
idx=0
digit=0
total=0
while idx<len(n):
    digit=int(n[idx])
    f=1
    while digit>0:
        f*=digit
        digit-=1
        print(f)
    total += f   # add factorial of digit
    idx+=1
print(total,"hi")
# Check strong number
if total == int(n):
    print(n, "is a Strong Number ✅")
else:
    print(n, "is NOT a Strong Number ❌")
"""

n=int(input("enter any number:"))
digit=n
while n>0:
    digit-=1
    print(digit)


