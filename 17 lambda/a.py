
#  Q=1

add = lambda a, b: a + b

print(add(10, 20))

#  Q=2

square=lambda a:a*a
print(square(6))

#  Q=3

 cube=lambda n: n*n*n
 print(cube(3))

#  Q=4

 check = lambda n: "Even" if n % 2 == 0 else "Odd"
 print(check(8))
 print(check(7))

#  Q=5

 big = lambda a, b: a if a > b else b
 print(big(20,10))

#  Q=6

 f=lambda c: (c*9/5)+32
 print(f(25))

#  Q=7

 l=lambda a: len(a)
 print(l("python"))

#  Q=8

 u=lambda b: b.upper()
 print(u("python"))

#  Q=9

 last=lambda last: last[-1]
 print(last("coding"))

#  Q=10

f=lambda o,d: o-(o*d/100)
print(f(1000,10))