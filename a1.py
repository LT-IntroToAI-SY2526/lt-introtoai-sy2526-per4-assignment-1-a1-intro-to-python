# Assignment 1: AI-Generated Python Problems
# Name: [Alex Zhou]
"""
AI-Generated Problem Set

INSTRUCTIONS:
1. Document your original AI prompt below
2. Copy the problems your AI assistant generated
3. Implement solutions for each problem
4. Include comments explaining your approach
5. Test your solutions with different inputs

Remember: The goal is to LEARN, not just get working code!
"""

# =============================================================================
# PART 1: DOCUMENT YOUR AI COLLABORATION
# =============================================================================

"""
MY ORIGINAL AI PROMPT:
[I just started learning Python can you give me 5 basic practice problems]
I just started learning python, can you give me a few simple problems ranging from loops, lists, if then statements, etc. Also give some pointers/hints
Example: "I'm learning Python basics in a high school programming class. 
I have some experience with Java. Can you create 5-7 practice problems that cover..."
"""

# =============================================================================
# PART 2: AI-GENERATED PROBLEMS & SOLUTIONS
# =============================================================================

"""
PROBLEM 1: Sum of numbers
Task: Write a program that asks the user for a number n and then calculates the sum of all numbers from 1 to n.
"""

n = int(input("Enter a number"))
t = sum(range(1,n+1))
print(f"The sum of numbers form 1 to {n} is {t}")
""""
Problem 2: Find Even and Odd numbers

Task: Write a program that akss the user for a number n and then identifies whether it is even or odd

"""
n = (int("Enter a number"))
if (n % 2 == 0):
    print("Even") 
else: 
    print("Odd")
""""

Problem 3: FizzBuzz

Task: Write a program that prints numbers from 1 to 20. For multiples of 3, print "Fizz" instead of the number, for multiples of 5, print "Buzz", and for numbers which are multiples of both 3 and 5, print "FizzBuzz".


"""
for i in range (1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("Fizzbuzz")
    if i % 3:
        print("fizz")
    if i % 5:
        print("buzz")
    else:
        print(i)

"""

Problem 4: Maximum Number in a List

Task: Write a program that finds the maximum number in a list

"""
num = [1,24,45,76,33,3]
largest_value = max(num)
print(num)

"""



Problem 5: Count Vowels in a String

Task: Write a program that counts how many vowels (a, e, i, o, u) are in a given string from the user.

"""
user = input("Enter a word")
i = 0
c = 0
vowels = ["a","e","i","o","u"]
while i < len(vowels):
    











# =============================================================================
# PART 3: TESTING YOUR SOLUTIONS
# =============================================================================


"""
Test all your solutions with different inputs

Add asserts if you feel comfortable

Example:
print("Testing Problem 1:")
print(f"is_even(4): {is_even(4)}")  # Should print True
print(f"is_even(7): {is_even(7)}")  # Should print False
"""

print(" Write a program that asks the user for a number n and then calculates the sum of all numbers")

"""
n = int(input("Enter a number"))
t = sum(range(1,n+1))
print(f"The sum of numbers form 1 to {n} is {t}")
"""

print("\nTesting Problem 2:")
# Add your tests here

print("\nTesting Problem 3:")
# Add your tests here

print("\nTesting Problem 4:")
# Add your tests here

print("\nTesting Problem 5:")
# Add your tests here


