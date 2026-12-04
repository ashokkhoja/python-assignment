# Q=1

# def print_message(n):
#     if n==0:
#       return
#     print_message(n-1)
#     print("Hello")
# print_message(3)


# Q=2
 
# def show(n):
#     if n < 1:
#         return
#     show(n - 1)
#     if n % 2 == 0:
#         print(n)
# show(10)


# Q=3

# def sum(n):
#     if n < 1:
#         return 0
#     if n % 2 == 1:
#         return n + sum(n - 1)
#     return sum(n - 1)
# print(sum(7))

# Q=4

# count=0
# def num(k):
#     global count
#     if k==0:
#         return 
#     n=k%10
#     if n%5==0 and n !=0:
#         count+=1
#     num(k//10)
# num(52525)
# print(count)

# Q=5

# count=0
# def num(k):
#     global count
#     if k==0:
#         return 
#     n=k%10
#     if n%5==0 and n !=0:
#         count+=1
#     num(k//10)
# num(234)
# print(count)

# Q=6

# def digit(nu):
#     if nu < 10:
#         return nu
#     return digit(nu // 10)
# print(digit(5837))  

# Q=7

# def digit(n, t):
#     if n < 10:
#         return n == t
#     if n % 10 == t:
#         return True
#     return digit(n // 10, t)

# print(digit(4826, 8))

# Q=8

# def string_length(s):
#     if s == "":
#         return 0
#     return 1 + string_length(s[1:])

# print(string_length("coding"))

# Q=9

# def count_vowels(s):
#     if s == "":
#         return 0

#     if s[0] in "aeiou":
#         return 1 + count_vowels(s[1:])
#     else:
#         return count_vowels(s[1:])

# print(count_vowels("education"))

# Q=10

# def palindrome(chr):
#     if len(chr) <= 1:
#         return True
#     if chr[0] != chr[-1]:
#         return False
#     return palindrome(chr[1:-1])
# print(palindrome("level"))