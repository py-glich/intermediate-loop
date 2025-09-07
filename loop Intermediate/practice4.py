# Day 1 Practice File 4 - loop Intermediate
# Write your code below
"""
4. Print Prime Factors of a Number

Take a number n and print its prime factors.

Example: 84 → 2, 2, 3, 7
"""
n = int(input("Enter a number: "))
factors=[]
if n>1:
    i=2
    while n>i:
        if n % i==0:
            factors.append(i) 
            print(n,"not prime")
            print(factors)
            break
        i+=1
        
    else:
        print("prime")
else:
    print("prime")
print("----")

n = int(input("Enter a number: "))
factors = []

i = 2
while n > 1:        # keep dividing until n becomes 1
    if n % i == 0:  
        factors.append(i)
        n = n // i   # reduce n
    else:
        i += 1

print("Prime factors:", factors)