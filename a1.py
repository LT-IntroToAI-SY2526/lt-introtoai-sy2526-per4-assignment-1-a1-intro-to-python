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
PROBLEM 1: [Sum of numbers]
Task: Write a program that asks the user for a number n and then calculates the sum of all numbers from 1 to n.

Hints:

Use a for loop to iterate from 1 to n.

Keep a variable to store the running total and add each number to it.

"""

n = int(input("Enter a number"))
t = sum(range(1,n+1))
print(f"The sum of numbers form 1 to {n} is {t}")
""""
Problem 2: Find Even Numbers in a List

Task: Given a list of numbers, create a new list that contains only the even numbers.

Example:
Input: [1, 2, 3, 4, 5, 6]
Output: [2, 4, 6]

Hints:

Use a for loop to go through each number in the list.

Use an if statement to check if the number is even (num % 2 == 0).

Append even numbers to a new list.
""""


""""

Problem 3: FizzBuzz (Classic)

Task: Write a program that prints numbers from 1 to 20. For multiples of 3, print "Fizz" instead of the number, for multiples of 5, print "Buzz", and for numbers which are multiples of both 3 and 5, print "FizzBuzz".

Hints:

Use a for loop from 1 to 20.

Use if-elif-else statements to check divisibility by 3 and 5.

Remember to check for multiples of both 3 and 5 first.

Problem 4: Maximum Number in a List

Task: Write a program that finds the maximum number in a list without using the built-in max() function.

Hints:

Assume the first element is the largest initially.

Iterate through the list, and if you find a number larger than the current max, update it.

Problem 5: Count Vowels in a String

Task: Write a program that counts how many vowels (a, e, i, o, u) are in a given string.

Hints:

Loop through each character in the string.

Check if the character is in a string or list of vowels.

Keep a counter to track the number of vowels.
"""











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

print("Testing Problem 1:")
# Add your tests here

print("\nTesting Problem 2:")
# Add your tests here

print("\nTesting Problem 3:")
# Add your tests here

print("\nTesting Problem 4:")
# Add your tests here

print("\nTesting Problem 5:")
# Add your tests here


