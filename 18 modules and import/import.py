# Q=1

# A module is a Python file (.py) that contains Python code such as:

# Q=2

# Imagine writing a program that contains 100 functions in a single file.

# Q=3

# We access its functions and variables using the module name followed by a dot (.).
# We can give a shorter name to a module using the as keyword.

# Q=4

# as keyword ka use kisi module ya function ko short name (alias) dene ke liye hota hai

# Q=5

# math – Mathematical calculations.
# random – Random numbers generate karna.
# datetime – Date and time.
# os – Operating system ke operations.
# sys – Python interpreter se related operations.

# Q=6

# import math
# n = int(input("Enter number: "))
# result = math.sqrt(n)
# print("Square root:", result)

# Q=7

# import random

# num = random.randint(1, 100)

# print(num)


# Q=8

# def welcome(name):
#     print("Welcome", name)

# import greetings
# greetings.welcome("Ashok")


# Q=9

# def add(a, b):
#     return a + b

# def subtract(a, b):
#     return a - b

# def multiply(a, b):
#     return a * b

# def divide(a, b):
#     return a / b



# import operations

# print(operations.add(10, 5))
# print(operations.subtract(10, 5))
# print(operations.multiply(10, 5))
# print(operations.divide(10, 5))


# Q=10

# Iska purpose hai check karna ki Python file directly run ho rahi hai ya kisi doosri file mein import hui hai.

# def hello():
#     print("Hello Python")

# if __name__ == "__main__":
#     print("This is main file")
#     hello()