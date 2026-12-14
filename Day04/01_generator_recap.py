# Generator: yield produces values one at a time.
def f1():
    yield 10
    yield 10 + 20
    yield 'D1', 'D2'
    yield 'D1', ['F1', 'F2'], ['F3', 'F4']
print(type(f1), type(f1()))
obj = f1()
while True:
    try: print('next:', next(obj))
    except StopIteration:
        print('Generator exhausted (StopIteration)'); break
for item in f1(): print('for:', item)
print('list:', list(f1()))
