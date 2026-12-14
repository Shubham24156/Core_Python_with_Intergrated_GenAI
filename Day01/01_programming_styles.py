# Procedure-style and functional-style programming
numbers = [10, 20, 30, 40, 50]
def add_100(value):
    return value + 100
results = []
for number in numbers:
    results.append(add_100(number))
print('Procedure style:', results)
print('Functional style:', list(map(lambda a: a + 100, numbers)))
# Object-oriented programming is introduced in later training days.
