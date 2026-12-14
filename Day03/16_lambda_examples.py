# Named functions versus lambda (anonymous functions)
def add(a1, a2): return a1 + a2
add_lambda = lambda a1, a2: a1 + a2
print(add(10, 20), add_lambda(10, 20))
def tax(a): return a * 0.18
tax_lambda = lambda a: a * 0.18
print(tax(1500), tax_lambda(1500))
print((lambda a: a.upper())('welcome'))
print((lambda a, b: a > b)(150, 45))
def choose(value):
    if 100 < value < 200: return value + 100
    elif 500 < value < 600: return value + 500
    return value + 1000
wrapped = lambda value: choose(value)
print(wrapped(150))
import math
print((lambda value: math.sin(value))(30))  # 30 radians, not degrees
print((lambda value: value.split(':'))('root:x:bin:bash'))
