# map transforms every value; filter retains matching values
numbers = [10, 20, 30, 40, 50]
print('Procedure style:')
result = []
def add_100(value): return value + 100
for number in numbers: result.append(add_100(number))
print(result)
print('map +100:', list(map(lambda a: a + 100, numbers)))
print('map booleans:', list(map(lambda a: a > 30, numbers)))
print('filter >30:', list(filter(lambda a: a > 30, numbers)))
# map and filter return iterators in Python 3, not generator objects.
