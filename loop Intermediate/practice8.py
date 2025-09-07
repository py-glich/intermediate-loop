# Day 1 Practice File 8 - loop Intermediate
# Write your code below
"""
8. Count Vowels and Consonants in a String (Using Loops)

Take a string input and count how many vowels and consonants it has.
"""
word=input("Enter any word:")
idx=0
vowel=['a','e','i','o','u']
vs=0
cs=0
while idx<len(word):
    dig=word[idx]
    if dig in vowel:
        vs+=1
        print(f"{dig} is a vowels")
    else:
        cs+=1
        print(f"{dig} is a consonant")
    idx+=1
print("total number of vowels",vs)
print("total number off consonant",cs)
