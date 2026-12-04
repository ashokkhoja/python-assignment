# # Q=1
# def show(n):  
#     if n == 0:
#         print("Stop")
#         return       
                     
#     print(n)   
#     show(n - 1)
#     print(n)   
# show(2)        


# output 2 1 stop 1 2


# Q=2

# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1)

# output: if n == 0:
    # return 0


# Q=3

# def count(n):
#     if n == 0:
#         return
#     count(n - 1)

# count(2)

# Q=4

# def answer(n):
#     if n == 0:
#         return 0

#     return n + answer(n - 1)

# print(answer(3))

# output: 6

# Q=5

# def countdown(n):
#     if n==0:
#         print("Done!")
#         return
#     print(n)
#     countdown(n-1)
# countdown(3)

# Q=6

# def count_up(n):
#     if n <= 0:
#         return
#     if n == 1:
#         print(n)
#         return
#     count_up(n - 1)
#     print(n)
# count_up(4)

#   Q=7

# sum=0 
# def sum_to(n):
#     global sum
#     if n<0:
#         return 
#     sum=sum+n
#     sum_to(n-1)
# sum_to(5)   
# print(sum)

# Q=8
# fact=1
# def factorial(n):
#     global fact
#     if n<=0:
#         return
#     fact=fact*n
#     factorial(n-1)
# factorial(5)
# print(fact)


# Q=9

# def digit_sum(n):
#     if n == 0:   
#         return 0
#     digit = n % 10
#     return digit + digit_sum(n // 10)
# print(digit_sum(583))
# print(digit_sum(7))
# print(digit_sum(0))

# Q=10

# def power(base, exponent):
#     result = 1
#     for i in range(exponent):
#         result = result * base
#     return result
# print(power(2, 5)) 
# print(power(9, 0)) 
# print(power(3, 1))  
 
#  Q=11
# count=0
# def count_digits(n):
#     if n<=0:
#         return

#     return count_digits(n//10)
# count+=1
# print(count_digits(5382))  # 4
# print(count_digits(6))     # 1
# print(count_digits(0))     # 1

# print(count)


# def count_digits(n):
#     if n == 0:
#         return 0
#     return 1 + count_digits(n // 10)
# print(count_digits(5382))  
# print(count_digits(6))     
# print(count_digits(0))     


#  Q=12

# def reverse_text(text):
#     if text=="":
#         return ""
#     return reverse_text(text[1:])+text[0]
# print(reverse_text("cat"))  
# print(reverse_text("a"))   
# print(reverse_text(""))     
    
    
# Q=13

# def fibonacci(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fibonacci(n-1) + fibonacci(n-2)
# print(fibonacci(0))  
# print(fibonacci(1))  
# print(fibonacci(6))  


# Q=14

# def max_digit(n):
#     if n == 0:
#         return 0
#     last = n % 10
#     remaining = max_digit(n // 10)
#     if last > remaining:
#         return last
#     else:
#         return remaining
# print(max_digit(4729)) 
# print(max_digit(555))   
# print(max_digit(0))     

# Q=15

# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)
# print(mystery(4))


# Q=16

# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# print(factorial(0))
# print(factorial(5))


# Q=17

# def stop_at_zero(n):
#     if n == 0:
#         return

#     stop_at_zero(n - 1)

# stop_at_zero(5)

# Q=18

# Too many recursive calls can consume a lot of memory.
# Python has a recursion depth limit.
# It may raise a RecursionError.
# A loop may be better for very large counting tasks because it avoids creating a new function call at every step and uses less memory.