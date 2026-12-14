# A generator function uses yield; values arrive one at a time
def regular(): return 10
def generator(): yield 10
print(type(regular), type(generator))
print(type(regular()), type(generator()))
obj = generator()
print(next(obj))
def calc():
    n = 10
    yield n + 100
    yield n + 200
    yield 'STDOUT', 'STDERR'
    yield 'D1', 'D2', 'D3'
for value in calc(): print(value)
print(list(calc()))
